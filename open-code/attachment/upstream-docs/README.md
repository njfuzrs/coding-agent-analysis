# 线上文档镜像

只读、按日期分目录、不覆盖。

- 目录名必须是抓取日 `YYYY-MM-DD`；不建 `latest` 指针或语言别名。
- 首次抓取时在 `../../00-基线.md` §二 登记该日期；每页 front matter 写 `last_verified`，不得早于代码快照日期。
- 当前**尚未抓取**。V2 文档源就在仓内 `services/site/src/docs/content/`，引用优先写 `路径@3facc60187`；本目录只用于 01 §6 的线上部署滞后与文档-实现偏差抽样。
- 抓取对象是 `https://opencode.ai/docs/` 的渲染页（并保留 `.md` 孪生页），不是仓内 mdx 的另一份拷贝。

```text
upstream-docs/
└── <YYYY-MM-DD>/
    ├── manifest.json      # URL、HTTP 状态、字节数、sha256、抓取时间
    └── **/*.md            # 每页一份，front matter 带 url、fetched_at、last_verified
```
