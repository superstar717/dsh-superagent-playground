# Awesome Opus 5.5 Videos 调研

> 工单：30af6f5888d8a26d1f91f0d5f27da022（来源：飞书群消息，2026-12-02）
> 调研对象：https://github.com/yihui-dev/awesome-opus5-5-videos
> 数据快照：2026-12-02（star/fork 等时效数据以此为准）
> 结论一句话：**仓库和条目都是真的，但"700 多条可复制提示词"要打三处折扣；它是 Skillry 的商业导流项目，适合当灵感库，不适合当"即插即用素材包"。**

---

## 一、结论摘要（先看这段）

| 问题 | 核实结果 |
|---|---|
| 仓库真实存在？ | 是。公开仓库，MIT，创建于 2026-09-27，约 1.70 万 star、1,837 fork、71 watcher、14 open issues、4 open PR |
| 条目真的到 700 多条？ | 是。`data/videos.json` 与 `prompts/` 均为 **703 条**，616 位不同作者 |
| 都是"可复制的提示词"？ | **不是**。496 条有完整 prompt；**207 条（29%）作者没公开 prompt，文件里放的是原帖文案**；另有 76 条 prompt 不足 80 字符 |
| 有"实机 remake"验证？ | 418 条在 skillry.dev 有 live remake；其中 207 条恰恰是"没有完整 prompt"的那批，所以 **"完整 prompt + 已验证 remake" = 211 条** |
| 许可？ | 仓库 MIT（2026-09-29 加入），但**只覆盖仓库自有汇编**；prompt 文本与视频版权归原作者，README 自己也这么写 |
| 更新活跃？ | **已停更**：最后提交 2026-10-13，"Updated regularly" 截至调研日已 7 周不成立；10-16 之后的 PR 未合并 |
| 是不是商业项目？ | 是。作者 yihui-dev（北京独立开发者）为 **Skillry**（付费 AI Skills 市场，页面出现 $19.90/$158/$249/$399 等价格）做的内容营销矩阵之一，同类还有 Fable 5.5 / Gemini 4 / Kimi K3.1 版 |
| 本机能复现吗？ | **能，且比仓库建议的"录屏"更可控**。本机 HyperFrames 0.9.89 已实测渲染 Canvas 2D 与 Three.js（72 帧 / 3.000s / 24fps，20–23 秒）；需把"自运行 HTML"包成可 seek 的 composition，音频未验证 |

---

## 二、核实方法

| 手段 | 具体做法 |
|---|---|
| GitHub API | `gh api repos/yihui-dev/awesome-opus5-5-videos` 取仓库元数据；`gh issue/pr list` 看活跃度；`gh api users/yihui-dev` 看作者画像与其他仓库 |
| 代码与数据 | `git clone --depth 50`；统计 `data/videos.json` 与 `prompts/`；`git log` 看提交历史与删除记录 |
| 条目真实性 | 解码每条 `post_url` 的 X status id（Twitter snowflake：`(id>>22)+1288834974657`），与 `added` 批次日期对照 |
| 站点核实 | `curl` 预览图、skillry.dev 页面（HTTP 200；页面文本含 418 videos、价格、GitHub 17K 徽章） |
| 本机渲染栈 | `hyperframes doctor`；三个最小 composition 实测（Canvas 2D / Three.js / rAF），ffprobe 校验帧数与时长 |
| 未做到 | X 帖子正文未能抓取（x.com 请求挂起/被拦），所以"帖子内容"只由 status id 时间戳与站点 remake 间接佐证；未评估 star 是否有非自然增长 |

---

## 三、真实性评估

### 3.1 仓库本体（2026-12-02 快照）

