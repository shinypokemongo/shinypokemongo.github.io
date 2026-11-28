# 한국어 원본에서 영어·일본어판을 만든다 → pogo-site/<언어>/<폴더>/index.html
# 사용: python _언어판.py <원본 html> <폴더이름>
# 번역표는 도구마다 _i18n/<폴더>.py:
#   TABLE = {한국어: (영어, 일본어)}  — 긴 것부터 문자열 치환
#   DESC = (영어 설명, 일본어 설명)
#   extra(src, li) — (선택) 표 치환 전에 돌리는 함수. li 0=영어 1=일본어. 데이터 속 이름 바꾸기 등
#   post(src, li)  — (선택) 표 치환 뒤에 돌리는 함수
# 포켓몬·기술·타입 이름은 _i18n/_이름.py(게임 문구 i18n_*.json)로 바꾼다 — 직역 금지
# 끝에 한글이 하나라도 남으면 멈춘다(언어 버튼의 '한국어'만 허용) — 원본 문구를 바꾸면 표도 같이 고칠 것
# 그림·데이터 같은 상대 주소는 <base href="/<폴더>/">로 한국어판 것을 같이 쓴다
import sys, os, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _머리 import extras
from _언어 import I18N, HREFLANG, alternates, switcher
SITE = 'https://shinypokemongo.github.io'
GC = '<script data-goatcounter="https://shinypokemongo.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
# 언어 순서(li)는 _i18n/_이름.py FILES·CODES와 같다. TABLE 값은 (영어, 일본어), 나머지 5개는 MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)}
LANGS = ('en', 'ja', 'zh', 'es', 'pt', 'fr', 'de')
LOCALE = {'en': 'en-US', 'ja': 'ja-JP', 'zh': 'zh-TW', 'es': 'es-ES', 'pt': 'pt-BR', 'fr': 'fr-FR', 'de': 'de-DE'}
FONT = {'ja': '"Hiragino Sans", "Yu Gothic", "Meiryo"', 'zh': '"PingFang TC", "Microsoft JhengHei", "Noto Sans TC"'}

def table_of(mod, li):
    # 그 언어의 치환표. li 0·1은 TABLE, 2~6은 MORE(없는 문구가 있으면 어떤 문구인지 알려 주고 멈춘다)
    if li < 2:
        return {k: v[li] for k, v in mod.TABLE.items()}
    more = getattr(mod, 'MORE', {})
    miss = [k for k in mod.TABLE if k not in more]
    if miss:
        sys.exit(f'[{LANGS[li]}] MORE에 없는 문구 {len(miss)}개: {miss[:40]}')
    return {k: more[k][li - 2] for k in mod.TABLE}

# 도구함 버튼 문구·브랜드를 언어마다 한 모양으로(도구마다 작업자가 달리 적은 것을 빌드 끝에서 맞춘다, 2026-11-28)
# 브랜드: 중국어만 異色收藏家, 나머지 새 언어는 영어 Shiny Collector. en·ja는 손대지 않는다
HOMEBTN = {'zh': 'Pokémon GO <b>異色收藏家</b> 工具箱', 'es': 'Herramientas <b>Shiny Collector</b>', 'pt': 'Ferramentas <b>Shiny Collector</b>',
           'fr': 'Outils <b>Shiny Collector</b>', 'de': '<b>Shiny Collector</b> Tools'}
def unify(src, lang):
    if lang not in HOMEBTN:
        return src
    src = re.sub(r'(<a class="home" href="/' + lang + r'/">)(.*?)(</a>)', lambda m: m.group(1) + HOMEBTN[lang] + m.group(3), src, count=1, flags=re.S)
    if lang == 'zh':
        src = src.replace('Shiny Collector Tools', '異色收藏家工具箱').replace('Shiny Collector', '異色收藏家')
    return src

