# 视频号 ALyVUIZkhw 文案提取（Token路由盒子，48s）

- **来源**：https://weixin.qq.com/sph/ALyVUIZkhw（object_id 15061957067435612646）
- **作者**：Token路由盒子 ｜ **发布**：2026-12-01（create_time 1795525201）｜ **时长**：48s
- **主题**：Inkling 2 Mini 本地跑 26B MoE、RTX 5090 预填充 11,306 tokens/s、Strata v0.2.19、Qwen 3.8 Flash Next 提速 40%
- **管线**：TikHub `wechat_channels/v2/fetch_video_detail`（share_url 直取）→ curl 下载（Referer）→ 本地解密服务（WASM，身份校验）→ ffmpeg 抽音 → SenseVoice-small 本地转写（工单路由指定路线，与上一条同处理）
- **数据状态（如实）**：CDN 下发 720×1280 转码流（2.4MB），与元数据 1080×1920/30.5MB 及 md5 不符；时长 48.3s 完整、音轨完整，对文案提取无影响。互动数：赞 20 / 藏 50 / 转 291 / 评 15。
- **产物**：`~/.local/share/wechat-sph/exports/ALyVUIZkhw/`（pilot.json / ALyVUIZkhw.txt / media/{enc,dec}.mp4 / tikhub_detail.json），管线脚本 `work/extract/pipeline.mjs`

## 文案原文（SenseVoice，未经人工校对）

> 什么inling2mini现在只要4GB显存就能跑RTX5090单卡预填充直接干到每秒11306个token，64路并发，总输出更是超过4000。开源推理引擎stratta更新到0.2.19QN3.8flash next部分配置直接提速四成左右。这波直接把本地大模型的天花板和地板一起掀翻了。第一，incle2mini全面支持5090单路输出最高每秒250个token快得离谱。第二，显存炸到极致。 SQ杠10量化包显存加内存混合运行，4GB显卡也能上车。第三，困也吃到了加速优化，升级后照常加载，不用额外配置环境变量，怎么玩？安装strta在应用或者终端里选好inclelink2mini和对应的量化包直接开跑。本地大模型终于不只是能跑，而是跑的爽。

## 专有名词音译对照（依据视频描述文本核实拼写，非臆测）

| ASR 原文 | 实际拼写（视频描述原文可证） |
|---|---|
| inling2mini / incle2mini / inclelink2mini | Inkling 2 Mini |
| stratta / strta | Strata（开源推理引擎，v0.2.19） |
| QN3.8flash next | Qwen 3.8 Flash Next |
| 困（"困也吃到了加速优化"） | 未确定：按上下文疑为 Qwen 或其他组件名，画面未核，保留存疑 |
| SQ杠10量化 | 未确定：量化包名称，画面未核，保留存疑 |

## 描述原文（作者文案）

😱😱8GB 笔记本也能流畅运行 26B MoE 模型？！
Inkling 2 Mini 仅需 4GB 显存就能运行！
RTX 5090 的预填充速度达到惊人的 11,306 tokens/s！开源推理引擎 Strata 也发布了 v0.2.19，Qwen 3.8 Flash Next 获得 40% 性能提升！这彻底刷新了本地运行大模型的下限和上限！#Inkling2Mini #Strata #本地大模型 #4GB显存跑大模型 #Qwen3.8 #AI前沿#晨羽智云#本地部署
