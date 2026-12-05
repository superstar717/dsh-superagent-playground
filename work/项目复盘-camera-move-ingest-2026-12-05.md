# 项目复盘：H3 运镜工作流入库（2026-12-05）

工单：camera-move-ingest-46cccb1cefb7 ｜ PR：#93 ｜ 知识库提交：c5a9631（kb-commit 门禁通过）

## 最终事实（声称 vs 验证分开列）

| 项 | 状态 |
|---|---|
| 来源消息为纯文本、无视频附件/链接 | 已验证（lark-cli messages-mget msg_type=text；线程全量 2 条；±5 条上下文核查） |
| 该消息此前从未入库（重试无残留） | 已验证（全库 grep `告别单一镜头|镜头推进|消息ID|camera-move-ingest` 0 命中；分支/开放 PR 列表核查） |
| 知识库新卡落 05-Skills + INDEX 导航行 + processing-log | 已验证（para_save 回执 + 读回全文自审 + kb-commit c5a9631） |
| 四要素×库内落地对照表逐行出处与验证状态 | 已验证（出处卡均为本库既有卡，引用行号经 read 核对） |
| 「四要素配合出层次感」效果 | 未验证——分享卡文案声称，原片不可得，卡带 candidate 标注 |

## 做得对的

- 先定验收再动工：交付物=知识库卡（要点提炼+来源标注）+工单记录 PR，与 PR #90 先例对齐，一次跑通。
- 来源边界诚实：文案只点名四要素、无任何操作细节，卡片不含编造细节，逐条标注「库内对照」与原片口径的区分。
- 复用 PR #90 全套惯例（para_route→para_save→INDEX→kb-commit→work 记录→PR），无新造流程。

## 犯过的错（附可推翻证据）

- 首次 `gh pr create --base master` 失败（No commits between）——根因是凭记忆用了 master，仓库默认分支实为 main（可推翻证据：`gh repo view --json defaultBranchRef` 返回 main）。未读仓库默认分支就下手，属第零步核实缺失，代价一次失败重试。

## 如果重来会怎么做

- 开工第一步就查 `defaultBranchRef`；其余流程不变。

## 仍未解决的

- 原片链接缺失：四要素的具体演示/参数永远无法核对，除非用户补链接（转正路径已写进卡片）。
- 时间口径说明：本复盘的耗时结论仅基于会话事件时间戳（15:35 接手→15:47 PR），不代表真实投入或质量。
- KB commit c5a9631 经 `git add -A` 顺带提交了并行工单的遗留改动（03-Resources Seedance 2.5 核实卡 67 行），与库内 a7a6136「补提交遗留改动」先例一致，内容未改动。
