# -*- coding: utf-8 -*-
"""tools/ko-source.html(한 페이지 원본)로 한국어 여러 페이지를 만든다.
   만들어지는 곳: / , /services/ , /services/*/ , /about/ , /faq/ , /contact/
   사용법: python3 tools/build_ko.py <저장소 폴더>"""
import re, sys, os

ROOT = sys.argv[1]
src = open(os.path.join(ROOT, 'tools', 'ko-source.html'), encoding='utf-8').read()
BASE = 'https://www.giantstar.kr'

def between(a, b, s=src):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]

head = src[:src.index('</head>')]
css_extra = '''
  /* ===== 여러 페이지용 ===== */
  .menu a.on{color:var(--signal);font-weight:700}
  .page-hero{background:var(--navy-deep);color:#fff;padding:60px 0 52px;position:relative;overflow:hidden}
  .page-hero::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:56px 56px}
  .page-hero .shell{position:relative}
  .crumb{font-size:13px;color:rgba(255,255,255,.55);margin:0 0 14px}
  .crumb a{color:rgba(255,255,255,.75)}
  .page-hero h1{font-size:clamp(28px,4vw,40px);margin:0 0 12px;letter-spacing:-.02em;line-height:1.3}
  .page-hero p.sub{margin:0;color:rgba(255,255,255,.72);max-width:720px}
  .cat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
  .cat{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:12px;padding:24px 22px;background:var(--card);transition:border-color .15s,transform .15s}
  .cat:hover{border-color:var(--signal);transform:translateY(-2px)}
  .cat .ic{width:34px;height:34px;color:var(--navy);margin-bottom:14px}
  .cat h3{margin:0 0 8px;font-size:17px}
  .cat p{margin:0 0 16px;color:var(--muted);font-size:14px;flex:1}
  .cat .more{font-size:13.5px;font-weight:700;color:var(--signal)}
  .cta-band{background:var(--navy);color:#fff;padding:44px 0}
  .cta-band .shell{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}
  .cta-band h2{margin:0 0 6px;font-size:22px}
  .cta-band p{margin:0;color:rgba(255,255,255,.75)}
  .cta-band .btns{display:flex;gap:10px;flex-wrap:wrap}
  .detail-grid{display:grid;grid-template-columns:1.3fr 1fr;gap:48px;align-items:start}
  .detail-grid h2{font-size:22px;margin:0 0 12px}
  .detail-grid p{color:#2b3644;margin:0 0 14px}
  .checks{list-style:none;margin:0;padding:0}
  .checks li{position:relative;padding:10px 0 10px 28px;border-bottom:1px solid var(--line);font-size:15px}
  .checks li::before{content:"✓";position:absolute;left:4px;top:9px;color:var(--signal);font-weight:800}
  .side{border:1px solid var(--line);border-radius:12px;padding:22px;background:var(--tint)}
  .side h3{margin:0 0 10px;font-size:16px}
  .side .btn{width:100%;justify-content:center;margin-top:8px}
  .lanes{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:8px}
  .lane{border:1px solid var(--line);border-radius:10px;padding:16px;background:#fff}
  .lane b{display:block;font-size:15px}
  .lane span{font-size:13px;color:var(--muted)}
  .svc-grid.cols2{grid-template-columns:repeat(2,1fr)}
  .svc-grid.cols2 .svc{border-right:1px solid var(--line)!important;border-bottom:1px solid var(--line)!important}
  .svc-grid.cols2 .svc:nth-child(2n){border-right:0!important}
  .related{margin-top:8px}
  .other-svc{display:flex;gap:10px;flex-wrap:wrap}
  .other-svc a{border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px;font-weight:600}
  .other-svc a:hover{border-color:var(--signal);color:var(--signal)}
  @media (max-width:900px){.cat-grid{grid-template-columns:1fr 1fr}.detail-grid{grid-template-columns:1fr;gap:28px}.lanes{grid-template-columns:1fr 1fr}.svc-grid.cols2{grid-template-columns:1fr}.svc-grid.cols2 .svc{border-right:0!important}}
  @media (max-width:560px){.cat-grid,.lanes{grid-template-columns:1fr}}
'''
head = head.replace('  /* 모바일 하단 고정 버튼 */', css_extra + '\n  /* 모바일 하단 고정 버튼 */', 1)