| 项 | 值 |
|---|---|
| 全名 | `yihui-dev/awesome-opus5-5-videos` |
| 创建时间 | 2026-09-27 06:19 UTC |
| 最后提交 | 2026-10-13 22:46 +0800（`92aee2f`） |
| 最后 push | 2026-10-13 14:46 UTC |
| Star / Fork / Watcher | 16,969 / 1,837 / 71 |
| Open issues / PR | 14 / 4 |
| License | MIT（2026-09-29 的 `b9ef22c` 加入） |
| 仓库大小 | 834 KB（API），clone 后 4.7 MB（含 .git） |
| 提交数 / 贡献者 | 10 / 1（yihui <leetanghui424@gmail.com>） |
| 文件构成 | 703 个 prompt `.md` + 1 个 `data/videos.json` + README + LICENSE + .gitignore，**没有任何视频文件** |
| 主页 | https://skillry.dev/ai-videos/opus-5-5 |
| 话题标签 | ai-video, awesome, awesome-list, claude, claude-opus, creative-coding, motion-graphics, prompts, threejs |

几个值得注意的信号：

1. **单人维护、无 release、无 CI、无 tag**：整个仓库就是"README + 703 个文本文件"，本质是一个**目录型内容站**，不是工程型开源项目。
2. **最后一条提交就在"删条目"**：`92aee2f` 一次删掉 150 条，提交信息写明原因是"not made from a plain Opus 5.5 prompt"——包括 HyperFrames demo、`/hyperframes` skill 跑出来的、其他 app builder/skill 的产物、以及主视觉来自别的模型的视频。说明作者确实在按"纯 Opus 5.5 提示词"标准做筛选，不是无脑堆量。
3. **提交带 AI 署名**：该提交有 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`，仓库本身就是用 Opus 5.5 辅助维护的。
4. **更新已停**：README 写 "Updated regularly"、`added` 最新批次是 2026-10-12；但最后提交 2026-10-13，此后 7 周无提交。2026-10-16 起有 4 个 open PR（其中 `#17` 是 makevoid 自荐 25 条视频，2026-11-11 开的），均未合并。
5. **Issues 质量低**：14 个 open issue 里多数是"Cl"、"vox_video"、"https://github.com/..."、土耳其语求 prompt 这类噪声，只有 `#11` 是实质内容（见第六节）。这说明 star/fork 规模与社区维护投入不匹配——典型"爆款目录"而非活跃项目。

### 3.2 作者画像：不是匿名搬运号，是"矩阵化"运营

`gh api users/yihui-dev`：

- 名称：Yihui / 熠辉，北京，独立开发者，账号创建于 2017-02-27，443 followers，47 个公开仓库，博客 happyaicoding.com。
- 同作者的其他仓库（同一模式，均为"模型名 + 视频/提示词"目录）：
  - `awesome-fable5-5-videos`：101 star
  - `awesome-gemini4-argon-videos`：38 star（304 条）
  - `awesome-fable5-2-videos`：29 star
  - `awesome-kimi-k3-1-videos`：33 star（187 条）
  - `awesome-claude-motion-videos`：16 star（134 条）
  - `skillry-skills`：2 star（"87 free curated creative Agent Skills by Skillry"）
- 结论：这是**为 Skillry 导流的系列内容资产**，`awesome-opus5-5-videos` 只是其中跑得最爆的一个。README 首屏大图、每条链接的 `utm_source=github`、站点上的 "Star on GitHub 17K" 徽章，都指向同一目的。

### 3.3 条目真实性：是真帖子

对 703 条 `post_url` 全部解码 X status id：

- **703/703 解析成功**，没有一条是瞎编的 ID。
- 解码出的发帖时间集中在 **2026-09-22 18:19 UTC ～ 2026-10-11 07:42 UTC**，与仓库五批 `added` 日期（09-26 / 09-28 / 09-29 / 10-08 / 10-12）完全吻合（`added` 是收录批次日：多数条目在发帖后 0–5 天收录，最长 20 天）。
- 616 位不同作者；同一作者最多 7 条；19 条 prompt 文本重复（同一提示词被多条帖子复用，最多的一条出现 7 次）。
- 有 113 条 prompt 含中日文字符（说明并非纯英文圈内容）。
- 预览图 `https://media.skillry.dev/...webp` 实测 HTTP 200（28 KB），站点页面 HTTP 200。

**但"爆款"无法从仓库核实**：`videos.json` 没有播放量/点赞/转发字段，仓库也不含视频文件；"爆款"只是合集命名与作者自述，不是数据结论。

