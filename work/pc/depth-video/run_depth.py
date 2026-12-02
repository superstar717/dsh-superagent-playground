#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ComfyUI 黑白深度视频一键脚本（Video Depth Anything + VideoHelperSuite）。

把任意视频转成黑底白近的灰度深度视频。只用标准库，可在 PC(Windows) 或 Mac 上跑：
脚本会把视频上传到 ComfyUI 的 input 目录，提交工作流，等完成后把结果下载到本地。

典型用法：
  # 本机 ComfyUI（PC 上直接跑）
  python run_depth.py my.mp4

  # 从 Mac 远程跑 PC 上的 ComfyUI（Tailscale 地址）
  python run_depth.py my.mp4 --comfy http://100.80.147.68:8188 --out my_depth.mp4

  # 只处理前 300 帧（长视频分段），并指定输出前缀
  python run_depth.py my.mp4 --cap 300 --prefix depth/my_part1

  # 自检：看服务器是否在线、深度节点是否装好
  python run_depth.py --check --comfy http://100.80.147.68:8188

模型：
  vits = Video-Depth-Anything-Small（约 111MB，Apache-2.0，默认，商用安全）
  vitb / vitl = Base / Large（更大更清晰，但权重是 CC-BY-NC-4.0，仅限非商用）

输出：默认写到输入文件同目录的 <原名>_depth.mp4；--out - 表示只打印远处路径不下载。
"""

import argparse
import json
import mimetypes
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

DEFAULT_COMFY = "http://127.0.0.1:8188"
MODEL_FILES = {
    "vits": "video_depth_anything_vits.pth",
    "vitb": "video_depth_anything_vitb.pth",
    "vitl": "video_depth_anything_vitl.pth",
}


def http_json(url, payload=None, timeout=30):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def upload_file(base, path):
    """上传视频到 ComfyUI input 目录；返回服务器上的文件名。"""
    name = os.path.basename(path)
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    if not safe.lower().endswith((".mp4", ".mov", ".webm", ".mkv", ".gif")):
        safe += ".mp4"
    boundary = "----depthvideo" + uuid.uuid4().hex
    ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        blob = f.read()
    parts = []
    parts.append(
        ('--%s\r\nContent-Disposition: form-data; name="image"; filename="%s"\r\n'
         "Content-Type: %s\r\n\r\n" % (boundary, safe, ctype)).encode("utf-8")
        + blob + b"\r\n")
    for field, value in (("overwrite", "true"), ("type", "input")):
        parts.append(
            ('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n'
             % (boundary, field, value)).encode("utf-8"))
    body = b"".join(parts) + ("--%s--\r\n" % boundary).encode("utf-8")
    req = urllib.request.Request(
        base + "/upload/image", data=body,
        headers={"Content-Type": "multipart/form-data; boundary=%s" % boundary})
    with urllib.request.urlopen(req, timeout=300) as r:
        info = json.loads(r.read().decode("utf-8"))
    # 服务器返回 name 可能是去重后的名字
    return info.get("name") or safe


def build_prompt(video_name, model_file, args):
    return {
        "1": {"class_type": "VHS_LoadVideo", "inputs": {
            "video": video_name,
            "force_rate": args.force_rate,
            "custom_width": args.width,
            "custom_height": args.height,
            "frame_load_cap": args.cap,
            "skip_first_frames": args.skip,
            "select_every_nth": args.every,
            "format": "AnimateDiff",
        }},
        "2": {"class_type": "VHS_VideoInfoLoaded", "inputs": {"video_info": ["1", 3]}},
        "3": {"class_type": "LoadVideoDepthAnythingModel", "inputs": {"model": model_file}},
        "4": {"class_type": "VideoDepthAnythingProcess", "inputs": {
            "vda_model": ["3", 0],
            "images": ["1", 0],
            "input_size": args.input_size,
            "max_res": args.max_res,
            "precision": args.precision,
        }},
        "5": {"class_type": "VideoDepthAnythingOutput", "inputs": {"depths": ["4", 0], "colormap": "gray"}},
        "6": {"class_type": "VHS_VideoCombine", "inputs": {
            "images": ["5", 0],
            "frame_rate": ["2", 0],
            "loop_count": 0,
            "filename_prefix": args.prefix,
            "format": args.format,
            "pingpong": False,
            "save_output": True,
            "crf": args.crf,
            "pix_fmt": "yuv420p",
            "save_metadata": False,
            "trim_to_audio": False,
        }},
    }


def find_video_output(outputs):
    """在 history 的 outputs 里找视频文件（VHS 或核心 SaveVideo 都兼容）。"""
    for node_out in outputs.values():
        for key in ("gifs", "images", "video"):
            for item in node_out.get(key, []) or []:
                if isinstance(item, dict) and item.get("filename", "").lower().endswith(
                        (".mp4", ".mov", ".webm", ".mkv")):
                    return item
    return None


def check_server(base):
    try:
        stats = http_json(base + "/system_stats", timeout=10)
    except Exception as e:
        print("ERROR 无法连接 ComfyUI: %s (%s)" % (base, e))
        return 2
    info = http_json(base + "/object_info", timeout=60)
    need = ["VHS_LoadVideo", "VHS_VideoCombine", "VHS_VideoInfoLoaded",
            "LoadVideoDepthAnythingModel", "VideoDepthAnythingProcess", "VideoDepthAnythingOutput"]
    missing = [n for n in need if n not in info]
    dev = (stats.get("devices") or [{}])[0]
    print("ComfyUI %s  version=%s  device=%s vram_free=%sMB" % (
        base, stats.get("system", {}).get("comfyui_version"),
        dev.get("name"), round((dev.get("vram_free") or 0) / 1048576)))
    print("深度节点:", "OK" if not missing else "缺少 " + ", ".join(missing))
    return 0 if not missing else 3


def main():
    ap = argparse.ArgumentParser(description="ComfyUI 黑白深度视频（Video Depth Anything）")
    ap.add_argument("video", nargs="?", help="输入视频路径（本地文件）")
    ap.add_argument("--comfy", default=DEFAULT_COMFY, help="ComfyUI 地址，默认 %s" % DEFAULT_COMFY)
    ap.add_argument("--input-name", help="视频已在 ComfyUI input 目录时，直接给文件名，跳过上传")
    ap.add_argument("--out", help="输出路径；默认 <输入名>_depth.mp4；'-' 表示不下载")
    ap.add_argument("--model", default="vits", choices=sorted(MODEL_FILES), help="深度模型，默认 vits")
    ap.add_argument("--input-size", type=int, default=518, help="推理输入边长，默认 518")
    ap.add_argument("--max-res", type=int, default=1280, help="预处理最大边长，默认 1280")
    ap.add_argument("--precision", default="fp16", choices=["fp16", "fp32"])
    ap.add_argument("--cap", type=int, default=0, help="最多读取多少帧（0=全部）")
    ap.add_argument("--skip", type=int, default=0, help="跳过开头多少帧")
    ap.add_argument("--every", type=int, default=1, help="每 N 帧取一帧")
    ap.add_argument("--force-rate", type=float, default=0, help="强制帧率（0=原帧率）")
    ap.add_argument("--width", type=int, default=0, help="读取时缩放宽（0=原宽）")
    ap.add_argument("--height", type=int, default=0, help="读取时缩放高（0=原高）")
    ap.add_argument("--prefix", default="depth/depth", help="输出文件前缀（可带子目录）")
    ap.add_argument("--format", default="video/h264-mp4", help="输出封装格式")
    ap.add_argument("--crf", type=int, default=19, help="x264 质量（越小越好，默认 19）")
    ap.add_argument("--timeout", type=int, default=3600, help="等待完成超时秒数")
    ap.add_argument("--check", action="store_true", help="只检查服务器与节点")
    args = ap.parse_args()

    base = args.comfy.rstrip("/")
    if args.check:
        return check_server(base)
    if not args.video and not args.input_name:
        ap.error("需要输入视频，或用 --input-name 指定已在 input 目录的文件")

    if args.input_name:
        video_name = args.input_name
        src_path = args.video
    else:
        src_path = os.path.abspath(args.video)
        if not os.path.isfile(src_path):
            print("ERROR 找不到输入视频:", src_path)
            return 2
        print("上传视频到 ComfyUI input …", flush=True)
        video_name = upload_file(base, src_path)
        print("  服务器文件名:", video_name)

    model_file = MODEL_FILES[args.model]
    prompt = build_prompt(video_name, model_file, args)
    t0 = time.time()
    try:
        res = http_json(base + "/prompt",
                        {"prompt": prompt, "client_id": str(uuid.uuid4())})
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        print("ERROR 提交被拒 HTTP %s\n%s" % (e.code, detail[:3000]))
        return 2
    pid = res.get("prompt_id")
    print("prompt_id:", pid, flush=True)

    misses = 0
    while time.time() - t0 < args.timeout:
        try:
            hist = http_json(base + "/history/" + pid, timeout=30)
        except Exception:
            hist = {}
        if pid in hist:
            h = hist[pid]
            status = h.get("status", {})
            if status.get("status_str") == "success":
                out = find_video_output(h.get("outputs", {}))
                if not out:
                    print("ERROR 完成但没找到视频输出:", json.dumps(h.get("outputs", {}))[:1000])
                    return 4
                remote = out["filename"]
                sub = out.get("subfolder", "")
                print("完成，用时 %.1fs" % (time.time() - t0))
                q = "filename=%s&subfolder=%s&type=%s" % (
                    urllib.parse.quote(remote), urllib.parse.quote(sub),
                    urllib.parse.quote(out.get("type", "output")))
                url = base + "/view?" + q
                if args.out == "-":
                    print("输出（服务器）:", ("%s/%s" % (sub, remote)) if sub else remote)
                    return 0
                if args.out:
                    dst = args.out
                elif src_path:
                    root, _ = os.path.splitext(src_path)
                    dst = root + "_depth" + os.path.splitext(remote)[1]
                else:
                    dst = remote
                print("下载:", url)
                urllib.request.urlretrieve(url, dst)
                print("已保存:", os.path.abspath(dst), "%.1f KB" % (os.path.getsize(dst) / 1024))
                return 0
            msgs = status.get("messages", [])
            for m in msgs:
                if m[0] in ("execution_error", "execution_interrupted"):
                    print("ERROR 执行失败:", json.dumps(m[1], ensure_ascii=False)[:3000])
            if status.get("status_str") == "error":
                return 5
            misses += 1
        else:
            try:
                q = http_json(base + "/queue", timeout=15)
                inq = any(x[1] == pid for x in q.get("queue_running", []) + q.get("queue_pending", []))
            except Exception:
                inq = True  # 服务器暂时不可达，继续等
            if inq:
                print("running... %.0fs" % (time.time() - t0), flush=True)
                misses = 0
            else:
                misses += 1
                if misses >= 6:
                    # 再确认一次：可能是重启过程中的短暂窗口
                    time.sleep(5)
                    try:
                        hist2 = http_json(base + "/history/" + pid, timeout=30)
                        q2 = http_json(base + "/queue", timeout=15)
                    except Exception:
                        hist2, q2 = {}, {"queue_running": [], "queue_pending": []}
                    still = any(x[1] == pid for x in q2.get("queue_running", []) + q2.get("queue_pending", []))
                    if pid not in hist2 and not still:
                        print("LOST 任务既不在队列也无历史（ComfyUI 可能重启了），请重跑")
                        return 3
                    misses = 0
        time.sleep(3)
    print("TIMEOUT 超过 %ss 未完成" % args.timeout)
    return 6


if __name__ == "__main__":
    sys.exit(main())
