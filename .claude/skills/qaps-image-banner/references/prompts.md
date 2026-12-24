# 생성 프롬프트 요령 (나노바나나3 · 2K)

`generate_image_batch` 로 한 번에 보낸다. 공통 파라미터:

```json
{ "model": "nano_banana_3", "resolution": "2k", "aspect_ratio": "1:1", "use_case": "portrait_fashion" }
```

- 모델컷 `use_case: "portrait_fashion"`, 도해·아이콘 `"info_ui"`, 일러스트 `"illustration"`
- 참고 그림이 있으면 `medias: [{ "role": "image_references", "value": "<media_id>" }]`

## 프롬프트에 꼭 넣는 것

1. **용도와 톤** — `Photorealistic high-end beauty editorial portrait for a premium Korean aesthetic clinic advertisement.`
2. **인물** — 나이대, 머리 모양, 고개 방향, 표정. 시술 부위가 드러나는 포즈(턱선이면 턱을 살짝 들고 머리를 묶는다).
   `luminous dewy skin with real natural texture, minimal makeup` — 과보정 방지. 중년 모델은 `natural fine lines kept visible`.
3. **배경** — `seamless very light <색> studio backdrop, completely plain`. 색은 세트 키컬러의 옅은 톤.
4. **구도** — 글자가 들어갈 자리를 말로 비워 둔다. 이게 빠지면 합성 때 글자가 얼굴을 덮는다.
   - 가운데 표지: `face horizontally centred in the upper two-thirds … shoulders fill the lower third (the lower third will later be covered by a colour gradient and headline)`
   - 옆 배치 표지: `positioned in the right half … the whole upper-left area is clean empty backdrop reserved for headline copy … kept away from the right edge`
   - 필 카드: `standing in the left third, in side profile facing right … the right half of the frame is nothing but clean empty backdrop reserved for text`
   - 여백을 너무 넉넉히 받으면 표지가 휑해 보인다(2026-12-16 피드백). 원본 구도와 상관없이 합성할 때 모델을
     1.25~1.35배로 키워 얼굴 폭을 캔버스의 40~45%로 맞춘다. 새로 생성할 때는 `tight head-and-shoulders close-up,
     the face fills about 45% of the frame width`처럼 처음부터 크게 받으면 확대로 인한 화질 손실이 없다.
5. **금지** — `No text, no letters, no logo, no watermark, no graphic elements.`

## 2026-12-16 작업에서 쓴 프롬프트 (그대로 고쳐 쓰면 된다)

**가운데 표지 (원데이 나비 리프팅)**
> Photorealistic high-end beauty editorial portrait for a premium Korean aesthetic clinic advertisement. A Korean woman in her early 30s, elegant and natural, dark brown hair pulled back into a neat low bun with a few soft loose strands, head turned three-quarter toward the left of the frame with her chin slightly lifted, showing a smooth, firm, cleanly defined jawline and lifted cheek contour. Calm confident soft closed-mouth smile, luminous dewy skin with real natural skin texture and fine pores, minimal natural makeup, bare shoulders with a thin ivory camisole strap. Background: seamless warm ivory-beige studio backdrop, completely plain. Soft diffused frontal key light with a gentle warm rim light. Composition: square frame; her head and face sit in the horizontal center and in the upper two-thirds of the frame, face fully visible and uncropped with a little headroom above the hair; neck, collarbone and shoulders fill the lower third (the lower third will later be covered by a colour gradient and headline, so nothing important there). The top-left corner is clean empty backdrop. Shot on an 85mm lens, shallow depth of field, ultra detailed. Colour palette: warm ivory, champagne, soft bronze. No text, no letters, no logo, no watermark, no graphic elements.

**옆 배치 표지 (안면거상술, 50대 후반)**
> Photorealistic high-end beauty portrait for a premium Korean aesthetic clinic advertisement about facelift surgery for mature patients. A refined, elegant Korean woman in her late 50s, hair styled in a chic low chignon, positioned in the right half of the square frame, face in three-quarter view turned toward the left, with a smooth firm facial contour and a clean jawline for her age, natural fine lines kept visible, a confident serene closed-mouth smile, eyes toward the camera. She wears a soft rose-beige silk blouse and a small pearl earring. Healthy luminous skin with real texture, not over-retouched. Background: seamless pale rose-beige studio backdrop, completely plain. Soft diffused light. Composition: square frame; the whole upper-left area of the frame is clean empty backdrop reserved for headline copy; her face sits in the upper-middle right of the frame, fully visible and not cropped, kept away from the right edge; neck and shoulders fill the bottom third (the bottom third will later be covered by a deep wine-burgundy gradient and a headline). Shot on an 85mm lens, shallow depth of field, ultra detailed. No text, no letters, no logo, no watermark, no graphic elements.

