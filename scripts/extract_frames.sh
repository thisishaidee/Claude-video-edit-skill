#!/usr/bin/env bash
# Usage: extract_frames.sh VIDEO OUTDIR [FPS=10] -> small JPEG frames (0.1s at fps=10).
mkdir -p "$2"; ffmpeg -v error -i "$1" -vf "fps=${3:-10},scale=480:-2" -q:v 4 "$2/%05d.jpg"
