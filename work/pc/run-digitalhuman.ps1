$ErrorActionPreference = 'Continue'
$plugin = 'D:\AI\ComfyUI\ComfyUI_windows_portable\ComfyUI\custom_nodes\FreeVideo'
$root = 'D:\AI\FreeVideo'
$smoke = 'D:\AI\FreeVideo\smoke'
$env:Path = 'E:\Git\cmd;' + $env:Path
$log = Join-Path $smoke 'digitalhuman-run.log'
Set-Content -Path (Join-Path $smoke 'digitalhuman-started.flag') -Value (Get-Date -Format o)
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $plugin 'freevideo.ps1') --root $root generate --prompt-file (Join-Path $smoke 'digitalhuman-prompt.txt') --media (Join-Path $smoke 'digitalhuman-media.json') --audio (Join-Path $smoke 'digitalhuman-voice.wav') --audio-use original --seed 42 --out (Join-Path $smoke 'digitalhuman-out.mp4') --width 480 --height 864 --seconds 8 *>&1 | Out-File -FilePath $log -Encoding utf8
Set-Content -Path (Join-Path $smoke 'digitalhuman-exit-code.txt') -Value $LASTEXITCODE
exit $LASTEXITCODE
