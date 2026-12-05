# Seedance 2.5 视频导演 Skill 调研（liyue-aigc 仓库核实 + Emily 2.0 包对照）

> 数据日期：2026-12-05 ｜ 来源：飞书群消息（用户转述 muse 的介绍并问「这个是不是调研过了」）
> 仓库：https://github.com/liyue-aigc/seedance-2-5-video-director
> 评价框架（显式声明）：**先审计**（仓库真实性/活跃度/工程质量/安全），**再映射**（muse 说法逐条对照仓库实际），**后对照**（与 Emily 2.0 包、本机已装 seedance 技能的关系）。
> 存量结论对齐：知识库卡《Seedance 2.0 导演 Skill 工具包值得装吗（Emily2040 仓库核实与本机 seedance-prompt-zh 对照·2026-12-03）》已确认 Emily 包只覆盖 2.0 不含 2.5；本卡补 2.5 这块拼图。

## 一句话结论

**仓库真实、MIT、纯提示词 Skill，工程与安全面干净；muse 说的「不耗积分／人物一致性／冲突检测」都对得上，但「三步拆分→分别生成镜头→拼接成片」不是这个仓库的流程**（长片走即梦原生 Long Video 30–180s 一次生成，仓库里没有分镜分别生成再拼接的工作流）。895★ 与维护投入比例反常（3 commits、一周窗口、2026-08-26 后无更新），作者是批量生产同构「导演 Skill」的矩阵作者，star 参考价值有限。已过 skill-vetter 安全审查并安装到本机，定位 = **2.5 平台提示词层**，与 Emily 2.0 包（2.0 导演方法论层）互补并存。

## 1. 仓库实况（2026-12-05 GitHub API 实测）

| 项 | 实测值 |
|---|---|
| 仓库 / 作者 | `liyue-aigc/seedance-2-5-video-director` / 李岳（liyue071714118） |
| 描述 | 「Seedance 2.5 视频导演 Skill：提示词、脚本、诊断、人物锁定、续写、编辑、转场与首次使用指导」 |
| License | **MIT** + NOTICE.md 第三方声明（非官方，平台商标归权利人） |
| Stars / Forks / Open issues | **895** / 108 / 2（抓取时点） |
| 贡献者 | **仅 1 人**：liyue071714118，3 commits |
| 账号背景 | 2025-11-30 注册，125 followers，bio「AI工具发烧友…AI爆文目前变现5w+」 |
| 创建 / 最后推送 | 2026-08-18 / **2026-08-26**（截至查证约 3.5 个月无更新） |
| 体量 | **15 个文件 / 约 100KB**（对比 Emily 包 205 文件 2.9MB） |
| Issues | #1 被 `UnderleveledBuilder/awesome-short-drama-skills` 收录（第三方账号，2026-11-06）；#2 无正文法语「Recherche」（噪声） |

## 2. 内容结构与质量（全量 15 文件实读）

- **SKILL.md（126 行）**：8 个主模式表（4–30s 普通视频 / 精确 30s 时间轴 / 30–180s Long Video / 前后置续写 / Smart Edit·标记编辑 / Clay Renderer 白模 / 两段无缝转场 / 多格分镜动画）+ 专项能力（真人表演、多人锁定、音色参考、BGM 移除、创意迁移、绿幕合成等，明确不算主模式）；最小提问策略（保留用户参数、补默认要标注）；**9 步导演工作流**（锁请求→素材清单→资产锁表→示例继承→专项能力→蓝图→连续性锁→起草→审计）；时序与参考规则（时间轴连续无缝、台词留表演时间、一人一身份源）；模式不变式（续写方向必须问清前后、编辑必须写保护清单）；5 种输出模式（full-direction / prompt-only / script-only / diagnosis-only / revision）；最终审计清单（17 项矛盾检查）。
- **references 6 份**：`capabilities-and-limits.md`（**官方 Dreamina Seedance 2.5 用户指南快照，注明 Lark 源链接 + 文档 revision 419 + 快照日期 2026-08-16**，含模式限制/输入要求/稳定性建议/校验行为）、`prompt-blueprints.md`（8 段式装配顺序 + 每模式公式）、`multimodal-patterns.md`（资产锁表/@Image·Video·Audio 引用语法/人物参考范围）、`realistic-direction-patterns.md`（真人表演因果、正反打、直播镜头语法、物理因果、矛盾审计）、`official-examples.md`（同样注明来源与快照日期）、`first-use-onboarding.md`（中文使用引导 + 最小输入模板 + 4 个学习示例）。
- **工程化**：`scripts/validate_skill.py` 结构校验器（frontmatter/必需文件/链接/元数据/测试契约/无 TODO 占位）——**本机实测运行通过**；`tests/cases.json` **13 条行为契约**（自述不调用生成服务，供人工回归或独立代理前向测试）；GitHub Actions CI 每次 push 跑同一校验器。
- **语言**：中文为主（SKILL.md 英文写给模型读，references 与 README 中文面向用户），默认中文输出。

