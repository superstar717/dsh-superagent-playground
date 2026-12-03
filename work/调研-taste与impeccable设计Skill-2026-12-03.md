# taste 与 impeccable 设计 Skill 调研（2026-12-03）

> 来源：飞书群视频号推广文案（009 期）：「两个 12 万星的 AI Skill……taste：12 万+ 星，帮你挑毛病、告诉你差在哪。impeccable：近 12 万星，说人话就能改排版配色动效。一个审、一个改，搭配着用才是王炸。安装包打包好了，评论区回『审美』。」
>
> 工单要求（routing note）：查仓库 / 星数真伪 / 许可；能否接进本机。
>
> 本机环境：Intel Mac（x86_64）macOS 13.7.8；Node v24.15.0；Chrome + Edge；ffmpeg；Claude Code 2.1.296、Codex 0.164.0-alpha.11.1、qwen 0.11.0、DSH（`~/.dsh/skills` 74 项、`~/.agents/skills` 65 项）；无 taste/impeccable 的既装实例（`~/.claude/skills/taste` 是另一个本地自建技能，见 §6.2）。

## 一句话结论

两个仓库都真实存在，视频里的星数基本属实（**124,983 / 121,269**，2026-12-03 20:18 CST），许可分别是 **MIT / Apache-2.0**；**impeccable 官方支持 DeepSeek Harness，可直接接入**，taste 用标准 `SKILL.md` 手动软链也能在本机 DSH 跑（但它的 Claude Stop hook 在 DSH 不生效，检查器需要手动跑）。视频「一个审、一个改」是简化说法：两个都是「能建能审」的前端设计 Skill，只是 taste 偏「从 0 建 + 收尾门禁」，impeccable 偏「审查/迭代已有界面 + 24 个命令」。

## 1. 视频说法逐条核对

| 视频说法 | 核实结果 | 判断 |
|---|---|---|
| taste：12 万+ 星 | `Leonxlnx/taste-skill` 124,983★（REST + GraphQL 双通道一致） | ✅ 属实 |
| impeccable：近 12 万星 | `pbakaus/impeccable` 121,269★（同一时点） | ✅ 属实 |
| taste「帮你挑毛病、告诉你差在哪」 | `gate.mjs` 在本机对示例页输出 17 条 `FAIL`，每条带 `fix:`；检查项覆盖 hero 高度、占位文案、CTA、失效链接、容器边、文案残留等 | ✅ 属实，但主要发生在「它自己主导的构建流程」里 |
| impeccable「说人话就能改排版配色动效」 | 24 个斜杠命令（`critique`/`audit`/`polish`/`bolder`/`quieter`/`animate` 等），目标是自然语言指定的元素/页面 | ✅ 基本属实；效果取决于所用模型和项目上下文 |
| 「一个审、一个改」 | taste 既生成也审查（finish gate）；impeccable 既审查也改（polish/bolder/live 等），两者都覆盖「建」与「审」 | ⚠️ 方向对，但表述过度简化 |
| 「安装包打包好了，评论区回『审美』」 | 两仓库本身 MIT / Apache-2.0 免费，官方安装方式公开；视频评论区的「安装包」不是官方产物，来源与内容未经验证 | ⚠️ 引流话术，不建议先装第三方整合包 |

> 两个项目都不是「纯审美点评工具」：taste 的核心是**反模板化建站流程**（真实素材、每屏一节、真实浏览器检查），impeccable 的核心是**设计词汇 + 可执行的审查/修改流程**（critique/audit/polish + 确定性检测器）。把它们理解成「设计总监 + 质检员」比「一个审一个改」更准确。

## 2. 仓库身份与元数据

数据抓取：2026-12-03 20:18 CST，GitHub REST 与 GraphQL 各取一次，数值一致。

| 项 | taste-skill | impeccable |
|---|---|---|
| 官方仓库 | https://github.com/Leonxlnx/taste-skill | https://github.com/pbakaus/impeccable |
| 官网 | https://tasteskill.dev | https://impeccable.style |
| 作者/组织 | Leonxlnx（Leon Lin） | pbakaus（Paul Bakaus，Khroma 作者、前 Google 工程师） |
| Stars | **124,983** | **121,269** |
| Forks | 8,461 | 7,316 |
| 贡献者 | 27（API，含匿名） | 69 |
| Open issues | 34 | 66 |
| 创建时间 | 2026-02-19 | 2025-11-16 |
| 最近推送 | 2026-11-26 | 2026-12-03（调研当天仍在推送） |
| License | **MIT** | **Apache-2.0** |
| 最新发布 | v2.5.1（2026-11-07），共 9 个 release | skill-v4.13.1（2026-12-02）、engine-v0.1.36（2026-12-03），共 140 个 release |
| 分发 | GitHub / npm `skills` CLI / Claude、Codex 插件 | npm `impeccable` 4.13.1 + 各宿主 skill 目录（含 DSH） |