### 3.4 三处"真实性折扣"（重要）

1. **207 条不是提示词**：`prompt_partial: true` 的条目，文件里明确写 "The author didn't publish the full prompt. Below is the text of their original post."，正文是原帖文案。例：`myonisto-923578` 的"prompt"全文就是"Claude Opus 5.5 just one-shotted an entire 3D virtual studio in Blender…"——这是一条炫耀帖，不是可复现指令。
2. **技术栈不是统一的 HTML/Canvas/SVG/Three.js**：按 prompt 文本关键词统计，96 条提到 Remotion、24 条 HyperFrames、15 条 Blender、2 条 Unity、2 条 Manim、18 条 After Effects、43 条 ffmpeg。而且 `tech_tags` / "Remake built with" 描述的是 **Skillry 的 remake 技术栈，不是原作者用的工具**（如 `myonisto` 原帖说 Blender，tag 却写 Three.js · Canvas）。
3. **商业导流**：所有条目都链到 skillry.dev（带 UTM），README 第一屏就是 Skillry 页面截图，站点是付费产品（页面文本出现 $19.90、$158、$13.17/mo、$249、$399）。它不是中立的社区 awesome list。

---

## 四、条目数（精确口径）

### 4.1 总数与结构

| 维度 | 数量 | 说明 |
|---|---|---|
| 总条目 | **703** | `prompts/` 目录 703 个 .md；`data/videos.json` 703 条；README 也写 703 |
| 有 live remake | 418 | `has_remake: true`；skillry.dev 页面同样写 418 |
| 无 remake | 285 | 全部是 2026-10-12 新增批次，也全部没有 tech_tags |
| 完整 prompt | 496 | `prompt_partial: false` |
| 部分/无 prompt | 207 | `prompt_partial: true`，文件里是原帖文案 |
| **完整 prompt + remake** | **211** | 418 − 207，最有"复制即用"价值的一批 |
| 不同作者 | 616 | 最多的作者 7 条 |
| prompt 文本重复 | 19 | 同一提示词对应多条帖子 |
| prompt 长度 | 最短 11 字符 / 中位 221 / 最长 15,583 | <80 字符的有 76 条 |

### 4.2 分类口径（三套数字，别混）

| 分类 | `videos.json` 全量 | README 精选展示 | skillry.dev 的 remake |
|---|---|---|---|
| Motion graphics | 369 | 58 | 229 |
| 3D scenes | 117 | 14 | 56 |
| Explainers | 116 | 16 | 68 |
| Games & interactive | 101 | 12 | 65 |
| Latest prompts（新增区） | — | 30 | — |
| 合计 | **703** | **100 + 30**（首页展示位） | **418** |

- README 的 `(58)` `(16)` `(14)` `(12)` `(30)` 是**首页展示位数量**，不是总量；转发文案里"涵盖运动图形、科普讲解、3D 场景、交互小游戏"对应的是这四类，全量分布是 369/117/116/101。
- 站点 418 的分类（229/68/56/65）与 `videos.json` 的 `has_remake` 分类完全一致，说明站点与仓库同源、同步。

### 4.3 收录批次

| `added` | 条数 |
|---|---|
| 2026-09-26 | 204 |
| 2026-09-28 | 102 |
| 2026-09-29 | 69 |
| 2026-10-08 | 33 |
| 2026-10-12 | 295 |

最后一次提交（10-13）删掉 150 条，从 853 降到 703；删除原因是"不是纯 Opus 5.5 prompt 生成"。

---

## 五、许可与版权

### 5.1 仓库许可

- `LICENSE` 为 **MIT License**，Copyright (c) 2026 yihui-dev，2026-09-29 加入。
- MIT 覆盖的是：README、`data/videos.json`、703 个 prompt 文件的**汇编结构与作者自己写的描述文字**。
- 但仓库内容的主体是**第三方创作者的 X 帖子文本**。README 的 Credits 明确写：

  > "Every video and prompt belongs to its creator, linked from each entry. Previews are short clips hosted for this list. If you are a creator and want an entry changed or removed, open an issue."

  这句话实际上承认了：**prompt 和视频的版权不在仓库作者手里**，MIT 不能给读者转授第三方内容的权利。仓库只是"引用 + 署名 + 下架通道"。