**사진 띠 (21:9, 턱선 클로즈업)**
> Photorealistic ultra-wide beauty close-up for a premium Korean aesthetic clinic advertisement. Side profile of a Korean woman in her early 30s facing left, framed from the cheekbone and nose down to the collarbone, chin slightly lifted, showing a clean, firm, elegantly defined jawline and a smooth long neck. Hair tied back so the ear and the whole jawline are fully exposed. Her fingertips lightly touch the skin just below the jaw angle near the ear. … Composition: ultra-wide banner; the subject is placed in the horizontal centre of the frame with generous empty plain backdrop on both the left and the right sides. No text, no letters, no logo, no watermark, no graphic elements.

**콜아웃용 도해 (참고 그림 첨부, 글자 없이)**
> Use the reference image only as a composition and concept guide and create a new, clean, photorealistic medical-beauty infographic base image WITHOUT any text. A Korean woman in her late 20s in front view, head tilted back with her chin raised … Painted softly onto her skin: a translucent warm-yellow highlighted zone under the chin (submental fat) outlined by a thin white dashed curve, and a translucent rose-red highlighted zone on one side of the neck showing the vertical fibres of the platysma muscle. Three circular inset illustrations with thin white borders, each connected to the relevant spot by a thin dark line ending in a small dot: (1) … (2) … (3) … Composition: square frame; the woman is centred; all three circular insets sit well inside the frame, clearly away from the left and right edges, and there is clean empty backdrop directly beneath each circle where a caption will be added later. Absolutely no text, no letters, no numbers, no labels, no check marks, no caption boxes, no logo, no watermark.

→ 받은 뒤 원 위치를 보고 `.callout` 좌표를 맞춘다. 그림은 가로 864px로 줄여 넣어야 라벨이 안전영역에 들어온다.

**시술 일러스트 (참고 그림 첨부, 절개선 표시)**
> Recreate the reference illustration as a refined, high-resolution medical-beauty illustration without any text. Soft semi-realistic digital painting of a woman's lower face and neck in three-quarter side view facing left … A neat cutaway window on the cheek reveals the yellow fat layer at its edge and the pink SMAS and muscle layer beneath, with three soft arrows pointing upward and backward toward the ear to show the lifting direction. Add a clearly visible facelift incision line drawn as a thin, crisp red dashed line: it starts inside the temple hairline above the ear, runs down closely along the front edge of the ear, curves around under the earlobe … elegant and gentle, no blood, no surgical tools. No text, no letters, no labels, no numbers, no logo, no watermark.

→ "절개선" 같은 라벨은 합성 단계에서 SVG 선 + `.callout` 으로 붙인다.

