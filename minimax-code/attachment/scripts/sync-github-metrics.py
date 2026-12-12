#!/usr/bin/env python3
"""抓取 MiniMax Code 的 GitHub 生态数据（issue / PR / review / 关联 / 评论元数据）并落盘为可离线复现的截面。

用法：
    python3 scripts/sync-github-metrics.py --repo MiniMax-AI/minimax-code
    python3 scripts/sync-github-metrics.py --repo MiniMax-AI/minimax-code --date 2026-12-12
    python3 scripts/sync-github-metrics.py --repo MiniMax-AI/minimax-code --force   # 覆盖同日截面
    python3 scripts/sync-github-metrics.py --from-dump github-metrics/2026-12-12 # 离线重算指标

产物（`attachment/github-metrics/<YYYY-MM-DD>/`）：
    meta.json          查询时点、端点、口径、取数结果与差额、限流状态
    issues.jsonl       每条 issue（含 label、评论数、维护者首次回复等派生字段）
    pulls.jsonl        每条 PR（含 merged_at、体积、作者关联、review 判定、关联 issue）
    bodies.jsonl.gz    issue / PR 正文（gzip），供后续做设计动机与问题主题分析
    metrics.json       全部聚合数字（章内数字的唯一出处）

## 为什么落盘响应，而不是只记查询命令

issue / PR 是活数据，与代码快照的 sha 没有绑定关系；同一命令隔一天跑出来的数字不同。
冻结「一次响应的归一化切片」，数字才能跨人、跨时点复现——口径同 `upstream-docs/`：
不冻结线上状态，冻结一份可核对的镜像。

## 口径（章内数字按此取用，不另立定义）

1. **PR 与 issue 同号段**：GitHub 两者共享编号空间。总数应为两者之和；若与最大编号不符，
   差额记入 `meta.json.missing_numbers`，不当作总数的一部分。
2. **合并判定**：`merged_at` 非空才算合并；`state=closed` 且 `merged_at` 为空是「关闭未合并」。
   不使用 `closed_at` 推断合并。
3. **bot / 自动化账号单列**：按登录名启发式判定（`*bot` / `[bot]`、`copilot-` / `codex-` 前缀、
   `*-connector`、`github-actions`、`dependabot`、`renovate`），覆盖不以 `bot` 结尾的 AI 评审 App。
   这些账号不计入人类贡献者与内外划分，review 统计另给「人工 / 自动化」两套数。
4. **内外划分**：只看 `author_association`（`NONE` / `CONTRIBUTOR` 为无写权限者，
   `COLLABORATOR` / `MEMBER` / `OWNER` 为有写权限者）。**不用邮箱域名**——多数核心开发者用个人邮箱。
   `CONTRIBUTOR` 是「此前有过合并 PR」，不等于外部人（内部人用个人账号提交时也会落在这里）；
   因此「外部合并占比」是该渠道的上限。
5. **分母写清**：issue 的比例以 issue 总数为分母；PR 的比例以 PR 总数为分母；合并相关的比例
   以已合并 PR 数为分母。不同分母的比例不得相加。
6. **取数通道单一**：只用 REST 列表端点分页（`/issues`、`/pulls`）与 GraphQL 批量查询。
   不使用 `search/issues` 的 `total_count` 做最终数字——搜索索引有滞后，且 1,000 条封顶。
7. **label 不是分类维度**：label 覆盖率低（实测约四分之一），按 label 分类会系统性漏项；
   本节只报「有 label 的比例」，不按 label 归纳主题。

## 认证

依次尝试：`GITHUB_TOKEN` / `GH_TOKEN` 环境变量 → `gh auth token`。
REST 与 GraphQL 都走同一 token。限流：核心 5,000/小时、GraphQL 5,000 点/小时，
本脚本约 1,000 次请求，正常一次跑完。

退出码：0 = 成功；1 = 致命错误；2 = 部分对象抓取失败（已落盘成功的部分）。
"""
import argparse
import gzip
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

API = 'https://api.github.com'
GRAPHQL = 'https://api.github.com/graphql'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_ROOT = os.path.normpath(os.path.join(HERE, '..', 'github-metrics'))
CONCURRENCY = 6
PER_PAGE = 100
REVIEW_BATCH = 50
CJK_RE = re.compile(r'[\u3400-\u9fff]')
APPROVE_RE = re.compile(r'(?m)^\s*/approve\b', re.I)
MAINTAINER_ASSOC = {'COLLABORATOR', 'MEMBER', 'OWNER'}

TOKEN = None
_print_lock = threading.Lock()
_failures = []


def log(msg):
    with _print_lock:
        print(msg, flush=True)


