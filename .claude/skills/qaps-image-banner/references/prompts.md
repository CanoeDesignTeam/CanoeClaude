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
