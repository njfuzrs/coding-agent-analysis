#!/usr/bin/env python3
"""代码规模统计（L1 / L2 三层口径，跨样本同一把尺子）。

用法：
    python3 loc-stats.py <repo_dir> [ts|rs] [src_roots...]

例：
    python3 loc-stats.py ~/Code/person/github/kimi-code ts apps packages
    python3 loc-stats.py ~/Code/person/sid-code ts src
    python3 loc-stats.py ~/Code/person/github/codex rs codex-rs

口径定义（与《代码规模横向对比分析》§2.5 一致）：
  L1 毛行数 = 各 src_root 下所有 **/src/** 内目标扩展名文件的物理行数（wc -l 口径）
  L2 纯自研 = L1 − src/ 内 test 文件 − src/ 内生成代码

两个必须避开的坑（旧版文档附录 A.2 的内联命令踩过，会导致数字错但不报错）：
  坑 1：`find A -exec find {} ... \\; -not -name X` 中，-exec 之后的 -not 作用在【外层】
        find 上（匹配的是 src 目录路径），剥离条件完全失效 → L2 恒等于 L1。
        本脚本只遍历一次目录树，用 /src/ 判定。
  坑 2：`xargs wc -l | tail -1` 在文件数超过 xargs 单批上限时会分批输出多个 total，
        `tail -1` 只取到最后一批 → 结果严重偏小（实测 5,632 个文件时把 129 万行报成 10 万行）。
        本脚本逐文件统计换行符后累加，不存在分批问题。

说明：Rust 的 src/ 内联 #[cfg(test)] 测试无法按文件名剥离，本脚本给出「从首个
      #[cfg(test)] 到文件末尾」的上界估算，并在输出中明确标注为估算值。

退出码：0 = 成功；1 = 参数或目录错误。
"""
import argparse
import os
import stat
import subprocess
import sys
import time

SRC_SKIP_DIRS = {'node_modules', 'vendor', 'build', 'dist'}
ALL_SKIP_DIRS = {'node_modules', '.git', 'build', 'dist', 'vendor'}
EXT = {'ts': ('.ts', '.tsx'), 'rs': ('.rs',)}


def is_regular(path):
    """等价于 find -type f：普通文件，不跟随符号链接。"""
    try:
        return stat.S_ISREG(os.lstat(path).st_mode)
    except OSError:
        return False


def count_lines(path):
    """wc -l 口径：统计字节流中的换行符个数。"""
    n = 0
    with open(path, 'rb') as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                return n
            n += chunk.count(b'\n')


def walk_files(roots, exts, skip_dirs):
    for root in roots:
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d not in skip_dirs]
            for fn in fns:
                if fn.endswith(exts):
                    p = os.path.join(dp, fn)
                    if is_regular(p):
                        yield p


def sum_lines(roots, exts, skip_dirs, keep):
    return sum(count_lines(p) for p in walk_files(roots, exts, skip_dirs) if keep(p))


def in_src(p):
    return '/src/' in p


