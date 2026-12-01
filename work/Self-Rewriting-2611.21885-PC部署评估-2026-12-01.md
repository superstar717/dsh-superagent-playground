# Self-Rewriting（arXiv 2611.21885）能否在 12G 显存 PC 部署 — 评估（2026-12-01）

工单：`08267f52d86d652ce6ee5479fd0eb540`（飞书 thread `om_x100b7fd73fb29ca8de1fd0d004c47f5`，用户问「PC上是否需要安装部署」）
路由注记：查 arXiv 原文与代码；对照 12G 显存给结论。
目标机参照：PC-20230915XMXX（RTX 3060 12GB / 64GB DDR4 / i5-12490F / Win10，实测先例见 `work/125B实测-2026-11-23.md`）

## 0. 结论（一句话）

**不需要，现阶段也做不到。** ①没有可安装之物：论文 v1/v2 均未附官方代码仓库，GitHub 检索也未发现官方实现——它是一个研究性实验流程（受限沙箱 + 计数 forward pass + 外部自动评分 + 预先固定的评测协议），不是插件/skill/产品；②12G 显存放不下论文主角 27B 的 bf16 权重（≈54GB），论文要求直接读写未量化权重，量化权重上的改写未经验证；③最关键：论文自己实测**自我改写能力随规模出现**——同族 2B 不动手、4B/9B 乱改把自己改坏，只有 27B 有效。PC 能塞下的模型全部无效，这不是部署难，是能力不出现。

## 1. 订正用户口径（两处）

| 用户说法 | 核实结果 |
|---|---|
| arxiv 编号 2511.21885 | **实为 2611.21885**（v1 2026-11-16，v2 2026-11-18；2511.21885 搜不到对应论文） |
| 「Qwen3.5-27B 连改8轮，490道新题 57.2%→63.8%」 | 模型对（Qwen3.5-27B）；准确机制：第二个协议（protocol 2）前 **8 个 session 各自提交一个 edit**，每个都在同一批 490 道 held-out 题（每题 8 答、配对检验）上单独评测，其中 **session 8 的 edit 达到 63.8% vs 基线 57.2%（+6.6pp，95%CI [5.0,8.1]，p<1e-5）**，session 2 = 61.3%；论文口径是「前 8 个 session 中模型在使用中只变更好」（Tab. 13），不是"一轮轮连改 8 轮后从 57.2 爬到 63.8"。第一个协议（protocol 1）那次 edit 是 57.2→58.3（+1.1pp） |

## 2. 论文事实（全部来自原文，标注节号）

