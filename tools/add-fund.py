#!/usr/bin/env python3
"""자료실에 '총동문회관 건립기금 현황' 칸을 넣는다 (메인버디 자료 '일맥_건립기금 현황', 2026.12.28. 기준).
사용: python3 -I tools/add-fund.py beta/archive/index.html   (이미 있으면 그대로 둔다)
숫자를 고칠 때는 ROWS 와 BASE_DATE 만 바꾸고, 기존 칸을 지운 뒤 다시 실행한다."""
import sys

BASE_DATE = "2026년 12월 28일"
# (구분, 금액, 만기, 금리, 은행)
ROWS = [
    ("정기예금", 692911359, "2027. 1. 16.", "2.70%", "제주은행"),
    ("정기예금", 292669997, "2027. 8. 14.", "3.30%", "농협은행"),
    ("정기예금", 348163244, "2027. 10. 29.", "4.10%", "제주은행"),
]
SAVING = 10000369      # 보통예금
LIFETIME = 52400000    # 평생회비

def won(n): return f"{n:,}"

def section():
    sub = sum(r[1] for r in ROWS) + SAVING
    total = sub + LIFETIME
    assert sub == 1343744969 and total == 1396144969, (sub, total)
    rows = "".join(f'<tr><td>{a}</td><td class="n">{won(b)}원</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in ROWS)
    return f'''<section id="fund" style="padding-top:26px">
<h2 class="part">총동문회관 건립기금</h2>
<p class="lead">총동문회관 건립을 위해 모인 기금 현황입니다. {BASE_DATE} 기준이며, 동문 여러분의 정성에 깊이 감사드립니다.</p>
<div class="tiles">
 <div class="tile"><div class="l">건립기금 총계</div><div class="v">13.96<small>억원</small></div><div class="s">1,396,144,969원 (약 13억 9천6백만 원)</div></div>
 <div class="tile"><div class="l">예금 소계</div><div class="v">13.44<small>억원</small></div><div class="s">1,343,744,969원 · 정기예금 3건 + 보통예금</div></div>
 <div class="tile"><div class="l">평생회비</div><div class="v">5,240<small>만원</small></div><div class="s">52,400,000원</div></div>
</div>
<div class="fund-wrap"><table class="fund-t"><thead><tr><th>구분</th><th>금액</th><th>만기</th><th>금리</th><th>은행</th></tr></thead><tbody>{rows}<tr><td>보통예금</td><td class="n">{won(SAVING)}원</td><td></td><td></td><td></td></tr><tr class="sum"><td>소 계</td><td class="n">{won(sub)}원</td><td></td><td></td><td></td></tr><tr><td>평생회비</td><td class="n">{won(LIFETIME)}원</td><td></td><td></td><td></td></tr><tr class="sum"><td>총 계</td><td class="n">{won(total)}원</td><td colspan="3">13억 9천 6백만 원</td></tr></tbody></table></div>
<div class="callout l2"><b>건립기금을 내실 때</b><br>제주은행 18-01-041858 · 제주제일고등학교총동문회<br>입금자명에 <b>이름과 졸업 기수</b>를 함께 적어 주세요. 예) 나제일23회, 김일맥52회<br>통장에는 6~7자만 표시되므로 은행 이름 같은 불필요한 말은 빼 주세요.</div>
<p class="note">문의: 총동문회 사무국 ☎ 064-755-7942</p>
</section>
'''

CSS = """
.fund-wrap{overflow-x:auto;margin:18px 0 8px}
.fund-t{width:100%;border-collapse:collapse;font-size:16px;min-width:560px}
.fund-t th,.fund-t td{padding:9px 8px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
.fund-t th{background:var(--card);color:var(--soft);font-size:15px}
.fund-t td.n{text-align:right;font-variant-numeric:tabular-nums;font-weight:700}
.fund-t tr.sum td{background:var(--card);font-weight:800}
"""

def add_fund(h):
    if 'id="fund"' in h:
        return h
    a = '<section id="life"'
    assert a in h, "평생회비 칸을 찾지 못함"
    h = h.replace(a, section() + a, 1)
    n = '<a href="#life">평생회비</a>'
    assert n in h
    h = h.replace(n, '<a href="#fund">건립기금</a>' + n, 1)
    h = h.replace("</style>\n</head>", CSS + "</style>\n</head>", 1) if "</style>\n</head>" in h else h.replace("</head>", "<style>" + CSS + "</style></head>", 1)
    h = h.replace("연회비, 평생회비, 만만장학금까지.", "연회비, 건립기금, 평생회비, 만만장학금까지.", 1)
    return h

if __name__ == "__main__":
    for p in sys.argv[1:]:
        s = open(p, encoding="utf-8").read()
        o = add_fund(s)
        open(p, "w", encoding="utf-8").write(o)
        print(p, "추가됨" if o != s else "이미 있음")