**质量定性**：小而完整。它是一份「平台提示词工程」技能——把官方用户指南沉淀成可校验的提示词蓝图与平台硬限制，不冒充官方、不声称能出片，边界声明清楚。缺点是体量小、无成片示例、单作者一周产出。

## 3. muse 说法逐条核实

| muse 说法 | 核实 | 依据 |
|---|---|---|
| 把 SKILL.md 等部署到支持 Custom Skills 的客户端（Cursor、Claude Desktop 等） | 🟡 大体成立：标准 Agent Skills 格式（SKILL.md frontmatter），装进任何读 `skills/` 目录的客户端都能用（本机 DSH 装入后即刻识别为技能）；**但 README 自己写的安装路径全是 Codex**（`~/.codex/skills`、`$skill-installer`、`npx skills add`），未提 Cursor/Claude Desktop | README 安装节 |
| 准备一张人物参考图 | ✅ 人物参考是核心能力：默认锁定**完整可见人物**（身份/脸/发型/体型/服装/鞋/配饰），默认不继承背景；明确「只参考脸」才缩小范围 | SKILL.md + multimodal-patterns.md |
| 标准三步：先生成并拆分提示词 → 参考同一张人物图分别生成镜头 → 拼接成片 | ❌ **仓库没有这个「三步分镜拼接」流程**。实际：选 1 个主模式→9 步工作流→产出**一份**可复制提示词；长片走即梦 **Long Video 原生模式（30–180s 一次生成）**，`capabilities-and-limits.md` 明确写「选 Long Video 而不是逐段续写」；「多格分镜」也是**单次生成**（每格=一个镜头，模型一次动画化）。全仓 grep 无「拆分/拼接/分别生成」流程。muse 把行业通用做法安到了这个仓库头上 | SKILL.md / capabilities-and-limits.md（grep 取证） |
| 自己不提交生成任务、不消耗积分 | ✅ 逐字级一致：README「本仓库不会调用付费生成接口，不会自动消耗积分」；SKILL.md Boundary「Produce planning and text prompts only. Never invoke video generation, spend credits, submit jobs」 | README / SKILL.md |
| 主打提示词拆分、人物一致性和冲突检测 | ✅ 三项都有：提示词蓝图（8 段式装配顺序 + 每模式公式）、人物锁定（完整人物默认锁 + 多人不交叉绑定）、冲突检测（diagnosis-only 输出模式 + 最终审计 17 项矛盾检查 + 学习示例三就是矛盾诊断教学） | 各文件 |
| 「目前公开能查到的比较完整的是这个」 | 🟡 未证实「最完整」：GitHub 另有多个 2.5 专项资料（allenGKC/Seedance-2.5、smixs/visual-skills、ye4wzp/seedance2.5-prompt-skill 等）各有侧重；本仓库是其中**可安装、结构完整**的一个，但「比较完整的是这个」是 muse 未做横评的主观断言 | web 检索（2026-12-05） |

## 4. 平台事实抽验（多独立来源交叉）

仓库快照的关键数字与至少三个独立来源一致：

