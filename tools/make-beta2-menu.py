#!/usr/bin/env python3
"""연습판2(beta2/): 연습판(beta/)을 5개 메뉴로 묶어 비교용으로 만든다.
beta/index.html 은 건드리지 않는다. 연습판이 바뀌면 이 스크립트를 다시 돌리면 된다.
사용: python3 tools/make-beta2-menu.py
"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root/'beta/index.html').read_text(encoding='utf-8')

# 1) 구역 잘라 내기
pat = re.compile(r'<section class="band[^"]*" id="(\w+)".*?</section>', re.S)
secs = {m.group(1): m.group(0) for m in pat.finditer(s)}
first, last = s.index(secs['greet']), s.index(secs['end'])
head, tail = s[:first], s[last:]

# 2) 5개 묶음 순서
order = ['greet','year','org','dept','festival','school','grad',      # 1 올해 소식
         'ourstory','rep','hist',                                      # 2 영상·사진첩
         'pride',                                                      # 3 자랑스러운 일고인
         'class','people',                                             # 4 기수·동문 소식
         'give','heart']                                               # 5 총동문회 안내
assert set(order) | {'end'} == set(secs), set(secs) ^ (set(order) | {'end'})
body = ''.join(secs[k] + '\n\n' for k in order)

# 2-b) 묶음 제목 띠: 각 묶음 맨 앞에 큰 제목을 둔다
def grp(n, kicker, title, desc, btns=''):
    return (f'<section class="grp" id="g{n}"><div class="wrap"><span class="gn" aria-hidden="true">{n}</span>'
            f'<div class="gt"><small>{kicker}</small><h2>{title}</h2><p>{desc}</p>{btns}</div></div></section>\n\n')
def btn(href, text):
    return f'<a class="gb" href="{href}" target="_blank" rel="noopener">{text} ›</a>'
G = {
 'greet':    grp(1,'2026년 한 해','올해 소식','총동문회가 걸어온 길, 행사와 축제, 모교와 함께한 이야기입니다.'),
 'ourstory': grp(2,'一脈의 사람들','영상·사진첩','영상과 사진으로 만나는 一脈의 이야기입니다.', btn('histwork/','일맥역사관(작업중)')),
 'pride':    grp(3,'본받고 싶은 동문','자랑스러운 일고인','올해 자랑스런 일고인 소식과 연도별 명단입니다.', btn('pride/','연도별 자랑스런 일고인')),
 'class':    grp(4,'우리 기수, 우리 동문','기수·동문 소식','회별 기념 모임과 동호회, 동문 동정입니다.', btn('matjip/','동문 맛집 지도')),
 'give':     grp(5,'회비와 장학금','총동문회 안내','장학금과 회비, 총동문회 자료를 한곳에 모았습니다.', btn('archive/','총동문회 자료실')),
}
for k, v in G.items():
    body = body.replace(secs[k], v + secs[k], 1)

# 3) 영상·사진첩 첫 칸 제목, 총동문회 안내에 자료실 링크
body = body.replace('<h2>우리들의 一脈</h2>', '<h2>우리들의 一脈 · 기수별 사진 4부작</h2>', 1)
body = body.replace('만만장학금 현황 자세히 보기 ›</a></p>',
    '만만장학금 현황 자세히 보기 ›</a> <a class="vbtn ghost-link" href="archive/" style="margin-left:8px">총동문회 자료실 (회비·졸업생 수·역대 회장) ›</a></p>', 1)

# 4) 위쪽 메뉴 5개
nav = ('<nav id="menu" aria-label="장 바로가기"><div class="wrap">'
       '<a href="#g1">올해 소식</a><a href="#g2">영상·사진첩</a><a href="#g3">자랑스러운 일고인</a>'
       '<a href="#g4">기수·동문 소식</a><a href="#g5">총동문회 안내</a></div></nav>')
head = re.sub(r'<nav id="menu".*?</nav>', nav, head, count=1, flags=re.S)

# 4-b) 위쪽 알약 버튼은 묶음 안 버튼과 겹치므로 연도 고르기만 남긴다
head = re.sub(r'<a class="mm"[^>]*>.*?</a>(?=<span class="yrs")', '', head, count=1, flags=re.S)
head = re.sub(r'(<a class="mm"[^>]*>[^<]*</a>)+(?=<span class="yrs")', '', head, count=1)
css = '''<style>
/* 연습판2 전용: 5개 묶음 */
nav#menu .wrap{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;overflow:visible;-webkit-mask-image:none;mask-image:none}
nav#menu a{min-height:48px;padding:4px 2px;justify-content:center;text-align:center;font-size:15px;line-height:1.25;white-space:normal;border-radius:14px}
.grp{background:var(--blue);color:#fff;padding:26px 0 24px;scroll-margin-top:64px}
.grp .wrap{display:flex;gap:16px;align-items:flex-start}
.grp .gn{flex:none;width:46px;height:46px;border-radius:50%;background:#fff;color:var(--blue);font-size:26px;font-weight:800;display:flex;align-items:center;justify-content:center}
.grp small{display:block;font-size:15px;font-weight:700;opacity:.85}
.grp h2{margin:2px 0 6px;font-size:30px;line-height:1.25;color:#fff}
.grp p{margin:0;font-size:18px;line-height:1.6;color:#fff;opacity:.95}
.grp .gb{display:inline-flex;align-items:center;min-height:44px;margin:12px 8px 0 0;padding:0 18px;border-radius:999px;background:#fff;color:var(--blue);font-weight:800;font-size:17px;text-decoration:none}
#ourstory .noph{font-size:22px;line-height:1.3;padding:10px;text-align:center}
</style>'''
head = head.replace('</head>', css + '</head>', 1)

# 5) beta2/ 에서도 beta/ 의 그림·링크가 열리게 base 지정 + #링크는 직접 이동
head = head.replace('<head>', '<head>\n<base href="/ilmack/beta/">\n<meta name="robots" content="noindex,nofollow">', 1)
fix = ('<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href^="#"]\');'
       'if(!a)return;var t=document.getElementById(a.getAttribute("href").slice(1));if(t){e.preventDefault();t.scrollIntoView({behavior:"smooth"})}});</script>')
notice = '<div style="background:#fff3cd;color:#5c4400;text-align:center;padding:8px 12px;font-size:16px;font-weight:700">연습판2 · 메뉴 5개 시안입니다 (비교용)</div>'
head = re.sub(r'(<body[^>]*>)', r'\1' + notice, head, count=1)
tail = tail.replace('</body>', fix + '</body>', 1)

(root/'beta2/index.html').write_text(head + body + tail, encoding='utf-8')
print('beta2/index.html 만듦', len(head+body+tail))
