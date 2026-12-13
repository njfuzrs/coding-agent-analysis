# 线上文档镜像

当前状态：**2026-12-14 已抓取 59 个路径**（`index` + 58 页），落盘 `2026-12-14/`；每页 `.md` 是 front matter（`last_verified` / `url` / `page_url` / `fetched_at` / `http_status` / `sha256`）+ 站点 Markdown 原文；`llms.txt` 是索引原文；`meta.json` 逐页记录 url / status / bytes / sha256。

omp 的文档源在研究对象仓库内（`site/src/routes/docs/pages/*.mdx`，59 个 mdx；开发者文档 `docs/**/*.md`，136 篇），随代码快照冻结。线上站点 `https://omp.sh/docs` 是渲染产物，只在 01 章 §6 做「部署是否滞后 / 文档与实现是否偏差」抽样时抓取。

抓取约定：

- 每次完整抓取落到 `upstream-docs/<YYYY-MM-DD>/`，旧截面保留、不覆盖。
- 只允许日期目录，不建 `latest` / `zh` / `en` 指针或兼容链接；引用写显式日期路径。
- 每页 front matter 写 `last_verified: <YYYY-MM-DD>`；不得早于代码快照日期。
- 数据源是 `https://omp.sh/llms.txt` 列出的 59 个 `.md` 路径（站点声明每页同时提供 Markdown）；页面 HTML 端点只是渲染外壳，抓它只会得到整页 HTML，不要用。
- 同步脚本：`../scripts/sync-oh-my-pi-docs.py --date <YYYY-MM-DD>`；同日目录已存在且非空时默认拒绝，`--resume` 补齐缺页、`--force` 重抓。
- 只读，不手改。

> 2026-12-13 的首次抓取误取了页面 HTML 端点，落盘的是 HTML 外壳，已作废删除；2026-12-14 用 `.md` 端点重抓。
