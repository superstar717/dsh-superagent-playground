#!/bin/bash
# 口型验证：音频能量包络 vs 嘴部区域帧间运动的相关性 + 抽帧
V="$1"; OUT="$2"
mkdir -p "$OUT"
SR=24000
ffmpeg -y -v error -i "$V" -f f32le -ac 1 -ar $SR "$OUT/audio.f32"
ffmpeg -y -v error -i "$V" -vf "fps=10,scale=240:432" "$OUT/f_%03d.png"
python3 - "$OUT" $SR <<'PY'
import sys, glob, numpy as np
from PIL import Image
out, sr = sys.argv[1], int(sys.argv[2])
x = np.fromfile(out+'/audio.f32', dtype=np.float32)
hop = sr//10
n = min(len(x)//hop, len(glob.glob(out+'/f_*.png')))
aud = np.array([np.sqrt((x[i*hop:(i+1)*hop]**2).mean()) for i in range(n)])
mouth = []
for i in range(n):
    im = np.asarray(Image.open(out+f'/f_{i+1:03d}.png').convert('L'), dtype=np.float32)
    h, w = im.shape  # 432x240; face upper-center -> mouth box y 120-200, x 80-160
    box = im[120:200, 80:160]
    mouth.append(box)
mouth = np.array(mouth)
mov = np.sqrt(((mouth[1:]-mouth[:-1])**2).mean(axis=(1,2)))
audc, movc = aud[1:], mov
print('frames:', n)
print('audio rms  mean=%.4f  speech_frames(>0.02)=%d/%d' % (aud.mean(), (audc>0.02).sum(), len(audc)))
print('mouth move mean=%.3f' % movc.mean())
if audc.std() > 1e-6 and movc.std() > 1e-6:
    r = np.corrcoef(audc, movc)[0,1]
    print('corr(audio_energy, mouth_motion) = %.3f' % r)
# 头尾静音段嘴动应显著小于说话段
sp = audc > 0.02
if sp.any() and (~sp).any():
    print('speech-seg mouth=%.3f  quiet-seg mouth=%.3f' % (movc[sp].mean(), movc[~sp].mean()))
PY
