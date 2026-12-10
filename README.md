# 2026 一脈 소식지 (제주제일고등학교 총동문회)

- 본판 주소: https://chongha5-lgtm.github.io/ilmack/
- 연습판 주소: https://chongha5-lgtm.github.io/ilmack/beta/  ← 오른쪽 위에 빨간 "연습판" 표시

## 고치는 순서
1. 소식지 원본(`/mnt/project-files/2026-newsletter/`)을 고칩니다.
2. 연습판에 올립니다. 본판 주소는 바뀌지 않습니다.

       bash tools/update.sh

3. 회장님·회장단이 연습판 주소에서 확인합니다.
4. 회장님이 **"본판 반영"** 이라고 하시면 그때만:

       bash tools/publish.sh

   연습판 내용이 본판 주소로 그대로 옮겨지고, "연습판" 표시는 빠집니다.

## 참고
- 연습판은 본판 페이지 어디에도 링크되지 않으며, 검색에도 안 나오게 해 두었습니다.
- `update.sh` 는 페이지가 쓰는 사진·영상만 복사하고, 유튜브 영상을 페이지 안에서 바로 재생되게 바꿉니다.
- 만만장학금(`2026-manman/`)·자랑스런 일고인(`2026-pride/`) 페이지도 함께 연습판으로 갱신되고, 본판 반영 때 같이 옮겨집니다.
- 반영까지 1~2분 걸립니다.

## 연습판2 (새 화면 시험용)
- 주소: https://chongha5-lgtm.github.io/ilmack/beta2/  (본판·연습판은 그대로, 사진·영상은 `beta/` 것을 함께 씀)
- 만들기: `python3 -I tools/build-beta2.py`  (`beta/index.html` 을 읽어 `beta2/index.html` 생성)
- 바뀐 점: 맨 위 고정 메뉴 7개, 짧은 카드(폰 2열/PC 3열), 누르면 팝업, ▶ 표시는 바로 재생, 一脈 행사, 올해의 자랑, 함께한 마음
- 디자인 비교(같은 내용, 새 옷): 2안 `beta2b/`(맑은 앱 느낌), 3안 `beta2c/`(따뜻한 잡지 느낌). 모두 `python3 -I tools/build-beta2.py` 로 한 번에 만듭니다.

## 화면이 안 바뀔 때
- 병합 후 1~2분이 지나도 새 화면이 안 보이면 GitHub의 [Actions](https://github.com/chongha5-lgtm/ilmack/actions) 에서 맨 위 "pages build and deployment" 상태를 봅니다. 빨간 X면 "Re-run failed jobs", "대기 중"이 오래가면 작은 수정을 새로 병합해 새 배포를 시작합니다.

## 연습판2 총동문회 자료실 (beta2b/archive/ 등)
졸업생 수 그래프, 역대 총동문회장(사진은 교체 예정), 만만장학금 현황을 한 페이지에 모은 자료실입니다. 소식지 첫머리 숫자 칸과 메뉴에서 연결됩니다. `python3 tools/build-beta2.py` 로 함께 만들어집니다.

## 본판 반영 (2026-12-10)
- 연습판2 2안을 본판(루트)에 반영했습니다. 맛집 지도는 제외, 방문 통계는 본판 것을 유지했습니다.
- 이전 본판은 `old-2026-12-10/index.html`(주소 `/ilmack/old-2026-12-10/`)과 git 태그 `honpan-backup-20261210` 에 보관되어 있습니다.
- 본판 생성: `python3 tools/build-beta2.py && python3 tools/publish-honpan.py`
