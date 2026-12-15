#!/usr/bin/env bash
# 소식지 갱신(연습판): 프로젝트 폴더의 최신 소식지를 저장소 src/ 에 넣고, 본판과 같은 화면(2안)으로 만들어 beta/ 에 올립니다.
# 사용: bash tools/update.sh [원본폴더]   (기본: /mnt/project-files/2026-newsletter)
# 결과(연습판): https://chongha5-lgtm.github.io/ilmack/beta/
# 본판 주소(https://chongha5-lgtm.github.io/ilmack/)는 바뀌지 않습니다.
# 회장님이 "본판 반영"이라고 하시면 그때: bash tools/publish.sh
set -euo pipefail
SRC="${1:-/mnt/project-files/2026-newsletter}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
git pull -q --no-rebase origin "$(git rev-parse --abbrev-ref HEAD)" || true
html="$SRC/index.html"
[ -f "$html" ] || { echo "원본 없음: $html"; exit 1; }
mkdir -p beta src/manman src/pride
cd beta

# 소식지 원본에 없는 사진(발자취 footstep*, 역사관 hall/)은 남기고, 나머지는 새로 복사
rm -rf vid; mkdir -p img vid; find img -maxdepth 1 -type f ! -name "footstep*" -delete
# 페이지가 실제로 쓰는 사진·영상만 복사
for f in $(grep -oE 'img/[A-Za-z0-9_-]+\.jpg' "$html"; grep -oE '(img|pf):"[A-Za-z0-9_-]+"' "$html" | sed -E 's/(img|pf):"(.*)"/img\/\2.jpg/'; grep -oE 'g:\[(\["[A-Za-z0-9_-]+","[^"]*"\],?)+\]' "$html" | grep -oE '\["[A-Za-z0-9_-]+"' | sed -E 's/\["(.*)"/img\/\1.jpg/'); do
  [ -f "$SRC/$f" ] && cp "$SRC/$f" "$f" || echo "경고: 없음 $f"
done
# 영상(f:"..." 및 data-f="..."). 유튜브로 연결된 항목은 페이지가 mp4를 안 쓰므로 제외
yt_f=$(grep -oE 'f:"[A-Za-z0-9_-]+",v:\[\["https://youtu' "$html" | sed -E 's/f:"([^"]+)".*/\1/' || true)
for k in $( (grep -oE '[^a-z]f:"[A-Za-z0-9_-]+"' "$html" | sed -E 's/.*f:"(.*)"/\1/'; grep -oE 'data-f="[A-Za-z0-9_-]+"' "$html" | sed -E 's/data-f="(.*)"/\1/'; grep -oE '\["[^"]+","[^"]*","[A-Za-z0-9_-]+"\]' "$html" | sed -E 's/.*","([A-Za-z0-9_-]+)"\]/\1/') | sort -u); do
  echo "$yt_f" | grep -qx "$k" && continue
  for ext in mp4 jpg; do
    if [ -f "$SRC/vid/$k.$ext" ]; then
      size=$(stat -c %s "$SRC/vid/$k.$ext")
      if [ "$size" -gt 95000000 ]; then echo "제외(95MB 초과): vid/$k.$ext"; else cp "$SRC/vid/$k.$ext" "vid/$k.$ext"; fi
    else echo "경고: 없음 vid/$k.$ext"; fi
  done
done
[ -f "$SRC/thumb.jpg" ] && cp "$SRC/thumb.jpg" thumb.jpg
cp "$REPO/tools/watch.html" watch.html   # "새 창에서 보기" 전용 영상 페이지

# index.html 복사 + 유튜브 인라인 재생 스크립트를 </body> 앞에 삽입
python3 -I "$REPO/tools/beta-mark.py" build "$html" "$REPO/tools/yt-inline.html" "$REPO/src/index.html"
# 방문 통계(관리자용): 본판에서만 세고, 연습판에는 회장님용 바로가기만 보임
GC_CODE="$(cat "$REPO/tools/goatcounter-code.txt" 2>/dev/null | tr -d '[:space:]' || true)"
python3 -I - "$REPO/tools/stats.html" "$REPO/src/index.html" "$GC_CODE" <<'PY'
import sys
snip, page, code = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(snip, encoding="utf-8").read()
if code: s = s.replace("__GC_CODE__", code)
h = open(page, encoding="utf-8").read()
if "<!--STATS-->" in h: h = h[:h.index("<!--STATS-->")] + h[h.index("<!--/STATS-->") + len("<!--/STATS-->"):]
i = h.rfind("</body>")
open(page, "w", encoding="utf-8").write(h[:i] + s + h[i:])
PY
# 만만장학금 현황 페이지(있으면 함께 갱신)
# 자료실(beta/archive)·만만장학금(beta/manman)은 본판 파일을 바탕으로 만들므로 여기서 복사하지 않음 (tools/publish-beta.py)
# 자랑스런 일고인 페이지(있으면 함께 갱신)
PR="$(dirname "$SRC")/2026-pride"
[ -f "$PR/index.html" ] && { cp "$PR/index.html" "$REPO/src/pride/index.html"; mkdir -p pride; cp -r "$PR"/. pride/; rm -f pride/index.html; }

# 동문 맛집 지도(있으면 함께 갱신)
MJ="$(dirname "$SRC")/2026-matjip/index.html"
[ -f "$MJ" ] && rm -rf matjip && mkdir -p matjip && cp "$MJ" matjip/index.html
[ -d "$(dirname "$MJ")/img" ] && cp -r "$(dirname "$MJ")/img" matjip/img
# 가게별 공유 미리보기 페이지: 연습판에서는 미리보기 주소를 연습판으로
if [ -d "$(dirname "$MJ")/s" ]; then
  cp -r "$(dirname "$MJ")/s" matjip/s
  find matjip/s -name index.html -exec sed -i 's#github.io/ilmack/matjip/#github.io/ilmack/beta/matjip/#g; s#<head><meta charset="utf-8">#<head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">#' {} +
fi

# 연습판 표시: 모든 페이지에 "연습판" 배지와 검색 제외 표시, 하위 페이지 링크는 연습판 안에서 열리게
(cd "$REPO/src" && for p in index.html manman/index.html pride/index.html; do
  [ -f "$p" ] && python3 -I "$REPO/tools/beta-mark.py" add "$p"
done)
[ -f matjip/index.html ] && python3 -I "$REPO/tools/beta-mark.py" add matjip/index.html
cd "$REPO"
# 본판과 같은 화면(2안)으로 만들어 beta/ 에 놓기: 소식지·자랑스런 일고인·2025판은 새로 만들고, 자료실·만만장학금은 본판 파일을 바탕으로 함
python3 -I tools/build-beta2.py >/dev/null
python3 -I tools/publish-beta.py
python3 -I tools/build-2025.py
touch .nojekyll

[ "${NO_PUSH:-}" = 1 ] && { echo "NO_PUSH: 복사만 했습니다 (beta/)"; exit 0; }
git add -A beta src .nojekyll
if git diff --cached --quiet; then echo "바뀐 내용 없음"; exit 0; fi
git commit -q -m "연습판 소식지 갱신 $(date +%Y-%m-%d)" -m "Co-Authored-By: Claude <noreply@anthropic.com>"
BR="$(git rev-parse --abbrev-ref HEAD)"
for i in 1 2 3 4; do git push -u origin "$BR" && break; sleep $((2**i)); done
echo "완료(연습판): https://chongha5-lgtm.github.io/ilmack/beta/ (1~2분 뒤 반영)"
echo "본판 주소는 그대로입니다. 본판 반영: bash tools/publish.sh"
