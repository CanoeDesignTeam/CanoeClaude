#!/usr/bin/env python3
"""투명 배경으로 한 장에 여러 개 생성한 아이콘·배지를 낱개 PNG 로 나눈다.

나노바나나3 에 `background: transparent` 로 "아이콘 3개를 한 줄로", "2x2 로 4개" 처럼 한 번에 받으면
크레딧을 아낄 수 있다. 이 스크립트는 알파(투명도)가 비어 있는 가로·세로 틈을 찾아 줄 → 칸 순서로 자른다.

  python3 split_alpha.py <원본.png> <출력폴더>/<이름> [--size 600] [--pad 0.06] [--expect 4]

  → <출력폴더>/<이름>_1.png, _2.png … (왼쪽 위부터 읽는 순서, 정사각 캔버스 가운데 정렬)

필요: numpy, pillow
"""
import argparse

import numpy as np
from PIL import Image


def runs(profile, min_len, min_gap):
    """profile(bool 1차원)에서 True 구간을 찾는다. min_gap 보다 좁은 틈은 이어 붙인다."""
    out, start, gap = [], None, 0
    for i, v in enumerate(profile):
        if v:
            if start is None:
                start = i
            gap = 0
        elif start is not None:
            gap += 1
            if gap > min_gap:
                out.append((start, i - gap + 1)); start, gap = None, 0
    if start is not None:
        out.append((start, len(profile) - gap))
    return [r for r in out if r[1] - r[0] >= min_len]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out_prefix")
    ap.add_argument("--size", type=int, default=600, help="출력 한 변(px)")
    ap.add_argument("--pad", type=float, default=0.06, help="여백 비율")
    ap.add_argument("--expect", type=int, default=0, help="기대 개수(다르면 오류)")
    ap.add_argument("--thr", type=int, default=24, help="이 알파값보다 진해야 그림으로 본다")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGBA")
    al = np.asarray(im)[..., 3] > a.thr
    H, W = al.shape
    boxes = []
    for y0, y1 in runs(al.any(1), H * .04, H * .02):
        for x0, x1 in runs(al[y0:y1].any(0), W * .04, W * .02):
            ys = np.where(al[y0:y1, x0:x1].any(1))[0]
            boxes.append((x0, int(y0 + ys.min()), x1, int(y0 + ys.max()) + 1))
    if a.expect and len(boxes) != a.expect:
        raise SystemExit(f"조각 {len(boxes)}개를 찾았습니다(기대 {a.expect}개). 원본의 간격을 확인하세요: {boxes}")
    side = max(max(b[2] - b[0], b[3] - b[1]) for b in boxes)       # 모든 조각을 같은 배율로
    scale = a.size * (1 - 2 * a.pad) / side
    for i, b in enumerate(boxes, 1):
        piece = im.crop(b)
        piece = piece.resize((max(1, round(piece.width * scale)), max(1, round(piece.height * scale))), Image.LANCZOS)
        canvas = Image.new("RGBA", (a.size, a.size), (0, 0, 0, 0))
        canvas.alpha_composite(piece, ((a.size - piece.width) // 2, (a.size - piece.height) // 2))
        canvas.save(f"{a.out_prefix}_{i}.png")
        print(f"✓ {a.out_prefix}_{i}.png  원본 영역 {b}")


if __name__ == "__main__":
    main()