def read_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def auth_token():
    for key in ('GITHUB_TOKEN', 'GH_TOKEN'):
        if os.environ.get(key):
            return os.environ[key].strip()
    try:
        out = subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True, timeout=10)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def request(path, data=None, headers=None, retries=4):
    """REST / GraphQL 通用请求，带 403/429 退避。"""
    url = path if path.startswith('http') else API + path
    body = None if data is None else json.dumps(data).encode()
    hdrs = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'minimax-code-research/1.0',
        'Authorization': f'Bearer {TOKEN}',
    }
    if headers:
        hdrs.update(headers)
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, headers=hdrs,
                                     method='POST' if body else 'GET')
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode()), dict(resp.headers)
        except urllib.error.HTTPError as e:
            payload = e.read().decode(errors='replace')
            if e.code in (403, 429) and attempt < retries - 1:
                reset = e.headers.get('X-RateLimit-Reset')
                wait = max(int(reset) - int(time.time()), 1) if reset else 30
                wait = min(wait, 120)
                log(f'  限流 {e.code}，等待 {wait}s（{path[:80]}）')
                time.sleep(wait)
                continue
            if e.code >= 500 and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f'{e.code} {path}: {payload[:300]}')
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f'网络错误 {path}: {e}')
    raise RuntimeError(f'重试耗尽 {path}')


def paginate(path):
    """按 Link 头取完一个列表端点。"""
    items = []
    url = path + ('&' if '?' in path else '?') + f'per_page={PER_PAGE}'
    page = 0
    while url:
        data, headers = request(url)
        if not isinstance(data, list):
            raise RuntimeError(f'列表端点返回非数组：{url}')
        items.extend(data)
        page += 1
        link = headers.get('Link', '')
        m = re.search(r'<([^>]+)>;\s*rel="next"', link)
        url = m.group(1) if m else None
        if page % 10 == 0:
            log(f'  {path.split("?")[0]} … {len(items)} 条')
    return items


def iso(dt):
    if not dt:
        return None
    return dt.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def parse(dt):
    return datetime.fromisoformat(dt.replace('Z', '+00:00')) if dt else None


def hours(a, b):
    if not a or not b:
        return None
    return round((b - a).total_seconds() / 3600, 2)


def quantile(vals, q):
    if not vals:
        return None
    s = sorted(vals)
    idx = min(int(round(q * (len(s) - 1))), len(s) - 1)
    return s[idx]


# 自动化账号的判定：GitHub App 不一定以 `bot` 结尾（如 chatgpt-codex-connector、
# copilot-pull-request-reviewer）。按后缀与已知前缀判定，避免把 AI 评审算成人工评审。
AUTOMATION_RE = re.compile(
    r'(?i)(\[bot\]$|bot$|^copilot-|^codex-|^github-actions$|^github-advanced-security$|^dependabot|^renovate|'
    r'-connector$|^changesets?)'
)


def is_bot(login):
    return bool(login) and bool(AUTOMATION_RE.search(login))


# ---------- 采集 ----------

def collect_reviews(pr_numbers):
    """GraphQL 批量取 review 判定、review 明细、关联 issue。"""
    out = {}
    records = []
    batches = [pr_numbers[i:i + REVIEW_BATCH] for i in range(0, len(pr_numbers), REVIEW_BATCH)]
    lock = threading.Lock()

    def one(batch):
        aliases = []
        for n in batch:
            aliases.append(
                f'p{n}: pullRequest(number: {n}) {{'
                f' reviewDecision reviews(first: 50) {{ totalCount nodes {{'
                f' author {{ login }} state createdAt body }} }}'
                f' closingIssuesReferences(first: 20) {{ totalCount nodes {{ number }} }} }}'
            )
        query = '{repository(owner:"%s",name:"%s"){%s}}' % (OWNER, NAME, ' '.join(aliases))
        try:
            data, _ = request(GRAPHQL, {'query': query})
        except RuntimeError as e:
            with lock:
                _failures.append(f'reviews batch {batch[0]}..{batch[-1]}: {e}')
            return
        nodes = (data.get('data') or {}).get('repository') or {}
        with lock:
            for n in batch:
                node = nodes.get(f'p{n}')
                if not node:
                    continue
                refs = node.get('closingIssuesReferences') or {}
                rv = node.get('reviews') or {}
                out[n] = {
                    'review_decision': node.get('reviewDecision'),
                    'review_count': rv.get('totalCount', 0),
                    'closing_ref_count': refs.get('totalCount', 0),
                    'closing_refs': sorted((x or {}).get('number') for x in (refs.get('nodes') or [])
                                           if (x or {}).get('number')),
                }
                for r in (rv.get('nodes') or []):
                    records.append({
                        'pull': n,
                        'author': ((r or {}).get('author') or {}).get('login'),
                        'state': (r or {}).get('state'),
                        'created_at': (r or {}).get('createdAt'),
                        'body': (r or {}).get('body') or '',
                    })

    with ThreadPoolExecutor(CONCURRENCY) as pool:
        list(pool.map(one, batches))
    return out, records