**官方身份判定**：两个 README 都指向各自官网；impeccable 的 npm 包 `repository` 字段指向 `pbakaus/impeccable`；`TechWithTy/impeccable` 是 0★ 的 fork，`senlindesign/taste-skill`（539★，未标 license）是另一个同名技能，均不是本尊。视频所指应为上述两个官方仓库。

## 3. 星数真伪

**结论：计数真实，增长轨迹与使用量一致；未发现刷星证据，但无法证明每个 star 都是真人。**

证据：

1. **双通道一致**：REST `stargazers_count` 与 GraphQL `stargazerCount` 均为 124,983 / 121,269；调研 20 分钟内两者还在涨（taste +6、impeccable +4），说明是实时数据。
2. **增长轨迹**：
   - taste：第三方 GitHub 周报（2026-11-02，[七牛开发者周报](https://news.qiniu.com/archives/1793586030871)）记录 **107,848★** → 本次 124,983★，约 **+17,135/月（+553/天）**；
   - impeccable：2026-03 媒体记载「不到 4 个月 10,000★」（[Abduzeedo](https://abduzeedo.com/node/89119)、[优设](https://www.uisdc.com/skills-9)）→ 本次 121,269★，属持续病毒式增长。
3. **使用量旁证**：impeccable 的 npm 包最近一周下载 **316,769 次**（2026-11-26 至 12-02，[npm downloads API](https://api.npmjs.org/downloads/point/last-week/impeccable)）；两个仓库分别有 8,461 / 7,316 forks、27 / 69 贡献者、9 / 140 releases，impeccable 调研当天仍在推送提交。
4. **局限**：
   - GitHub REST 的 stargazers 时间戳接口在 2026-12-03 对 `anthropics/skills`、两个目标仓库等均返回 **404**，无法抽样逐日星标曲线；因此「增长曲线」用的是第三方记录 + 当前计数的交叉印证，不是逐条 star 审计。
   - 星数只能说明热度和安装意愿，**不等于设计质量或适用性**；本报告不把星数当作推荐理由。

## 4. 许可与合规

| 项 | taste-skill | impeccable |
|---|---|---|
| 代码许可 | MIT（Copyright 2026 Leonxlnx） | Apache-2.0（含专利授权；需保留 LICENSE/NOTICE） |
| 第三方内容 | 内置照片来自 Wikimedia Commons / Unsplash 等，页脚统一署名；图标来自 simple-icons / Lucide 等 | `NOTICE.md`：`skill/reference/ios.md`、`android.md` 改编自 ehmo/platform-design-skills（MIT）；浏览器扩展字体 OFL；扩展的 consent-rules 为 MPL-2.0（仅扩展部分） |
| 商用 | 可以，保留版权声明；注意照片/图标的单独许可与「替身图不得冒充客户实景」的使用约束 | 可以，保留 LICENSE/NOTICE；Apache 不授予商标权 |
| 付费墙 | 无；有 GitHub Sponsors / TasteCode 桌面端（免费开源） | 无；官方称以匿名遥测 + 目录服务维持免费 |

**遥测/隐私（重要）**：

- **taste**：脚本内未发现遥测上报；网络访问仅限 Google Fonts、Wikimedia、Unsplash/Picsum、jsDelivr 等素材/字体源；`install.sh` 只做软链，不下载执行远程脚本。
- **impeccable**：**遥测默认开启**。只在「新建视觉方向」时向 `impeccable.style/api` 发送匿名选择（seed key、scope、mode、round、catalog id、客户端版本），官方声明不上传代码、文件、项目名；可用 `npx impeccable telemetry off`、`DO_NOT_TRACK=1` 或 `.impeccable/config.json` 的 `"telemetry": false` 关闭。关闭后同时失去 catalog 方向与每日更新检查。
- **技能本体是「给 agent 的指令」**：安装即改变 agent 行为，建议先在测试项目用；不要把来源不明的「整合包」当官方包。

## 5. 能力与依赖对比

| 维度 | taste-skill（v2.5.1） | impeccable（skill 4.13.1 / engine 0.1.35） |
|---|---|---|
| 定位 | 反模板化的公司站/落地页**构建**流程 + 收尾门禁 | 前端**设计词汇 + 审查/迭代**框架（24 命令） |
| 形态 | 单个 skill `design-taste-frontend`；`SKILL.md` 381 行 / 30,970 B；整包 1,631 文件 / **39 MB**；12 个脚本/模板文件（10 个 `.mjs` + 2 个 HTML 模板）+ 照片/图标/模板库 | 每宿主一份编译产物；DSH 版 63 文件 / **2.3 MB** + 自包含引擎 **24.8 MB**（按需下载） |
| 运行依赖 | **Node 22+**、Chrome/Edge/Chromium；ffmpeg 可选；**无需 API key** | 技能本身无需 Node（引擎是原生二进制）；URL/live 扫描需 Chrome；图像生成才需要 `OPENAI_API_KEY`（可选） |
| 检查能力 | `gate.mjs`：一致性、布局、文案、性能等，最多 3 轮；只检查本地页面 | `detect`：62 条规则（`--list-rules --json` 计数 62，分 slop / quality 两类）；输出 text/JSON/SARIF/GitHub 注解；无需 LLM/API key |
| 适合 | 从 0 做公司站、产品页、餐厅/酒店/工作室等「有真实素材」的页面 | 已有界面做 critique/audit/polish；也可从 0 建，但更偏迭代 |
| 官方宿主 | Claude Code、Codex（插件/软链） | Claude Code、Cursor、Codex、**DeepSeek Harness**、Gemini、Copilot、Devin 等 20+ |
| 不适合 | 小修小补；纯后端；没有 Chrome/Node 的环境 | 只想要「一键出图」；不愿接受重流程/遥测 |

> `impeccable` 的 62 条规则目录覆盖：低对比度、灰字压彩底、Inter 等过度使用字体、嵌套卡片、紫蓝 AI 渐变、扁平字阶、`div` 套 `div`、行宽/行高、标题跳级、溢出等。示例页（故意写坏）命中 7 条，退出码 2。

## 6. 本机接入实测

### 6.1 环境

- `uname -m` = `x86_64`，macOS 13.7.8；`node -v` = v24.15.0；Chrome、Edge 均已安装；ffmpeg 在 PATH。
- DSH 技能目录：`~/.dsh/skills`（74 项）、`~/.agents/skills`（65 项）；项目级支持 `.dsh/skills`（见 DSH `docs/subsystems/skills.md`）。
- 已装宿主：Claude Code 2.1.296、Codex 0.164.0-alpha.11.1、qwen 0.11.0、Cursor 3.15.6。

### 6.2 taste：标准 SKILL.md，手动软链可用；hook 不生效

**安装名与冲突**：`SKILL.md` frontmatter 的 `name` 是 `design-taste-frontend`（不是 `taste`）。本机 `~/.claude/skills/taste` 是一个不同的本地自建技能（中文评审标准），安装本技能不会覆盖它。

**实测（项目级 DSH 目录）**：

```bash
mkdir -p /tmp/taste-dsh/.dsh/skills
ln -s /path/to/taste-skill/skills/taste-skill /tmp/taste-dsh/.dsh/skills/taste-skill
cd /tmp/taste-dsh
node .dsh/skills/taste-skill/scripts/start.mjs deal --page place --trade cafe
# → 输出 3 套 cafe 配色（linen-harbour / moss-sand / warm-paper-walnut）与字体配对，rc=0
```

**检查器实测**（对故意写坏的示例页）：

```bash
node .dsh/skills/taste-skill/scripts/gate.mjs --start index.html
node .dsh/skills/taste-skill/scripts/gate.mjs
# → GATE: FAIL 17 (round 1 of 3)
# 例：FAIL hero-screen / FAIL placeholder / FAIL cta / FAIL copy-fact / FAIL container-edges / FAIL copy-residue
# 每条附 fix: 说明；6 条 WARN 不阻塞
```

**结论**：脚本链在本机（Node 24 + Chrome）可跑；DSH 能识别标准 `SKILL.md`（name/description 必填，未知字段忽略）。但 `SKILL.md` 里的 `hooks:` 是 Claude 的 Stop hook，**DSH 没有对应的磁盘 hook 面**，所以「门禁」不会自动触发，必须由 agent 按技能正文手动跑 `gate.mjs`。

**官方安装**（README）：

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
# 或 Claude/Codex：./install.sh --claude / --codex / --all-agents（只做软链，不覆盖 DSH）
```

### 6.3 impeccable：官方支持 DSH，引擎校验通过

**a) npm 入口**：

```bash
npx -y impeccable@latest --version
# → 4.13.1
```

**b) 原生引擎**（本机为 Intel Mac，需要 darwin-x64）：从 npm 平台包取 `@impeccable/cli-darwin-x64@0.1.35` 的二进制，24,836,136 B，sha256 为 `3bce91e…f7e2`，与仓库 `skill/scripts/engine-checksums.txt` 的记录**逐位一致**。

```bash
./impeccable --version          # → 0.1.35+engine
./impeccable detect --list-rules --json | python3 -c 'import json,sys;print(len(json.load(sys.stdin)))'
# → 62
cd /tmp/imp-test && ./impeccable detect index.html
# → 7 anti-patterns：gray-on-color、low-contrast ×2、overused-font(inter)、
#   flat-type-hierarchy、nested-cards、ai-color-palette；exit code 2
```

**c) DSH 目录形态**：把仓库自带的 `.dsh/skills/impeccable`（63 文件 / 2.3 MB）复制到 `$DSH_HOME/skills/impeccable`，把引擎放到 `scripts/bin/darwin-x64/impeccable` 后：

```bash
./scripts/impeccable --version   # → 4.13.1
./scripts/impeccable context
# → 正常输出 RESOLVED_CONTEXT，并打印：
#   MANUAL_DETECTOR_REQUIRED: No automatic Impeccable design hook is active this session...
```

这条 `MANUAL_DETECTOR_REQUIRED` 是 DSH 下的真实行为：**impeccable 没有 DSH hook**，检测器需要在改完 UI 后手动跑 `detect`。其余命令（critique/audit/polish 等）通过技能正文驱动 agent 执行。

**d) 官方安装命令**（README / installer help）：

```bash
npx impeccable install --providers=dsh --scope=global
# 或手动（官方 README 的 manual copy 路径）：
mkdir -p ~/.dsh/skills && cp -R impeccable/.dsh/skills/impeccable ~/.dsh/skills/
```

> 诚实说明：本机到 GitHub release CDN 的下载被限速，`install --providers=dsh` 的打包下载在本次没有跑完（进程卡在 release 资产连接，非参数/宿主不兼容）；**手动复制 `.dsh/skills` + 本地引擎的路径已实测通过**，与官方 manual copy 文档一致。首次运行若走 launcher，会自动下载引擎并按 `engine-checksums.txt` 校验。

### 6.4 接入结论

| 宿主 | taste | impeccable |
|---|---|---|
| **DSH（本机）** | ✅ 手动软链到 `~/.dsh/skills` 或项目 `.dsh/skills`；检查器手动跑 | ✅ 官方 DSH 产物 + 官方 installer provider `dsh`；检测器可独立跑 |
| Claude Code | ✅ `npx skills add` / `install.sh --claude` / 插件市场 | ✅ `npx impeccable install` / 插件市场 |
| Codex | ✅ `install.sh --codex` / `npx skills add` | ✅ 官方产物 |
| 硬件/依赖 | Node 24 + Chrome 已满足 | darwin-x64 引擎 + Chrome 已满足 |

## 7. 风险与边界

1. **重流程、耗时**：两者都不是「一键美化」；taste 的完整构建包含素材、排版、浏览器检查与最多 3 轮 gate，适合正式页面，不适合小修小补。第三方周报转述「一次构建 30–45 分钟、几十万 token」（[七牛周报](https://news.qiniu.com/archives/1793586030871)；本报告未独立计时/计量，仅作量级参考）。
2. **安装体积**：taste 39 MB / 1,631 文件，纳入项目或全局目录前要考虑仓库/备份体积；impeccable 2.3 MB + 首次 24.8 MB 引擎。
3. **hook 落差**：taste 的 Stop hook、impeccable 的 design hook 在 DSH 都**不会自动运行**；如果按「装了就有强制门禁」预期使用，会落空。DSH 下必须显式跑 `gate.mjs` / `detect`。
4. **遥测**：impeccable 默认开（匿名、不含代码/文件名），介意就 `DO_NOT_TRACK=1` 或 `npx impeccable telemetry off`；关闭会失去 catalog 方向与更新检查。taste 未发现遥测。
5. **供应链**：impeccable 安装器/引擎从 GitHub 下载（sha256/签名校验）；taste 的 `install.sh` 只做软链。视频评论区的「安装包」不是官方产物，**不要优先装**。
6. **素材许可**：taste 内置照片是「持牌替身图」，用于客户项目时要遵守署名与「不得冒充客户实景」的约束；impeccable 的第三方参考/字体见 NOTICE。
7. **能力边界**：规则检测能抓「AI 味」的常见 tell，但不能替代人的创意判断；星数/命令数不等于在你的项目上一定更好。

## 8. 建议

1. **先装 impeccable**（本机 DSH 官方支持，检测器可脱离 agent 使用）：
   ```bash
   # 官方安装器（需要能访问 GitHub release；本机曾因限速未跑完）
   npx impeccable install --providers=dsh --scope=global
   # 或手动：克隆后复制官方 DSH 产物，引擎首次运行自动下载并校验
   git clone --depth 1 https://github.com/pbakaus/impeccable ~/src/impeccable
   mkdir -p ~/.dsh/skills && cp -R ~/src/impeccable/.dsh/skills/impeccable ~/.dsh/skills/
   ```
   若在意遥测：`export DO_NOT_TRACK=1`（会同时关闭 catalog 方向与更新检查）。
2. **taste 放项目级**，在要做公司站/落地页时再装；DSH 用软链，Claude/Codex 用官方 `npx skills add`：
   ```bash
   git clone --depth 1 https://github.com/Leonxlnx/taste-skill ~/src/taste-skill
   ln -s ~/src/taste-skill/skills/taste-skill ~/.dsh/skills/design-taste-frontend
   ```
   不要把它当 DSH 的自动门禁，改完手动跑 `gate.mjs`。
3. **组合方式**：taste 出首版（方向、素材、版式）→ impeccable `critique`/`audit`/`polish` 做审查与收尾；已有页面直接上 impeccable，不需要 taste。
4. **不装第三方「安装包」**：两个仓库本身免费、许可清晰，官方命令已足够。

## 9. 证据与复现

| 证据 | 值/命令 |
|---|---|
| 仓库计数（20:18 CST） | `gh api repos/Leonxlnx/taste-skill` → 124,983★ / 8,461 forks；`gh api repos/pbakaus/impeccable` → 121,269★ / 7,316 forks |
| GraphQL 交叉 | `stargazerCount` 同上 |
| 许可 | `gh api ... --jq .license.spdx_id` → MIT / Apache-2.0；LICENSE 文件头已读 |
| impeccable npm | `npx -y impeccable@latest --version` → 4.13.1；npm downloads last-week = 316,769 |
| 引擎校验 | `shasum -a 256` = `3bce91eaf57f9a1a6395e745236fe5a3238ba6c122098e5a66bcf2cfd511f7e2`，与 `engine-checksums.txt` 一致 |
| 检测器 | `detect --list-rules --json` → 62 条规则；示例页 `detect` → 7 条，exit 2 |
| taste 检查器 | `gate.mjs` → `GATE: FAIL 17 (round 1 of 3)`，6 WARN |
| DSH 兼容依据 | DSH `docs/subsystems/skills.md`（根目录优先级、frontmatter 必填 name/description）；impeccable `docs/HARNESSES.md` 的 DSH 行（2026-09-06 核实）与仓库内 `.dsh/skills/impeccable` |
| 第三方增长记录 | [2026-11-02 周报](https://news.qiniu.com/archives/1793586030871)（taste 107,848★）；[2026-03 报道](https://abduzeedo.com/node/89119)（impeccable 10k★） |

## 10. 未验证 / 局限

- 未做一次完整的「从 brief 到成页」实测，因此**不对成页质量、30–45 分钟耗时、token 消耗下结论**；本报告验证的是「能装、能跑、检查器输出真实」。
- 未启动一次真实 DSH 会话来观察技能目录注入；DSH 兼容性依据是官方 `docs/subsystems/skills.md` 的格式/根目录规则、frontmatter YAML 解析通过，以及脚本在 DSH 目录布局下实跑通过。
- `npx impeccable install --providers=dsh` 的完整打包下载因本机到 GitHub CDN 限速未跑完；手动复制路径已验证。两者产物应等价，但未逐文件比对。
- 未逐文件审计 taste 的 1,631 个资源文件；安全扫描覆盖脚本、安装器、外联域名与 hook 命令，未做完整供应链审计。
- 星标时间序列不可得（REST stargazers 接口 404），无法证明每个 star 的真实性；「未发现刷星证据」不等于「绝对没有刷星」。
- 视频评论区的「安装包」未获取、未分析，只根据两个官方仓库的许可与安装方式判断其非必要。
