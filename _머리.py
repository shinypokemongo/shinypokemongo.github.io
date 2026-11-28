# 모든 페이지 <head>에 같이 넣는 것 — 사이트 아이콘·홈 화면 추가(manifest)·AI/검색용 구조화 데이터 (2026-11-28)
# _감싸기.py · _언어판.py가 부른다. 자주 묻는 질문은 원본의 <details class="faq"><summary>질문</summary><div>답</div></details> 에서 뽑는다.
import json, re
ICONS = ('<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/favicon.ico" sizes="32x32">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/manifest.webmanifest">\n<meta name="theme-color" content="#0F0D1C">\n')
# 언어가 4개 넘을 때 쓰는 접는 메뉴. 도구 CSS보다 뒤에 와야 해서 </head> 바로 앞이 아니라 extras 맨 끝 <style>로 넣고 선택자를 세게 잡는다
LANGCSS = ('<style id="langmenu">details.lang.langmenu{margin-left:auto;position:relative;display:block;letter-spacing:0}'
           'details.lang.langmenu>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:4px 12px;border-radius:999px;'
           'border:1px solid var(--line,#34305A);background:var(--surface,#1A1830);color:var(--text,#F1EEFA);font-size:12.5px;font-weight:600}'
           'details.lang.langmenu>summary::-webkit-details-marker{display:none}details.lang.langmenu>summary::after{content:"▾";font-size:11px;opacity:.7}'
           'details.lang.langmenu>nav{position:absolute;right:0;top:calc(100% + 6px);z-index:50;display:grid;gap:2px;min-width:150px;padding:6px;border-radius:12px;'
           'border:1px solid var(--line,#34305A);background:var(--surface,#1A1830);box-shadow:0 12px 30px -10px rgba(0,0,0,.55)}'
           'details.lang.langmenu>nav a{display:flex;align-items:center;min-height:40px;padding:0 12px;border-radius:8px;border:0;background:none;color:var(--text,#F1EEFA);text-decoration:none;font-size:14px;white-space:nowrap}'
           'details.lang.langmenu>nav a[aria-current]{background:var(--surface-2,rgba(127,127,127,.18));font-weight:700}</style>' + chr(10))
_strip = lambda s: ' '.join(re.sub(r'<[^>]+>', ' ', s).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').split())

def extras(src, title, desc, url, lang, site_name):
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": title, "description": desc, "url": url, "inLanguage": lang,
           "applicationCategory": "GameApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "isPartOf": {"@type": "WebSite", "name": site_name, "url": "https://shinypokemongo.github.io/"}}
    out = ICONS + '<script type="application/ld+json">' + json.dumps(app, ensure_ascii=False) + '</script>\n'
    qa = re.findall(r'<details class="faq"[^>]*>\s*<summary>(.*?)</summary>\s*<div>(.*?)</div>\s*</details>', src, re.S)
    if qa:
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _strip(q), "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in qa]}
        out += '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>\n'
    return out + LANGCSS