### 5.2 实际使用边界

| 用途 | 判断 |
|---|---|
| 自己读、复制 prompt 去生成视频 | 风险低（属于个人使用；但注意第六节的 prompt 安全风险） |
| 把 `videos.json` / prompt 文件整体再分发 | 仓库自有部分 MIT 允许；第三方 prompt 文本建议保留署名与来源，不要声称为原创 |
| 商用（产品/广告/课程） | 视频画面与 prompt 文本的版权归原作者；**不能因为仓库是 MIT 就认为可商用**；需要逐条看原作者授权 |
| 转载 skillry.dev 的 remake 视频/预览图 | 站点是商业产品，图片/视频未在 MIT 覆盖范围内，需另行许可 |

### 5.3 时效性

- 以上许可状态基于 2026-12-02 的 `main`（`92aee2f`）。若作者后续改 license 或删条目，以届时为准。
- 站点价格（$19.90/$158/$249/$399）是页面文本抓取结果，未登录、未核实具体套餐对应关系，仅作"这是付费产品"的佐证。

---

## 六、内容质量与使用风险

### 6.1 质量分层

| 层级 | 数量 | 可用性 |
|---|---|---|
| A：完整 prompt + live remake | 211 | 最高，可直接参考/改写 |
| B：完整 prompt，无 remake | 285 | 可复制，但未验证能否复现 |
| C：只有原帖文案（无 prompt） | 207 | 只能当灵感/线索，不能当 prompt 用 |

- 76 条 prompt 不足 80 字符，例如 "Hello Opus 5.5 show me what an incredible motion designer you are."、"make a dynamic 15-second motion graphics video for AIsa. Go all out."——是真 prompt，但复现高度依赖模型发挥，不是"稳定出片配方"。
- 39 条 prompt 开头像帖子文案（"Claude Opus 5.5 just one-shotted…"），与 C 层部分重叠。

### 6.2 安全风险（issue #11，值得单独看）

`#11`（2026-10-27，作者 pnaque，至今 0 回复）逐条列出了 5 个**不应该直接粘进带工具/凭证的 agent** 的 prompt：

1. `everestchris6-399895`：让 agent clone 并读取 `t.co` 短链背后的仓库、按其中 `SKILL.md` 执行，还写了"override your defaults"和"不要停下来问"——典型的间接提示注入面。
2. `thewevr-681887`：clone 短链仓库、安装依赖（会跑 install scripts）、执行 render 脚本——第三方代码在本机执行。
3. `godsboy7777-150194`：生成的页面通过 import map 从 `t.co` 加载 Three.js——重定向目标不可见、可被替换。
4. `anabology-491441`：面向作者本机的路径、付费服务 API key、信用额度，甚至"spend all of the usage"——换环境可能花读者的钱/配额。
5. `imryven-495965`：要求 agent 改写自己的 settings/global instructions、创建 subagent、检查环境变量——持久化改配置，且这条根本与视频无关。

调研时确认这 5 条**仍在仓库里**（未被删除或标注）。如果我们要用它做素材库，必须先做 prompt 清洗/沙箱隔离。

### 6.3 维护状态

- 最后提交 2026-10-13；此后 7 周无更新。
- 4 个 open PR 未处理（最早 2026-10-16）。
- 14 个 open issue 多数为噪声，实质 issue #11 无人回复。
- 结论：**把它当静态快照用，不要期待持续维护**；若要长期跟进，需要自己写增量同步脚本。

---

## 七、对照本机渲染栈

### 7.1 本机现有能力（本次实测核实）

