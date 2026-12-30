#!/bin/bash
# Kenali ucapan dengan Whisper small. Pakai: bash mesin/alat/kenali.sh MEDIA FOLDER_BARU   -> kata.json, draft.srt, contact sheet (bila video)
# Model (484 MB) diunduh sekali dari huggingface.co; host itu TIDAK ada di daftar "package managers" Codex cloud, jadi harus diizinkan tersendiri.
set -eo pipefail
A=$(cd "$(dirname "$0")/../.." && pwd); W=$A/.venv-ucap; D=$A/.model-whisper
[ -x "$W/bin/python" ] || "$A/.venv/bin/python" -m venv "$W"
"$W/bin/python" -c 'import faster_whisper' 2>/dev/null || "$W/bin/python" -m pip install -q --disable-pip-version-check faster-whisper==1.2.1 ctranslate2==4.9.4 av==17.1.0
U=https://huggingface.co/Systran/faster-whisper-small/resolve/536b0662742c02347bc0e980a01041f333bce120; mkdir -p "$D"
for f in config.json tokenizer.json vocabulary.txt model.bin; do [ -s "$D/$f" ] || { curl -fsSL --retry 6 --retry-delay 15 -o "$D/$f.tmp" "$U/$f" || { echo "UNAVAILABLE: $f tidak bisa diunduh dari huggingface.co"; exit 2; }; mv "$D/$f.tmp" "$D/$f"; }; done
echo "3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671  $D/model.bin" | sha256sum -c --quiet
"$W/bin/python" "$A/mesin/alat/qa.py" "$1" "$2" --model "$D"
