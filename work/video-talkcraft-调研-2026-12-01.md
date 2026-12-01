# video-talkcraft 调研（口播视频动效技能包 · 以仓库代码/文档为准）

> **调研时间**：2026-12-01 16:33–16:50 CST
> **上游版本**：`Vincentwei1021/video-talkcraft` @ main `c3e8c33`（2026-11-29 提交，本机 tarball 全量读取）
> **方法**：gh api 取元数据 + 全量下载仓库读代码/文档（SKILL.md 497 行、README、cinematography.md、review-protocol.md、配方卡索引与样卡、time戳/验收脚本、workbench README）。**未做 Remotion 实渲染**（渲染需 npm 栈 + Chrome Headless 下载，本票为调研票，下文如实标注证据等级）。
> **证据等级**：A=本机克隆的代码/文件直接核实；B=仓库文档/作者自述（未复现）；C=issue/第三方。

## 一句话结论

**它是真的、且是同作者 video-shotcraft（2026-11-23 已调研）的口播姊妹篇，工程完成度比 shotcraft 更进一步**：口播稿 + 成品配音 → 本机 CPU 字级对齐（实测中位 20–40ms）→ SHOTBOOK 分镜 → Remotion 渲染动效解说成片，108 张配方卡、七层相机、机器闸+独立审片三重验收、剪映式可改可单镜重渲的工作台全部有对应代码。**两点必须记住**：① 许可证是 **PolyForm Noncommercial——商用要找作者授权**（仓库里已有两条商用授权请求 issue）；② 它不是"一键出片 App"，自动化主体是外部 coding agent，成本大头在 agent 工时与反复渲染（作者自己在 issue #24 承认成本纪律"是散文不是机器闸"）。

## 1. 项目基本面（A，gh api + 本机文件）

| 项 | 值 |
|---|---|
| Stars / Forks | **2631 / 264**（2026-12-01 实测） |
| 创建 → 最近提交 | 2026-08-22 → **2026-11-29**（3 个多月，日更活跃，9 月以来 ≥100 commits） |
| 贡献者 | 5 人（主作者 Vincentwei1021） |
| 主语言 | HTML（画廊/demo 为主），核心管线 Python + TS/Remotion |
| License | **PolyForm Noncommercial 1.0.0 + 自加前言**（详见 §3） |
| 依赖锚点 | Remotion 4.0.519（runtime/package.json 统一钉版，工程软链共享 node_modules）；Node 18+；对齐需 Python + sherpa-onnx（FireRedASR2-CTC int8 模型 767MB 手动下载，或 faster-whisper 460MB 自动） |
| 发布物 | 无版本 release/tag（仅 `gallery-media` 媒体分支——**画廊 mp4 不在主库**，本地用 `verify-demo.mjs` 出帧替代） |
| Open issues | 6 条，含两条**商用授权请求**（#54、#46）、一条 Windows 兼容（#45 motion_check）、一条渲染成本纪律（#24）、workbench 软链（#57） |

定性：它是一个 **Agent Skill**（根目录 SKILL.md 带 frontmatter），不是独立 App、不内嵌任何 LLM 调用——分镜、选卡、写代码、跑验收全部由外部 coding agent（Claude Code / Codex 等）执行；唯一外部 API 是**可选**的 Fish Audio 配音合成（`.env` 配 key，默认 `s2.1-pro-free`），默认路线"成品配音 + 本机对齐"完全离线。

## 2. 五项声称能力逐条核验

