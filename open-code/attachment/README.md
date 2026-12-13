# 附件

只放支承资产，不放研究结论。三类分开：

| 目录 | 内容 | 规则 |
|---|---|---|
| `scripts/` | 只服务本对象的复现与校验工具 | 不含结论；跨对象调用会得到错误的通过 / 失败结论 |
| `upstream-docs/` | 线上文档站的按日期镜像 | 只读、不手改；首次抓取时建日期目录；见其 [README](upstream-docs/README.md) |
| `github-metrics/` | issue / PR / review / 评论的生态截面 | 只读、不手改；按查询日分目录；尚未拉取 |

当前文档（V2）的**源**在研究对象仓库内 `services/site/src/docs/content/`（英文 80 页 + 17 语言 × 76 页 = 1,372 个 mdx），随代码快照 `3facc60187` 冻结；V1 历史文档在 `services/site/src/docs/v1/content/`（594 页）。`upstream-docs/` 只用于核对线上部署是否滞后。
