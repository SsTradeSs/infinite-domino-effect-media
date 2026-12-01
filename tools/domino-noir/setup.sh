#!/usr/bin/env bash
# One-time setup for the Domino Noir renderer (Linux / Debian-Ubuntu, Python 3.10+).
# Run from anywhere:  bash tools/domino-noir/setup.sh
set -e
cd "$(dirname "$0")"
SUDO=$(command -v sudo || true)
command -v ffmpeg >/dev/null || { $SUDO apt-get update -qq && $SUDO apt-get install -y -qq ffmpeg; }
python3 -m pip install -q --break-system-packages skia-python kokoro-onnx soundfile numpy pillow 2>/dev/null \
  || python3 -m pip install -q skia-python kokoro-onnx soundfile numpy pillow
mkdir -p models
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "models/$f" ] || curl -sSL -o "models/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
echo "Domino Noir ready. Try:  python3 run.py specs_reality stills ryc_001_the_box"