hero      = between('<!-- ===================== 히어로', '<!-- ===================== 숫자 띠')
stats     = between('<!-- ===================== 숫자 띠', '<!-- ===================== 블로그 배너')
banners   = between('<!-- ===================== 블로그 배너', '<!-- ===================== 서비스')
services  = between('<!-- ===================== 서비스', '<!-- ===================== 진행 절차')
process   = between('<!-- ===================== 진행 절차', '<!-- ===================== 강점')
strengths = between('<!-- ===================== 강점', '<!-- ===================== 회사 소개')
about     = between('<!-- ===================== 회사 소개', '<!-- ===================== 네트워크')
network   = between('<!-- ===================== 네트워크', '<!-- ===================== FAQ')
faq       = between('<!-- ===================== FAQ', '<!-- ===================== 문의')
contact   = between('<!-- ===================== 문의', '</main>')
certbox   = between('<!--KO-ONLY-->\n<dialog id="certbox"', '<!-- ===================== 푸터')
footer    = between('<!-- ===================== 푸터', '<!-- 카카오톡 떠 있는 버튼')
tail      = src[src.index('<!-- 카카오톡 떠 있는 버튼'):]

# 서비스 카드 하나씩
cards = {}
for m in re.finditer(r'      <div class="svc">\n.*?\n      </div>\n', services, re.S):
    t = re.search(r'<h3>(.*?)</h3>', m.group(0)).group(1)
    cards[t] = m.group(0)
def pick(*names): return ''.join(cards[n] for n in names)

faqs = {}
for m in re.finditer(r'      <details><summary>(.*?)</summary>.*?</details>\n', faq, re.S):
    faqs[m.group(1)] = m.group(0)

# ---------- 헤더 (메뉴를 페이지 링크로) ----------
MENU = [('/services/', '서비스'), ('/about/', '회사소개'), ('/network/', '네트워크'), ('/faq/', 'FAQ'), ('/cbm/', 'CBM 계산기'), ('/guide/', '고객 안내')]
def header_for(active):
    h = between('<!-- ===================== 헤더', '<main id="top">')
    links = '\n'.join(f'      <a href="{u}"' + (' class="on" aria-current="page"' if u == active else '') + f'>{t}</a>' for u, t in MENU)
    h = re.sub(r'(<nav class="menu" aria-label="주요 메뉴">\n).*?(\n      <a href="https://blog\.naver\.com)', lambda m: m.group(1) + links + m.group(2), h, flags=re.S)
    mlinks = '\n'.join(f'    <a href="{u}">{t}</a>' for u, t in MENU)
    h = re.sub(r'(<div class="mobile-menu" id="mm"[^>]*>\n).*?(\n    <a href="https://blog\.naver\.com)', lambda m: m.group(1) + mlinks + m.group(2), h, flags=re.S)
    h = h.replace('<a href="#top" class="brand"', '<a href="/" class="brand"')
    return h

LINKMAP = {'#services': '/services/', '#process': '/services/#process', '#strengths': '/#strengths', '#about': '/about/',
           '#network': '/network/', '#faq': '/faq/', '#contact': '/contact/'}
