#!/usr/bin/env bash
# MediaPipe selfie segmentation model for the v5 outline-cutout intro (Apache-2.0, Google)
set -euo pipefail
d="$(dirname "$0")/../assets/models"
mkdir -p "$d"
curl -sSfL -o "$d/selfie_multiclass_256x256.tflite" \
  https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite
