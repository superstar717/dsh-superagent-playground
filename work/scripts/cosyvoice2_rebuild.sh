#!/bin/bash
# CosyVoice2-0.5B 环境重建（E140 配方；常驻 ~/.local/tts-cosyvoice2/，不用 /tmp）
set -x
ROOT=~/.local/tts-cosyvoice2
mkdir -p $ROOT/repo $ROOT/models
exec > >(tee -a $ROOT/rebuild.log) 2>&1

# 1) 仓库
cd $ROOT/repo
[ -d CosyVoice-main ] || git clone --depth 1 https://github.com/FunAudioLLM/CosyVoice CosyVoice-main \
  || git clone --depth 1 https://ghfast.top/https://github.com/FunAudioLLM/CosyVoice CosyVoice-main
cd CosyVoice-main
[ -d third_party/Matcha-TTS ] || { mkdir -p third_party
  git clone --depth 1 https://github.com/shiivvy/Matcha-TTS third_party/Matcha-TTS \
  || git clone --depth 1 https://ghfast.top/https://github.com/shiivvy/Matcha-TTS third_party/Matcha-TTS; }

# 2) 模型下载（modelscope，与 pip 并行无依赖，先跑大头）
MS=/Users/huweixing/src/compare-ocr-models-8ca7b0b3fd79/test/venv/bin/python
$MS -c "import modelscope" 2>/dev/null || $MS -m pip install -q modelscope
$MS -m modelscope download --model iic/CosyVoice2-0.5B --local_dir $ROOT/models/CosyVoice2-0.5B
$MS -m modelscope download --model iic/CosyVoice-BlankEN --local_dir $ROOT/models/CosyVoice-BlankEN

# 3) venv + 钉版本（E140）
cd $ROOT
if [ ! -x venv/bin/python ]; then
  python3 -m venv venv
  export UV_HTTP_TIMEOUT=600
  ./venv/bin/pip install --upgrade "pip<25" "setuptools<81" wheel
  ./venv/bin/pip install numpy==1.26.4 torch==2.2.2 torchaudio==2.2.2 numba==0.59.1 llvmlite==0.42.0 opencv-python-headless==4.5.4.60 cryptography==42.0.8
fi

# 4) CosyVoice 依赖：requirements 去掉 x86_64 mac 装不了的 torch 系（pins 已装）
cd $ROOT/repo/CosyVoice-main
grep -v -E "^(torch|torchaudio|triton|pyworld)" requirements.txt > /tmp/cv_req.txt
$ROOT/venv/bin/pip install -r /tmp/cv_req.txt || $ROOT/venv/bin/pip install pyarrow gdown wget librosa==0.10.2.post1 hyperpyyaml onnxruntime soundfile conformer lightning pydantic rich
$ROOT/venv/bin/pip install pyworld || echo PYWORLD_SKIPPED

# 5) 导入自检
cd $ROOT/repo/CosyVoice-main
$ROOT/venv/bin/python - <<'PY'
import sys
sys.path.insert(0, 'third_party/Matcha-TTS')
try:
    from cosyvoice.cli.cosyvoice import CosyVoice2
    print('IMPORT_OK')
except Exception as e:
    import traceback; traceback.print_exc()
    print('IMPORT_FAIL', repr(e)[:300])
PY
echo REBUILD_DONE
