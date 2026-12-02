# ComfyUI 黑白深度视频（Video Depth Anything）

把任意视频转成「近白远黑」的灰度深度视频（MP4）。时序一致（不是逐帧估深再拼），支持长视频分段。

## 现状（2026-12-03 已在 PC 配好并实测）

- ComfyUI：`D:\AI\ComfyUI\ComfyUI_windows_portable`，0.46.0，端口 8188（计划任务 `\ComfyUI` 开机自启）
- 深度节点：`custom_nodes/ComfyUI-Video-Depth-Anything`（[yuvraj108c](https://github.com/yuvraj108c/ComfyUI-Video-Depth-Anything)，Apache-2.0）
- 视频读写：`custom_nodes/ComfyUI-VideoHelperSuite`（[Kosinkadink](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)，GPL-3.0；自带 ffmpeg）
- 权重：`ComfyUI/models/videodepthanything/video_depth_anything_vits.pth`
  - **VDA-Small**，111MB，**Apache-2.0（商用安全）**，默认
  - 可选 Base/Large（更清晰但 **CC-BY-NC-4.0 仅限非商用**，见下）
- 工作流：`ComfyUI/user/default/workflows/黑白深度视频.json`（界面 Workflows 菜单里直接打开）
- 脚本：`D:\AI\tools\depth-video\run_depth.py`（本文件同目录，PC/Mac 都能跑）

## 用法 A：ComfyUI 界面（推荐日常用）

1. 浏览器打开 `http://127.0.0.1:8188`（局域网/远程用 `http://100.80.147.68:8188`）
2. 左侧 **工作流 / Workflows → 黑白深度视频**
3. 在「VHS 载入视频」节点里选择或拖入视频
4. 点「运行」；完成后在输出目录 `E:\AI\ComfyUI\outputs\depth\<前缀>_00001_.mp4`

节点/参数：

| 节点 | 参数 | 说明 |
|---|---|---|
| VHS_LoadVideo | video | 视频文件（首次用「choose video to upload」上传） |
| | frame_load_cap | **长视频必设**：一次最多读多少帧（0=全部）。30fps 下 300≈10s |
| | skip_first_frames | 跳过开头帧，配合 cap 做分段 |
| | custom_width/height | 读取时缩放（0=原尺寸），可降分辨率提速 |
| VideoDepthAnythingProcess | input_size | 推理边长，默认 518；越大细节越多、越慢/越吃显存 |
| | max_res | 预处理最大边，默认 1280 |
| | precision | fp16（默认）/ fp32 |
| VideoDepthAnythingOutput | colormap | **gray = 黑白深度**；inferno = 伪彩色 |
| VHS_VideoCombine | frame_rate | 自动接视频帧率，一般不用改 |
| | filename_prefix | 输出前缀，`depth/xxx` 存到 outputs/depth/ |
| | crf | 画质，默认 19（越小越好） |

黑白方向：**亮=近、暗=远**。要反过来（远白近黑）在 VDA 输出后接一个 `ImageInvert` 节点即可。

## 用法 B：脚本（批量/远程/自动化）

```bash
# Mac 上远程跑 PC（Tailscale 地址）
python3 run_depth.py 输入.mp4 --comfy http://100.80.147.68:8188 --out 输出_depth.mp4

# PC 本机
python run_depth.py 输入.mp4

# 长视频分段（每段 300 帧）
python run_depth.py 输入.mp4 --cap 300 --skip 0    --prefix depth/part1
python run_depth.py 输入.mp4 --cap 300 --skip 300  --prefix depth/part2

# 只处理一段并换更大模型（非商用）
python run_depth.py 输入.mp4 --model vitl

# 自检
python3 run_depth.py --check --comfy http://100.80.147.68:8188
```

脚本会：上传视频到 ComfyUI input → 提交工作流 → 等完成 → 下载结果到本地。
`--out -` 只打印服务器路径不下载；`--input-name` 可直接用已上传的文件名。

常用参数：`--model vits|vitb|vitl`、`--cap`、`--skip`、`--every`、`--width/--height`、
`--input-size`、`--max-res`、`--precision`、`--crf`、`--prefix`、`--timeout`。

## 模型与许可（重要）

| 模型 | 文件 | 大小 | 许可 | 用途 |
|---|---|---|---|---|
| Video-Depth-Anything-Small | video_depth_anything_vits.pth | 111MB | **Apache-2.0** | 默认，商用可用 |
| Video-Depth-Anything-Base | video_depth_anything_vitb.pth | ~400MB | CC-BY-NC-4.0 | 仅非商用 |
| Video-Depth-Anything-Large | video_depth_anything_vitl.pth | 1.5GB | CC-BY-NC-4.0 | 仅非商用，细节最好 |

下载（PC 上，走 hf-mirror，GitHub/HF 直连被墙）：

```bat
curl.exe -L --retry 4 -C - -o D:\AI\ComfyUI\ComfyUI_windows_portable\ComfyUI\models\videodepthanything\video_depth_anything_vits.pth ^
  https://hf-mirror.com/depth-anything/Video-Depth-Anything-Small/resolve/main/video_depth_anything_vits.pth
```

## 性能参考（RTX 3060 12G，fp16，input_size=518）

| 输入 | 帧数 | 推理 | 端到端 | 显存峰值 |
|---|---|---|---|---|
| 480×864 24fps 12.25s | 294 | 14 chunk × 2.47s ≈ 39s | 51.5s | 同机驻留占满 12G 时仍可跑 |
| 960×544 24fps 31.33s | 752 | 35 chunk × 5.14s ≈ 180s | 252s | 同上，约 8 倍实时 |
| 480×864 24fps 5s（脚本冒烟） | 120 | 6 chunk | 43s（含上传/下载） | — |

长视频注意：

- 节点一次性把整段视频读成 IMAGE batch（内存随帧数线性涨），**超过 ~1-2 分钟的视频建议 `frame_load_cap` 分段**，
  每段跑完再下一段；PC 68G 内存实测 752 帧（31s@24fps）全量载入会触发长时间换页/失败。
- 分段长度按内存和显存试：960×544 建议 ≤300 帧/段，480×864 可 300-400 帧/段。

## 已知坑

- **ComfyUI 被重启后队列会丢**：脚本会报 `LOST`，重跑即可；PC 是共享机器，别人重启/占 GPU 时会变慢。
- 输出是**全片统一归一化**（min→0/max→255），所以整段对比度稳定，但如果片中有极端近/远物体，整体会偏灰。
- 输出固定是灰度（R=G=B），时长/帧率/分辨率与输入一致（已用 ffprobe + 逐帧通道差验证）。
- 若 VDA 节点报 `NestedTensor.contiguous`、`HostBuffer` 等错误，那是显存/内存不足或模型文件损坏，先 `POST /free {"unload_models":true}` 再跑。

## 相关文件

- 部署与验证记录：`work/部署与验证记录-ComfyUI黑白深度视频-2026-12-03.md`
- 工作流（界面版）：`黑白深度视频.json`
- 工作流（API 版）：`workflow_api.json`
- 脚本：`run_depth.py`