def collect_full_reviews(pr_numbers):
    """对 review 数超过 GraphQL 批次上限的 PR，用 REST 取全量 review。"""
    out = []
    lock = threading.Lock()

    def one(n):
        try:
            rows = paginate(f'/repos/{OWNER}/{NAME}/pulls/{n}/reviews')
        except RuntimeError as e:
            with lock:
                _failures.append(f'reviews #{n}: {e}')
            return
        recs = [{
            'pull': n,
            'author': ((r.get('user') or {}).get('login')),
            'state': r.get('state'),
            'created_at': r.get('submitted_at'),
            'body': r.get('body') or '',
        } for r in rows]
        with lock:
            out.extend(recs)

    with ThreadPoolExecutor(CONCURRENCY) as pool:
        list(pool.map(one, pr_numbers))
    return out


def collect_comments(issue_numbers, issue_authors):
    """取 issue 评论：元数据用于统计，正文单独落盘（后续做设计动机与争议分析）。"""
    out = {}
    records = []
    lock = threading.Lock()

    def one(n):
        try:
            comments = paginate(f'/repos/{OWNER}/{NAME}/issues/{n}/comments')
        except RuntimeError as e:
            with lock:
                _failures.append(f'comments #{n}: {e}')
            return
        issue_author = issue_authors.get(n)
        rec = {
            'comment_count': len(comments),
            'maintainer_comment_count': 0,
            'non_author_comment_count': 0,
            'first_comment_at': None,
            'first_maintainer_comment_at': None,
            'first_non_author_at': None,
            'approved_by_maintainer': False,
            'approve_in_any_comment': False,
        }
        rows = []
        for c in comments:
            assoc = c.get('author_association')
            created = parse(c.get('created_at'))
            body = c.get('body') or ''
            login = (c.get('user') or {}).get('login')
            rows.append({
                'issue': n,
                'id': c.get('id'),
                'author': login,
                'author_association': assoc,
                'created_at': c.get('created_at'),
                'body': body,
            })
            if login != issue_author:
                rec['non_author_comment_count'] += 1
                if rec['first_non_author_at'] is None:
                    rec['first_non_author_at'] = iso(created)
            if APPROVE_RE.search(body):
                rec['approve_in_any_comment'] = True
            if assoc in MAINTAINER_ASSOC:
                rec['maintainer_comment_count'] += 1
                if rec['first_maintainer_comment_at'] is None:
                    rec['first_maintainer_comment_at'] = iso(created)
                if APPROVE_RE.search(body):
                    rec['approved_by_maintainer'] = True
            if rec['first_comment_at'] is None:
                rec['first_comment_at'] = iso(created)
        with lock:
            out[n] = rec
            records.extend(rows)

    with ThreadPoolExecutor(CONCURRENCY) as pool:
        list(pool.map(one, issue_numbers))
    return out, records


def load_dump(dirp):
    """读取已落盘截面（不访问网络）。"""
    def jsonl(name):
        with open(os.path.join(dirp, name), encoding='utf-8') as f:
            return [json.loads(l) for l in f if l.strip()]

    issues = jsonl('issues.jsonl')
    pulls = jsonl('pulls.jsonl')
    with gzip.open(os.path.join(dirp, 'comments.jsonl.gz'), 'rt', encoding='utf-8') as f:
        comment_records = [json.loads(l) for l in f if l.strip()]
    with gzip.open(os.path.join(dirp, 'reviews.jsonl.gz'), 'rt', encoding='utf-8') as f:
        review_records = [json.loads(l) for l in f if l.strip()]
    return issues, pulls, comment_records, review_records


