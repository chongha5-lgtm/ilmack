#!/usr/bin/env python3
"""一脈 쇼츠 썸네일 틀 (1080x1920). 틀은 고정, 입력은 사진·문구만.
사용법: python3 make_thumb.py 문구.json 사진.jpg 출력폴더 [--font 글꼴.ttf]
문구.json 예: {"small":"38회 이범석 원장","variants":{"1안_사람":["후배들 앞에 선","이범석 원장"],...}}
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "logo.png")          # 학교 로고 원본(투명 배경)
FONT = os.environ.get("THUMB_FONT", os.path.join(HERE, "NotoSansKR.ttf"))

# ---- 고정 틀 (여기 숫자는 시안 확정 전 임시값. 바꾸면 모든 안이 같이 바뀜) ----
W, H = 1080, 1920
TOP = 576                      # 상단 30%: 브랜드·작은글·제목은 이 안에
NAVY, GOLD, WHITE = (13, 27, 46), (255, 200, 64), (255, 255, 255)
BRAND_Y, LOGO_H = 40, 130
SMALL_Y, SMALL_SIZE = 200, 48  # 작은 글자 자리(없어도 비워 둠)
TITLE_Y, TITLE_SIZE, LINE_GAP = 265, 112, 1.18
LEFT, MAX_W = 60, 960          # 제목이 MAX_W 넘으면 줄이지 않고 오류(문구를 줄여 쓰기)
PHOTO_Y = TOP + 20

def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f

def render(photo_path, line1, line2, small=None):
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    logo = Image.open(LOGO).convert("RGBA")
    lg = logo.resize((int(LOGO_H * logo.width / logo.height), LOGO_H), Image.LANCZOS)
    # 머리 줄 맞춤(v1.1): 로고는 그대로 두고, '一脈 + 제주제일고 총동문회' 글씨 묶음의 세로 중심을 로고 중심에 맞춘다.
    f1, f2 = font(80, "Bold"), font(44, "Medium")
    b1 = d.textbbox((0, 0), "一脈", font=f1)                    # 실제 글자 윗면·아랫면
    b2 = d.textbbox((0, 0), "제주제일고 총동문회", font=f2)
    h1, h2, GAP = b1[3] - b1[1], b2[3] - b2[1], 18
    top = BRAND_Y + (LOGO_H - (h1 + GAP + h2)) / 2              # 묶음 윗끝 = 로고 중심 - 묶음높이/2
    d.rectangle((60, BRAND_Y, 70, BRAND_Y + LOGO_H - 1), fill=GOLD)
    img.paste(lg, (95, BRAND_Y), lg)
    x = 95 + lg.width + 55
    d.text((x, round(top) - b1[1]), "一脈", font=f1, fill=GOLD)
    d.text((x, round(top) + h1 + GAP - b2[1]), "제주제일고 총동문회", font=f2, fill=WHITE)
    if small:
        sf = font(SMALL_SIZE, "Bold")
        if d.textlength(small, font=sf) > MAX_W:
            small = None           # 길면 생략 (줄이지 않음)
        else:
            d.text((LEFT, SMALL_Y), small, font=sf, fill=GOLD)
    tf = font(TITLE_SIZE, "ExtraBold")
    for i, (t, c) in enumerate(((line1, WHITE), (line2, GOLD))):
        w = d.textlength(t, font=tf)
        if w > MAX_W:
            raise ValueError(f"제목이 너무 깁니다({int(w)}px>{MAX_W}): '{t}' → 문구를 줄여 주세요")
        d.text((LEFT, TITLE_Y + i * TITLE_SIZE * LINE_GAP), t, font=tf, fill=c)
    ph = Image.open(photo_path).convert("RGB")
    s = min(W / ph.width, (H - PHOTO_Y) / ph.height)   # 원본 비율 유지, 확대는 너비까지만
    ph = ph.resize((int(ph.width * s), int(ph.height * s)), Image.LANCZOS)
    img.paste(ph, ((W - ph.width) // 2, PHOTO_Y))
    return img

if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    if "--font" in args:
        i = args.index("--font"); FONT = args[i + 1]; del args[i:i + 2]
    cfg_path, photo, outdir = args
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    os.makedirs(outdir, exist_ok=True)
    for name, (l1, l2) in cfg["variants"].items():
        out = os.path.join(outdir, f"{cfg.get('name','썸네일')}_{name}.jpg")
        render(photo, l1, l2, cfg.get("small")).save(out, quality=95)
        print(out)