**아이콘 4종 (한 장에 2×2로 받아 잘라 쓴다)**
> A set of four minimalist beauty-clinic line icons arranged in a clean 2x2 grid on a pure white background. One consistent style for all four: thin uniform rounded outline strokes in deep wine-burgundy (#6B2D3C) with a few soft pale rose-beige flat fills … Each icon is centred in its own quadrant with generous white space around it and no frame. Top-left icon: … Top-right icon: … Bottom-left icon: … Bottom-right icon: … No text, no letters, no numbers, no labels, no borders, no shadows.

→ 선 색은 세트 키컬러로 지정한다. 사분면별로 잘라 `whiten.py`로 배경을 정리한 뒤 흰 카드에 넣는다.

## 2026-12-24 수정 작업에서 쓴 프롬프트 (병원 수정 가이드 반영)

공통: 아이콘·배지·오려 쓸 일러스트는 `"background": "transparent", "output_format": "png"` 로 받는다(2K 0.75크레딧 그대로).
한 장에 여러 개를 받았으면 `scripts/split_alpha.py` 로 나눈다. 이전 생성물을 고칠 때는 `medias` 의 `value` 에 그 job id 를 넣어도 된다.

**표지 모델 눈가 보정 (기존 모델컷 편집, `use_case: "edit"`)** — "모델 눈밑 사진이 너무 주름이 많아요" 대응.
"주름을 조금 줄여" 수준으로 쓰면 거의 안 바뀐다. 표정(눈웃음)을 풀고 나이대를 낮추라고 해야 눈밑이 펴진다.
> Edit the reference photo. Keep the same woman and identity, the same wavy shoulder-length dark brown hair, the same ivory silk blouse, the same framing, the same soft studio lighting and the same plain pale sage-green backdrop, but make her look about ten years younger and beautifully cared for, like an elegant woman in her early 40s after successful upper and lower eyelid surgery. Her expression is calm and relaxed with only a very slight closed-mouth smile, so no smile creases form around the eyes. The under-eye area is completely smooth, firm, plump and bright: no wrinkles, no fine lines, no eye bags, no dark circles. No crow's feet at the outer eye corners. Smooth, lifted upper eyelids with a clean natural double-eyelid crease and bright, clear, open eyes. Smooth forehead and softened smile lines. Healthy luminous skin that still shows real fine pores and natural texture - not plastic, not airbrushed, not blurred. Photorealistic, 85mm lens, shallow depth of field, ultra detailed. No text, no letters, no logo, no watermark, no graphic elements.

→ 받은 뒤 눈가(x 28~72%, y 24~46%)를 확대해 원본과 나란히 비교한다. 남은 잔주름은 `scripts/soften_region.py` 로 눈밑·눈꼬리만 정리한다.

**시술 효과 일러스트 (16:9, 참고 그림 첨부)** — "지방, 근육층 일러는 없애주시고 그냥 피부 위로 화살표"
> Use the reference image as the guide for composition and style, and recreate it as a clean high-resolution beauty illustration without any text. Soft photo-like semi-realistic rendering of a woman's lower face in side three-quarter view facing left, framed from the tip of the nose down to the upper neck: nose tip, lips, chin, a firm clean jawline, the cheek, the whole ear and dark brown hair pulled back behind the ear. Smooth, healthy, luminous skin only - absolutely no anatomy cutaway, no fat layer, no muscle layer, no SMAS layer shown. On the skin of the cheek, three elegant soft white translucent curved arrows sweep from the jawline and lower cheek upward and backward toward the ear, showing the lifting direction, with a very subtle soft pink glow on the lifted cheek area. A thin, delicate dashed rose-red line follows the front edge of the ear, from the hairline at the temple down along the front of the ear and curving around under the earlobe, marking the facelift incision line. Background: seamless very pale rose-beige, completely plain. Wide composition with the face on the left and centre and the ear right of centre, calm empty space at the lower right. Refined, gentle, premium aesthetic-clinic look. No text, no letters, no labels, no callout boxes, no numbers, no logo, no watermark.

→ 참고 그림이 카드 모양이면 결과도 흰 테두리 카드로 나온다. 테두리 안쪽만 잘라(가로 5~95.5%, 세로 5.5~94.5%) 둥근 프레임에 넣는다.

**원인 설명 일러스트 (1:1, 투명 배경, 참고 그림 첨부)** — 모델 사진 + 원형 인서트를 "일러스트로 수정"
> Use the reference image as the guide for the idea and recreate it as a refined, high-resolution medical-beauty illustration without any text. Soft semi-realistic digital painting of a woman's lower face and neck in exact side profile facing left, framed from the nose and lips down to the collarbone and the top of the shoulder, dark hair pulled back so the ear and the jawline are fully visible. She has a mild double chin. A soft translucent anatomical overlay on the area under the chin and down the front of the neck shows three clearly distinguishable layers: (1) a soft yellow layer of fat under the chin; (2) slightly loose, sagging skin and tissue along the lower jawline, shown as a soft peach-pink layer; (3) the platysma neck muscle shown as a band of fine pink-red fibres running down the side and front of the neck. Gentle and elegant, not gory, no blood, no surgical tools. Clean soft shading, warm natural skin tones with a faint pale lavender ambience. The subject is placed in the left and centre of the square frame, leaving the right third empty. Isolated subject on a fully transparent background with clean soft edges. No text, no letters, no labels, no leader lines, no callout boxes, no numbers, no logo, no watermark.

→ `.bg-set` 과 `.grad-bottom` 사이에 깔면 어깨가 밴드 속으로 자연스럽게 사라진다. 라벨은 오른쪽에 `.callout.dot` + SVG 선·점으로 붙인다.

**원형 배지 3개 (21:9, 투명 배경, 참고 그림 첨부)**
> A set of exactly three round icon badges in one horizontal row, evenly spaced with clear gaps between them, in the same style as the reference image. Each badge is a perfect circle filled with a soft deep-purple gradient (from #5e3a7e to #9278b8) with a subtle glossy highlight on the upper left, and contains one clean white line icon with consistent stroke weight: (1) left badge: … (2) centre badge: … (3) right badge: … Minimal, elegant, premium aesthetic-clinic style. Fully transparent background around the three badges. No text, no letters, no numbers, no labels, no dividers, no logo, no watermark.

**선 아이콘 4개 (1:1, 2×2, 투명 배경)**
> A set of exactly four minimal line icons of a single human eye, arranged in a neat 2 by 2 grid with generous empty space between them. Thin, even, rounded strokes in deep green (#3d6052), flat, no fill, no shading, no background shapes, all four icons the same size and style: (1) top-left: … (2) top-right: … (3) bottom-left: … (4) bottom-right: … Simple, consistent, elegant medical-clinic icon style. Fully transparent background. No text, no letters, no numbers, no labels, no frames, no logo, no watermark.

→ 색은 세트 키컬러 hex 로 지정한다. `split_alpha.py --expect 4` 로 나누면 네 개가 같은 배율로 잘린다.
