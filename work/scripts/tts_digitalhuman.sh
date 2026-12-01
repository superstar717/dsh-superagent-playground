#!/bin/bash
# 用重建好的 CosyVoice2 零样本克隆 voice.wav 音色，产 8s 测试片配音
set -e
ROOT=~/.local/tts-cosyvoice2
OUT=$ROOT/segs
mkdir -p "$OUT"
printf '%s\n' '我们在学习某一类知识的时候，或者我们看到某一类知识的时候，那这个东西挺好的，然后就随手收藏。' > "$OUT/prompt_text.txt"
printf '%s\n' '这是一条测试片：一张照片，一段克隆配音，口型对齐，全程跑在家用电脑上。' > "$OUT/script.txt"
SPEED=${SPEED:-1.0}
COSY_ROOT=$ROOT/repo/CosyVoice-main MATCHA_ROOT=$ROOT/repo/CosyVoice-main/third_party/Matcha-TTS \
  $ROOT/venv/bin/python /Users/huweixing/src/digital-human-test-3d03b601e6e8/work/scripts/tts_cosyvoice2_run.py \
  --model "$ROOT/models/CosyVoice2-0.5B" \
  --prompt /Users/huweixing/src/digital-human-test-3d03b601e6e8/work/assets/prompt_7s.wav \
  --prompt-text-file "$OUT/prompt_text.txt" \
  --script "$OUT/script.txt" --out "$OUT" --speed "$SPEED"
# 注意：BlankEN 必须位于模型目录内（cosyvoice.py:200 os.path.join(model_dir,'CosyVoice-BlankEN')）
