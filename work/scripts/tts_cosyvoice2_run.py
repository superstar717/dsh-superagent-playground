#!/usr/bin/env python3
"""CosyVoice2 zero-shot TTS for the v2 script (10s prompt, per-sentence segments).

用法:
  COSY_ROOT=/tmp/cosy_repo/CosyVoice-main MATCHA_ROOT=/tmp/cosy_repo/CosyVoice-main/third_party/Matcha-TTS \
  /tmp/tts_venv/bin/python tts_cosyvoice2.py --model /tmp/cosy2 --prompt prompt_10s.wav \
      --prompt-text-file prompt_10s.txt --script script_new.txt --out segs --speed 1.0
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import torch
import torchaudio

COSY_ROOT = os.environ.get("COSY_ROOT", "/tmp/cosy_repo/CosyVoice-main")
MATCHA_ROOT = os.environ.get("MATCHA_ROOT", "/tmp/cosy_repo/CosyVoice-main/third_party/Matcha-TTS")
if not Path(MATCHA_ROOT).exists():
    MATCHA_ROOT = "/tmp/matcha_repo/Matcha-TTS-main"
sys.path.insert(0, COSY_ROOT)
sys.path.insert(0, MATCHA_ROOT)

from cosyvoice.cli.cosyvoice import CosyVoice2  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="/tmp/cosy2")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--prompt-text-file", required=True)
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--speed", type=float, default=1.0)
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    prompt_text = Path(args.prompt_text_file).read_text(encoding="utf-8").strip()
    sentences = [s.strip() for s in Path(args.script).read_text(encoding="utf-8").splitlines() if s.strip()]

    print("loading model…", flush=True)
    t0 = time.time()
    cosy = CosyVoice2(args.model, load_jit=False, load_trt=False, fp16=False)
    print(f"model loaded in {time.time() - t0:.1f}s, sample_rate={cosy.sample_rate}", flush=True)
    info = torchaudio.info(args.prompt)
    print(f"prompt {args.prompt} sr={info.sample_rate} dur={info.num_frames/info.sample_rate:.2f}s", flush=True)

    timing = []
    total = 0.0
    for i, sent in enumerate(sentences):
        t = time.time()
        chunks = []
        for res in cosy.inference_zero_shot(sent, prompt_text, args.prompt, stream=False,
                                            speed=args.speed, text_frontend=False):
            chunks.append(res["tts_speech"])
        audio = torch.cat(chunks, dim=1)
        dur = audio.shape[1] / cosy.sample_rate
        path = out / f"seg_{i:02d}.wav"
        torchaudio.save(str(path), audio, cosy.sample_rate)
        print(f"[{i}] {dur:5.2f}s (gen {time.time() - t:.1f}s) {sent}", flush=True)
        timing.append({"i": i, "text": sent, "dur": round(dur, 3), "file": path.name,
                       "start": round(total, 3), "end": round(total + dur, 3)})
        total += dur

    (out / "timing.json").write_text(json.dumps({"sample_rate": cosy.sample_rate, "speed": args.speed,
                                                 "segments": timing, "total": round(total, 3)},
                                                ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"TOTAL {total:.2f}s -> {out}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
