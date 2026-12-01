# 三个热门 AI Skill 是否值得装：last30days / ffmpeg-skill / stitch-skills

> 工单 eval-hot-skills-2beef4805ce7　|　2026-12-01　|　数据截至 2026-12-01 14:40 +08:00
> 触发消息（飞书）称三者为本周 GitHub 涨速前三，问「PC 机上是否值得安装」。
> 方法：先查存量（知识库/工单记录/本机技能目录），再 gh api 核仓库与维护度，三仓库克隆做红旗扫描（skill-vetter 协议），ffmpeg-skill 做了真实冒烟，PC 侧 pc-inv 全盘扫描核实宿主与依赖。

## 结论速览

| Skill | 仓库（已核实身份） | Star(12-01) | 结论 |
|---|---|---|---|
| ffmpeg-skill | kajisho5/ffmpeg-skill | 13,126 | **值得装，Mac+PC 都装**。纯本地无 key，Mac 已实测跑通；PC 宿主/ffmpeg9.1/Python3.12 全就绪 |
| last30days-skill | mvanhorn/last30days-skill | 78,405 | **值得装 Mac（调研主力机）**；PC 按需。免 key 可用一半源，中文平台弱 |
| stitch-skills | google-labs-code/stitch-skills | 14,976 | **暂缓**。谷歌 Labs org 出品但自述「非官方支持产品」；画 UI 必须接 Stitch 云（key+月度配额）；Mac 已有 frontend-design 覆盖主场景 |

「装到 PC」的原始提问前提需修正：**PC 上其实有三个可用 agent 宿主**（Claude Code 2.1.39 / qwen-code 0.10.1 / codex），skills 装上去有载体，只是都不在默认 PATH 上（详见第三节）。

## 一、仓库核实（gh api 实测，2026-12-01）

| 项 | last30days-skill | stitch-skills | ffmpeg-skill |
|---|---|---|---|
| 仓库 | mvanhorn/last30days-skill | google-labs-code/stitch-skills | kajisho5/ffmpeg-skill |
| Star / Fork | 78,405 / 7,070 | 14,976 / 1,790 | 13,126 / 1,045 |
| 建仓 | 2026-01-23 | 2026-01-16 | 2026-09-03 |
| 最近 push | 2026-11-30（昨天） | 2026-12-01（今天） | 2026-12-01（今天） |
| License | MIT | Apache-2.0 | MIT |
| 语言 | Python(+Rust) | TypeScript | Python |
| Release | v4.8.1 | v1.0 | v4.38.0 |
| Open issues | 64 | 27 | 20 |
| 贡献者 | ~198 | ~26 | ~22 |
| 定位 | 跨 25+ 平台的 30 天 OSINT 调研，按真实互动量/赔率打分合成带来源简报 | Google Stitch 的 16 个 Agent Skills（design 6 / build 5 / utilities 5），是 Stitch MCP 的「指令层」 | 给 coding agent 的 42 个类型化 ffmpeg 工具 + MCP 双入口，probe→edit→verify 自校验 |

**涨速榜真实性**：ffmpeg-skill 增速实测属实——知识库 11-20 实测卡记录 8,349★，今日 13,126★，11 天 +4,777（≈+430/天）。last30days 自带 GitHub Trending #1 徽章，78k★ 与「全场第一」相容。stitch 15k★ 量级相符。**榜单本身口径未核**（触发消息未给榜单源），只对仓库级事实背书。

### 各仓库工作方式（读 README/代码核实）