| 快照数字 | 独立来源验证 |
|---|---|
| 基础 4–30s（97–721 帧），480p/720p | ✅ [smixs/visual-skills 官方指南摘录](https://github.com/smixs/visual-skills/blob/main/video/references/seedance-25.md)（2026-07-31 官方指南）、[allenGKC/Seedance-2.5 capabilities](https://github.com/allenGKC/Seedance-2.5/blob/main/skill/seedance-25/references/capabilities.md)（手册 rev 8502） |
| 超长模式 30–180s | ✅ 同上两源 |
| 参考 30 图 + 10 视频 + 10 音频（50 slot） | ✅ 同上两源 |
| 续写：源 ≤30s，嵌套续到 60s | ✅ allenGKC capabilities（「extend ≤30s 源，结果可达 60s，可再嵌套」） |
| 分辨率 | 🟡 时效漂移：[seeddance.io 实测界面](https://www.seeddance.io/blog/seedance-2-5-settings-cheat-sheet)（2026-11-10）显示已有 480p Draft/720p/1080p——快照（8 月中）只写 480p/720p。仓库自己声明「UI 与最新官方文档优先于本仓库」，属正常快照老化 |

官方源文档（Lark wiki）链接活但**跳飞书登录**，本次未登录核对原文；上表一致性是间接验证。**声称 vs 验证**：验证过 = GitHub 元数据、15 文件全读、校验器本机跑通、安装后技能列表出现、平台数字多源一致；未验证 = 13 条行为契约对应的实际出片质量（未跑真实生成）、快照与官方原文的逐字一致性（需登录）、star 真实性（未做 star 历史取证）。

## 5. 真实性风险与保留意见

1. **skill 矩阵作者**：liyue-aigc 组织名字带 director 的仓库共 7 个（含本仓库）：female-portrait-director 1818★、female-outfit-director 902★、本仓库 895★、xianxia-visual-director 600★、xianxia-cinematic-video-director 284★、seedance-2-5-fight-director 151★、outfit-director 84★；另有 moodreel（风格→reel 工具）等视频类仓库。是熟练的批量 Skill 生产者，内容有真实工程，但「单仓库 star ≈ 社区公认度」的推断在这里不成立。
2. **star 与投入比例反常**：3 commits（8/18、8/18、8/26）一周窗口对 895★；同体量参考 dexhunter/seedance2-skill（4,627★，2026-09-19 前持续维护）。未做 star 历史取证，不下「刷 star」结论，只记「参考价值有限」。
3. **3.5 个月未更新**：2.5 平台界面已变（1080p 档），快照老化中，无证据表明作者会跟进。
4. **无公开成片**：纯提示词技能本身不产成片，测试集也自述不调生成服务——与 Emily 包「0 条已渲染示例」不同，本仓库根本不做效果声明，这点反而诚实。
5. **安全面干净**（skill-vetter 报告见 §6）。

## 6. 安全审查（skill-vetter，2026-12-05）

```
SKILL VETTING REPORT
Skill: seedance-2-5-video-director  Author: liyue071714118 (李岳)  Version: 无版本号（3 commits）
VERDICT: SAFE
PERMISSIONS: 运行时零权限——纯 markdown 提示词技能，不读用户文件、不写文件、不联网、不执行命令
  validate_skill.py 仅 pathlib+re+json，无 requests/urllib/socket/subprocess 导入（grep 实证）
RED FLAGS: 0
  全仓外部 URL 仅 2 个：官方 Lark 源文档 + 自身 clone 地址（sort -u 实证）
  无 base64 混淆、无 curl/nc/eval、无凭据路径、无越权文件模式、无提示词注入模式
  名称无 typosquat（与既有 seedance-20 / seedance-prompt-zh 明显不同名、不同版本定位）
RECOMMENDATION: install（已执行）
```

## 7. 与 Emily 2.0 包对照（Emily2040/seedance-2.0，已装 `~/.agents/skills/seedance-20`）

| 维度 | 本仓库 seedance-2-5-video-director | Emily 包 seedance-20 |
|---|---|---|
| 覆盖版本 | **Seedance 2.5 专项**（即梦/Dreamina，官方指南快照） | **只覆盖 2.0**；`platform-constraints.md` 明确 2.0 数字不得迁移 2.5，issue #110 就是用户求 2.5 更新 |
| 定位 | **平台提示词层**：模式选择+平台硬限制+可复制提示词+诊断 | **导演方法论 OS**：Director's Read、分镜表、33 类型库、13 配方、多语种、交付 QC |
| 形态 | 15 文件 ~100KB，单 SKILL.md + 6 references，中文为主 | 205 文件 2.9MB，28 子技能 + 94 references + 41 docs，英文为主（中文 AI 起草待审） |
| 平台事实 | 内置 2.5 限制表 + 稳定性建议 + 资产校验规则（带来源+快照日期） | 内置 2.0 平台约束 |
| 工程化 | 校验器 + CI + 13 条行为契约（自述不自动跑） | 56 tests + 安装器 + doctor + CI（更重） |
| 活跃度 | 最后推送 2026-08-26（3.5 个月前） | main 最后提交 2026-09-26（Emily 卡查证时点约 2 个月前） |
| 热度 | 895★（与投入比例反常，矩阵作者） | 8,450★ / 1,227 fork（Emily 卡 2026-12-03 口径） |
| 效果声明 | 无（纯提示词，不承诺结果） | 有示例但 0 条已渲染 |
| 许可 | MIT | MIT |

**互补而非替代**：Emily 卡当时明确留了缺口——「只覆盖 2.0 不含 2.5，等作者更新或另找 2.5 资料」。本仓库正好是 **2.5 的平台提示词层**那块拼图；但它**不是** Emily 的方法论层——2.5 版的「导演方法论」（类型库/配方/交付 QC）目前**两边都没有**（未发现，检索范围：本仓库全文、Emily 包、web 检索 2026-12-05）。与本机 `seedance-prompt-zh`（dexhunter 2.0 中文单文件）的关系同理：各管各的版本层。

**本机三件套定位**（2026-12-05 起）：
| 场景 | 用哪个 |
|---|---|
| 即梦 2.0 快速出单条中文提示词 | `seedance-prompt-zh` |
| 2.0 多镜头/短剧/连续性/专业交付 | `seedance-20`（Emily） |
| **即梦 2.5**（30–180s 长片、精确 30s、续写、编辑、白模、转场、诊断旧提示词） | `seedance-2-5-video-director`（本次新装） |

## 8. 安装结果（2026-12-05）

- 来源 commit `ad0e68ba`（main HEAD），安装到 `~/.agents/skills/seedance-2-5-video-director`（去 .git，128KB，附 `.install-provenance.json` 记录来源/commit/审查结论/卸载命令）。
- 安装目录内 `python3 scripts/validate_skill.py` → **Validation passed**（结构/引导/链接/元数据/测试契约）。
- 安装后本会话技能列表即时出现 `seedance-2-5-video-director`，无需重启。
- 调用：支持 Agent Skills 的客户端里点名技能即可；Codex 语法 `使用 $seedance-2-5-video-director，…`。卸载 = 删除该目录。
- 未改动 `~/.dsh/AGENTS.md` 二十四节分流表；建议后续把上表三件套定位并入（本报告 §7 即来源）。

## 9. 建议

1. **可以用，引用 muse 说法时先修正**：「三步拆分→分别生成镜头→拼接成片」不是它的流程；正确说法是「一次出一份可复制提示词，长片靠即梦 Long Video 原生 30–180s」。
2. **star 别当热度证据**：895★ 来自矩阵作者的一周产出，参考 `README` 与文件本身即可。
3. **快照时效**：分辨率/上传限制以即梦当前界面为准（仓库自带此声明）；若 2.5 界面大改，此技能的限制表会静默过期。
4. **2.5 导演方法论是空白**：若后续重度用 2.5 拍多镜头片子，需要的是「2.5 版 Emily 方法论」，目前未发现现成包——可以基于本仓库平台层 + Emily 方法论自行组合。
5. **无成本试错**：技能纯文本、零积分消耗，装着没有副作用；不满意直接删目录。

## 10. 来源

- 仓库：https://github.com/liyue-aigc/seedance-2-5-video-director （commit ad0e68ba，2026-12-05 全量文件实读）
- 官方源（仓库声明）：https://bytedance.larkoffice.com/wiki/NjnWwvf4BiFYFLk2RzrcEgaunGf （需飞书登录，本次未核对原文）
- 交叉验证：[smixs/visual-skills seedance-25.md](https://github.com/smixs/visual-skills/blob/main/video/references/seedance-25.md)、[allenGKC/Seedance-2.5 capabilities.md](https://github.com/allenGKC/Seedance-2.5/blob/main/skill/seedance-25/references/capabilities.md)、[Seedance 2.5 Settings Cheat Sheet](https://www.seeddance.io/blog/seedance-2-5-settings-cheat-sheet)
- 收录列表：https://github.com/UnderleveledBuilder/awesome-short-drama-skills （issue #1）
- 对照卡：知识库《Seedance 2.0 导演 Skill 工具包值得装吗（Emily2040 仓库核实与本机 seedance-prompt-zh 对照·2026-12-03）》
- 本机对照：`~/.agents/skills/seedance-2-5-video-director/`（本次安装）、`~/.agents/skills/seedance-20/`、`~/.agents/skills/seedance-prompt-zh/`
