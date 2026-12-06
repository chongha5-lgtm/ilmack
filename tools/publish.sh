#!/usr/bin/env bash
# 공개 반영: 베타(beta/)에서 확인한 소식지를 공개 주소로 그대로 옮깁니다.
# 회장님이 "공개 반영"이라고 하셨을 때만 실행하세요.
# 사용: bash tools/publish.sh
# 결과: https://chongha5-lgtm.github.io/ilmack/  (베타 배지는 빠지고, 내용은 베타와 같아짐)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
BR="$(git rev-parse --abbrev-ref HEAD)"
git pull -q --no-rebase origin "$BR" || true
[ -f beta/index.html ] || { echo "베타가 없습니다. 먼저 bash tools/update.sh"; exit 1; }

# 베타에 있는 것만 공개 쪽으로 교체 (공개 쪽에만 있는 다른 페이지는 건드리지 않음)
for item in index.html thumb.jpg img vid manman pride; do
  [ -e "beta/$item" ] || continue
  rm -rf "./$item"
  cp -r "beta/$item" "./$item"
done
# 베타 표시(배지·검색 제외·베타 링크) 제거
for p in index.html manman/index.html pride/index.html; do
  [ -f "$p" ] && python3 -I tools/beta-mark.py strip "$p"
done
grep -l 'BETA-->' index.html manman/index.html pride/index.html 2>/dev/null && { echo "베타 표시가 남아 있어 중단합니다"; exit 1; }
touch .nojekyll

[ "${NO_PUSH:-}" = 1 ] && { echo "NO_PUSH: 복사만 했습니다"; exit 0; }
git add -A index.html thumb.jpg img vid manman pride .nojekyll
if git diff --cached --quiet; then echo "공개판이 이미 베타와 같습니다"; exit 0; fi
git commit -q -m "공개 반영 $(date +%Y-%m-%d) (베타 → 공개)" -m "Co-Authored-By: Claude <noreply@anthropic.com>"
for i in 1 2 3 4; do git push -u origin "$BR" && break; sleep $((2**i)); done
echo "완료(공개): https://chongha5-lgtm.github.io/ilmack/ (1~2분 뒤 반영)"
