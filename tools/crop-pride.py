# 7월 신문 광고(2026h1_1/2)에서 자랑스런 일고인 33칸(30명+축구부)의 사진을 잘라 p01~p33.jpg 로 저장한다.
# 자르기만 하고 보정은 하지 않는다. 저장 위치: beta/pride/img/ 와 본판 pride/img/
import pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = ROOT / "beta/pride/img"
a = Image.open(R / "2026h1_1.jpg").convert("RGB")
b = Image.open(R / "2026h1_2.jpg").convert("RGB")
boxes = []
x1 = [35, 183, 330, 478, 624, 771, 913, 1063, 1210]
for y in (186, 436):
    for x in x1: boxes.append((a, (x, y, x + 118, y + 130)))
for x in [55, 222, 391, 561, 730, 899, 1068, 1237]: boxes.append((b, (x, 109, x + 122, 243)))
for x in [47, 214, 383, 561]: boxes.append((b, (x, 371, x + 122, 505)))
boxes += [(b, (785, 372, 908, 505)), (b, (938, 372, 1060, 505)), (b, (1097, 372, 1380, 507))]
assert len(boxes) == 33
for out in (ROOT / "beta/pride/img", ROOT / "pride/img"):
    out.mkdir(parents=True, exist_ok=True)
    for i, (im, (l, t, r, bt)) in enumerate(boxes, 1):
        im.crop((l + 3, t + 3, r - 3, bt - 3)).save(out / ("p%02d.jpg" % i), quality=93)
print("saved", len(boxes))