KO_TEXT = {
    '20FT·40FT·40HQ 단독 컨테이너 선적을 화물 특성, 납기, 예산에 맞춰 수배합니다.': '20FT·40FT·40HQ 단독 컨테이너 선적을 화물 특성, 납기, 예산에 맞춰 진행합니다.',
    '한국에서 해외로 나가는 화물을 FCL·LCL·항공으로 수배합니다.': '한국에서 전세계로 나가는 화물을 해상 FCL·LCL과 항공으로 운송합니다.',
}
def fix_links(s):
    for k, v in KO_TEXT.items():
        s = s.replace(k, v)
    for k, v in LINKMAP.items():
        s = s.replace(f'href="{k}"', f'href="{v}"')
    s = s.replace('src="assets/', 'src="/assets/').replace('href="assets/', 'href="/assets/')
    s = s.replace('href="guide/"', 'href="/guide/"').replace('href="privacy.html"', 'href="/privacy.html"')
    s = s.replace('<a href="./" class="on" aria-current="page">KO</a><a href="en/">EN</a><a href="zh/">中文</a>',
                  '<a href="/" class="on" aria-current="page">KO</a><a href="/en/">EN</a><a href="/zh/">中文</a>')
    return s

def footer_new():
    f = footer
    new_links = '''        <li><a href="/services/">서비스</a></li>
        <li><a href="/services/china-import/">중국 수입</a></li>
        <li><a href="/services/export/">수출 포워딩</a></li>
        <li><a href="/about/">회사소개</a></li>
        <li><a href="/network/">네트워크</a></li>
        <li><a href="/faq/">FAQ</a></li>
        <li><a href="/cbm/">CBM 계산기</a></li>
        <li><a href="/guide/">통관서류 출력 안내</a></li>
        <li><a href="/assets/giantstar-company-profile.pdf" target="_blank" rel="noopener">회사소개서 (PDF)</a></li>
        <li><a href="https://blog.naver.com/giantstar0" target="_blank" rel="noopener">네이버 블로그</a></li>
        <li><a href="/contact/">견적·문의</a></li>'''
    f = re.sub(r'(<h4>바로가기</h4>\n      <ul>\n).*?(\n      </ul>)', lambda m: m.group(1) + new_links + m.group(2), f, flags=re.S)
    return f

def tail_new():
    t = tail
    # 문의 폼이 없는 페이지에서도 오류가 나지 않게
    t = t.replace("  form.addEventListener('submit', async (e) => {", "  if (form) form.addEventListener('submit', async (e) => {", 1)
    return t

def page_head(title, desc, path, extra=''):
    h = head
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h, 1)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h, 1)
    h = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title}">', h, 1)
    h = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{desc}">', h, 1)
    h = h.replace('<link rel="canonical" href="https://www.giantstar.kr/">', f'<link rel="canonical" href="{BASE}{path}">')
    h = h.replace('<meta property="og:url" content="https://www.giantstar.kr/">', f'<meta property="og:url" content="{BASE}{path}">')
    if path != '/':
        h = re.sub(r'\n<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', h)
        h = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', h, flags=re.S)
    h = h.replace('href="assets/', 'href="/assets/')
    return h + extra + '</head>\n'

def page_hero(crumbs, h1, sub):
    c = ' › '.join([f'<a href="{u}">{t}</a>' for u, t in crumbs[:-1]] + [crumbs[-1][1]])
    return f'''<section class="page-hero">
  <div class="shell">
    <p class="crumb">{c}</p>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
  </div>
</section>
'''

CTA = '''<section class="cta-band">
  <div class="shell">
    <div>
      <h2>화물 조건만 알려주시면 운임과 스케줄을 안내드립니다</h2>
      <p>영업일 기준 24시간 이내 회신 · 견적·상담 1544-5421</p>
    </div>
    <div class="btns">
      <a class="btn btn-signal" href="/contact/">견적 문의하기 →</a>
      <a class="btn btn-kakao" href="https://pf.kakao.com/_MVJxfn/chat" target="_blank" rel="noopener"><img class="kch" src="/assets/kakao-ch.png" alt="" aria-hidden="true">카카오톡 문의</a>
    </div>
  </div>
</section>
'''

