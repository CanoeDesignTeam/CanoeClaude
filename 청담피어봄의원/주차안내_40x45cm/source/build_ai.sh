#!/bin/sh
# v3 PNG/PDF 와 같은 레이아웃으로 레이어 살린 .ai 생성 (텍스트는 Pretendard 아웃라인)
# 필요: pip install uharfbuzz fonttools zstandard, Pretendard OTF 폴더, Illustrator 30.6 빈 CMYK 템플릿
#   템플릿: https://raw.githubusercontent.com/kenny-t-vo/hidden-lines/HEAD/adobe/illustrator/template/kit-template.ai
#   → python3 -I extract_ai_template.py kit-template.ai template.txt
# 사용: sh build_ai.sh TEMPLATE_TXT FONT_DIR
set -e
cd "$(dirname "$0")"
for v in A B; do
  node measure.js $v > /tmp/pieobom_layout_$v.json
  python3 -I build_ai.py /tmp/pieobom_layout_$v.json "$1" "$2" "../2026-12-15_청담피어봄_주차안내_40x45cm_${v}_v3.ai" PIEOBOM_Cheongdam_Parking_$v
done