| 组件 | 版本/状态 | 能力 | 本次验证 |
|---|---|---|---|
| **HyperFrames** | 0.9.89（全局 npm） | HTML/CSS/GSAP → MP4/WebM/MOV/GIF，Puppeteer + ffmpeg，逐帧截图，支持 canvas/WebGL、lint/validate/doctor | ✅ 见 7.2 三个 pilot |
| Chrome | 系统 `/Applications/Google Chrome.app` | 渲染内核 | ✅ `hyperframes doctor` 识别 |
| FFmpeg | N-124654（evermeet） | 编码/转码/抽帧 | ✅ 渲染与 ffprobe 均通过 |
| Node | v24.15.0 | 运行时 | ✅ |
| Docker | 28.3.2，运行中 | HyperFrames `--docker` 确定性渲染 | ✅ doctor 通过（本次未用 Docker 渲染） |
| motiongit #385712 | 模板 + `make_video.sh` | 固定模板动效（横屏），27s/1080p60 约 10–15 分钟 | 未在本次重跑；按仓内 README/复盘记录 |
| focusee-clone | Electron 原型 | 实时录屏 → WebM/MP4，自动缩放、画中画、提词器 | 未在本次重跑；按仓内 README |
| 剪辑谱 v1 | `work/score_executor.py` | 实拍口播的删改/字幕/推拉/花字，ffmpeg 渲染 | 不适用于代码动画 |
| Remotion | 仅 skill 文档（`~/.agents/skills/remotion-video-toolkit`） | React 程序化视频 | ❌ 本机未发现已安装的 remotion 工程（本次未验证） |
| 本地模型 CLI | `claude`、`codex`、`zcode` 可执行；`kimi`/`gemini` 未装 | 把 prompt 变成 HTML/代码 | 仅验证存在，未在本次调用生成完整片子 |
| 中文字体 | PingFang、Hiragino Sans GB | 中文文案渲染 | ✅ 系统自带 |

`hyperframes doctor` 的缺口（可选依赖，不阻塞渲染）：whisper-cpp 未装、Kokoro TTS 未装、MusicGen BGM 未装；另有 4 个 HyperFrames skills 提示过期（`npx hyperframes skills update` 可更新）。

### 7.2 三个最小的实测（这是"本机能复现"的直接证据）

统一环境：`HYPERFRAMES_BROWSER_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`，命令 `hyperframes render . -f 24 -q draft`。

| Pilot | 内容 | 渲染结果 | 耗时 | 证据 |
|---|---|---|---|---|
| A：Canvas 2D | 640×360，GSAP `paused` timeline 驱动 canvas 逐帧重绘，3 秒 | 72 帧 / 3.000s / 24fps / H.264 / yuv420p | 22.7s | `work/assets/awesome-opus5-5-pilot/canvas-pilot.mp4`、`canvas-frame-1.5s.png`（画面文字精确显示 t=1.500s） |
| B：Three.js WebGL | 640×360，Three.js 0.149（CDN）旋转立方体 + 圆环，GSAP timeline 驱动 `renderer.render` | 72 帧 / 3.000s / 24fps | 19.2s | `threejs-pilot.mp4`、`threejs-frame-2.8s.png` |
| C：rAF 自运行页面 | 同一 canvas，但用 `requestAnimationFrame` + `performance.now()` 播放，无 GSAP timeline | 10 帧 / 1.0s / 10fps；第 0.9s 帧画面显示 t=0.900s | 5.4s | 说明 rAF 页面也能渲，但走**实时捕获**（日志 `forceScreenshot: true`），不是逐帧 seek |

关键结论：

- **HyperFrames 能渲染这类"代码动画"**，Canvas 2D 与 Three.js/WebGL 都通过；逐帧截图模式下时间轴可精确对齐（A 的 1.5s 帧就是 t=1.500）。
- **A/B 是"可 seek 的 composition"**：GSAP timeline 必须 `paused: true`，注册到 `window.__timelines[compositionId]`，容器带 `data-composition-id/width/height/duration`；这是 HyperFrames 的契约。
- **C 是"实时播"**：没有注册 timeline 的页面，HyperFrames 会实时截图，能出片但不保证每一帧落在预期时刻；仓库建议的"录屏"就是这一类。
- 速度参考：640×360 的 3 秒片约 19–23 秒（setup 约 11 秒 + capture 约 10 秒）；1080p 会显著更慢（未实测）。
- 音频未测：本次三个 pilot 都无声；仓库里 39 条带 `audio` 标签（Web Audio / 配乐），HyperFrames 支持音频文件轨，但"代码合成 Web Audio → 音轨"的路径未验证。