- **last30days**：免 key 即用 Reddit / HN / Polymarket / GitHub / 掘金 / V2EX / dev.to / 专利/招聘页；X、YouTube、TikTok、Instagram、LinkedIn 等需浏览器 session 或 SCRAPECREATORS_API_KEY（第三方付费）。安装 `npx skills add mvanhorn/last30days-skill -g` 或 Claude Code plugin marketplace。setup 会装 yt-dlp 等源 CLI、写 `~/.config/last30days/.env`。
- **stitch-skills**：16 个 skill 只是提示词+校验脚本，**真正生成 UI 发生在 Stitch 云端**——必须配 Stitch MCP（`stitch.googleapis.com/mcp`，`X-Goog-Api-Key`，key 从 stitch.withgoogle.com/settings 取；第三方资料一致记载：任何 Google 账号可开、免费用但有月度生成配额、付费层已预告；官方文档页 JS 渲染不可机读，无法直读配额数字）。
- **ffmpeg-skill**：`npx ffmpeg-skill` 安装（npm 包与仓库同版本 4.38.0），默认装 `~/.claude/skills/`，`--codex` 装 `~/.agents/skills/`，`--dir` 自定义；有 `--uninstall` / `doctor` / `contract` / 只读模式 `FFMPEG_SKILL_READ_ONLY`。CI 矩阵覆盖 ffmpeg 6.1–9.x。

## 二、安全审查（skill-vetter 协议，三仓库克隆全扫）

| 项 | last30days | stitch-skills | ffmpeg-skill |
|---|---|---|---|
| 判定 | SAFE（附使用注意） | SAFE | SAFE |
| 外联域名 | 全部为其宣称的调研目标平台（reddit/x/tiktok/scrapecreators/github…），未发现无关端点 | 仅 stitch.withgoogle.com / stitch.googleapis.com / npmjs / github | github/ffmpeg.org/npm 等，纯本地工具 |
| 危险模式 | 无（`sudo` 均为安装提示文案；cookie 显式授权门控，代码注释与实现均为「从不读取 cookie 值」；自述无遥测/无更新检查，有 SECURITY.md 与私漏洞报告通道） | 零危险模式（唯一 SSL 相关是 certifi 证书路径） | 无（sudo 为安装提示；安装器 allow-list 拷贝+拒绝未知 flag；提供只读模式） |
| 凭证面 | `.env` 自管理（用户手填 key），X 登录态需显式 grant | 需外部 Google API key（放 MCP 配置） | 无凭证需求 |
| 使用注意 | OSINT 爬虫类：用自己的平台登录态高频爬取有风控/封号暴露（本机抖音 dysub 教训 E191/E215 同源），建议按需 opt-in 源、控制频率 | 「非官方支持产品」声明在 README 末行；配额随时可能变收费 | 本机 Mac 默认 python3=3.10，4.38 仍支持但 5.0 起需 3.11+（本机已有 3.13 可指） |

## 三、本机存量对照（关键：PC 结论的修正过程）

### Mac（主力调研/交付机）
- ffmpeg 已装（tessus git 构建无版本号——ffmpeg-skill doctor 会如实警告「不受 CI 矩阵覆盖」，行为符合其自校验设计）
- 技能 60+：`frontend-design`（前端 UI 生成）、`design-md`（品牌设计规范索引，注意：与 stitch-utilities 的 design-md「从 Stitch 项目反推 DESIGN.md」**不同源不同用**）、`remotion-video-toolkit`、`seedance-prompt-zh`、`lemo-opuscar` 等；另有自研剪辑谱管线（谱+执行器）
- 宿主：claude 2.x / codex / hermes / qwen / zcode / DSH superagent（技能目录 `~/.agents/skills`）
- **ffmpeg-skill 冒烟实测（本次新增）**：临时目录安装成功 → doctor 识别 ffmpeg → 真剪一例（3s 测试片 → 1s 无损剪切，输出 1.083s，probe→edit→verify 全链路输出自校验信息）。升级了存量记录（11-24 复用资产对照表标注「仅核过仓库实况未实测」→ 现已实测）

