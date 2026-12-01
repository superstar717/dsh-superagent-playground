# 视频号拆解：显存壁垒正式死了？125B 跑 RTX 4090（科技速递Daily）

- **来源**：https://weixin.qq.com/sph/ALAd5TpXi2 （视频号「科技速递Daily」）
- **发布时间**：2026-08-27 14:04 ｜ **时长**：7.97s ｜ **规格**：720×1280 竖屏 30fps ｜ **音轨**：BGM（无口播，SenseVoice ASR 0 汉字，mean -14.2dB 纯音乐）
- **作者 description 原文**：当MoE架构遇上智能卸载，昂贵的显存不再是绝对门槛。普通人用普通配置就能拥有曾经只有大厂才能负担的推理能力，这才是真正的技术平权。#本地大模型 #Qwen3.8 #RTX4090 #显存优化 #AI平权
- **提取方法**：TikHub 详情+下载+解密（`~/.local/wechat-sph/bin/sph_transcript_pipeline.py`）→ 无口播确认 → 6fps 逐帧拼条 + 定向全分辨率补帧（`ffmpeg tile/crop`，E139/E182 章法）逐区读图
- **提取日期**：2026-12-01（时效性信息以此为准）
- **诚实边界**：TikHub 下载件 288KB（元数据标称 2.3MB，疑经转码压缩；全时长可解码、画面文字清晰可读，不影响拆解）。视频与「本机 125B 实测」的对照为两条独立数据源，未复现视频环境。

## 一句话总结

7 秒纯文字卡点视频（无口播）：用「双截图实况 + 三个红箭头标注」演示 Qwen3.8 Flash Next 125B（Q4_K_XL）在 RTX 4090 24G 上以 llama.cpp 混合卸载跑出 prefill 350 t/s / decode 21–22 t/s，文案宣称「显存壁垒正式死了」——是一条把基准截图当素材、靠打字动画造「实时感」的技术快讯卡。

## 一、文案全文（以画面烧录文字为准，逐字抄录）

**标题（两行，红/黄撞色）**

> 显存壁垒正式死了
> 24G显卡跑出数据中心级？

**白色字幕条（截图上方横贯画面）**

> Qwen 3.8 Flash Next Q4_K_XL – RTX 4090 (24 GB VRAM) – 22 tokens/sec!!
> 350 tokens/sec prefill – llama.cpp

**正文段落（画面下部，7 行白字，全片常驻）**

> 一张RTX 4090，居然跑起125B的
> Qwen3.8 Flash Next MoE模型，
> 上下文直接拉到25万token！
> 预填充364 t/s，解码稳定21 t/s，
> 靠系统内存混合卸载专家层，几乎不掉速。
> 这意味着消费级硬件已经能扛起数据中心级模型，
> 本地AI真正迎来全民时代。

**UI 内出现的技术信息（截图区，非排版文案）**

- KoboldCpp 页脚模型行：`Qwen3.8 Flash Next 125 Q4_K_XL (-00001-of-00004) · 4k 655 tokens · ~2?.83 t/s`（末位数字被 Decode 红箭头遮挡，量级 21–23 t/s）
- 用户输入框（标签页标题）：`summarize this in 500 words`
- AI 输出（打字机逐字生成）：`Definition. A large language model (LLM) is an AI model—typically a neural network—trained on vast amounts of text for natural language processing…` → `…pre-trained transformers (GPTs) are pre-trained to predict the next token and then fine-tuned to follow instructions…benchmarks try to measure reasoning, factual accuracy, alignment, and safety.` → `History. Before 2017, some language models were "large" for their time: IBM's`（**句子在此截断，未写完**）

## 二、逐帧拆解（6fps 拼条 + 全分辨率补帧核验）

**画面分区（0.00s 起全片固定的静态底图）**

| 区域 | 位置(720×1280) | 内容 |
|---|---|---|
| 标题区 | y≈180–310 | 红字「显存壁垒正式死了」+ 黄字「24G显卡跑出数据中心级？」，黑体粗描边 |
| 字幕条 | y≈330–400 | 白底黑字两行技术口径（上文引用） |
| 左截图 | x≈0–365, y≈415–590 | llama.cpp/llama-swap bench 日志滚动（`slot print_timing… n_gen=404→697, tg=21.06–21.23`；`progress 0.79→2.33, 358.67 tokens per second`） |
| 右截图 | x≈370–720, y≈415–825 | KoboldCpp/KoboldAI WebUI 演示：提交「summarize this in 500 words」→ AI 摘要打字机生成 |
| GPU 监视 | x≈0–365, y≈600–830 | nvtop（`RTX 4090 · GPU 100% · MEM 18251MiB · 36°C · 109–224/450W`）+ btop 式面板（`GPU MEM 22.5/24GB · HOST MEM 13109MiB`）+ nvidia-smi 行（`Compute 21-31% · 18250MiB · HOST_MEM 111997MiB · ../build/bin/ll…`） |
| 正文区 | y≈875–1060 | 7 行白字文案（上文引用） |
| 背景 | 全屏 | 深蓝科技风：顶部地球网格、底部城市夜景光轨（素材底图） |

