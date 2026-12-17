# 이달의 아몽PICK — SNS 피드 템플릿 (1080×1350)

- 시안 A `a_ticket.html` 픽 티켓 (퍼플 배경 + 티켓 카드, 아몽이 빼꼼)
- 시안 B `b_report.html` 관찰 리포트 (모눈 배경, 돋보기 아몽이, 체크 포인트)
- 시안 C `c_award.html` 어워드 (리본·방사광, 점프 아몽이 + 말풍선)

컬러: #914099(로고 퍼플) · #BA68AB(로고 오키드) · #531450(플럼) · #F1E6F0 / #E9D8E7(라일락) · #FAF6F9 · #FFFFFF · #2D1F2B(본문)

## 매달 교체하는 곳
- `1월` → 해당 월, 수술명 칩, 포인트 문구 2줄
- 사진: `<div class="ph" ...>` 안에 `<img src="img/파일.jpg">` 넣기 (object-fit: cover)

## 출력
```
node render.js a_ticket.html b_report.html c_award.html   # → ../*.png
```
