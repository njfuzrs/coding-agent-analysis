# 线上文档镜像

当前状态：**尚未抓取**。

omp 的文档源在研究对象仓库内（`site/src/routes/docs/pages/*.mdx`，59 页；开发者文档 `docs/**/*.md`，136 篇），随代码快照冻结。线上站点 `https://omp.sh/docs` 是渲染产物，只在 01 章 §6 做「部署是否滞后 / 文档与实现是否偏差」抽样时抓取。

抓取约定：

- 每次完整抓取落到 `upstream-docs/<YYYY-MM-DD>/`，旧截面保留、不覆盖。
- 只允许日期目录，不建 `latest` / `zh` / `en` 指针或兼容链接；引用写显式日期路径。
- 每页 front matter 写 `last_verified: <YYYY-MM-DD>`；不得早于代码快照日期。
- 只读，不手改；由 `scripts/` 下的同步脚本生成（尚未建立）。