def comments_from_records(records, issue_authors):
    """从评论正文记录重建 per-issue 聚合（口径与在线抓取一致）。"""
    agg = {}
    for c in records:
        n = c['issue']
        a = agg.setdefault(n, {
            'comment_count': 0, 'maintainer_comment_count': 0, 'non_author_comment_count': 0,
            'first_comment_at': None, 'first_maintainer_comment_at': None,
            'first_non_author_at': None, 'approved_by_maintainer': False,
            'approve_in_any_comment': False,
        })
        a['comment_count'] += 1
        created = c.get('created_at')
        if created and (a['first_comment_at'] is None or created < a['first_comment_at']):
            a['first_comment_at'] = created
        if c.get('author') != issue_authors.get(n):
            a['non_author_comment_count'] += 1
            if created and (a['first_non_author_at'] is None or created < a['first_non_author_at']):
                a['first_non_author_at'] = created
        approved = bool(APPROVE_RE.search(c.get('body') or ''))
        if approved:
            a['approve_in_any_comment'] = True
        if c.get('author_association') in MAINTAINER_ASSOC:
            a['maintainer_comment_count'] += 1
            if created and (a['first_maintainer_comment_at'] is None
                            or created < a['first_maintainer_comment_at']):
                a['first_maintainer_comment_at'] = created
            if approved:
                a['approved_by_maintainer'] = True
    return agg


def probe_missing(numbers):
    """对编号空洞做一次 GET，区分「已删除」与「索引外」。"""
    out = []
    for n in numbers:
        try:
            request(f'/repos/{OWNER}/{NAME}/issues/{n}')
            out.append({'number': n, 'status': 'exists'})
        except RuntimeError as e:
            msg = str(e)
            code = msg.split(' ')[0] if msg else ''
            out.append({'number': n, 'status': f'http_{code}' if code.isdigit() else 'error'})
    return out


# ---------- 归一化 ----------

def norm_issue(raw):
    labels = [l.get('name') for l in (raw.get('labels') or []) if isinstance(l, dict)]
    user = (raw.get('user') or {}).get('login')
    return {
        'number': raw['number'],
        'title': raw.get('title') or '',
        'state': raw.get('state'),
        'state_reason': raw.get('state_reason'),
        'created_at': raw.get('created_at'),
        'closed_at': raw.get('closed_at'),
        'author': user,
        'author_association': raw.get('author_association'),
        'bot': is_bot(user),
        'labels': labels,
        'comments': raw.get('comments', 0),
        'cjk_title': bool(CJK_RE.search(raw.get('title') or '')),
    }


def norm_pull(raw):
    labels = [l.get('name') for l in (raw.get('labels') or []) if isinstance(l, dict)]
    user = (raw.get('user') or {}).get('login')
    return {
        'number': raw['number'],
        'title': raw.get('title') or '',
        'state': raw.get('state'),
        'draft': raw.get('draft', False),
        'created_at': raw.get('created_at'),
        'closed_at': raw.get('closed_at'),
        'merged_at': raw.get('merged_at'),
        'merged': raw.get('merged_at') is not None,
        'author': user,
        'author_association': raw.get('author_association'),
        'bot': is_bot(user),
        'base_ref': (raw.get('base') or {}).get('ref'),
        'head_ref': (raw.get('head') or {}).get('ref'),
        'labels': labels,
        # 注意：列表端点不返回 PR 的体积、提交数与评论数（这些只在单 PR 详情里）；
        # 不在这里补 0，避免下游把「字段不存在」当成「数量为 0」。
        'cjk_title': bool(CJK_RE.search(raw.get('title') or '')),
    }


# ---------- 聚合 ----------

def assoc_dist(rows):
    c = Counter(r['author_association'] or 'UNKNOWN' for r in rows)
    return dict(sorted(c.items(), key=lambda kv: -kv[1]))


def by_month(rows, field):
    c = Counter()
    for r in rows:
        dt = parse(r.get(field))
        if dt:
            c[dt.strftime('%Y-%m')] += 1
    return dict(sorted(c.items()))


