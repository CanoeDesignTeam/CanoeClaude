#!/usr/bin/env python3
"""표지 모델컷의 스튜디오 배경을 세트 공통 배경색으로 맞춘 표지 배경 이미지를 만든다.

세트 3장이 인스타 그리드에서 "하나의 배경"으로 이어져 보이려면, 표지 사진의 배경과
내용 장의 배경(qa.css 의 --bg0 → --bg1 세로 그라데이션)이 픽셀 단위로 같아야 한다.
이 스크립트는
  1) 사진에서 배경(단색 스튜디오 배경)의 밝기·색 변화(조명 얼룩·모서리 비네팅 포함)를 추정하고
  2) 배경 픽셀에만 (목표 배경색 − 추정 배경색)을 더해 배경을 목표색으로 옮긴 뒤
     (인물·머리카락·그림자 질감은 그대로 남는다)
  3) 사진을 표지 위치(k, left, top)에 놓은 2160x2160 타일로 굽는다.

  python3 cover_bg.py <사진> <출력.jpg> --k 1300 --left -40 --top -110 --bg0 "#e4e1ea" --bg1 "#eeebf3"

  --k        사진 한 변을 1080 캔버스에서 몇 px 로 놓을지 (정사각 사진 기준)
  --left/top 사진 왼쪽 위 모서리의 캔버스 좌표(px, 음수 가능)
  --bg0/bg1  배경 위쪽 색 / 캔버스 높이의 --mid(기본 0.6) 지점부터 아래쪽 색. qa.css 테마 값과 같게 준다
  --feather  사진 변이 캔버스 안쪽에 놓일 때 그 변을 흐리는 폭(px, 기본 60)
  --flip     좌우 반전
  --debug    배경으로 판정한 영역을 <출력>_mask.jpg 로 저장

필요: numpy, pillow, opencv-python-headless
"""
import argparse

import cv2
import numpy as np
from PIL import Image


def hex2rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def feats(x, y):
    return [np.ones_like(x), x, y, x * x, x * y, y * y, x ** 3, x * x * y, x * y * y, y ** 3]