ICON = {
 'import': '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>',
 'export': '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 'air': '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/></svg>',
 'customs': '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15l2 2 4-4"/></svg>',
}
CATS = [
 ('/services/china-import/', 'import', '중국 수입', '광저우·이우·위해 직영지사와 연결해 중국 공장 픽업부터 한국 입고까지 FCL·LCL로 진행합니다.'),
 ('/services/export/', 'export', '수출 포워딩', '한국발 전세계 해상 FCL·LCL·항공 수출을 진행하고, 수출 통관과 선적 서류까지 처리합니다.'),
 ('/services/air/', 'air', '항공 운송', '샘플·고가 부품·시즌 상품처럼 납기가 급한 화물을 항공으로 빠르게 운송합니다.'),
 ('/services/customs/', 'customs', '통관 · 수출대행 · FTA', '수출입 통관, 중국 수출대행, 한-중 FTA 원산지증명, 관세·원산지 리스크를 함께 점검합니다.'),
]
def cat_grid(exclude=None):
    out = '<div class="cat-grid">\n'
    for u, ic, t, d in CATS:
        if u == exclude: continue
        out += f'  <a class="cat" href="{u}">{ICON[ic]}<h3>{t}</h3><p>{d}</p><span class="more">자세히 보기 →</span></a>\n'
    return out + '</div>\n'

def other_services(current):
    return '<div class="other-svc">' + ''.join(f'<a href="{u}">{t}</a>' for u, _, t, _ in CATS if u != current) + '</div>'

def write(path, title, desc, active, body):
    html = page_head(title, desc, path) + '<body>\n\n' + header_for(active) + '<main id="top">\n\n' + body + '\n</main>\n\n' + footer_new() + tail_new()
    html = fix_links(html)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    return out

# ================= 페이지 =================
pages = []

# 홈
home_services = f'''<!-- ===================== 서비스 요약 ===================== -->
<section id="services">
  <div class="shell">
    <p class="eyebrow">Services</p>
    <h2 class="title">수출입 전 과정을 하나의 창구에서</h2>
    <p class="lead">중국 출고, 해외 수출, 국제운송, 통관, 창고, 배차를 각각 관리하지 마세요. 거성해운항공이 수입과 수출 모두 한 창구에서 연결해 드립니다.</p>
    {cat_grid()}
    <p style="margin-top:22px"><a class="btn btn-navy" href="/services/">전체 서비스 보기 →</a></p>
  </div>
</section>

'''
pages.append(write('/', '거성해운항공(주) | 국제운송·통관·한중 복합운송 포워딩',
  '거성해운항공(주)는 2006년 설립된 국제물류주선업체입니다. 해상(FCL·LCL)·항공 운송, 수출입 통관 대행, 중국 광저우·이우·위해 직영지사 연계 수입, 베트남·전세계 수출 포워딩까지 한 창구에서 관리합니다.',
  None, hero + stats + banners + home_services + strengths + process + CTA))

# 서비스 전체
svc_all = services.replace('<section id="services">', '<section id="all-services">').replace('<h2 class="title">수출입 전 과정을 하나의 창구에서</h2>', '<h2 class="title">전체 서비스</h2>')
pages.append(write('/services/', '서비스 | 거성해운항공(주) 중국 수입·수출 포워딩·항공·통관',
  '중국 수입(FCL·LCL), 베트남·전세계 수출, 항공 특송, 수출입 통관·중국 수출대행·FTA 원산지증명, 보관·유통가공, 셀러 물류까지 거성해운항공의 전체 서비스를 안내합니다.',
  '/services/',
  page_hero([('/', '홈'), ('', '서비스')], '서비스', '수입과 수출, 해상과 항공, 통관과 내륙 배송까지 하나의 창구에서 연결합니다.')
  + '<section style="padding-bottom:20px"><div class="shell"><p class="eyebrow">Categories</p><h2 class="title">분야별 서비스</h2><p class="lead">필요하신 분야를 눌러 자세한 내용을 확인하세요.</p>' + cat_grid() + '</div></section>\n'
  + svc_all + process + CTA))