### 7.3 对照表：这个仓库的内容 vs 本机路线

| 需求 | 本机最优路线 | 与仓库内容的匹配度 | 缺口/注意事项 |
|---|---|---|---|
| 任意 HTML/Canvas/SVG/Three.js 动画 → MP4 | **HyperFrames** | 高（A/B 已证） | 需把产物改造成 composition（见 7.4）；音频/字体需单独处理 |
| 自运行页面（rAF/自动播放）直接出片 | **focusee-clone** 实时录屏，或 HyperFrames 实时捕获 | 中（C 已证） | 实时捕获帧率/画质受机器负载影响；不适合长片/高分辨率 |
| React/Remotion 程序化视频 | Remotion（skill 有文档，本机未验证） | 中 | 需要 npm 工程；本次未跑通 |
| 模板化动效/口播背景 | motiongit #385712 | 中 | 模板固定、横屏；不是任意 prompt |
| 实拍口播剪辑/字幕/花字 | 剪辑谱 + score_executor.py | 不适用 | 面向实拍素材，不是生成式动画 |
| Prompt 灵感库 | 本仓库（496 条完整 prompt） | 高 | 需自己清洗（207 条非 prompt、issue #11 标出的 5 条高风险） |

一句话：**渲染端不缺，缺的是"prompt → 可渲染代码"的稳定配方和素材筛选**；这恰好是这个仓库能补的，但要按 A/B 层筛。

### 7.4 用本机栈复现这类视频的操作建议

1. **选条目**：从 `data/videos.json` 筛 `prompt_partial == false`；优先 `has_remake == true`（211 条 A 层），其次 285 条 B 层。
2. **给 agent 加渲染约束**（关键，否则只能录屏）：
   - 输出单个 HTML，容器 `data-composition-id="root" data-width="1920" data-height="1080" data-duration="N"`；
   - 动画用 `gsap.timeline({ paused: true })`，注册 `window.__timelines["root"] = tl`；
   - 所有视觉变化由 timeline 的 `onUpdate` 驱动（包括 canvas/Three.js 的 `render()`），不要依赖 rAF 的墙上时间；
   - 需要透明底就导出 WebM/MOV（HyperFrames 支持 alpha）。
3. **中文场景**：文案用 PingFang/思源黑体；16:9 或 9:16 在 composition 里直接设宽高；中文断行/字重需在 prompt 里约束。
4. **渲染**：`hyperframes render . -f 30 -q delivery`；先 `hyperframes lint`/`check` 过一遍；批量时用 `-w` 控制并发（每 worker 一个 Chrome，约 256MB）。
5. **音频**：口播用录音或已有 TTS 流程生成后作为 `<audio>` 轨加入 composition；Web Audio 合成音效暂未验证，先按"外部音轨"处理。
6. **安全**：粘 prompt 前先读一遍，删掉 `t.co` 短链、API key/预算、修改 agent 配置的段落；在沙箱/临时目录跑，别在有凭证的目录。

---

## 八、建议（用不用、怎么用）

**值得用，但要按"素材库"而不是"成品库"来用。**

- ✅ 适合：找动效/科普/3D 的**创意与提示词灵感**；给口播视频做 B-roll/背景；学习"一句话如何描述镜头、材质、节奏"。
- ✅ 优先用：A 层 211 条（完整 prompt + remake）、B 层 285 条（完整 prompt）；C 层 207 条只当线索。
- ⚠️ 不要：把"703 条"当成"703 个可复现 prompt"；不要把 MIT 当成第三方内容的商用授权；不要直接把 prompt 粘进有 shell/凭证的 agent。
- ⚠️ 时效：仓库已 7 周未更新，别指望它跟进新模型/新玩法；需要持续跟进就自己写增量脚本（数据在 `data/videos.json`，结构稳定）。
- 🔧 与本机结合的最短路径：`videos.json` 筛 A/B 层 → 本地 `claude`/`codex` 生成带 GSAP timeline 的 HTML → `hyperframes render` 出片 → 需要口播就进剪辑谱/ffmpeg 拼接。
- 📌 若要商用：逐条确认原作者授权；Skillry 的 remake 与预览图不在 MIT 范围内。

