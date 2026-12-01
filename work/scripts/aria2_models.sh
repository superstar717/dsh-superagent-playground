#!/bin/bash
# modelscope 多连接补齐剩余模型文件（llm.pt / speech_tokenizer ×2 / BlankEN 全套）
set -x
B="https://www.modelscope.cn/models/iic/CosyVoice2-0.5B/resolve/master"
D=~/.local/tts-cosyvoice2/models/CosyVoice2-0.5B
cd "$D"
for f in llm.pt speech_tokenizer_v2.onnx speech_tokenizer_v2.batch.onnx; do
  aria2c -c -x16 -s16 -k4M --file-allocation=none --console-log-level=warn --summary-interval=15 -d "$D" -o "$f" "$B/$f"
done
for f in model.safetensors vocab.json merges.txt tokenizer_config.json config.json generation_config.json; do
  aria2c -c -x8 -s8 -k4M --file-allocation=none --console-log-level=warn --summary-interval=15 -d "$D/CosyVoice-BlankEN" -o "$f" "$B/CosyVoice-BlankEN/$f"
done
echo ARIA2_DONE