### PC（pc-20230915xmxx，12G RTX3060 Win10）
- **宿主（全盘扫描核实，修正了 PATH where 的漏判）**：Claude Code 2.1.39（`E:\nodejs\node-global\claude.cmd`）、qwen-code 0.10.1（同目录）、codex（`C:\Users\Administrator\.dsh\harness-patch\...\codex.cmd`）；`C:\Users\Administrator\.claude` 有 projects/history/todos = 真实在用
- **技能存量**：`.agents\skills` 21 个 + `.claude\skills` 15 个，明显偏视频（auto-editor 全家桶、video-use、rea-video、hyperframes×3、narration-storyboard、media-use、reverse-any-video、style-sampling、各 CLI-calling、memory-consolidate）
- **依赖**：ffmpeg 9.1 full（gyan.dev，**恰在官方 CI 测试矩阵 6.x–9.x 内**）、Python 3.12.10、node v24.21
- `C:\Users\Administrator\video-cut-skill`（ZhaofanQiu，MIT）已装
- **结论含义**：三个 skill 装到 PC 都有宿主可跑；此前「PC 无 agent」判断是 `where` 只查 PATH 所致——E:\nodejs\node-global 与 .dsh 都不在默认 PATH。第二十五节 pc-inv 全盘规则是对的，本次正是靠它纠偏

## 四、逐个结论

### 1. ffmpeg-skill —— 值得装，Mac + PC 都装（本次三个里唯一的「直接装」）。**已于 2026-12-01 应用户要求实装到 PC 四个宿主目录（见下节安装记录）**
- 增量逻辑：本机管线大量裸调 ffmpeg；42 个带 probe→edit→verify 的类型化工具把「剪坏了但命令返回 0」这类静默失败挡住，agent 驱动的单点剪辑（裁切/字幕/响度/批量转码）直接受益；与 PC 已装 auto-editor 互补（auto-editor=自动粗剪，ffmpeg-skill=精细修整），与剪辑谱执行器不冲突（执行器参数已固化，不必迁）
- PC 就绪度最高：ffmpeg 9.1 在测试矩阵内、Python 3.12 达标、宿主齐
- 安装：PC `npx ffmpeg-skill`（默认进 Claude Code）或 `--codex`（进 .agents\skills）；Mac 建议同命令。注意 Mac 默认 python3 是 3.10（4.38 可用；5.0 起 `python3.13` 指定）
- 本次验证：Mac 真实冒烟通过（安装+doctor+真剪一例）；PC 依赖/宿主就绪度核实但未实跑

### 2. last30days-skill —— 值得装 Mac，PC 按需
- 与用户工作流契合：对标博主调研、AI 趋势追踪、选题发现正是高频需求；「按互动量/赔率打分+带原始来源」的形态比通用搜索强
- 密钥策略：零配置先 Reddit/HN/Polymarket/GitHub/掘金/V2EX；强源（X/YouTube/TikTok）要逐步配 session 或付费 key——**不配 key 它就是半成品**，装前预期要对齐
- 中文短板：微博/知乎/B站/抖音无覆盖（小红书需另接 x-mcp）。中文互联网调研可补 **Jesseovo/last30days-skill-cn**（2,297★/15 贡献者/2026-11-24 仍在推/8 大中文平台+每日热榜；注意其 license 标 NOASSERTION 未沿用上游 MIT，商用/再分发前先看）
- 风控提醒：用自己账号 session 爬平台要克制（E191/E215 教训同源），opt-in 源、控频率
- PC 按需的理由：调研决策发生在 Mac，PC 是执行端；装了也行（宿主在），但优先级低

### 3. stitch-skills —— 暂缓（暂不装）
- 「谷歌出品」需精确化：仓库在 google-labs-code org（Google Labs），但 README 末行自述 **"This is not an officially supported Google product"**
- 价值链断点：16 个 skill 是指令层，画 UI 必须配 Stitch MCP 云服务（Google 账号+API key+月度生成配额，付费层已预告）；「直接帮你画 UI」= 调谷歌云，不是本地能力，配额与定价不受自己控制
- 与存量重叠：Mac `frontend-design` 已覆盖「生成高质量前端 UI」主场景且无外部依赖；用户工作流以视频/封面/知识库为主，UI 原型低频
- 何时再装：真要做 Stitch 风格 UI 原型时，注册 key + 配 MCP 约半小时，届时再装不迟

