import sys, time
from modelscope import snapshot_download
for mid in ("iic/CosyVoice2-0.5B", "iic/CosyVoice-BlankEN"):
    for attempt in range(3):
        try:
            p = snapshot_download(mid, local_dir=f"/Users/huweixing/.local/tts-cosyvoice2/models/{mid.split('/')[1]}")
            print("OK", mid, p, flush=True)
            break
        except Exception as e:
            print("RETRY", mid, attempt, repr(e)[:200], flush=True)
            time.sleep(5)
    else:
        print("FAIL", mid, flush=True); sys.exit(1)
print("MODELS_DONE", flush=True)
