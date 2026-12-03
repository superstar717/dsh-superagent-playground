# VidFace 5.0 调研：是闭源整合包，不是新模型

> 日期：2026-12-03（Asia/Shanghai）
> 背景：用户分享了一条 VidFace 5.0 宣传片，要求调研这个「模型」；原消息标题含「面部锁定、表情同步、10 倍提速、8G 显存流畅跑」。
> 主要来源视频：B站 `BV1wzkzzMEVB`（3:26，2026-12-03 12:33 发布，UP「西瓜AI达人」）
> 同款 5.0 宣传片：B站 `BV17sWT6kEN3`（2026-11-11 发布，UP「facefusion最新」，6890 播放）
> 说明：用户消息的标题与 B 站 5.0 宣传片的核心措辞一致（面部锁定/表情同步/10 倍提速/8G），按同款内容核对；不排除用户看到的是视频号转载版。

## 0. 一句话结论

**VidFace 5.0 不是一个公开发布的开源换脸模型，而是一个闭源、网盘分发的 ComfyUI 整合包**：未发现官方仓库、公开权重或 license；它做的是**已有视频的换头/换脸（后期编辑）**，不是 H3 那种**音频驱动生成数字人**。宣传里的「8G 显存」是低分辨率/短片段的**最低门槛**，不是「8G 流畅跑 2K」；「10 倍提速」没有任何测试条件，无法复核。

## 1. 它到底是什么（实锤）

### 1.1 分发形态

- 视频简介只给百度网盘：`https://pan.baidu.com/s/1XC8bM-P539pTJIBBmgaWDw?pwd=x56v`，标题写「最强视频一键换头换脸 VidFace.Studio 整合包 V5.0」。
- 2.6 / 2.8 / 5.0 三个版本的宣传片用同一套模板；2.6 与 5.0 共用同一链接/提取码（`1XC8bM...` / `x56v`），2.8 用另一链接（`1leDrtrh...` / `89xm`）。发布账号包括「facefusion最新」「资深鱿鱼」「可爱大用户」「AI未来2026」「账号已注销」「西瓜AI达人」等，属于典型的多账号推广/分销，而不是官方发布渠道。
- 视频内可见的界面是 **ComfyUI 新前端**：左侧工作流列表包含
  - `VidFace一键换头5.0.json`
  - `VidFace一键换头5.0（低显存）.json`
  - `VidFace一键换脸5.0.json`
  - `VidFace一键换脸5.0（低显存）.json`
- 节点区可见 `Load Video (Upload)`、`frame_load_cap`、`skip_first_frames`、`select_every_nth` 等 **VideoHelperSuite（VHS）视频加载参数**（另有 `meta_batch`、`vae` 节点）；口播也明确说「解压后直接运行，一键启动」「从左侧菜单打开工作流」。
- 结论：这是 **Windows + NVIDIA + ComfyUI 的「模型 + 工作流 + 启动器」打包**，不是独立训练的新模型；Mac 不能直接用。

### 1.2 视频里的能力演示

演示覆盖：多镜头切换、侧脸/低头/抬头、产品遮挡、动漫人像（紫发精灵耳）、影视二创、热舞。效果上确实能做到：

- 换头：改发色、发长、耳型、肤色，身体/服装/背景/遮挡物保持；
- 换脸：保留目标发型，只换五官；
- 多镜头下身份基本稳定，表情跟随。

但这些都是**精选短片段 + 剪辑后的成片**，没有原始素材、失败案例、长视频压力测试；不能据此推断任意素材都稳定。

## 2. 仓库 / 权重：未发现官方公开版本

检索时间：2026-12-03。检索式与结果：

