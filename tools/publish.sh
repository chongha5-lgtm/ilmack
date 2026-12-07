#!/usr/bin/env bash
# 본판 반영: 연습판(beta/)에서 확인한 소식지를 본판 주소로 그대로 옮깁니다.
# 회장님이 "본판 반영"이라고 하셨을 때만 실행하세요.
# 사용: bash tools/publish.sh
# 결과: https://chongha5-lgtm.github.io/ilmack/  (연습판 배지는 빠지고, 내용은 연습판과 같아짐)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
BR="$(git rev-parse --abbrev-ref HEAD)"
git pull -q --no-rebase origin "$BR" || true
[ -f beta/index.html ] || { echo "연습판이 없습니다. 먼저 bash tools/update.sh"; exit 1; }

# 연습판에 있는 것만 본판 쪽으로 교체 (본판 쪽에만 있는 다른 페이지는 건드리지 않음)
for item in index.html watch.html thumb.jpg img vid manman pride matjip; do
  [ -e "beta/$item" ] || continue
  rm -rf "./$item"
  cp -r "beta/$item" "./$item"
done
# 연습판 표시(배지·검색 제외·연습판 링크) 제거
for p in index.html manman/index.html pride/index.html matjip/index.html; do
  [ -f "$p" ] && python3 -I tools/beta-mark.py strip "$p"
done
[ -d matjip/s ] && find matjip/s -name index.html -exec sed -i 's#github.io/ilmack/beta/matjip/#github.io/ilmack/matjip/#g; s#<meta name="robots" content="noindex,nofollow">##' {} +
grep -l 'BETA-->' index.html manman/index.html pride/index.html matjip/index.html 2>/dev/null && { echo "연습판 표시가 남아 있어 중단합니다"; exit 1; }
touch .nojekyll

[ "${NO_PUSH:-}" = 1 ] && { echo "NO_PUSH: 복사만 했습니다"; exit 0; }
git add -A index.html watch.html thumb.jpg img vid manman pride matjip .nojekyll
if git diff --cached --quiet; then echo "본판이 이미 연습판과 같습니다"; exit 0; fi
git commit -q -m "본판 반영 $(date +%Y-%m-%d) (연습판 → 본판)" -m "Co-Authored-By: Claude <noreply@anthropic.com>"
for i in 1 2 3 4; do git push -u origin "$BR" && break; sleep $((2**i)); done
echo "완료(본판): https://chongha5-lgtm.github.io/ilmack/ (1~2분 뒤 반영)"