def build_metrics(issues, pulls, reviews, comments, review_records, comment_records):
    for p in pulls:
        rv = reviews.get(p['number'], {})
        p['review_decision'] = rv.get('review_decision')
        p['review_count'] = rv.get('review_count', 0)
        p['closing_refs'] = rv.get('closing_refs', [])

    merged = [p for p in pulls if p['merged']]
    open_prs = [p for p in pulls if p['state'] == 'open']
    unmerged = [p for p in pulls if p['state'] == 'closed' and not p['merged']]

    human_prs = [p for p in pulls if not p['bot']]
    human_merged = [m for m in merged if not m['bot']]
    human_issues = [i for i in issues if not i['bot']]
    human_pr_numbers = {p['number'] for p in human_prs}
    issue_by_number = {i['number']: i for i in issues}

    # review 事件（含 COMMENTED）按 PR 归并；只用人类 PR 统计。
    # 自动化评审（AI 代码评审、Copilot 等）单列——它们抬高「有 review」的比例，
    # 但不代表有人读过。
    review_states = defaultdict(set)          # 任意来源
    human_review_states = defaultdict(set)    # 只算人工 review
    for r in review_records:
        if r['pull'] not in human_pr_numbers:
            continue
        review_states[r['pull']].add(r['state'])
        if not is_bot(r['author']):
            human_review_states[r['pull']].add(r['state'])
    prs_any_review = {n for n in human_pr_numbers if review_states.get(n)}
    prs_with_human_review = {n for n in human_pr_numbers if human_review_states.get(n)}
    prs_with_approved = {n for n in prs_any_review if 'APPROVED' in review_states[n]}
    prs_with_human_approved = {n for n in prs_with_human_review if 'APPROVED' in human_review_states[n]}
    prs_with_changes = {n for n in prs_any_review if 'CHANGES_REQUESTED' in review_states[n]}
    prs_comment_only = prs_any_review - prs_with_approved - prs_with_changes

    # reviewDecision 是「当前判定」（可能因分支保护要求而停在 REVIEW_REQUIRED），
    # 与「是否发生过 review」是两回事，两者都报，不互相替代。
    rd = Counter((p.get('review_decision') or 'NO_DECISION') for p in human_prs)
    rd_merged = Counter((p.get('review_decision') or 'NO_DECISION') for p in human_merged)

    review_event_states = Counter(r['state'] for r in review_records if r['pull'] in human_pr_numbers)
    human_review_event_states = Counter(r['state'] for r in review_records
                                        if r['pull'] in human_pr_numbers and not is_bot(r['author']))
    reviewer_counts = Counter(r['author'] for r in review_records
                              if r['pull'] in human_pr_numbers and r['author'] and not is_bot(r['author']))
    automation_review_events = sum(1 for r in review_records
                                   if r['pull'] in human_pr_numbers and is_bot(r['author']))
    automation_reviewers = Counter(r['author'] for r in review_records
                                   if r['pull'] in human_pr_numbers and is_bot(r['author']))

    closing_numbers = set()
    for p in merged:
        closing_numbers.update(p.get('closing_refs') or [])
    closed_by_pr = closing_numbers & set(issue_by_number)
    closed_issue_rows = [issue_by_number[n] for n in closed_by_pr]

    # 评论派生字段挂回 issue
    for i in issues:
        c = comments.get(i['number'], {})
        i['maintainer_replied'] = c.get('maintainer_comment_count', 0) > 0
        i['non_author_replied'] = c.get('non_author_comment_count', 0) > 0
        i['first_comment_at'] = c.get('first_comment_at')
        i['first_maintainer_comment_at'] = c.get('first_maintainer_comment_at')
        i['first_non_author_at'] = c.get('first_non_author_at')
        i['first_response_hours'] = hours(parse(i['created_at']), parse(c.get('first_comment_at')))
        i['first_non_author_hours'] = hours(parse(i['created_at']), parse(c.get('first_non_author_at')))
        i['approved_by_maintainer'] = c.get('approved_by_maintainer', False)
        i['approved_by_anyone'] = c.get('approve_in_any_comment', False)

    closed_issues = [i for i in issues if i['state'] == 'closed']
    ttc = [hours(parse(i['created_at']), parse(i['closed_at'])) for i in closed_issues]
    ttm = [hours(parse(p['created_at']), parse(p['merged_at'])) for p in merged]
    ttr = [i['first_response_hours'] for i in issues if i['first_response_hours'] is not None]
    ttn = [i['first_non_author_hours'] for i in issues if i['first_non_author_hours'] is not None]

    metrics = {
        'repo': f'{OWNER}/{NAME}',
        'fetched_at': NOW,
        'counts': {
            'issues': len(issues),
            'issues_open': sum(1 for i in issues if i['state'] == 'open'),
            'issues_closed': len(closed_issues),
            'issues_with_labels': sum(1 for i in issues if i['labels']),
            'issues_zero_comment': sum(1 for i in issues if not i['comments']),
            'issues_cjk_title': sum(1 for i in issues if i['cjk_title']),
            'issues_bot': sum(1 for i in issues if i['bot']),
            'issues_non_author_replied': sum(1 for i in issues if i.get('non_author_replied')),
            'issues_maintainer_replied': sum(1 for i in issues if i.get('maintainer_replied')),
            'issues_approved_by_maintainer': sum(1 for i in issues if i.get('approved_by_maintainer')),
            'issues_approved_by_anyone': sum(1 for i in issues if i.get('approved_by_anyone')),
            'issue_state_reasons': dict(sorted(Counter(
                i.get('state_reason') or 'NONE' for i in closed_issues).items(), key=lambda kv: -kv[1])),
            'issues_closed_by_merged_pr': len(closed_by_pr),
            'prs': len(pulls),
            'prs_open': len(open_prs),
            'prs_merged': len(merged),
            'prs_closed_unmerged': len(unmerged),
            'prs_bot': sum(1 for p in pulls if p['bot']),
            'prs_bot_merged': sum(1 for p in merged if p['bot']),
            'prs_with_closing_refs': sum(1 for p in pulls if p.get('closing_refs')),
            'prs_merged_with_closing_refs': sum(1 for p in merged if p.get('closing_refs')),
            'prs_cjk_title': sum(1 for p in pulls if p['cjk_title']),
        },
        'author_association': {
            'issues': assoc_dist(issues),
            'issues_human': assoc_dist(human_issues),
            'issues_closed_by_merged_pr': assoc_dist(closed_issue_rows),
            'prs': assoc_dist(pulls),
            'prs_merged': assoc_dist(merged),
            'prs_merged_human': assoc_dist(human_merged),
            'issue_comments': dict(sorted(Counter(c['author_association'] or 'UNKNOWN'
                                                  for c in comment_records).items(), key=lambda kv: -kv[1])),
        },
        'external_merged_upper_bound': {
            'count': sum(1 for p in human_merged if p['author_association'] in ('NONE', 'CONTRIBUTOR')),
            'denominator': len(human_merged),
            'note': 'CONTRIBUTOR 含用个人账号提交的内部人，故此数是上限，不是外部贡献的确数',
        },
        'reviews': {
            'human_prs': len(human_prs),
            'human_prs_with_any_review': len(prs_any_review),
            'human_prs_with_any_review_ratio': round(len(prs_any_review) / len(human_prs), 4) if human_prs else None,
            'human_prs_without_any_review': len(human_pr_numbers - prs_any_review),
            'human_prs_with_human_review': len(prs_with_human_review),
            'human_prs_with_human_review_ratio': round(len(prs_with_human_review) / len(human_prs), 4) if human_prs else None,
            'human_prs_without_human_review': len(human_pr_numbers - prs_with_human_review),
            'human_prs_with_approved_review': len(prs_with_approved),
            'human_prs_with_human_approved': len(prs_with_human_approved),
            'human_prs_with_changes_requested': len(prs_with_changes),
            'human_prs_comment_only': len(prs_comment_only),
            'review_event_states': dict(sorted(review_event_states.items(), key=lambda kv: -kv[1])),
            'human_review_event_states': dict(sorted(human_review_event_states.items(), key=lambda kv: -kv[1])),
            'total_review_events_human_prs': sum(review_event_states.values()),
            'automation_review_events': automation_review_events,
            'automation_reviewers': [{'login': k, 'n': v} for k, v in automation_reviewers.most_common(5)],
            'top_human_reviewers': [{'login': k, 'n': v} for k, v in reviewer_counts.most_common(10)],
            'decision_dist_all_human': dict(sorted(rd.items(), key=lambda kv: -kv[1])),
            'decision_dist_human_merged': dict(sorted(rd_merged.items(), key=lambda kv: -kv[1])),
            'decision_note': 'reviewDecision 是当前判定；APPROVED 才表示当前满足批准条件，'
                             'REVIEW_REQUIRED 表示仍未满足（即使曾有人 approve）',
            'truncation_note': 'GraphQL 每 PR 取前 50 条，超过 50 条的 PR 已用 REST 补全；'
                               'state 分布为全量，PR 级占比不受影响',
            'automation_note': 'automation_review_events 按登录名启发式判定（bot 后缀、copilot-/codex-、*-connector 等），'
                               '不是 GitHub 官方字段；人工 review 统计已扣除这些账号',
        },
        'links': {
            'issues_closed_by_merged_pr': len(closed_by_pr),
            'issues_closed_by_merged_pr_ratio': round(len(closed_by_pr) / len(issues), 4) if issues else None,
            'prs_with_closing_refs': sum(1 for p in pulls if p.get('closing_refs')),
            'merged_prs_with_closing_refs': sum(1 for p in merged if p.get('closing_refs')),
            'distinct_issues_referenced': len(closing_numbers),
        },
        'timing_hours': {
            'issue_time_to_close_median': quantile([v for v in ttc if v is not None], 0.5),
            'issue_time_to_close_p90': quantile([v for v in ttc if v is not None], 0.9),
            'issue_first_response_median': quantile(ttr, 0.5),
            'issue_first_response_p90': quantile(ttr, 0.9),
            'issue_first_non_author_response_median': quantile(ttn, 0.5),
            'issue_first_non_author_response_p90': quantile(ttn, 0.9),
            'pr_time_to_merge_median': quantile([v for v in ttm if v is not None], 0.5),
            'pr_time_to_merge_p90': quantile([v for v in ttm if v is not None], 0.9),
            'basis': '仅统计有该时间戳的对象，不是全体；首响只统计有评论的 issue；'
                     'issue 的关闭时间取 closed_at，与是否由 PR 关闭无关',
        },
        'monthly': {
            'issues_created': by_month(issues, 'created_at'),
            'issues_closed': by_month(closed_issues, 'closed_at'),
            'prs_created': by_month(pulls, 'created_at'),
            'prs_merged': by_month(merged, 'merged_at'),
        },
    }
    return metrics