| 检索 | 结果 |
|---|---|
| `gh search repos "VidFace"` | 9 个同名仓库；最高星是 `yuangan/VidFace`（13★，MIT，2021 年论文），做的是**低分辨率人脸幻构/超分**，不是换脸 |
| `gh search repos "VidFace.Studio"` | 仅 `alokksinghgnd-max/VidFace_Studio`，内容只有一个 `index.html`，无关 |
| `gh search repos "VidFace studio"` | 无官方仓库；无 VidFace.Studio 组织 |
| B站搜索「VidFace」 | 2.6/2.8/5.0 全是营销片，下载只给网盘，无 GitHub/HF/官网 |
| `vidface.studio` / `vidface.ai` | 域名无响应（无官网） |
| HF / ModelScope 搜索「VidFace」 | 未发现 VidFace 权重（HF 直连被限流，按「未发现」而非「没有」） |
| 百度网盘分享页 | 需提取码/登录，拿不到文件列表；页面无文件清单、无校验和、无 license |

**因此「查仓库/权重」的答案是：未发现 VidFace 本身可审计的公开仓库或权重；公开的只是营销视频和网盘包。** 同名 GitHub 项目 `yuangan/VidFace` 是 2021 年 arXiv 2105.14954 的官方实现（视频人脸幻构，输入多张低分辨率快照、输出高分辨率人脸），与本次换脸产品不是一回事；`VividFace`（NeurIPS 2025，视频换脸）和 `VFace`（WACV 2026）也是不同项目，不要混淆。

## 3. 技术底座：高度疑似开源 BFS Head V5 + Qwen-Image-Edit 2511

这是本次调研最有价值的发现，但先标证据等级：**高置信推断，不是 100% 证实**。

### 3.1 证据链

1. **版本号与时间线吻合**：第三方 BFS v5 整合包文章在 2026-11-08 更新（jian27），对应 `bfs_head_v5_2511_original.safetensors`（Qwen-Image-Edit 2511 的 V5 换头 LoRA）；B站可见的 VidFace 5.0 首个宣传片在 2026-11-11 上线，同样叫「V5」。
2. **双工作流吻合**：BFS 同时提供 Head（换头）与 Face（换脸）两族 LoRA；VidFace 也正好是「换头 5.0 / 换脸 5.0」两套工作流，且各带低显存版。
3. **行为描述吻合**：BFS Head V5 的官方 prompt 是：
   > `head_swap: start with Picture 1 as the base image, keeping its lighting, environment, and background. remove the head from Picture 1 completely and replace it with the head from Picture 2, strictly preserving the hair, eye color, and nose structure of Picture 2. copy the eye direction, head rotation, and micro-expressions from Picture 1.`
   
   翻成中文就是：保留目标图的灯光/环境/背景，把头整个换掉；**严格保留参考图的头发、眼睛颜色、鼻型**；**复制目标图的视线、头部旋转、微表情**。这正好对应 VidFace 宣传的「面部锁定」「表情同步」「换头能改发色/耳型」。
4. **8G 口径吻合**：BFS 社区（jian27 的 `Image21-bfs_head` v5.0 整合包、KodeIsFun 的 T4 配方）都主打「最低 8G 英伟达」「1024×576 约 33 秒/张（16G）」「4070 Ti Super 最快 11 秒/张」；VidFace 也主打 8G。
5. **许可组合吻合**：BFS V5 对应 Qwen-Image-Edit 2511（Apache-2.0），BFS LoRA 本身 MIT；这套「Apache-2.0 基座 + MIT LoRA」是社区里少数可商用的换头组合，正好是「整合包」最可能选的底座。

### 3.2 如果推断成立，意味着什么

VidFace 的「模型能力」并不是它自己训练的：核心是 **MIT 许可的 BFS LoRA + Qwen 基座**，VidFace 的增量主要是：

- ComfyUI 工作流编排（换头/换脸、低显存分支）；
- 视频逐帧/批处理（VHS 加载、`meta_batch`、抽帧/时长控制）；
- 启动器、UI、打包和网盘分发。

也就是说：**「一键换头换脸」的效果来自开源权重，闭源包卖的是整合与易用性。** 如果能接受自己搭工作流，完全可以不装这个包。

### 3.3 不能证实的地方

VidFace 的视频、简介、网盘页都没有署名 BFS/Qwen，也没有给模型清单；以上是「同代版本 + 同双工作流 + 同 prompt 行为 + 同 8G 口径」的推断。要 100% 确认，需要拿到包内的 `models/loras` 文件名或工作流 JSON（本轮没有安装闭源包）。