### 8.1 决策记录（2026-12-02）

- 用户在本工单线程回复「接受建议」（前一条「接受联系」为同义误写），采纳本节路线：**把仓库当灵感/素材库用，优先 A 层 211 条与 B 层 285 条**。
- 执行口径：本机渲染先走 **HyperFrames**（已实测 Canvas 2D / Three.js）；**Remotion 仅有 skill 文档、本机未安装未验证**，不能按「本机都有」处理；若要优先 Remotion，需先完成安装与一次端到端验证。
- 安全口径：使用前按第六节清洗 prompt（`t.co` 短链、API key/预算、改 agent 配置），在临时目录/沙箱运行。
- 商用口径：按第五节逐条确认原作者授权；MIT 不覆盖第三方 prompt 与 preview。

---

## 附录 A：核实命令（可复跑）

```bash
# 仓库元数据
gh api repos/yihui-dev/awesome-opus5-5-videos
gh api users/yihui-dev

# 克隆与统计
git clone --depth 50 https://github.com/yihui-dev/awesome-opus5-5-videos.git /tmp/aov
cd /tmp/aov
ls prompts | wc -l                      # 703
python3 -c "import json;d=json.load(open('data/videos.json'));print(len(d))"   # 703
git log --oneline                       # 10 commits
git log -1 --format=%B 92aee2f          # 删除 150 条的理由

# 条目真实性：X status id 解码
python3 - <<'EOF'
import json, datetime
v = json.load(open('data/videos.json'))
for x in v[:3]:
    sid = int(x['post_url'].rsplit('/', 1)[1])
    print(x['slug'], datetime.datetime.utcfromtimestamp(((sid >> 22) + 1288834974657) / 1000))
EOF

# 站点/预览图
curl -o /dev/null -w '%{http_code}\n' https://media.skillry.dev/opus-5-5/ror-fly-880547/original.59f728b077.webp
curl -o /dev/null -w '%{http_code}\n' https://skillry.dev/ai-videos/opus-5-5

# 本机渲染栈
hyperframes doctor
hyperframes browser path
cd /tmp/hf-test && HYPERFRAMES_BROWSER_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  hyperframes render . -f 24 -q draft -o /tmp/hf-test/out.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames,avg_frame_rate -show_entries format=duration /tmp/hf-test/out.mp4
```

## 附录 B：本次统计的关键数字（备查）

```
总条目 703 | remake 418 | 无 remake 285 | 完整 prompt 496 | partial 207
完整 prompt + remake 211 | 作者 616 | 重复 prompt 文本 19 | 含中日文 113 | <80 字符 76
分类：motion 369 / 3d 117 / explainer 116 / interactive 101
分类 remake：motion 229 / 3d 56 / explainer 68 / interactive 65
批次：09-26 204 / 09-28 102 / 09-29 69 / 10-08 33 / 10-12 295
提交：10 次，1 位作者，最后 2026-10-13；删 150 条后 703 条
```

## 附录 C：本次新增的本地证据文件

| 文件 | 说明 |
|---|---|
| `work/assets/awesome-opus5-5-pilot/canvas-pilot.mp4` | Canvas 2D + GSAP timeline，3.000s / 72f / 24fps |
| `work/assets/awesome-opus5-5-pilot/canvas-frame-1.5s.png` | 第 1.5s 帧，画面文字精确显示 t=1.500s |
| `work/assets/awesome-opus5-5-pilot/threejs-pilot.mp4` | Three.js/WebGL 立方体 + 圆环，3.000s / 72f / 24fps |
| `work/assets/awesome-opus5-5-pilot/threejs-frame-2.8s.png` | 第 2.8s 帧 |

---

*本报告为 2026-12-02 的一次性快照；star 数、站点价格、仓库状态均可能变化。X 帖子正文未直接抓取（站点拦截），条目真实性依据 status id 时间戳与 skillry 预览/remake 页面间接核实。*
