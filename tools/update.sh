#!/usr/bin/env bash
# 소식지 갱신: 프로젝트 폴더의 최신 소식지를 이 저장소로 복사하고 GitHub에 올립니다.
# 사용: bash tools/update.sh [원본폴더]   (기본: /mnt/project-files/2026-newsletter)
# 결과 주소: https://chongha5-lgtm.github.io/ilmack/
set -euo pipefail
SRC="${1:-/mnt/project-files/2026-newsletter}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
html="$SRC/index.html"
[ -f "$html" ] || { echo "원본 없음: $html"; exit 1; }

rm -rf img vid; mkdir -p img vid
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

# index.html 복사 + 유튜브 인라인 재생 스크립트를 </body> 앞에 삽입
python3 -I - "$html" tools/yt-inline.html index.html <<'PY'
import sys
src,inj,out=sys.argv[1:]
h=open(src,encoding="utf-8").read(); s=open(inj,encoding="utf-8").read()
i=h.rfind("</body>")
h=h[:i]+s+h[i:] if i>=0 else h+s
open(out,"w",encoding="utf-8").write(h)
PY
touch .nojekyll
# 만만장학금 현황 페이지(있으면 함께 갱신)
MM="$(dirname "$SRC")/2026-manman/index.html"
[ -f "$MM" ] && mkdir -p manman && cp "$MM" manman/index.html
# 자랑스런 일고인 페이지(있으면 함께 갱신)
PR="$(dirname "$SRC")/2026-pride"
[ -f "$PR/index.html" ] && rm -rf pride && mkdir -p pride && cp -r "$PR"/. pride/

[ "${NO_PUSH:-}" = 1 ] && { echo "NO_PUSH: 복사만 했습니다"; exit 0; }
git add -A
if git diff --cached --quiet; then echo "바뀐 내용 없음"; exit 0; fi
git commit -q -m "소식지 갱신 $(date +%Y-%m-%d)" -m "Co-Authored-By: Claude <noreply@anthropic.com>"
BR="$(git rev-parse --abbrev-ref HEAD)"
for i in 1 2 3 4; do git push -u origin "$BR" && break; sleep $((2**i)); done
echo "완료: https://chongha5-lgtm.github.io/ilmack/ (1~2분 뒤 반영)"