def detail(path, key, title_short, seo_title, desc, h1, sub, intro_paras, fits, lanes_html, card_names, faq_names):
    body = page_hero([('/', '홈'), ('/services/', '서비스'), ('', title_short)], h1, sub)
    body += f'''<section>
  <div class="shell detail-grid">
    <div>
      <h2>{title_short} 서비스 안내</h2>
      {''.join(f'<p>{p}</p>' for p in intro_paras)}
      <h2 style="margin-top:28px">이런 화물에 맞습니다</h2>
      <ul class="checks">{''.join(f'<li>{x}</li>' for x in fits)}</ul>
    </div>
    <aside class="side">
      <h3>견적을 받으려면</h3>
      <p style="font-size:14px;color:var(--muted);margin:0 0 8px">품목, 출발지·도착지, 중량·부피(CBM), 희망 선적일, 인코텀즈를 알려주세요. 대략적인 조건만으로도 예상 범위를 먼저 안내드립니다.</p>
      <a class="btn btn-signal" href="/contact/">견적 문의하기 →</a>
      <a class="btn btn-kakao" href="https://pf.kakao.com/_MVJxfn/chat" target="_blank" rel="noopener"><img class="kch" src="/assets/kakao-ch.png" alt="" aria-hidden="true">카카오톡 문의</a>
      <a class="btn btn-ghost-dark" href="tel:15445421">견적·상담 1544-5421</a>
    </aside>
  </div>
</section>
'''
    if lanes_html:
        body += f'<section class="process" style="padding:64px 0"><div class="shell"><p class="eyebrow">Lanes</p><h2 class="title">주요 상담 구간</h2><div class="lanes">{lanes_html}</div><p class="hint" style="margin-top:14px;font-size:13px;color:var(--muted)">* 실제 소요일과 운임은 선사·항공사 스케줄, 통관 상황, 화물 조건에 따라 달라집니다.</p></div></section>\n'
    body += f'<section><div class="shell"><p class="eyebrow">Services</p><h2 class="title">관련 서비스</h2><div class="svc-grid cols2">\n{pick(*card_names)}</div></div></section>\n'
    if faq_names:
        body += '<section style="padding-top:0"><div class="shell"><p class="eyebrow">FAQ</p><h2 class="title">자주 묻는 질문</h2><div class="faq-list">\n' + ''.join(faqs[n] for n in faq_names) + '</div><p style="margin-top:18px"><a href="/faq/" style="font-weight:700;color:var(--signal)">FAQ 전체 보기 →</a></p></div></section>\n'
    body += f'<section style="padding-top:0"><div class="shell"><h2 class="title" style="font-size:20px">다른 서비스</h2>{other_services(path)}</div></section>\n'
    body += CTA
    pages.append(write(path, seo_title, desc, '/services/', body))

def lane(a, b): return f'<div class="lane"><b>{a}</b><span>{b}</span></div>'

detail('/services/china-import/', 'import', '중국 수입',
  '중국 수입 포워딩 | 광저우·이우·위해 FCL·LCL | 거성해운항공(주)',
  '광저우·이우·위해 직영지사와 연결해 중국 공장 픽업, 수출통관, FCL·LCL 해상운송, 한국 통관과 내륙 배송까지 진행합니다. 공장 수출권이 없어도 진출구 명의 수출대행 가능.',
  '중국 수입 물류, 현지 지사와 함께 끝까지',
  '광저우·이우·위해 직영지사가 중국 현지 픽업과 수출통관을 맡고, 인천 본사가 해상운송·통관·국내 배송까지 연결합니다.',
  ['중국에서 한국으로 들어오는 화물을 <b>FCL(컨테이너 단독)</b>과 <b>LCL(혼적)</b>으로 진행합니다. 광저우·이우·위해 직영지사가 현지에서 화물을 받고, 인천 본사 담당자가 선적부터 통관, 국내 입고까지 한 흐름으로 관리합니다.',
   '공장에 수출 등록(수출권)이 없어도 당사 진출구(수출입) 명의로 중국 수출을 대행하고, 한-중 FTA 원산지증명서도 발급해 드립니다.'],
  ['광저우·광동성 공장 출고 화물 (FCL·LCL)', '이우 시장·이커머스 소량·다품종 화물', '위해·산동 지역 출고 화물', '1CBM 미만 소량 화물, 샘플·테스트 물량', '공장에 수출권이 없는 중국 구매 화물'],
  lane('광저우 → 인천', 'FCL / LCL · 광동성 지역 화물 관리') + lane('이우 → 인천', '소량·유통화물 · 이커머스 화물') + lane('위해 → 인천', '한중 해상운송 연계') + lane('중국 주요 도시 → 한국', '픽업·수출통관') + lane('중국 → 한국 창고', '보관·유통가공 연계') + lane('중국 → 납품처', '내륙운송·직배송'),
  ['FCL 컨테이너 운송', 'LCL 혼적 운송', '전자상거래 셀러 물류', '보관 · 유통가공', '내륙운송 · 배송', '중국 수출대행 · FTA 원산지증명'],
  ['중국 공장에 수출 등록(수출권)이 없어도 수입할 수 있나요?', 'LCL 소량 화물도 진행 가능한가요?', '중국 출고 소형 화물도 상담 가능한가요?', '처음 수입을 진행하는데 무엇부터 준비해야 하나요?'])