| 触发消息的说法 | 仓库实际 | 判定 |
|---|---|---|
| **① 字级配音同步，本地对齐时间戳，节拍锚在确切的字上** | `scripts/timestamps_cpu.py`（A）：ASR 出带时间词表 → 与口播稿做**字符级 difflib 对齐**（繁简归一+数字转中文+无声调拼音做匹配键），输出与 GPU ForcedAligner 同 schema 的逐字时间戳；`make_timing.py` 展开到逐字；节拍落 `remotion/beats.json`，`beat_lint.py` 机检节拍表 vs 时间戳一致性（A）。文档给了四配置实测表（B，n=472）：FireRed 中位 40ms / p95 100ms / **最大 200ms（6 帧）** / 零误报。长音频按静音切 ≤75s 段（210s 起整段会崩，已工程化规避） | **成立，工程化程度高**；"每个节拍锚在确切的字上"成立，但尾部 200ms 意味着极快语速下动效可能挂错字 ±6 帧 |
| **② 108 张动效配方卡，带意图/参数/可复用源码** | `references/cards/` **108 个 md**（A），`cards-index.json` 108 条（含意图/能量/P0-P2 优先级/语义标签/输入类型/props）；`template/cards/` 108 个自包含 tsx；`demos/` 109 目录 = 108 demo + `_lib` 共享库。7 类分布：素材呈现 27 / 字幕花字 22 / 数据信息图 14 / 强调标注 14 / 转场结构 13 / 人物互动 10 / 运镜 8。其中 **19 张从 video-shotcraft 移植**（89→108，带母本溯源）。样卡（line-chart-story-draw）质量高：意图讲"命门"、参数表带"调节手感"、已知坑成节（A） | **成立**。注意 GitHub 仓库**简介写 109 张**（stale，一切以库内 108 为准） |
| **③ 七层反 PPT 相机系统** | `references/cinematography.md`（A）：L1 相机（唯一要求的运动=极缓推拉）…L7 遮罩七层词汇表 + 层预算（英雄 4–6 层/过渡 2–3 层，明确"处处在动"已被否决）；全局代码实装于 `template/motion-systems/`（camera.tsx/life.tsx/env.tsx/transitions.tsx/longtake.tsx 全在，A）；**六式运动承接转场**每式一卡（推穿/过曝翻页/甩镜/黑震切/后拉冷却/粒子溶接），硬规则"禁止裸切、黑震切全片限一次"；另有长镜头世界画布范式作转场替代 | **成立**，且是"做减法"的方法论（删掉了 shotcraft 时代的 idle 呼吸层），有明确反 PPT 病根自检 |
| **④ 三重验收：机器抓静止帧+抖动，配独立审片** | 关卡 1 机器闸（A，5 个脚本全在）：`freeze_probe.py`（渲染前静止探针，每镜 3 时点双帧判，与 freezedetect 一致率 98%）、`motion_check.py`（并发光栅抖动专项闸）、`sfx_check.py --mix`（音效可听度）、`beat_gap_check.py`、`qa_extract.py`（锚点连拍三帧抓时域缺陷）；关卡 2 **独立审片协议**（A，review-protocol.md 121 行）：强制独立 subagent（禁止 fork 自评/自证闭环）、评审五件套（拼图+原版卡对比帧+词落点表+音效报告+语义覆盖表）、缺陷 P0/P1/P2 分级、REVIEW.md 增量落盘纪律（10 分钟无增量即终止重派）、>8 镜分片评审；关卡 3 规则合规（beat_lint/版式轮换/语义覆盖）。修完 P0+P1 才交付 | **成立且远超"机器抓帧"的字面**——独立审片协议是整套 skill 里最有复用价值的部分（见 §5） |
| **⑤ 剪映式工作台，成片后可改，单镜修改无需整条重渲** | `workbench/`（A，独立 Vite 工程 3.4MB）：多轨时间线（拖拽/裁剪/变速 0.25–4×/分割/吸附）+ 素材库四 tab（素材/108 卡动效库/33 音效/6 幕底）+ schema 属性面板（**108 卡 100% 参数化**，动效命门 FIXED 不暴露）+ 成片拆解（镜头/字幕句/音效/转场逐条成 clip）；改动写回工程 `remotion/overrides.json`，**成片渲染读同一份**（参数不漂移）；`render_shots.mjs --only s2,s4 / --changed sNN` **只重渲改动段±邻段再拼装**（A，SKILL.md ⑥⑦ 明文）；另支持右键导出透明通道（ProRes 4444/VP9 alpha）给剪映/PR/AE 当叠加层 | **成立**。"无需整条重渲"= 段级缓存拼装，机制与本项目剪辑谱的"谱驱动重渲"同思路 |