**论文**：*Language Models Can Rewrite Their Own Weights*，Jiajun Fan（UIUC，一作）等，UIUC/CMU/Rutgers/Princeton/Stanford/Yale。arXiv [2611.21885](https://arxiv.org/abs/2611.21885)（[HTML v2](https://arxiv.org/html/2611.21885v2)）。

**方法（Sec 2）**：一个会话内，模型拿到三样东西——自己的权重（沙箱里可读写的 bf16 张量）、自己带评分的练习题答案、调用自身做 forward pass 的能力。模型每轮执行一个动作：对权重跑代码 / 对候选 edit 跑配对测试 / 读自己的 hidden states。无梯度、无优化器、无更强模型指导。改进直接写进权重，之后推理零额外开销。

**硬约束（Sec 2.3）**：Python 沙箱关闭梯度、拒绝一切算梯度/跑优化器的调用；**沙箱本身无 GPU**、禁止加载模型、起子进程、联网（forward pass 只能走分配的次数预算）；禁止改 input embedding、最后 norm 层、output layer；禁止只缩放整张量（那等价于改采样温度）。

**模型（Sec 3.1）**：Qwen3.5 家族四档 2B/4B/9B/27B（引用 [20] Qwen Team 2026 *Qwen3.5: towards native multimodal agents*），thinking 开，16,384 tokens/答案预算；27B 的部分 session 用更短 token 预算换更多测试次数。

**单 session 成本（Tab. 4 / Sec E.1）**：20 次 forward pass + 200 次代码运行 + ≤160 轮 + 2.5–3.5h 墙钟；起始诊断 256 题；练习集外有 1,000 道 held-out（评测固定在 200 题初筛 → 490 题×8 答正式配对检验）。

**结果（Sec 3 / E）**：
- **27B 自我改进**：protocol 1 一次有效 edit：held-out 57.2→58.3（+1.1pp 显著），自己任务上 22.4→29.6；protocol 2 八个 session 中 session 8 = 63.8% vs 57.2%（+6.6pp，490 题，p<1e-5）。诊断的失败模式 = 答案撞 16k token 上限/复读；edit 把撞限率从 33.6% 降到 26.1%。
- **修损坏副本（Sec 2.4/3.2）**：只告诉模型"部分数值被破坏"，不说位置/数值/方式；实际损坏 = layer 30/64 的 `mlp.down_proj` 第 3068–3075 行被 200σ 高斯噪声覆盖。27B 把受损副本 held-out 从 0.0% 修到 33.0%（基线 58.5%；只裁剪它点名的那个矩阵就有 55.0%）。2B/4B/9B 都修不了。
- **规模阶梯（Sec 3.8 "Only at Scale"）**：同一任务同一工具，**2B 根本不做 edit；4B/9B 给权重加随机噪声、把自己改坏**（4B 在自己测试里全错、session 末尾撤回；9B 提交的 edit 让它答不出 held-out 题）；只有 27B 有效。论文原话：能力"不需要 frontier 模型，一个 27B 开放模型就有"。
- **成本**：「每个产生最大收益的 session 在单 GPU 上数小时」——论文未写 GPU 型号；无训练基础设施。

**代码**：论文 v1/v2 全文均无官方仓库链接（全文仅出现的 github 链接是引用 [25] 的第三方博客 *Sparks of Weight-Space Programming*，rikiyat.github.io，技术前作）。截至 2026-12-01 **未发现官方代码**（检索证据见 §5）。

## 3. 对照 PC（12G RTX3060 / 64G RAM）逐项

| 维度 | 论文要求 | PC 现实 | 判定 |
|---|---|---|---|
| 权重显存 | 27B bf16 ≈ 54GB（serving 引擎持有，repair 实验还要同时挂完好+损坏两份） | 12GB VRAM；125B Q2_0 实测显存峰值 11.28GiB 已近乎塞满 | ❌ 放不下，连推理都要量化 |
| 权重可编辑性 | 直接读写 bf16 张量、做 rank-one 级小修改 | PC 上一切 27B 级权重都是量化件（GGUF 等）；量化权重上的改写论文没做，小改动大概率被量化噪声淹没 | ❌ 未验证的技术路线 |
| 小模型替代 | 2B 不动手、4B/9B 改坏自己，**只有 27B 有效** | 12G 恰好只能装下 9B 及以下 | ❌ 能装下的都无效 |
| 算力/时长 | 单 GPU 数小时/session，protocol 2 要 8 个 session | 无 A100/H100 级单卡；CPU/量化推理 tok/s 低 1–2 个量级，单 session 会拉长到天级 | ❌ 不现实 |
| 运行环境 | 受限 Python 沙箱（无 GPU/无网/禁子进程）+ 计数 forward pass + 外部自动评分 + 预先固定的评测协议 + 复现用的练习/held-out 题池 | 论文未发布该 scaffold 与题池 | ❌ 无可安装之物 |
| PC 现成的相关能力 | — | 量化推理跑 27B 级模型（与 self-rewriting 无关）；125B 级 MoE 推理已跑通 | 与本题无关，但说明"跑大模型"与"改自己权重"是两回事 |

**回答「PC 上是否需要安装部署」：不需要，也装不了。** 它不是插件或 skill，没有可安装的成品；论文效果只在 27B 未量化权重 + 大显存 + 外部评分协议下成立，12G PC 三条全不满足。等官方（或可信第三方）放出代码、且出现"量化权重可改写"或"更小模型有效"的后续研究，再重新评估。

## 4. 跟进建议

1. 跟进官方放码：盯 arXiv 页面与 HN 帖（[50577265](https://news.ycombinator.com/item?id=50577265)）、一作 Jiajun Fan（UIUC）主页。
2. 同方向后续已出现：*Recursive Self-Editing*（arXiv 2611.29513，11-21）。若后续论文出现「量化权重改写」或「小模型（≤9B）有效」结论，可重启 PC 复现评估。
3. PC 侧当前可做且值得做的只有：量化推理使用 Qwen3.5-27B 本体（已具备），这与"自我改写"无关，不要混为一谈。
4. 旁支线索（非本题）：技术前作 *Sparks of Weight-Space Programming*（前沿模型改 0.8B 小模型，2026-11-02）的产物是公开的——HF 上有 `RikiyaT/Qwen3.5-0.8B-weight-space-programming`（被改写后的 checkpoint）等。0.8B 在 PC 上随便跑，但那是"大模型改小模型"，不是自我改写；论文也证明了小模型自己改不了自己。想体验"被改写过的权重"可以下载玩，别指望复现 Self-Rewriting。

## 5. 检索证据（「未发现」断言的检索式，2026-12-01）

- 官方代码：`gh search repos "self-rewriting language models rewrite own weights"`、`gh search repos "self-rewriting"`、`gh search code "Language Models Can Rewrite Their Own Weights"`（命中的全是论文追踪仓库 AISafetyHot/agents-radar/AI-Pedigree 等，非官方实现）；`gh search repos "weight-space programming"|"sparks weight-space"` 命中的是前作衍生/无关仓库（AHA、csinva/weight-space-programming-autoresearch、AxOrganization/WeightSpaceProgramming、mbzuai-oryx/LoopedWSP 等），仍非本论文官方实现；论文 v1/v2 全文 grep `github` 仅命中引用 [25] 博客链接。结论按「未发现官方代码仓库」表述（检索范围：GitHub 公开仓库/代码 + 论文全文 + HN 讨论区前 8 条）。
- 用户给的编号 2511.21885 在 arXiv 与全网检索均无对应论文；2611.21885 为论文真实编号（多源交叉：arXiv listing、BAAI 智源社区、shaqiu.cn、Gigazine、rdworldonline）。

## 6. 参考资料

- 论文：https://arxiv.org/abs/2611.21885 ；HTML v2：https://arxiv.org/html/2611.21885v2
- 中文解读（智源社区）：https://hub.baai.ac.cn/view/59883
- 报道：https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy
- HN 讨论：https://news.ycombinator.com/item?id=50577265
- 后续方向：Recursive Self- Editing，https://arxiv.org/abs/2611.29513
- PC 硬件实测先例：本仓库 `work/125B实测-2026-11-23.md`