detail('/services/export/', 'export', '수출 포워딩',
  '수출 포워딩 | 베트남·전세계 FCL·LCL·항공 수출 | 거성해운항공(주)',
  '한국에서 베트남을 비롯한 전세계로 나가는 화물을 해상 FCL·LCL과 항공으로 운송하고, 수출 통관·내륙 픽업·선적 서류까지 인천 본사에서 진행합니다.',
  '한국발 전세계 수출, 선적부터 서류까지',
  '베트남 정기 수출부터 전세계 FCL·LCL·항공 수출까지 인천 본사 수출 데스크에서 진행합니다.',
  ['한국에서 전세계로 나가는 화물을 <b>해상 FCL·LCL과 항공</b>으로 운송합니다. 수출 통관, 공장 픽업, CFS 반입, 선적 서류까지 한 번에 진행해 수출 담당자의 업무를 줄여 드립니다.',
   '특히 한국-베트남 구간은 원자재·부자재·완제품 수출을 정기적으로 진행하고 있어, 화물 조건에 맞는 선적 스케줄과 운임을 빠르게 안내드립니다.'],
  ['베트남 공장·법인으로 보내는 원자재·부자재', '해외 바이어에게 보내는 완제품 FCL·LCL', '급한 샘플·부품 항공 수출', '수출 통관과 선적 서류를 함께 맡기고 싶은 경우'],
  lane('한국 → 베트남', '수출 FCL / LCL') + lane('한국 → 전세계', 'FCL·LCL 수출 포워딩') + lane('인천공항 → 해외', '항공 수출'),
  ['전세계 수출 포워딩', '베트남 수출', '수출입 통관 대행', '내륙운송 · 배송'],
  ['베트남이나 다른 나라로 수출도 가능한가요?', '견적을 받으려면 어떤 정보가 필요한가요?', '결제 조건은 어떻게 되나요?'])

detail('/services/air/', 'air', '항공 운송',
  '항공 운송 | 긴급 화물·샘플·항공 특송 | 거성해운항공(주)',
  '샘플, 고가 부품, 시즌 상품처럼 납기가 중요한 화물을 항공으로 빠르게 운송합니다. 해상 운송과 비용·리드타임을 비교해 안내합니다.',
  '급한 화물은 항공으로 빠르게',
  '해상 운송과 비용·소요 시간을 함께 비교해, 화물에 맞는 가장 합리적인 방법을 안내합니다.',
  ['샘플, 고가 부품, 시즌 상품처럼 <b>납기가 중요한 화물</b>은 항공 운송으로 빠르게 처리합니다. 인천공항과 중국 주요 공항 구간을 비롯해 해외 항공 수출도 진행합니다.',
   '부피가 아주 작은 화물은 항공 특송이 해상 LCL보다 총비용이 유리할 수 있어, 두 가지 방식을 비교한 견적을 함께 드립니다.'],
  ['개발 샘플·테스트 물량', '고가 부품, 소형 정밀 화물', '판매 시기가 정해진 시즌 상품', '생산 라인이 멈추지 않도록 급히 필요한 부자재'],
  lane('인천공항 ↔ 중국', '항공 운송') + lane('중국 → 한국', 'Door-to-Door 특송 연계') + lane('한국 → 해외', '항공 수출'),
  ['항공 특송 · 긴급 운송', '수출입 통관 대행', '적하보험 · 클레임 지원', '내륙운송 · 배송'],
  ['LCL 소량 화물도 진행 가능한가요?', '운송 중 화물이 파손되면 어떻게 되나요?'])

