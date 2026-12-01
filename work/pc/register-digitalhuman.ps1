schtasks /Create /TN DigitalHumanTest /TR "powershell -NoProfile -ExecutionPolicy Bypass -File D:\AI\FreeVideo\smoke\run-digitalhuman.ps1" /SC ONCE /ST 00:00 /RU SYSTEM /RL HIGHEST /F
schtasks /Run /TN DigitalHumanTest
