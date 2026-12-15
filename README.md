# 2026 一脈 소식지 (제주제일고등학교 총동문회)

- 본판 주소: https://chongha5-lgtm.github.io/ilmack/
- 연습판 주소: https://chongha5-lgtm.github.io/ilmack/beta/  ← 오른쪽 위에 빨간 "연습판" 표시

## 주소는 두 곳만 (2026-12-15 정리)
- **연습판** `/ilmack/beta/` : 본판과 같은 화면(2안). 고치는 곳은 여기 하나입니다. 소식지(2026), `2025/`, `archive/`(총동문회 자료실), `manman/`, `pride/`, `matjip/`(맛집 지도).
- **본판** `/ilmack/` : 동문들이 보는 곳. "본판 반영"이라고 할 때만 바꿉니다.
- 예전 주소 `beta2/`, `beta2b/`, `beta2c/`, `old-2026-12-10/` 는 내용을 지우고 **대기 중**입니다. 누르면 연습판으로 넘어갑니다. 옛 내용은 git 기록에 남아 있습니다.

## 고치는 순서
1. 소식지 원본(`/mnt/project-files/2026-newsletter/`)을 고치고 연습판에 올립니다.

       bash tools/update.sh

   원본은 `src/` 에 들어가고, `tools/build-beta2.py` → `tools/publish-beta.py` → `tools/build-2025.py` 가 본판과 같은 화면으로 만들어 `beta/` 에 놓습니다. (`_gen/` 은 중간 결과라 저장소에 올리지 않습니다.)
2. 연습판 주소에서 확인합니다.
3. 기범이 **"본판 반영"** 이라고 하면 그때만:

       python3 -I tools/publish-honpan.py

   연습판(`beta/`)의 소식지·2025판·자료실·만만장학금·자랑스런 일고인이 본판 주소로 옮겨지고 "연습판" 표시는 빠집니다. 맛집 지도는 연습판에만 있고, 기범 승인 후에만 본판에 올립니다. 방문 통계는 본판 것을 그대로 둡니다.

## 참고
- `archive/`(자료실)·`manman/` 은 손으로 고친 숫자·사진이 들어 있어서 본판 파일을 바탕으로 만듭니다(메뉴: 소식지 · 졸업생 수 · 역대 회장 · 연회비 · 만만장학금).
- 2025판은 `python3 -I tools/build-2025.py` 로 만듭니다(원고는 `tools/build-2025.py` 안의 목록). 맨 위 연도 버튼 2026 | 2025, 내년엔 2027을 더하면 됩니다.
- 연습판은 어느 페이지에서도 링크되지 않고 검색에도 안 나오게 해 두었습니다.

## 화면이 안 바뀔 때
- 병합 후 1~2분이 지나도 새 화면이 안 보이면 GitHub의 [Actions](https://github.com/chongha5-lgtm/ilmack/actions) 에서 맨 위 "pages build and deployment" 상태를 봅니다. 빨간 X면 "Re-run failed jobs", "대기 중"이 오래가면 작은 수정을 새로 병합해 새 배포를 시작합니다.