detail('/services/customs/', 'customs', '통관 · 수출대행 · FTA',
  '수출입 통관·중국 수출대행·FTA 원산지증명 | 거성해운항공(주)',
  '관세사 협업 수출입 통관, 공장 수출권이 없는 중국 화물의 진출구 명의 수출대행, 한-중 FTA 원산지증명서 발급, HS코드·수입요건 사전 점검을 진행합니다.',
  '통관 리스크는 선적 전에 점검합니다',
  '관세청 AEO A등급 공인 포워더로서 HS코드, 수입요건, 원산지 서류를 선적 전에 확인해 통관 지연과 추가 비용을 줄입니다.',
  ['수출입 통관을 <b>관세사 협업망</b>과 함께 진행합니다. HS코드, 수입요건, FTA 원산지 서류처럼 통관 지연과 추가 비용으로 이어질 수 있는 요소를 선적 전에 점검합니다.',
   '공장에 수출 등록(수출권)이 없는 중국 화물은 <b>당사 진출구(수출입) 명의로 중국 수출을 대행</b>합니다. 공장 측 계약서나 发票가 따로 필요 없고, <b>한-중 FTA 원산지증명서</b>도 발급해 한국 수입 시 협정관세 적용을 지원합니다.'],
  ['처음 수입하는 품목으로 수입요건·인증 확인이 필요한 경우', 'FTA 협정관세를 적용받고 싶은 중국산 화물', '공장에 수출권이 없는 중국 구매 화물', '파손·분실 위험이 있어 적하보험이 필요한 화물'],
  '',
  ['중국 수출대행 · FTA 원산지증명', '수출입 통관 대행', '관세 · 원산지 리스크 상담', '적하보험 · 클레임 지원'],
  ['중국 공장에 수출 등록(수출권)이 없어도 수입할 수 있나요?', '한-중 FTA 원산지증명서도 발급되나요?', '처음 수입을 진행하는데 무엇부터 준비해야 하나요?', '운송 중 화물이 파손되면 어떻게 되나요?'])

# 회사소개
pages.append(write('/about/', '회사소개 | 거성해운항공(주) 연혁·AEO 인증·지사 네트워크',
  '2006년 설립된 거성해운항공(주)의 회사 개요, 연혁, 관세청 AEO A등급 증서, 회사소개서, 인천 본사와 중국 광저우·이우·위해 직영지사 네트워크를 소개합니다.',
  '/about/',
  page_hero([('/', '홈'), ('', '회사소개')], '회사소개', '2006년부터 인천 송도 본사와 중국 직영지사를 기반으로 수입·수출 화물의 국제운송과 통관을 관리해 왔습니다.')
  + about + certbox
  + '<section style="padding-top:0"><div class="shell"><a class="guide-link" href="/network/" style="max-width:520px"><b>인천 본사와 중국 광저우·이우·위해 직영지사</b><span>네트워크 자세히 보기 →</span></a></div></section>\n'
  + CTA))

