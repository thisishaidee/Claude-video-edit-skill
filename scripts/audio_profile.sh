#!/usr/bin/env bash
# Usage: audio_profile.sh VIDEO  -> silences (<-45dB, >=0.3s) and integrated loudness.
# Measures audio; it cannot tell music from speech. Use with cut times to find audio-driven cuts.
ffmpeg -hide_banner -i "$1" -af "silencedetect=n=-45dB:d=0.3,ebur128" -f null - 2>&1 \
 | grep -E "silence_(start|end)|^\s+I:|LRA:"