def main():
    ap = argparse.ArgumentParser(description='代码规模统计（L1 / L2 三层口径）')
    ap.add_argument('repo', help='待统计的仓库目录')
    ap.add_argument('kind', nargs='?', default='ts', choices=sorted(EXT),
                    help='语言类型（默认 ts）')
    ap.add_argument('roots', nargs='*', help='统计根（默认仓库根）')
    args = ap.parse_args()
    repo, kind = args.repo, args.kind
    roots = args.roots or ['.']
    try:
        os.chdir(repo)
    except OSError as e:
        print(f'无法进入目录: {repo}（{e}）', file=sys.stderr)
        return 1

    for i, r in enumerate(roots):
        if not (r.startswith('/') or r.startswith('./')):
            roots[i] = './' + r

    exts = EXT[kind]

    def is_test(p):
        base = os.path.basename(p)
        if kind == 'ts':
            return (base.endswith(('.test.ts', '.test.tsx', '.spec.ts', '.spec.tsx'))
                    or '/src/tests/' in p)
        return '/src/tests/' in p

    def is_gen(p):
        return '/generated/' in p or '/gen/' in p

    print('=== 代码规模统计 ===')
    print(f'仓库:   {os.getcwd()}')
    print(f'语言:   {kind}   统计根: {" ".join(roots)}')
    if os.path.isdir('.git'):
        head = subprocess.run(
            ['git', 'log', '-1', '--format=%h %ad %s', '--date=short'],
            capture_output=True, text=True).stdout.strip()
        if head:
            print(f'HEAD:   {head}')
    print(f'时间:   {time.strftime("%Y-%m-%d %H:%M")}')
    print()

    l1 = sum_lines(roots, exts, SRC_SKIP_DIRS, in_src)
    test_in_src = 0
    if kind == 'ts':
        test_in_src = sum_lines(roots, exts, SRC_SKIP_DIRS, lambda p: in_src(p) and is_test(p))
    # gen 统计排除 test 文件：同一文件既在 generated/ 下又是 test 命名时，
    # L1 − TEST − GEN 会重复扣减，导致自校验误报
    gen_in_src = sum_lines(roots, exts, SRC_SKIP_DIRS,
                           lambda p: in_src(p) and is_gen(p) and not is_test(p))
    # L2 独立过滤计算，用于与 L1−test−gen 做交叉校验
    l2 = sum_lines(roots, exts, SRC_SKIP_DIRS,
                   lambda p: in_src(p) and not is_test(p) and not is_gen(p))

    print('--- 三层口径 ---')
    print(f'  L1 毛行数（src/ 全量）      {l1:>10}')
    print(f'  ├ src/ 内 test 文件         {test_in_src:>10}')
    print(f'  └ src/ 内生成代码           {gen_in_src:>10}')
    print(f'  L2 纯自研                   {l2:>10}')

    expect = l1 - test_in_src - gen_in_src
    if expect == l2:
        print(f'  校验: L1 − test − gen = {expect} = L2 ✓ 一致')
    else:
        print(f'  校验: ⚠ 不一致（L1−test−gen={expect}，独立过滤 L2={l2}），需人工排查')
    if l1 > 0:
        print(f'  L1→L2 落差: {(l1 - l2) * 100 / l1:.1f}%')
    print()

    all_lines = sum_lines(['.'], exts, ALL_SKIP_DIRS, lambda p: True)
    print(f'--- 全仓 {kind} 行数（排除 node_modules/build/dist/vendor）: {all_lines}')
    print()

    if kind == 'rs':
        inline = 0
        for p in walk_files(roots, exts, SRC_SKIP_DIRS):
            if not in_src(p):
                continue
            with open(p, encoding='utf-8', errors='ignore') as f:
                lines = f.read().splitlines()
            for i, line in enumerate(lines):
                if '#[cfg(test)]' in line:
                    inline += len(lines) - i
                    break
        print('--- Rust src/ 内联 #[cfg(test)] 测试（上界估算）---')
        print('  估算方法：每个含标记的文件按「首个 #[cfg(test)] 所在行 → 文件末尾」计，是上界')
        print(f'  内联测试估算: {inline}')
        print()

    print('--- 各 src/ 目录明细（L1 毛行数，降序）---')
    dirs = []
    for root in roots:
        for dp, dns, _ in os.walk(root):
            dns[:] = [d for d in dns if d not in SRC_SKIP_DIRS]
            if os.path.basename(dp) == 'src':
                n = sum(count_lines(p) for p in walk_files([dp], exts, set()))
                dirs.append((n, dp))
    dirs.sort(key=lambda t: t[1], reverse=True)   # 与 sort -rn 的并列次序一致
    dirs.sort(key=lambda t: -t[0])
    for n, d in dirs:
        print(f'{n:>9}  {d}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
