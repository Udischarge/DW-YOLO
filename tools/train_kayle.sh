#!/usr/bin/env bash

set -x

python -u tools/train.py \
    configs/yolox/my_yolox.py \
    --work-dir /workspace/data/Outputs/Yolo-DW/classAwareSampler+DBS+WIOU \