### 3.4 那 BFS + Qwen 2511 能直接做视频吗？

**不能「直接」——它是图像换头工作流，不是视频模型。** BFS 官方仓库只有 10 个图像工作流（`Head Swap 2511 - V5 Simple Workflow.json` 等），没有视频工作流；Qwen-Image-Edit 2511 也是图像编辑模型。要做视频，必须自己加一条管线：

1. **拆帧**：ComfyUI 的 VHS `Load Video (Upload)` 读视频，按 `select_every_nth` 抽帧或逐帧；
2. **逐帧/批处理换头**：每帧走 BFS Head V5 + Qwen-Image-Edit 2511；
3. **时序稳定**：固定参考图/种子、人脸跟踪或遮罩、批处理；必要时加去闪烁/插帧，否则容易闪、身份漂移；
4. **重新封装**：VHS `Video Combine` 或 ffmpeg 合回音轨/字幕。

VidFace 5.0 很可能就是这条管线的整合包。社区里 `mothercats777/BFS-Best-Face-Swap-Video` 只是一个 440 字节的 stub（调用一个不存在的 HF 端点），不是可用实现；`manat0912/BHS-Ultimate-HeadSwap-FaceSwap` 的「视频换脸」用的是 VisoMaster，BFS 只负责图像换头。BFS 另有一组 **experimental LTX-2 视频 LoRA**（`bfs_head_swap_v1_ltx2_*`），但标注 experimental，且不是 Qwen 2511 路线。

所以：**技术上可以做出视频换头/换脸，但要工程化，不是「模型原生支持」；不想自己搭就用 VidFace 这类整合包，或先做 5 秒测试片验证闪烁/相似度再决定。**

## 4. 「8G / 10 倍 / 2K」说法核验

### 4.1 8G 显存：半真半假

**真的部分：**

- 包内确实有「低显存」工作流；
- 默认参数是「最长边 640、时长 5.0 秒」（视频 00:37 画面），不是 2K；
- 同类开源 BFS 在 16G T4 上可用 GGUF Q4 跑 1024² 换头，8G 级显卡用更低分辨率/分块/offload 也能「跑起来」。

**虚的部分：**

- 视频没有标注测试显卡、分辨率、帧率、单段耗时；「8G 流畅」没有证据；
- 默认就是 640/5s，和「2K 直出」不在同一档；
- 同类开源 BFS 的实测（KodeIsFun，2026-09-30，免费 T4 **16G**，GGUF Q4_K_M）：

| 任务 | 分辨率 | 单张耗时 | 备注 |
|---|---|---|---|
| 换头 | 1024² | **96.1 秒/张**（10.54 s/step） | ArcFace 相似度 0.632 |
| 换身 | 768² | 270.3 秒/张 | 小脸场景 |
| 换头 | 1408² | 477.6 秒/张 | 身份迁移反而失败 |

  5 秒 30fps = 150 帧；假设逐帧处理，按 96 秒/帧粗算约 **4 小时/5 秒片段**（若抽帧到 10fps 约 80 分钟；未计批处理；8G 只会更慢）。即使换 6/8 步 turbo + 抽帧，仍是分钟到十几分钟级，不是「实时流畅」。
- 结论：**8G 是「低分辨率、短片段能跑」的门槛，不是「8G 流畅跑 2K 视频」的承诺。** 把「能跑」说成「流畅」是营销放大。

### 4.2 10 倍提速：无法复核

- 只有口播「速度提升 10 倍」，没有基线（相对 4.0？相对传统逐帧？）、没有分辨率/步数/显卡/帧数，视频也没有计时器或前后对照。
- 从技术路线看，「10 倍」更可能来自 **少步数蒸馏（Lightning/turbo 6–8 步）+ GGUF 量化 + 批处理**：同类开源方案相对 int8 20 步大致能到数倍（2.3× 量化 × 约 3× 少步数 ≈ 7×），所以「10 倍」可能是相对自家旧版的特定环节，**不是绝对速度**。
- 结论：**不可复核的营销口径**，不能当作「比同类快 10 倍」。

### 4.3 2K 直出：与 8G 矛盾

- 口播称「最大支持 2K 直出」，但演示上传的是 480p（B 站免费档），没有 2K 成片/耗时；工作流默认 640 长边。
- 8G 上做 2K 原生逐帧扩散基本不现实；更可能是放大/分块输出，而不是 2K 原生生成。视频没有给出 2K 的显存/时间数据。
- 结论：**「2K」和「8G」不能同时按字面理解。**

## 5. 对照我们的 H3 数字人路线

| 维度 | VidFace 5.0 | H3（我们已跑通） |
|---|---|---|
| 任务 | 已有视频 → 换头/换脸（后期） | 参考图 + 音频 → 说话视频（生成） |
| 输入 | 目标视频 + 参考人脸图 | 参考图 + 配音（可加首尾帧） |
| 输出 | 替换人脸/头的原视频 | 新生成的数字人口播视频 |
| 硬件 | 宣称 8G NVIDIA；Windows 整合包 | 实测 12G RTX 3060；960×544，8+3 步，约 7 分钟/段（5–10 秒音频） |
| 仓库/权重 | 无公开仓库/权重；网盘闭源包 | H3 开源权重（商用需按许可） |
| 质量 | 演示强，但精选/剪辑/无第三方验证 | 已多条成片验证；瓶颈在参考图/配音 |
| 成本 | 网盘包（是否含付费引流未验证）+ 时间 | 本地电费；约 7 分钟/段 |
| 适用 | 已有素材换人、二创、电商模特 | 从零生成口播数字人 |
| 风险 | 闭源包安全/许可/肖像权/合规 | 商用许可需确认；画质/时长限制 |

**结论：**

1. **如果你的目标是做口播数字人：VidFace 不解决「从音频生成说话视频」，不能替代 H3。** 继续 H3 路线。
2. **如果你的目标是把已拍视频里的人换掉：VidFace 是候选，但不必装闭源包。** 可以用开源的 BFS Head V5 + Qwen-Image-Edit 2511 在 ComfyUI 里自建同款，权重可审计、分辨率可调，12G 3060 就能跑（只是慢）。
3. **「H3 生成 → VidFace 换脸」组合**技术上可行，但 H3 已经用参考图锁定身份，二次换脸会增加闪烁/时序风险，**不建议作为默认链路**。

## 6. 风险与合规

- **闭源包安全**：百度网盘分发、无签名/校验和/license、多个营销号共用链接；建议只在隔离机/虚拟机 + 杀毒 + 网络监控下试，不要装在生产 PC。
- **基座许可**：BFS LoRA 是 MIT；`Qwen-Image-2.1` 是 `qwen-research`（研究许可；BFS 镜像页注明 non-commercial）；`Qwen-Image-Edit-2511` 是 **Apache-2.0**（2026-12-03 经模型卡核实）。如果 VidFace 用的是 2511 + BFS V5，底座许可相对干净（Apache-2.0 + MIT）；但 **未发现 VidFace 包自己的 license**，商业分发/使用仍需自行核对，且不能把开源基座的许可当成闭源包的授权。
- **肖像权/深度合成**：中国《互联网信息服务深度合成管理规定》要求显著标识；未经同意不得使用他人人脸。视频里的「仅供 AI 学习交流」免责声明不能替代授权。
- **素材风险**：演示含影视片段、名人脸、动漫角色；商用风险高。

## 7. 建议下一步

1. **先别急着装 VidFace 5.0**：先按包内 `models/loras` 文件名确认它是不是 BFS V5；如果是，直接自建更可控。
2. **要在 12G PC 上验证**：用 ComfyUI + Qwen-Image-Edit 2511 + BFS Head V5 LoRA + VHS，先跑 640p/5s 单段，记录显存/耗时，再决定是否批量。
   - `pc-inv` 扫描（2026-12-03）显示：这台 PC 已有 ComfyUI、`Qwen_Image-Q4_K_S.gguf`、`Qwen-Image-Lightning-8steps-V1.1`、`qwen_image_2.1_turbo_int8_convrot`、`qwen_image_2.1_vae_bf16`；**没有 BFS LoRA，也没有 Qwen-Image-Edit 2511 权重**，要自建需补下载。