## 3. 许可证与商用（A，LICENSE 全文已读）

- 正文 = **PolyForm Noncommercial 1.0.0**；作者自加前言：**"noncommercial use is free; any commercial use of the toolkit requires prior authorization from the author"**，并明确 **"Videos produced with this toolkit belong to their creators"**（成品版权归创作者，不归作者）。
- 即：**做视频不付费、视频归你；但把这套工具本身用于商业目的（含受雇制作/商业交付）需要作者授权**——仓库 open issues 里已有 YouTube 频道主的商用授权请求（#46）与商用授权申请（#54），可参考其路径。
- 这与姊妹项目 video-shotcraft（Apache-2.0）**不同**，与 motiongit 模板（个人包带账号 Key 需私密）、adu-motion（MIT）也不同——**商用场景先拿授权或换路线**。
- 附加成本提醒（B）：Remotion 本身公司使用可能需付费许可（shotcraft 调研已核实过同一提醒）；渲染需本机 Node + Chrome Headless Shell（首跑下载 ~95MB）。

## 4. 工作流（SKILL.md 实读，A）

口播稿（数字写汉字、钩子第一句）→ ⓪定画幅（**横 1920×1080 默认，竖 1080×1920 支持**）+ 视觉语言派生（读稿定领域→风格档 token，卡是中性 UI 进片必须蒙皮）→ ②配音输入：已有录音走本机 CPU 对齐（767MB 模型一次下载），或 Fish Audio 合成 → ②-1 语义标注（逐句 sem/weight/entities，26 词封闭词表）→ ③素材（实拍/图/截图/B-roll，VFR·重复帧·fps 一致性预检，**FAIL 不进下一阶段**）→ ④SHOTBOOK 层矩阵分镜（必产出、实现前评审，含素材对账+版式轮换机检）→ ⑤Remotion 实现（首镜先做先确认；工作台全程实时看板）→ ⑥⑦渲染+三重验收（渲染前静态预检→机器闸全过→1 轮独立审片修完 P0/P1→交付，响度归一）→ 迭代纪律（静帧优先、改哪段渲哪段、复审攒批）。

## 5. 对照本机已有路线（本票核心问题）

### 5.1 场景定位：不冲突，是第三条路线的候选

| | 剪辑谱路线（AGENTS 二十四节主路线） | motiongit 模板（十六节默认） | **video-talkcraft** |
|---|---|---|---|
| 输入 | 已拍真人素材 | `user.json`+配音（固定模板） | 口播稿+配音（无素材或少量素材） |
| 产出 | 真人成片（删口误/字幕/花字/推拉） | 模板风格文字动效片 | **从零代码绘制的动效解说片** |
| 技术 | ffmpeg + 谱 | 模板包 + make_video.sh | Remotion + 108 卡 + agent |
| 同步机制 | whisper 词级→SRT 烧录（本机 subtitle_v2.sh） | reading hold 凑时长（**无字级对齐**） | **字级锚定每个动效节拍**（本机 CPU） |
| 竖屏 | 可 | 免费公开包仅横屏（竖屏包已下未接入） | 横竖都行（画幅开工定） |
| 文案容量 | 无限制（真人说话） | 硬容量（keyword≤8 等） | 无硬容量（代码自由，受排版预算约束） |
| License | 自研无约束 | 个人包需私密 | **非商用免费，商用要授权** |
| 已验证程度 | 双向验证（PSNR=inf 重渲/正向产谱 97% 踩点） | 实测成片 | 本票未渲染（B 级）；shotcraft 同族实渲过一帧为真 |

按二十四节"按场景分流"口径：**真人素材→剪辑谱；模板化文字动效→motiongit；重语义、数据/图表/推演型、无素材的解说片（财经拆解/科普复盘）→ video-talkcraft 是本机三条路线里唯一字级对齐+可参数化的候选**。它与 Remotion skill（remotion-video-toolkit）同栈，相当于"别人把 Remotion 路线打磨成了带配方库和验收闸的成品 skill"。

### 5.2 架构同构性：与剪辑谱是同一设计哲学的两支

