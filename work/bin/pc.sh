#!/bin/bash
# pc.sh '<powershell command>' — run on PC via EncodedCommand (UTF-16LE base64)
CMD="$1"
B64=$(printf '%s' "$CMD" | iconv -f UTF-8 -t UTF-16LE | base64 | tr -d '\n')
ssh -o ConnectTimeout=10 administrator@pc-20230915xmxx "powershell -NoProfile -EncodedCommand $B64"