3. **一次性换脸任务**：优先用商业 API/云工具，省去装包和调试；本地自建只在批量、隐私要求高时值得。
4. **H3 路线不变**：VidFace 只作为「已有素材换人」的补充，不作为数字人主线。

## 8. 证据等级与未验证项

**A 级（实锤）**

- B 站视频/简介/网盘链接、发布时间、UP 主；
- 视频内 ComfyUI 工作流名与 VHS 节点；
- 多账号同链接推广；
- GitHub 同名项目 `yuangan/VidFace` 是 2021 年人脸幻构论文，非本产品；
- 未发现官方仓库/官网/公开权重。

**B 级（高置信推断）**

- VidFace 5.0 ≈ ComfyUI + BFS Head V5（Qwen-Image-Edit 2511）的封装；
- 8G 是低分辨率/短片段门槛，不是 2K 流畅。

**C 级（未验证）**

- 10 倍提速、2K 直出、任意素材稳定性、闭源包安全性、是否收费/引流、VidFace 与 BFS 的正式关系。

**本轮没有做第一手实测**：VidFace 包是闭源网盘包，需要 Windows + NVIDIA + 百度网盘登录；未下载安装，因此不对其实际画质/速度下第一手结论。以上「8G/速度」判断基于其自身工作流默认值与同类开源实测数据。

## 9. 复现检索

```bash
gh search repos "VidFace" --sort stars --limit 20
gh search repos "VidFace.Studio" --limit 10
gh search code "VidFace一键换头" --limit 10
# B站搜索: https://search.bilibili.com/all?keyword=VidFace
# 视频详情: https://api.bilibili.com/x/web-interface/view?bvid=BV1wzkzzMEVB
curl -sL 'https://hf-mirror.com/Alissonerdx/BFS-Best-Face-Swap/raw/main/README.md'
curl -sL 'https://hf-mirror.com/Alissonerdx/BFS-Best-Face-Swap/raw/main/docs/qwen-image-edit.md'
```

## 10. 参考链接

- 源视频（5.0 西瓜AI达人）：<https://www.bilibili.com/video/BV1wzkzzMEVB/>
- 5.0 另一宣传片（facefusion最新）：<https://www.bilibili.com/video/BV17sWT6kEN3/>
- 2.8 宣传片：<https://www.bilibili.com/video/BV1UwHQ6EEfQ/>
- 2021 VidFace 论文/官方实现（同名不同物）：<https://github.com/yuangan/VidFace>，<https://arxiv.org/abs/2105.14954>
- BFS 模型卡：<https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap>
- BFS Qwen-Image-Edit 指南：<https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/blob/main/docs/qwen-image-edit.md>
- BFS 免费 T4 实测配方：<https://github.com/KodeIsFun/run-bfs-face-swap-on-free-colab>
- BFS v5 整合包文章（8G/11 秒口径）：<https://www.jian27.com/html/1327.html>
- BFS 入门（Qwen/Flux 基座、8G 建议）：<https://adg.csdn.net/6a311a58662f9a54cb7fd7df.html>
- Qwen-Image-2.1 模型卡（qwen-research 非商用）：<https://huggingface.co/Qwen/Qwen-Image-2.1>
- 本地 H3 基线：`work/12G显存PC做口播视频-可行性与分工-2026-11-21.md`；本机 12G 3060 实测（960×544、8+3 步、约 7 分钟/段）。

## 附：一句话结论（可直接转发）

> VidFace 5.0 不是开源模型，是网盘分发的闭源 ComfyUI 整合包（没仓库/权重/license），做的是已有视频换头换脸，不能替代 H3 数字人；「8G」只是低分辨率短片段的门槛，「10 倍提速/2K」无测试数据；底座大概率是开源 BFS V5 + Qwen-Image-Edit 2511，能自建就不必装闭源包。
