#!/usr/bin/env bash
# Prepara el entorno para generar videos de GeoQuark. Idempotente.
set -e
pip install --break-system-packages -q cairocffi opencv-python-headless kokoro-onnx soundfile "geopandas==0.14.4" librosa scipy 2>&1 | grep -v WARNING || true
VD="${GQ_VOICES:-/home/claude/voices}"
mkdir -p "$VD"
[ -s "$VD/kokoro.onnx" ] || curl -sSL -o "$VD/kokoro.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -s "$VD/voices.bin" ] || curl -sSL -o "$VD/voices.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || echo "FALTA ffmpeg"
fc-list | grep -q "Inter Display" || echo "AVISO: falta la fuente Inter Display"
echo "listo"
