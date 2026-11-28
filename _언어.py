# 언어판 공통: _감싸기.py(한국어판)와 _언어판.py(영어·일본어판)가 같이 쓴다
# 한국어판은 /<폴더>/, 번역판은 /<언어>/<폴더>/ — 주소가 따로라 검색엔진이 언어마다 색인한다
# '' = 도구함 첫 화면
I18N = {f: ['en', 'ja', 'zh', 'es', 'pt', 'fr', 'de'] for f in ['', 'shop', 'search', 'showcase', 'legacy', 'circle', 'trade', 'pick', 'powerup', 'damage', 'mega', 'bg', 'research']}
NAMES = {'ko': '한국어', 'en': 'English', 'ja': '日本語', 'zh': '繁體中文', 'es': 'Español', 'pt': 'Português', 'fr': 'Français', 'de': 'Deutsch'}
# 주소 폴더 이름 → 검색엔진·브라우저에 알리는 언어 코드
HREFLANG = {'ko': 'ko', 'en': 'en', 'ja': 'ja', 'zh': 'zh-Hant', 'es': 'es', 'pt': 'pt-BR', 'fr': 'fr', 'de': 'de'}

def url_path(lang, folder):
    if folder == '':
        return '/' if lang == 'ko' else f'/{lang}/'
    return f'/{folder}/' if lang == 'ko' else f'/{lang}/{folder}/'

def alternates(folder, site):
    # hreflang: 이 페이지의 다른 언어판이 어디 있는지 구글에 알려 준다
    if folder not in I18N:
        return ''
    langs = ['ko'] + I18N[folder]
    out = ''.join(f'<link rel="alternate" hreflang="{l}" href="{site}{url_path(l, folder)}">\n' for l in langs)
    return out + f'<link rel="alternate" hreflang="x-default" href="{site}{url_path("ko", folder)}">\n'

def switcher(lang, folder):
    # 원본의 <!--lang--> 자리에 들어가는 언어 고르기. 언어가 3개 이하면 버튼 줄, 넘으면 접는 메뉴(모양은 _머리.py LANGCSS)
    if folder not in I18N:
        return ''
    langs = ['ko'] + I18N[folder]
    links = ''.join(
        f'<a href="{url_path(l, folder)}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}"' + (' aria-current="page"' if l == lang else '') + f'>{NAMES[l]}</a>'
        for l in langs)
    if len(langs) <= 3:
        return f'<nav class="lang" aria-label="Language">{links}</nav>'
    return f'<details class="lang langmenu"><summary aria-label="Language">{NAMES[lang]}</summary><nav>{links}</nav></details>'
