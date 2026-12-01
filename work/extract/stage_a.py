#!/usr/bin/env python3
"""Stage A: detail → download → decrypt（不动 venv，转写另行跑）"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".local/wechat-sph/bin"))
import sph_transcript_pipeline as P

SID = "ApDTd92QLT"
share = f"https://weixin.qq.com/sph/{SID}"
out = Path.home() / ".local/share/wechat-sph/exports" / SID
media = out / "media"; media.mkdir(parents=True, exist_ok=True)

det = P.fetch_detail(share)
(out / "detail.json").write_text(json.dumps(det, ensure_ascii=False, indent=1), encoding="utf-8")
size_mb = round((det["file_size"] or 0)/1048576, 1)
print(f"[{SID}] {det['author']} {det['duration']}s 原始{size_mb}MB desc={len(det['description'])}")
enc = media / f"{SID}_enc.mp4"
got = P.download(det["url"], enc)
print(f"[{SID}] 下载完成 {got/1048576:.1f}MB → 解密…")
dec = media / f"{SID}_dec.mp4"
P.decrypt(enc, det["decode_key"], dec)
print(f"[{SID}] 解密完成 {dec.stat().st_size/1048576:.1f}MB")