两边独立收敛到了同一个模式——**声明式决策层 + 通用执行器 + 机器验收**：

| 概念 | 剪辑谱（本机） | video-talkcraft |
|---|---|---|
| 决策声明 | `score.json`（beats/keep/edits/effects+理由+expected_out） | `SHOTBOOK`（层矩阵+意图+节拍表）+ `beats.json`（词锚节拍，机器可验） |
| 通用执行器 | `score_executor.py`（stdlib+ffmpeg） | Remotion 工程 + `render_shots.mjs`（段级渲染拼装） |
| 渲染后自检 | 时长对账/重映射自检/真值 PSNR 比对 | 冻结探针/抖动闸/音效闸/抽帧连拍 |
| 改动重渲 | 谱驱动重渲（PSNR=inf 对账） | overrides.json + `--only/--changed` 段级重渲 |
| 创意决策边界 | 钩子/花字/推拉位需人拍板（诚实声明在谱边界节） | 分镜/选卡由 agent 做，但**强制独立审片兜底** |

差异：剪辑谱的执行器是"对已有像素做减法"（ffmpeg 滤镜），talkcraft 是"无中生有"（React 逐帧画）；因此 talkcraft 多出一整层本机没有的东西——**视觉语言系统**（风格档派生/蒙皮契约/排版预算/版式轮换），这层恰是我们做 motiongit 模板接入时手工处理的部分。

### 5.3 可直接借鉴的机制（低成本、可迁移）

1. **独立审片协议**（review-protocol.md）→ 剪辑谱 QC 目前是"真值比对+抽帧"，没有"独立上下文评审"这一层；其 P0/P1/P2 分级、评审五件套、REVIEW.md 增量落盘+10 分钟无增量判死、>8 镜分片，都是可直接抄给任何出片管线的组织纪律。
2. **词落点核对表**：beats.json 锚字定妆帧逐个核"词说出口时画面是否在响应"——比我们字幕"97% 踩点"的口径更细，可用于口播花字/推拉落点的验收。
3. **渲染前静止探针**（freeze_probe 用静帧近似 freezedetect，一致率 98%）：比"渲完母版才发现静止段"便宜一个量级，可挂在剪辑谱执行器的 acceptance 预检里。
4. **数字写汉字再对齐**、繁简/拼音归一匹配键：直接适用于 subtitle_v2.sh 的对齐鲁棒性。

### 5.4 风险与缺口（诚实清单）

- **商用授权是硬门槛**（§3）；个人/内部非商用无碍。
- **成本**：无内嵌 LLM，SHOTBOOK+选卡+实现+审片全烧 agent token；issue #24 作者自认"成本纪律是散文而非机器闸，无计量无预算帽"——批量出片前要自设渲染预算。
- **对齐尾部**：200ms 最大偏差（6 帧）对快语速动效锚定是真实风险；英文/品牌词多的稿子要靠 `match<0.90` 人工听检兜底（管线已内置标记）。
- **Windows**：motion_check 有未关的 Windows 兼容 issue（#45）——12G PC 上跑验收闸前先看该 issue。
- **未实测项**：本票未跑 Remotion 冒烟渲染与对齐脚本实跑（证据等级见各节标注）；同作者 shotcraft 此前实渲通过过一帧，栈可行性有旁证。

## 6. 结论与建议

1. **项目为真、质量高、仍在日更**；声称的五大能力全部有代码对应，无"视频说大了"级别的包装（唯一小出入是 GitHub 简介的 109 vs 实际 108）。
2. **建议定位**：作为「无素材语义解说片」场景的候选路线收进二十四节分流表（真人→剪辑谱 / 模板化→motiongit / 语义动效→talkcraft 或裸 Remotion skill），**不替代**任何既有路线；商用交付前先解决 PolyForm 授权。
3. **建议动作（低成本优先）**：a) 把独立审片协议摘译成我们剪辑谱 QC 的一节；b) 若后续真要接，先跑 `runtime/check-runtime.sh` 冒烟 + 一支 5 镜小样实测 agent 成本与渲染时长，再决定是否进默认路线。
