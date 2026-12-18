# 이달의 아몽PICK — SNS 피드 템플릿 (1080×1350)

- 시안 A `a_ticket.html` 픽 티켓 — 사진칸 904×372 (약 2.4:1, 양쪽 눈 가로형)
- 시안 B `b_report.html` 관찰 리포트 — 사진칸 940×360 (약 2.6:1, 양쪽 눈 가로형)
- 시안 C `c_award.html` 어워드(라벤더 배경) — 사진칸 912×384 (약 2.4:1, 양쪽 눈 가로형)
  - 퍼플 배경 버전: `c_award_purple.html` (c_award.html + 하단 오버라이드 스타일)

폰트: Pretendard만 사용 (Medium~Black)

컬러: #5F4A8B(메인 퍼플) · #B597DF(라벤더) · #F6F0E0(크림) · #FFFFFF · #000000 — 이 5색만 사용 (로고도 #5F4A8B·화이트 단색)

## 매달 교체하는 곳
- `1월` → 해당 월, 수술명 칩, 포인트 문구 2줄
- 사진: `<div class="ph" ...>` 안에 `<img src="img/파일.jpg">` 넣기 (object-fit: cover)

## 출력
```
node render.js a_ticket.html b_report.html c_award.html   # → ../*.png
```
