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
# 3D (three.js en Chrome sin pantalla)
HERE="$(cd "$(dirname "$0")" && pwd)"
( cd "$HERE/3d" && [ -d node_modules/three ] || npm i --silent >/dev/null 2>&1 )
[ -x /usr/bin/google-chrome ] || echo "AVISO: falta Chrome para el 3D"
# fuentes propias del repo (tools/assets/fonts)
mkdir -p ~/.local/share/fonts && cp -n "$HERE"/assets/fonts/*.ttf ~/.local/share/fonts/ 2>/dev/null; fc-cache -f >/dev/null 2>&1 || true
echo "listo"
