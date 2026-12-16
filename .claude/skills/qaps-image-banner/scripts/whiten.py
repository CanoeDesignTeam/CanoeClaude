#!/usr/bin/env python3
"""흰 배경 이미지(아이콘·도해 등)의 배경을 '완전한 흰색'으로 정리한다.

생성 이미지나 홈페이지 이미지는 배경이 #FDFBF8 처럼 살짝 누렇거나 얼룩져 있어서,
틴트 배경 위에 mix-blend-mode:multiply 로 올리거나 흰 카드에 넣으면 네모난 자국이 보인다.
네 모서리에서 배경색을 재서 그 색이 흰색이 되도록 밝기를 맞춘다.

    python3 whiten.py <입력> <출력.png> [--soft 12]

--soft : 흰색 근처(255-soft 이상)를 흰색으로 밀어 올리는 범위. 기본 12.
"""
import sys
import numpy as np
from PIL import Image

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    soft = 12
    if "--soft" in sys.argv:
        soft = int(sys.argv[sys.argv.index("--soft") + 1])
        args = [a for a in args if a != str(soft)]
    src, dst = args[:2]
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    h, w, _ = im.shape
    k = max(8, min(h, w) // 40)
    corners = np.concatenate([im[:k, :k].reshape(-1, 3), im[:k, -k:].reshape(-1, 3), im[-k:, :k].reshape(-1, 3), im[-k:, -k:].reshape(-1, 3)])
    bg = np.median(corners, axis=0)
    out = im * (255.0 / np.maximum(bg, 1))
    lo = 255.0 - soft
    out = np.where(out >= lo, 255.0, out * (255.0 / lo))  # 흰색 근처를 흰색으로
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst)
    print(f"{src} -> {dst}  배경색 {tuple(int(v) for v in bg)} -> 흰색")

if __name__ == "__main__":
    main()
