# CLAUDE.md（kimi-code）

> **本文件只约束 `kimi-code/` 目录。** 全仓库公共约定（术语基线、证据分级）见 [`../CLAUDE.md`](../CLAUDE.md)。

## 开工前先读什么

| 你要做的事 | 先读 |
|---|---|
| 写某一章 | `00-baseline.md` → `NN-章名/README.md` → `../outline/README.md` 对应章 |
| 引用任何数字 | `00-baseline.md` §二「各章截面」，确认是哪天的 |
| 判断某章结论是否失效 | `00-baseline.md` §三「换代与失效规则」 |
| 新开一章 | 复制 [`_templates/`](_templates/) 下的模板 |
| 想说「这个拿不到」 | `00-baseline.md` §五 先查是否已登记 |

## 硬约束：基线唯一

任何数字都绑定一个快照 sha；本目录所有章节默认取同一 sha。**换代是整体动作**——换 sha 必须同时重测所有受影响章节、重抓文档镜像（`bun run scripts/sync-kimi-code-docs.ts`）并重校 01 章的 `upstream-docs/…:行号` 引用。只改 sha 不改数字视为造假，**代码已换代而文档镜像仍停在旧截面同样视为造假**。

每个章 README、节文件与 `forms/` 下每个 `.md` 的首部必须有统一格式的基线行：

```
> **基线**：`<sha>`（YYYY-MM-DD），见 [`../00-baseline.md`](../00-baseline.md)
```

有额外材料（如文档镜像）另起一行 `> **附加材料**：…`，**不要塞进基线行**——塞进去会让校验正则失效。完整规则见 `00-baseline.md` §三。

## 提交前

**已配置为 pre-commit 门禁**：`core.hooksPath` 指向 `kimi-code/scripts/hooks`，每次提交自动校验，未通过即拒绝提交。新 clone 或换机器后启用一次：

```bash
git config core.hooksPath kimi-code/scripts/hooks
```

也可手动跑：

```bash
python3 scripts/check-baseline.py
```

**该脚本只校验 `kimi-code/` 目录**（扫 `NN-章名/` 与 `forms/` 下所有 `.md`，外加 `upstream-docs/` 镜像的截面日期），不涉及 `claude-code/` 或 `outline/`。它检查五项：

1. 章节与形态目录（`NN-章名/`、`forms/`）下每个 `.md` 是否都有基线行
2. 格式是否统一（一条正则精确匹配，不接受变体）
3. sha 是否等于 `00-baseline.md` §一 的主快照
4. 非主快照是否已在 §二 登记
5. 文档镜像是否落后于代码截面：`upstream-docs/` 每页的 `last_verified` 不得早于 §一「快照日期」

**新增章节后必须跑通再提交。** 退出码 0 才算通过。

## 不要做的事

- 不要为了「看起来是最新的」把旧截面数字改标成新快照日期
- 不要在 `00-baseline.md` 里写研究结论——它只记前提与取证，结论在章节里
- 不要手动改 `upstream-docs/`（文档镜像，由 `scripts/sync-kimi-code-docs.ts` 生成）
- 不要在章节里重复统计口径定义，口径只在 `03-代码规模分析/01-统计口径与可信度.md` 定义一次
- 不要把本目录的基线规则写进根 `CLAUDE.md`——那是全仓库级文件，只放公共约定