def border_connected(mask):
    """mask(bool) 중 위·왼쪽·오른쪽 테두리에 닿은 연결 영역만 남긴다(아래쪽은 인물 몸이 닿으므로 제외)."""
    n, lab = cv2.connectedComponents(mask.astype(np.uint8), connectivity=4)
    keep = np.zeros(n, bool)
    for edge in (lab[0, :], lab[:, 0], lab[:, -1]):
        keep[np.unique(edge)] = True
    keep[0] = False
    return keep[lab]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--k", type=float, required=True)
    ap.add_argument("--left", type=float, required=True)
    ap.add_argument("--top", type=float, required=True)
    ap.add_argument("--bg0", required=True); ap.add_argument("--bg1", required=True)
    ap.add_argument("--mid", type=float, default=0.6)
    ap.add_argument("--size", type=int, default=2160)
    ap.add_argument("--t0", type=float, default=9.0, help="이 값보다 배경과 가까우면 완전한 배경")
    ap.add_argument("--t1", type=float, default=26.0, help="이 값보다 멀면 인물")
    ap.add_argument("--feather", type=float, default=60, help="사진 변이 캔버스 안쪽에 있을 때 흐리는 폭(px)")
    ap.add_argument("--flip", action="store_true")
    ap.add_argument("--debug", action="store_true")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGB")
    if a.flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    I = np.asarray(im, dtype=np.float32)
    H, W, _ = I.shape

    # ── 1) 배경 추정 ──
    # (a) 저해상도에서 3차 다항식으로 대략의 배경을 잡고
    n = 384
    small = np.asarray(im.resize((n, n), Image.BILINEAR), dtype=np.float32)
    ys, xs = np.mgrid[0:n, 0:n].astype(np.float32)
    xn, yn = xs / (n - 1) * 2 - 1, ys / (n - 1) * 2 - 1
    F = np.stack([f.ravel() for f in feats(xn, yn)], 1)
    frame = (ys < n * .10) | (xs < n * .08) | (xs > n * .92)
    med = np.median(small[frame], 0)
    mask = frame & (np.abs(small - med).max(2) < 30)
    for it in range(4):
        coef = np.linalg.lstsq(F[mask.ravel()], small.reshape(-1, 3)[mask.ravel()], rcond=None)[0]
        poly = (F @ coef).reshape(n, n, 3)
        res = np.linalg.norm(small - poly, axis=2)
        mask = border_connected(res < (16 if it < 2 else 11))
        if mask.sum() < 500:
            raise SystemExit("배경을 찾지 못했습니다. 단색 배경 사진인지 확인하세요.")
    # (b) 배경 픽셀만 넓게 흐려(정규화 블러) 모서리 비네팅·조명 얼룩까지 따라가는 배경 지도를 만든다
    mask = border_connected(res < 24)
    k3 = np.ones((3, 3), np.uint8)
    Bl = poly
    for it in range(3):
        m = cv2.erode(mask.astype(np.uint8), k3, iterations=2).astype(np.float32)
        sig = n * (.035 if it < 2 else .025)
        den = cv2.GaussianBlur(m, (0, 0), sig)
        num = cv2.GaussianBlur(small * m[..., None], (0, 0), sig)
        w = np.clip(den / .25, 0, 1)[..., None]
        Bl = w * (num / np.maximum(den, 1e-4)[..., None]) + (1 - w) * poly
        res = np.linalg.norm(small - Bl, axis=2)
        mask = border_connected(res < 13)

    # ── 2) 원본 해상도에서 배경 정도 계산 ──
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    B = cv2.resize(Bl, (W, H), interpolation=cv2.INTER_CUBIC)
    D = np.linalg.norm(I - B, axis=2)
    D = cv2.GaussianBlur(D, (0, 0), 1.2)
    soft = np.clip((a.t1 - D) / (a.t1 - a.t0), 0, 1)
    soft = soft * soft * (3 - 2 * soft)
    region = border_connected(D < a.t1).astype(np.float32)
    region = cv2.GaussianBlur(region, (0, 0), 2.0)
    alpha = soft * region

    # ── 3) 목표 배경(캔버스 좌표의 세로 그라데이션) ──
    c0, c1 = hex2rgb(a.bg0), hex2rgb(a.bg1)

    def base_at(ty):
        t = np.clip(ty / (1080 * a.mid), 0, 1)[..., None]
        return c0 * (1 - t) + c1 * t

    tile_y = a.top + (yy + .5) * (a.k / H)
    out = np.clip(I + alpha[..., None] * (base_at(tile_y) - B), 0, 255).astype(np.uint8)

    # ── 4) 캔버스(2배)로 굽기 ──
    s = a.size / 1080
    canvas_y = (np.mgrid[0:a.size, 0:a.size][0].astype(np.float32) + .5) / s
    canvas = Image.fromarray(np.clip(base_at(canvas_y), 0, 255).astype(np.uint8))
    side = (round(a.k * s), round(a.k * H / W * s))
    px, py = round(a.left * s), round(a.top * s)
    # 사진이 캔버스보다 작게 놓여 가장자리가 캔버스 안에 들어오면(어깨가 잘린 선이 보일 수 있다) 그 변만 부드럽게 흐린다
    m = np.ones((side[1], side[0]), np.float32)
    f = max(1, round(a.feather * s))
    ramp = np.clip(np.arange(max(side)) / f, 0, 1).astype(np.float32)
    if px > 0: m *= ramp[:side[0]][None, :]
    if px + side[0] < a.size: m *= ramp[:side[0]][::-1][None, :]
    if py > 0: m *= ramp[:side[1]][:, None]
    if py + side[1] < a.size: m *= ramp[:side[1]][::-1][:, None]
    canvas.paste(Image.fromarray(out).resize(side, Image.LANCZOS), (px, py), Image.fromarray((m * 255).astype(np.uint8)))
    if a.out.lower().endswith((".jpg", ".jpeg")):
        canvas.save(a.out, quality=95, subsampling=0)
    else:
        canvas.save(a.out)
    if a.debug:
        Image.fromarray((alpha * 255).astype(np.uint8)).resize((800, 800)).save(a.out.rsplit(".", 1)[0] + "_mask.jpg", quality=85)
    shift = (base_at(tile_y) - B)[alpha > .98]
    print(f"✓ {a.out}  배경 판정 {alpha.mean() * 100:.0f}%  평균 보정 {shift.mean(0).round(1).tolist()}  최대 {np.abs(shift).max():.0f}")


if __name__ == "__main__":
    main()