# ---------- 主流程 ----------

def main():
    global TOKEN, OWNER, NAME, NOW
    ap = argparse.ArgumentParser(description='抓取并落盘 GitHub 生态数据截面')
    ap.add_argument('--repo', help='owner/name（抓取时必填；--from-dump 时可省略）')
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'), help='截面目录名（默认今天）')
    ap.add_argument('--force', action='store_true', help='覆盖已存在的同日截面')
    ap.add_argument('--from-dump', metavar='DIR',
                    help='不发网络请求，从已落盘目录重算 metrics.json（口径或 bot 判定变化时用）')
    args = ap.parse_args()

    if args.from_dump:
        dirp = args.from_dump
        meta_fp = os.path.join(dirp, 'meta.json')
        if not os.path.exists(meta_fp):
            print(f'致命：{dirp} 下没有 meta.json')
            return 1
        meta = json.loads(read_text(meta_fp))
        OWNER, NAME = meta['repo'].split('/', 1)
        NOW = meta.get('fetched_at') or datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        issues, pulls, comment_records, review_records = load_dump(dirp)
        for i in issues:
            i['bot'] = is_bot(i['author'])
        for p in pulls:
            p['bot'] = is_bot(p['author'])
        reviews = {p['number']: {
            'review_decision': p.get('review_decision'),
            'review_count': p.get('review_count', 0),
            'closing_refs': p.get('closing_refs') or [],
        } for p in pulls}
        comments = comments_from_records(comment_records, {i['number']: i['author'] for i in issues})
        metrics = build_metrics(issues, pulls, reviews, comments, review_records, comment_records)
        with open(os.path.join(dirp, 'metrics.json'), 'w', encoding='utf-8') as f:
            json.dump(metrics, f, ensure_ascii=False, indent=2)
            f.write('\n')
        meta['metrics_recomputed_at'] = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        meta['automation_rule'] = AUTOMATION_RE.pattern
        meta.setdefault('collection', {})
        meta['collection'].update({
            'issues': len(issues),
            'pulls': len(pulls),
            'comment_records': len(comment_records),
            'review_records': len(review_records),
        })
        with open(meta_fp, 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print(json.dumps(metrics['counts'], ensure_ascii=False, indent=2))
        return 0

    if not args.repo or '/' not in args.repo:
        print('致命：抓取模式需要 --repo owner/name')
        return 1
    OWNER, NAME = args.repo.split('/', 1)
    NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    TOKEN = auth_token()
    if not TOKEN:
        print('致命：没有 GitHub token（GITHUB_TOKEN / GH_TOKEN / gh auth token 均不可用）')
        return 1

    out = os.path.join(OUT_ROOT, args.date)
    if os.path.exists(out) and not args.force:
        print(f'致命：{out} 已存在。截面不可覆盖——换 --date，或确认要重抓时加 --force')
        return 1
    os.makedirs(out, exist_ok=True)

    log(f'抓取 {OWNER}/{NAME} → {out}')
    log('REST：issues（含 PR）+ pulls')
    raw_issues = paginate(f'/repos/{OWNER}/{NAME}/issues?state=all&sort=created&direction=asc')
    raw_pulls = paginate(f'/repos/{OWNER}/{NAME}/pulls?state=all&sort=created&direction=asc')

    issues = [norm_issue(x) for x in raw_issues if 'pull_request' not in x]
    pulls = [norm_pull(x) for x in raw_pulls]
    log(f'  issue {len(issues)} 条，PR {len(pulls)} 条')

    log(f'评论：{sum(1 for i in issues if i["comments"])} 个有评论的 issue')
    comments, comment_records = collect_comments(
        [i['number'] for i in issues if i['comments']],
        {i['number']: i['author'] for i in issues},
    )

    log(f'GraphQL：review 判定、明细与关联 issue（{len(pulls)} 个 PR）')
    reviews, review_records = collect_reviews([p['number'] for p in pulls])

    # GraphQL 每 PR 只取前 50 条 review；超过的用 REST 补全，避免 state 分布少计
    oversized = [n for n, r in reviews.items() if (r.get('review_count') or 0) > 50]
    if oversized:
        log(f'  补全 review 明细：{len(oversized)} 个 PR 超过 50 条')
        full = collect_full_reviews(sorted(oversized))
        review_records = [r for r in review_records if r['pull'] not in set(oversized)] + full

    max_number = max([i['number'] for i in issues] + [p['number'] for p in pulls], default=0)
    missing = [n for n in range(1, max_number + 1)
               if n not in {i['number'] for i in issues} and n not in {p['number'] for p in pulls}]
    log(f'编号空洞：{len(missing)} 个（最大编号 {max_number}）')
    missing_probe = probe_missing(missing) if missing else []

    metrics = build_metrics(issues, pulls, reviews, comments, review_records, comment_records)

    meta = {
        'repo': f'{OWNER}/{NAME}',
        'snapshot_date': args.date,
        'fetched_at': NOW,
        'fetched_by': 'scripts/sync-github-metrics.py',
        'endpoints': {
            'issues': f'GET /repos/{OWNER}/{NAME}/issues?state=all&sort=created&direction=asc',
            'pulls': f'GET /repos/{OWNER}/{NAME}/pulls?state=all&sort=created&direction=asc',
            'comments': f'GET /repos/{OWNER}/{NAME}/issues/:number/comments',
            'graphql': 'repository.pullRequest(number){reviewDecision reviews{totalCount} closingIssuesReferences}',
        },
        'collection': {
            'issues': len(issues),
            'pulls': len(pulls),
            'issues_with_comments': sum(1 for i in issues if i['comments']),
            'comment_records': len(comment_records),
            'review_records': len(review_records),
            'max_number': max_number,
            'missing_numbers_count': len(missing),
            'missing_numbers': missing,
            'missing_probe': missing_probe,
            'failures': _failures,
        },
        'caveats': [
            'PR 与 issue 同号段，总数 = 两者之和；编号空洞不补、不当作对象。',
            '合并以 merged_at 非空判定；不按 closed_at 推断。',
            'bot 账号单列，不进人类贡献者与内外划分。',
            '内外划分只看 author_association；CONTRIBUTOR 不等于外部人，外部占比只作上限。',
            'label 覆盖率低，只报覆盖率，不按 label 归纳主题。',
            '不使用 search 的 total_count 作最终数字（索引滞后、1000 条封顶）。',
            '评论只取元数据与首响时间，不取正文（正文在 bodies.jsonl.gz）。',
            'PR 列表端点不返回体积、提交数、评论数——pulls.jsonl 不含这些字段；需要时按 PR 详情另抓。',
        ],
        'rate_limit': None,
    }
    try:
        rl, _ = request('/rate_limit')
        meta['rate_limit'] = {k: v for k, v in (rl.get('resources') or {}).items()
                              if k in ('core', 'graphql', 'search')}
    except RuntimeError:
        pass

    with open(os.path.join(out, 'issues.jsonl'), 'w', encoding='utf-8') as f:
        for i in issues:
            f.write(json.dumps(i, ensure_ascii=False) + '\n')
    with open(os.path.join(out, 'pulls.jsonl'), 'w', encoding='utf-8') as f:
        for p in pulls:
            f.write(json.dumps(p, ensure_ascii=False) + '\n')
    with gzip.open(os.path.join(out, 'bodies.jsonl.gz'), 'wt', encoding='utf-8') as f:
        for x in raw_issues:
            if x.get('body'):
                f.write(json.dumps({'number': x['number'], 'kind': 'issue' if 'pull_request' not in x else 'pull',
                                    'body': x['body']}, ensure_ascii=False) + '\n')
        seen = {x['number'] for x in raw_issues}
        for x in raw_pulls:
            if x.get('body') and x['number'] not in seen:
                f.write(json.dumps({'number': x['number'], 'kind': 'pull', 'body': x['body']},
                                   ensure_ascii=False) + '\n')
    with gzip.open(os.path.join(out, 'comments.jsonl.gz'), 'wt', encoding='utf-8') as f:
        for c in comment_records:
            f.write(json.dumps(c, ensure_ascii=False) + '\n')
    with gzip.open(os.path.join(out, 'reviews.jsonl.gz'), 'wt', encoding='utf-8') as f:
        for r in review_records:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(os.path.join(out, 'metrics.json'), 'w', encoding='utf-8') as f:
        json.dump(metrics, f, ensure_ascii=False, indent=2)
        f.write('\n')
    with open(os.path.join(out, 'meta.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
        f.write('\n')

    log(f'完成：{out}')
    print(json.dumps({k: metrics['counts'][k] for k in metrics['counts']}, ensure_ascii=False, indent=2))
    if _failures:
        print(f'警告：{len(_failures)} 个对象抓取失败，见 meta.json.collection.failures', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
