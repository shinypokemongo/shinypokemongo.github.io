# 모든 페이지 <head>에 같이 넣는 것 — 사이트 아이콘·홈 화면 추가(manifest)·AI/검색용 구조화 데이터 (2026-11-28)
# _감싸기.py · _언어판.py가 부른다. 자주 묻는 질문은 원본의 <details class="faq"><summary>질문</summary><div>답</div></details> 에서 뽑는다.
import json, re
ICONS = ('<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/favicon.ico" sizes="32x32">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/manifest.webmanifest">\n<meta name="theme-color" content="#0F0D1C">\n')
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
    return out