## 四·补、ffmpeg-skill PC 实装记录（2026-12-01 14:55，用户指令「把1安装到pc机上」）

PC 上四个宿主各读各的技能目录（同为 Agent Skills 开放标准的 SKILL.md 格式，装哪份哪个宿主生效，互不冲突）。官方安装器 `npx ffmpeg-skill@4.38.0` 每目录一次运行完成，四份均已落位并在 PC 真跑验证：

| 宿主 | 安装目录（实测落位） | 说明 |
|---|---|---|
| Claude Code 2.1.39 | `C:\Users\Administrator\.claude\skills\ffmpeg-skill\` | 安装器默认目标 |
| codex ＋ DSH（deepseek harness superagent profile） | `C:\Users\Administrator\.agents\skills\ffmpeg-skill\` | 安装器 `--codex` 目标；DSH 两侧机器均默认读用户级 `~/.agents/skills`（本会话技能目录即实证），与 codex 同目录一份两用 |
| zcode | `C:\Users\Administrator\.zcode\skills\ffmpeg-skill\` | 安装器 `--dir` 指到 zcode 技能父目录（`zcode skills list` 实证读 `~/.zcode/skills/<name>/SKILL.md`，PC 该目录已有 15 个视频向技能） |
| workbuddy | `C:\Users\Administrator\.workbuddy\skills\ffmpeg-skill\` | 同 `--dir` 方式（workbuddy 技能格式同为 SKILL.md，PC 该目录已有 talking-head-video/video-post） |

**PC 冒烟（与 Mac 同一用例）**：ffmpeg 9.1 (gyan.dev) 生成 3s 测试片 → `python …\cut.py --start 1 --end 2` → 输出 1.083s 无损剪切，probe→edit→verify 自校验输出完整（`wrote … (1.083s, expected ~1.000s, lossless stream copy, packet precision)`），自动解析到 WinGet 的 ffmpeg.exe。测试文件已清理。

**升级方式**：拷贝式安装不会自动更新——重跑对应 `npx ffmpeg-skill …` 命令即刷新该目录（卸载 `--uninstall`）。版本：4.38.0。

## 五、边界与未验证项（诚实清单）

- **未实测**：last30days 未真实跑调研（配 session/key 属用户决策，且涉及平台账号风控，不宜替用户授权）；stitch-skills 未装未测（需 Google 账号+key）；ffmpeg-skill 在 PC 未实跑（依赖/宿主就绪度已核实，Mac 冒烟已过）
- **未核**：「本周涨速前三」榜单的出处与口径；Stitch 官方配额数字（官方文档页不可机读，用第三方多方一致记载并标注）
- **工具小坑（非本工单修）**：pc-inv 本地收尾在本次运行中报 `line 57: RESULT…: unbound variable`（脚本 `set -u`；远端扫描结果完整，已直接 `type D:\AI\tools\scan-result.txt` 取回，脚本静态 `bash -n` 与字节检查均正常，成因未定位）——工具归属 pc-freevideo-h3 工单，留观
- PC 侧首次 `where` 漏判的教训：PATH where ≠ 全盘资产，跨机判断按第二十五节走 pc-inv 全盘扫描（本次实测再次验证该规则价值）

## 六、如果只记三句话

1. **ffmpeg-skill：装，两台都装**——唯一本次真跑通过的，PC 条件最好。
2. **last30days-skill：Mac 装**——调研刚需，但先接受「不配 key 只有半功能」；中文场景看 cn 分叉。
3. **stitch-skills：先不装**——谷歌 org 出品但非官方支持产品，价值在云端 Stitch 且要 key/配额，本机 frontend-design 先顶着。
