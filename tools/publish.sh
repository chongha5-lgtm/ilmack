#!/usr/bin/env bash
# 본판 반영: 연습판(beta/)을 본판 주소로 옮깁니다. 기범이 "본판 반영"이라고 했을 때만 실행하세요.
# 사용: bash tools/publish.sh   (실제 작업은 tools/publish-honpan.py)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
[ -f beta/index.html ] || { echo "연습판이 없습니다. 먼저 bash tools/update.sh"; exit 1; }
python3 -I tools/publish-honpan.py
touch .nojekyll
[ "${NO_PUSH:-}" = 1 ] && { echo "NO_PUSH: 만들기만 했습니다"; exit 0; }
git add -A index.html archive manman pride 2025 hist img watch.html thumb.jpg .nojekyll
if git diff --cached --quiet; then echo "본판이 이미 연습판과 같습니다"; exit 0; fi
git commit -q -m "본판 반영 $(date +%Y-%m-%d) (연습판 → 본판)" -m "Co-Authored-By: Claude <noreply@anthropic.com>"
BR="$(git rev-parse --abbrev-ref HEAD)"
for i in 1 2 3 4; do git push -u origin "$BR" && break; sleep $((2**i)); done
echo "완료(본판): https://chongha5-lgtm.github.io/ilmack/ (1~2분 뒤 반영)"
