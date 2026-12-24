#!/usr/bin/env python3
"""인물 사진의 지정한 타원 영역에서 잔주름(어두운 가는 선)만 약하게 만든다. 눈밑·눈꼬리 부분 보정용.

편집 생성으로도 눈가 잔주름이 남을 때 마지막에 쓴다. 영역 밖은 1픽셀도 바뀌지 않고, 모공 같은 밝은 결은 대부분 남긴다.
좌표는 사진 크기에 대한 %(가로, 세로)다. 먼저 눈가를 확대해 격자를 그려 보고 좌표를 정한다.

  python3 soften_region.py <원본.png> <출력.png> --ellipse 39.6,35.8,5.6,2.0 --ellipse 55.6,36.8,5.8,2.4 [--ellipse cx,cy,rx,ry,세기]

필요: numpy, pillow, opencv-python-headless
"""
import argparse

import cv2
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--ellipse", action="append", required=True, help="cx,cy,rx,ry[,세기 0~1] (모두 %)")
ap.add_argument("--dark", type=float, default=0.22, help="어두운 선(주름)을 남기는 비율")
ap.add_argument("--light", type=float, default=0.55, help="밝은 결을 남기는 비율")
ap.add_argument("--lift", type=float, default=2.5, help="영역을 살짝 밝히는 정도(0~255)")
a = ap.parse_args()

im = np.asarray(Image.open(a.src).convert("RGB"), dtype=np.float32)
H, W, _ = im.shape
mask = np.zeros((H, W), np.float32)
for e in a.ellipse:
    v = [float(x) for x in e.split(",")]
    cx, cy, rx, ry = v[:4]; s = v[4] if len(v) > 4 else 1.0
    m = np.zeros((H, W), np.float32)
    cv2.ellipse(m, (int(W * cx / 100), int(H * cy / 100)), (int(W * rx / 100), int(H * ry / 100)), 0, 0, 360, float(s), -1)
    mask = np.maximum(mask, m)
mask = cv2.GaussianBlur(mask, (0, 0), W * 0.008)[..., None]
low = cv2.GaussianBlur(im, (0, 0), W * 0.0055)
high = im - low
soft = low + np.where(high < 0, high * a.dark, high * a.light) + a.lift
Image.fromarray(np.clip(im * (1 - mask) + soft * mask, 0, 255).astype(np.uint8)).save(a.dst)
print("✓", a.dst)
