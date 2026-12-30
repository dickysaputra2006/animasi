#!/bin/bash
# Siapkan mesin di Codex cloud (Linux x86_64). Pakai: bash mesin/alat/siapkan.sh
# Perlu akses ke pypi.org dan files.pythonhosted.org; bila ffmpeg atau Python 3.13 belum ada, juga archive.ubuntu.com atau github.com.
set -eo pipefail
A=$(cd "$(dirname "$0")/../.." && pwd); V=$A/.venv
[ "$(uname -s)" = Linux ] || { echo "BERHENTI: skrip ini hanya untuk cloud Linux, jangan dijalankan di PC"; exit 1; }
ada(){ command -v "$1" >/dev/null 2>&1; }
if ! ada ffmpeg || ! ada ffprobe; then
  S=; [ "$(id -u)" = 0 ] || S=sudo
  $S apt-get update -qq && $S apt-get install -y -qq ffmpeg || { echo "GAGAL: ffmpeg/ffprobe tidak ada dan tidak bisa dipasang"; exit 1; }
fi
FL=$(ffmpeg -hide_banner -filters 2>/dev/null); for f in rubberband drawtext loudnorm; do [[ $FL == *" $f "* ]] || echo "PERINGATAN: ffmpeg ini tanpa filter $f"; done
if [ ! -x "$V/bin/python" ]; then
  # Harus 3.13: pocketsphinx 5.1.1 hanya punya paket jadi untuk versi itu (dicek 28 Des 2026)
  if ada python3.13; then python3.13 -m venv "$V"
  else ada uv || python3 -m pip install -q --user uv || python3 -m pip install -q --break-system-packages uv
    PATH=$HOME/.local/bin:$PATH; uv venv -q --seed --python 3.13 "$V"; fi
fi
"$V/bin/python" -m pip install -q --disable-pip-version-check -r "$A/mesin/kebutuhan.txt"
mkdir -p /tmp/w
"$V/bin/python" -c "import sys,numba,cv2,PIL,scipy,soundfile,librosa,pocketsphinx;print('SIAP | python',sys.version.split()[0],'| numba',numba.__version__)"
echo "CPU $(nproc) | RAM $(free -g | awk '/Mem/{print $2}') GiB | disk kosong $(df -h --output=avail "$A" | tail -1 | tr -d ' ') | $(ffmpeg -version | head -1 | cut -d' ' -f1-3)"