def translate(raw, folder, li, mod):
    lang = LANGS[li]
    src = mod.extra(raw, li) if hasattr(mod, 'extra') else raw
    tab = table_of(mod, li)
    for ko in sorted(tab, key=len, reverse=True):
        src = src.replace(ko, tab[ko])
    if hasattr(mod, 'post'):
        src = mod.post(src, li)
    src = re.sub(r'[ \t]*/\*[^*]*[가-힣][^*]*\*/\n?', '', src)       # 한글 CSS·JS 블록 주석
    src = re.sub(r'(?m)^[ \t]*//[^\n]*[가-힣][^\n]*\n', '', src)                  # 한글 JS 주석만 있는 줄
    src = re.sub(r'(?m)([;{},)\]])[ \t]+//[^\n\'"`]*[가-힣][^\n\'"`]*$', r'\1', src)  # 코드 뒤에 붙은 한글 주석(코드는 남김)
    src = re.sub(r'<!--(?!lang-->)[^>]*?[가-힣][\s\S]*?-->', '', src)  # 한글 HTML 주석
    src = src.replace('"ko-KR"', f'"{LOCALE[lang]}"').replace("'ko-KR'", f"'{LOCALE[lang]}'")
    src = src.replace('<!--lang-->', switcher(lang, folder))
    src = src.replace('class="home" href="../"', f'class="home" href="/{lang}/"')  # 도구함 버튼은 그 언어 첫 화면으로
    src = unify(src, lang)
    if lang in FONT:
        # 일본어·중국어는 띄어쓰기가 없어 keep-all이면 줄이 안 바뀐다. 글꼴도 그 언어 글꼴부터
        src = src.replace('word-break: keep-all', 'word-break: normal; line-break: strict')
        src = src.replace('"Apple SD Gothic Neo", "Malgun Gothic"', FONT[lang])
    elif lang != 'en':
        src = src.replace('word-break: keep-all', 'word-break: normal; overflow-wrap: break-word')  # 긴 낱말(독일어 등)이 칸을 넘지 않게
    return src

def build(src_path, folder, only=None):
    raw = open(src_path, encoding='utf-8').read()
    mod = importlib.import_module(f'_i18n.{folder}')
    for li, lang in enumerate(LANGS):
        # 등록된 언어만 만든다(_언어.py I18N). 시험할 땐 셋째 인자로 언어를 준다: python _언어판.py <원본> <폴더> zh,es
        if (lang not in only) if only else (lang not in I18N.get(folder, [])):
            continue
        src = translate(raw, folder, li, mod)
        left = sorted(set(re.findall(r'[가-힣][가-힣 ·]*', src.replace('>한국어<', '><'))))
        if left:
            sys.exit(f'[{lang}/{folder}] 한글이 남음 {len(left)}개: {left[:80]}')
        title = re.search(r'<title>(.*?)</title>', src).group(1)
        desc = mod.DESC[li]
        url = f'{SITE}/{lang}/{folder}/'
        i = src.index('</style>') + len('</style>')
        head = (f'<!doctype html>\n<html lang="{HREFLANG[lang]}">\n<head>\n<meta charset="utf-8">\n'
                f'<base href="/{folder}/">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                f'<meta name="description" content="{desc}">\n'
                f'<link rel="canonical" href="{url}">\n' + alternates(folder, SITE) +
                f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="{"異色收藏家工具箱" if lang == "zh" else "Shiny Collector Tools"}">\n<meta property="og:locale" content="{LOCALE[lang].replace("-", "_")}">\n'
                f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url}">\n'
                f'<meta property="og:image" content="{SITE}/og/{folder}.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                '<meta name="twitter:card" content="summary_large_image">\n' + extras(src, title, desc, url, lang, '異色收藏家工具箱' if lang == 'zh' else 'Shiny Collector Tools'))
        out = head + src[:i] + '\n</head>\n<body>\n' + src[i:] + '\n' + GC + '\n</body>\n</html>\n'
        dest = os.path.join(HERE, lang, folder)
        os.makedirs(dest, exist_ok=True)
        open(os.path.join(dest, 'index.html'), 'w', encoding='utf-8').write(out)
        print('built ->', f'{lang}/{folder}')

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
