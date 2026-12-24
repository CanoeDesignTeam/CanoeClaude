#!/usr/bin/env python3
"""세트 3장을 인스타그램 프로필 그리드(3:4 썸네일)처럼 나란히 붙인 미리보기를 만든다.

정방형(1080x1080)으로 올린 게시물은 그리드에서 가운데 3:4(810x1080)만 보인다.
세트 3장의 배경이 하나로 이어져 보이는지, 글자가 잘리지 않는지 이 미리보기로 확인한다.

  python3 grid_preview.py <출력.jpg> <1번.png> <2번.png> <3번.png> [--gap 6] [--ratio 0.75]

인스타 그리드는 최신 게시물이 왼쪽이다. 표지가 왼쪽에 오게 하려면 3번 → 2번 → 표지 순으로 올린다.
필요: pillow
"""
import argparse

from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("tiles", nargs="+")
ap.add_argument("--gap", type=int, default=6)
ap.add_argument("--ratio", type=float, default=0.75, help="썸네일 가로/세로 비(3:4 = 0.75, 4:5 = 0.8, 1:1 = 1)")
a = ap.parse_args()

tiles = []
for p in a.tiles:
    im = Image.open(p).convert("RGB"); w, h = im.size
    cw = min(w, round(h * a.ratio)); x = (w - cw) // 2
    tiles.append(im.crop((x, 0, x + cw, h)))
H = tiles[0].height
sheet = Image.new("RGB", (sum(t.width for t in tiles) + a.gap * (len(tiles) - 1), H), "white")
x = 0
for t in tiles:
    sheet.paste(t.resize((round(t.width * H / t.height), H)), (x, 0)); x += t.width + a.gap
sheet.save(a.out, quality=92)
print("✓", a.out, sheet.size)