**动态元素时间轴（帧位 = 6fps 序号 ÷6 秒；全分辨率单帧复核）**

| 时间 | 事件 |
|---|---|
| 0.00s | 画面全要素已在位（无转场/淡入），三处标注开始打字：`P│`（右上）、`D│`（右下）、`V│`（GPU 图表内） |
| 0.17–0.50s | 三条标注带光标打完并定格：`Prefill →`（红箭头指向「summarize this in 500 words」提交按钮=预填充阶段）、`Decode ←`（红箭头指向页脚速度行=解码阶段）、`VRAM ↑`（红箭头指向显存曲线=占用） |
| 0–7.97s 全程 | ①右侧 AI 摘要打字机逐字生成（Definition→GPT 段→History 段）；②左侧 bench 日志逐行滚动、token 计数 26908→29471+；③GPU 面板数字跳动（PCIe 流量计数 51.66M→304.0M、功耗 109→224W、显存曲线阶梯） |
| ≈4.6–5.2s | **「Prefill」标注被逐字符退格删除**（4.9s 帧实锤 `Pre│` 半透明箭头），红箭头同步淡出；`Decode ←` 与 `VRAM ↑` 保留到片尾 |
| 7.97s 片尾 | 摘要停在 `…for their time: IBM's` 半句处结束 |

## 三、画面证据 vs 文案口径一致性核对

| 文案口径 | 画面证据 | 一致性 |
|---|---|---|
| 「22 tokens/sec !!」/「解码稳定21 t/s」 | bench `tg = 21.06–21.23`；Kobold 页脚 ~2?.83 t/s | ✅ 一致 |
| 「预填充364 t/s」/「350 tokens/sec prefill」 | bench `progress 0.79→2.33, 358.67 tokens per second`；文案两个数字 364/350 是同指标的取整口径 | ✅ 一致（350≈364≈358 取整差异） |
| 「24G 显卡」/显存占用 | nvtop `MEM 18251MiB`、面板 `22.5/24 GB` | ✅ 画面自证约 18.3–22.5/24 GB |
| 「靠系统内存混合卸载专家层」 | nvidia-smi `HOST_MEM 111997MiB`（≈112GB 主机内存驻留）；PCIe 计数 51.66M→304M 的大流量搬运 | ✅ 画面自证 |
| 「模型 125B Q4_K_XL」 | 页脚 `Qwen3.8 Flash Next 125 Q4_K_XL (-00001-of-00004)`（4 分片） | ✅ 一致 |
| 「上下文直接拉到25万token」 | 演示页脚 `4k 655 tokens`（演示会话上下文约 4k 量级） | ⚠️ **仅文案宣称，画面未演示长上下文场景** |
| 「几乎不掉速」 | 演示仅单轮 500 词摘要、tg 波动 21.06–21.23（±1%） | ⚠️ 单轮短任务无法证明「不掉速」，属营销表述 |

## 四、与本机实测对照（独立数据源，未复现视频环境）

本仓库 2026-11-23 已实测同一模型家族（`work/125B实测-2026-11-23.md`）：**Qwen3.8-Flash-Next Q2_0（66.4GB）在 RTX 3060 12G + 64G 内存的 PC 上 decode 49.3–59.3 tok/s、prefill 最高 593 t/s、显存峰值 11.28 GiB**（PolyStrata 引擎 + MTP 投机解码，接受率 66–75%）。

- 视频的 4090 + Q4_K_XL（llama.cpp，无 MTP）decode 21–22 t/s，**慢于**我们 12G 机的 Q2_0 实测 49–59 t/s——量化精度更高但引擎无投机解码；两条数据互相印证「MoE + 内存卸载让消费级显卡跑得动 125B」这一主线，也说明**引擎/量化选择对速度的影响大于显卡档次**（此为跨配置对比，非同条件 A/B，仅作量级参考）。
- 视频宣称「25 万 token 上下文」我们未实测过（本机跑的是 32K 配置），真伪存疑待验。

## 五、制作手法拆解（可复刻要点）

1. **形态**：7 秒「静态底图 + 截图实况 + 打字动画 + BGM」的快讯卡，零口播零配音，信息密度全靠排版分区（标题/字幕条/双截图/正文段四层）。
2. **实时感伪造**：bench 日志滚动 + 打字机摘要 + 监控数字跳动，三个「动」元素让静态截图变成「正在跑」的演示——实际是一条 7.97s 循环素材。
3. **三箭头标注法**：`Prefill→`（提交处）、`Decode←`（速度行）、`VRAM↑`（显存曲线）精确对应文案三个卖点（350 t/s、21 t/s、24G 装下），观众视线被箭头引导完成「证据阅读」。开场 0.5s 内全部打入，符合短视频前 3 秒定去留。
4. **细节**：≈4.6s 主动退格删掉 `Prefill` 标注（给摘要正文让视线）；片尾句子停在半句（`IBM's`），若循环播放则与开头打字动作无缝衔接——**循环钩子设计（推测，画面无法证实作者意图）**。
5. **可复刻清单**：跑真基准 → 截录屏 → 底图排版四分区 → AE/剪映做 3 处打字标注 + 打字机文字 → BGM 卡点 → 结尾半句截断促循环。