# 네트워크
NET_LANES = ''.join(f'<div class="lane"><b>{a}</b><span>{b}</span></div>' for a, b in [
  ('광저우 → 인천', 'FCL / LCL · 광동성 지역 화물 관리'), ('이우 → 인천', '소량·유통화물 · 이커머스 화물'),
  ('위해 → 인천', '한중 해상운송 연계'), ('중국 주요 도시 → 한국', '픽업·수출통관'),
  ('한국 → 베트남', '수출 FCL / LCL'), ('한국 → 전세계', '해상·항공 수출')])
pages.append(write('/network/', '네트워크 | 거성해운항공(주) 인천 본사·중국 광저우·이우·위해 직영지사',
  '인천 송도 본사와 중국 광저우·이우·위해 직영지사, 한국발 전세계 수출 데스크로 이어지는 거성해운항공의 물류 네트워크와 주요 상담 구간을 소개합니다.',
  '/network/',
  page_hero([('/', '홈'), ('', '네트워크')], '네트워크', '인천 본사와 중국 3개 직영지사가 현지 픽업부터 한국 반입, 그리고 한국발 수출까지 연결합니다.')
  + re.sub(r'<div>\s*<p class="eyebrow">Network</p>.*?</div>\s*(<a class="btn btn-signal")', r'<div></div>\n      \1', network, count=1, flags=re.S).replace('<section id="network" class="network">','<section id="network" class="network" style="padding-top:8px">')
  + f'<section class="process" style="padding:64px 0"><div class="shell"><p class="eyebrow">Lanes</p><h2 class="title">주요 상담 구간</h2><div class="lanes">{NET_LANES}</div><p style="margin-top:14px;font-size:13px;color:var(--muted)">* 실제 소요일과 운임은 선사·항공사 스케줄, 통관 상황, 화물 조건에 따라 달라집니다.</p></div></section>\n'
  + CTA))

# FAQ
pages.append(write('/faq/', '자주 묻는 질문 | 거성해운항공(주)',
  '견적에 필요한 정보, 처음 수입 준비, LCL 소량 화물, 중국 수출대행, FTA 원산지증명, 수출, 결제 조건 등 자주 묻는 질문을 정리했습니다.',
  '/faq/',
  page_hero([('/', '홈'), ('', 'FAQ')], '자주 묻는 질문', '여기에 없는 내용은 문의 폼이나 전화로 알려주세요. 실무 담당자가 직접 답변드립니다.')
  + faq.replace('<h2 class="title">자주 묻는 질문</h2>', '').replace('<p class="eyebrow">FAQ</p>', '').replace('<p class="lead">여기에 없는 내용은 문의 폼이나 전화로 알려주세요. 실무 담당자가 직접 답변드립니다.</p>', '')
  + CTA))

# CBM 계산기
from cbm_page import CBM_BODY
pages.append(write('/cbm/', 'CBM 계산기 · 컨테이너 적재 수량 계산 | 거성해운항공(주)',
  '박스 가로·세로·높이와 수량을 넣으면 총 CBM과 20GP·40GP·40HQ 컨테이너 적재 가능 수량, 필요 대수를 바로 계산합니다.',
  '/cbm/',
  page_hero([('/', '홈'), ('', 'CBM 계산기')], 'CBM · 컨테이너 적재 계산기', '박스 규격과 수량을 넣으면 CBM과 20GP / 40GP / 40HQ 적재 가능 수량을 바로 계산합니다.')
  + CBM_BODY))

# 견적 문의
pages.append(write('/contact/', '견적 문의 | 거성해운항공(주) 운임 견적·물류 상담',
  '품목, 출발지·도착지, 물량, 희망 선적일을 남겨주시면 담당 포워더가 영업일 기준 24시간 이내에 운임 견적과 스케줄을 회신드립니다. 견적·상담 1544-5421.',
  '/contact/',
  page_hero([('/', '홈'), ('', '견적 문의')], '운임 견적 · 물류 상담', '아래 항목을 남겨주시면 담당 포워더가 배정되어 영업일 기준 24시간 이내에 회신드립니다.')
  + contact))

print('\n'.join(os.path.relpath(p, ROOT) for p in pages))
