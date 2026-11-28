# 포켓몬 교환 리스트 /trade/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 데이터(DATA) 속 이름은 extra에서 바꾼다:
#   포켓몬 이름 = 게임 문구 pokemon_name_XXXX (없으면 포고에셋/_names.json 영어)
#   폼 이름 = 게임 문구 form_<종>_<폼> → form_<폼> → 지역 폼은 pokedex_info_form_*
#   코스튬 이름 = 게임에 이름이 없어 그림 파일 이름을 풀어 쓴 것(한국어판도 같음, 발밑에 안내) — 아래 TOKEN 표
#   배경 이름 = 포고에셋/배경/_배경.json 의 name(Bulbapedia 영어). 일본어 배경 이름은 자료가 없어 영어 그대로
import json, re, sys, unicodedata
from pathlib import Path
from ._이름 import _load, game, CODES

ASSET = Path(r'C:\Users\user\포고에셋')
L = game   # li 0 영어 1 일본어 2 중국어 번체 3 스페인어 4 포르투갈어 5 프랑스어 6 독일어
KO = lambda: _load('korean')
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())

# 지역 폼: 게임 도감 문구 pokedex_info_form_*
REGION = {'ALOLA': 'pokedex_info_form_alolan', 'GALARIAN': 'pokedex_info_form_galarian', 'HISUIAN': 'pokedex_info_form_hisuian', 'PALDEA': 'pokedex_info_form_paldean'}
# 일반 폼 키(form_<폼>)가 다른 포켓몬 것이라 틀리는 경우 — 직접 키를 댄다
FIXED_KEY = {(931, 'WHITE'): 'form_squakabilly_white', (413, 'WORMADAM_SANDY'): 'form_burmy_sandy', (413, 'WORMADAM_TRASH'): 'form_burmy_trash', (413, 'WORMADAM_PLANT'): 'form_burmy_plant'}
# ── 아래 낱말 표는 7칸 (영어, 일본어, 중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어). 칸이 모자라면 영어 칸을 쓴다(_t) ──
_t = lambda tr, li: tr[li] if li < len(tr) else tr[0]
_gk = lambda key, f=(lambda v: v): tuple(f(' '.join(game(i)[key].split())) for i in range(2, 7))   # 새 언어 5칸을 게임 문구 키에서


def _region_case(v):
    # 게임 도감 문구는 전부 대문자(ALOLA · DE GALAR · D’ALOLA) → 낱말 첫 글자만 대문자, 전치사 de·d’는 소문자. 한자는 그대로
    return re.sub(r'[^\W\d_]+', lambda m: m.group().lower() if m.group().lower() in ('de', 'd') else m.group().capitalize(), v)


# 영상·게임 문구로 확인한 코스튬 이름 (한국어판 SPECIAL과 짝). 새 언어: 게임 문구에 없는 낱말(Hanbok·Goggles·Captain Hat)은 영어 그대로, 제주 중국어만 게임 문구 badge_aa_2023_jeju_day_00(濟州島)
SPECIAL = {'K_2026_A_01': ('Hanbok 2026', '韓服 2026'), 'GOGGLES_2026': ('Goggles 2026', 'ゴーグル 2026'), 'HORIZONS': ('Captain Hat', 'キャプテン帽'),
           'JEJU': ('Jeju', '済州', '濟州', 'Jeju', 'Jeju', 'Jeju', 'Jeju'),
           'UNOWN_EXCLAMATION_POINT': ('!', '!'), 'UNOWN_QUESTION_MARK': ('?', '?')}
# 아이돌·하드록 피카츄: 게임 문구 branch_pop_star_title_short / branch_rock_star_title_short (새 언어는 거기서 피카츄를 뺀 낱말)
# 1주년: 게임 문구 9th_anniversary_event_name의 서수 적는 법(9.º · 9º · 9ᵉ · 9.) · 바다: form_east_sea / form_west_sea
PHRASE = {'ROCK_STAR': ('Rock Star', 'ハードロック', '硬搖滾', 'Roquera', 'Rock Star', 'Rockeur', 'Rocker'),
          'POP_STAR': ('Pop Star', 'アイドル', '偶像', 'Superstar', 'Pop Star', 'Star', 'Star'),
          'ONE_YEAR': ('1st', '1', '1', '1.º', '1º', '1er', '1.'),
          'FIFTY_PERCENT': ('50%', '50%'), 'TEN_PERCENT': ('10%', '10%'),
          'EAST_SEA': ('East Sea', 'ひがしのうみ') + _gk('form_east_sea'), 'WEST_SEA': ('West Sea', 'にしのうみ') + _gk('form_west_sea')}
# 그림 파일 이름 낱말. 지역 이름은 게임 문구 badge_pokedex_entries_* 그대로
# 새 언어 5칸의 근거(게임 문구 키): 주년 go_anniversary_event_name · 계절 form_spring/summer/autumn/winter(「~의 모습」에서 계절 낱말만) · 홀리데이 winter_holiday_event_name(중국어는 winter_holidays_event_name)
#   핼러윈 halloween_event_name · 패션 fashion_week_event · GO Fest go_fest_event_name · GO Tour avatar_hat_gotour_kanto_bundle_icon · 월드챔피언십 wcs_2022_title · 사파리존 safari_zone_event_name
#   달 month_*(프랑스어는 대문자를 첫 글자만, 중국어는 localized_month_*_key) · 카드게임 avatar_*_tcgcollab*·jun22_tcg_* · 와일드에리어 badge_gowa_2024_test_title · 코스튬 pokedex_info_costume_title/filter_key_costume
#   색 form_flabebe_*·form_blue/yellow/green(꽃·깃털 이름에서 색 낱말만) · 비행 pokemon_type_flying · 가라르 pokedex_info_form_galarian
_cap = lambda v: v[:1].upper() + v[1:].lower()
_mon = lambda n, short: ('%d月' % n,) + tuple(_cap(' '.join(game(i)['month_' + short].split())) for i in range(3, 7))
TOKEN = {'ANNIVERSARY': ('Anniversary', '周年', '週年', 'Aniversario', 'Aniversário', 'Anniversaire', 'Jubiläum'),
         'FALL': ('Fall', '秋', '秋天', 'Otoño', 'Outono', 'Automne', 'Herbst'), 'AUTUMN': ('Fall', '秋', '秋天', 'Otoño', 'Outono', 'Automne', 'Herbst'),
         'WINTER': ('Winter', '冬', '冬天', 'Invierno', 'Inverno', 'Hiver', 'Winter'), 'SPRING': ('Spring', '春', '春天', 'Primavera', 'Primavera', 'Printemps', 'Frühling'),
         'SUMMER': ('Summer', '夏', '夏天', 'Verano', 'Verão', 'Été', 'Sommer'),
         'HOLIDAY': ('Holiday', 'ホリデー', '歲末節慶', 'Fiestas', 'Festas', 'Fêtes d’hiver', 'Feiertage'), 'HALLOWEEN': ('Halloween', 'ハロウィン') + _gk('halloween_event_name'),
         'FASHION': ('Fashion', 'ファッション', '時裝', 'Moda', 'Fashion', 'Fashion', 'Fashion'), 'GOFEST': ('GO Fest', 'GO Fest') + _gk('go_fest_event_name'),
         'GOTOUR': ('GO Tour', 'GO Tour', 'GO Tour', 'Tour de GO', 'GO Tour', 'Circuit GO', 'GO Tour'),
         'WCS': ('World Championships', 'ワールドチャンピオンシップス', 'World Championships', 'Campeonato Mundial', 'Campeonato Mundial', 'Championnats du Monde', 'Weltmeisterschaften'),
         'SAFARI': ('Safari Zone', 'サファリゾーン') + _gk('safari_zone_event_name'),
         'KANTO': ('Kanto', 'カントー') + _gk('badge_pokedex_entries_title'), 'JOHTO': ('Johto', 'ジョウト') + _gk('badge_pokedex_entries_gen2_title'),
         'HOENN': ('Hoenn', 'ホウエン') + _gk('badge_pokedex_entries_gen3_title'), 'SINNOH': ('Sinnoh', 'シンオウ') + _gk('badge_pokedex_entries_gen4_title'),
         'JAN': ('Jan', '1月') + _mon(1, 'jan'), 'FEB': ('Feb', '2月') + _mon(2, 'feb'), 'APRIL': ('Apr', '4月') + _mon(4, 'apr'), 'MAY': ('May', '5月') + _mon(5, 'may'), 'NOVEMBER': ('Nov', '11月') + _mon(11, 'nov'),
         'TCG': ('TCG', 'カードゲーム', 'TCG', 'JCC', 'Estampas Ilustradas', 'JCC', 'Sammelkartenspiel'),
         'WILDAREA': ('Wild Area', 'ワイルドエリア', '曠野地帶', 'Área Silvestre', 'Área Selvagem', 'Terres Sauvages', 'Naturzone'),
         'COSTUME': ('Costume', 'コスチューム', '造型', 'Disfraz', 'Traje', 'Costume', 'Kostüm'),
         'RED': ('Red', '赤', '紅', 'Rojo', 'Vermelho', 'Rouge', 'Rot'), 'BLUE': ('Blue', '青', '藍', 'Azul', 'Azul', 'Bleu', 'Blau'), 'YELLOW': ('Yellow', '黄', '黃', 'Amarillo', 'Amarelo', 'Jaune', 'Gelb'),
         'ORANGE': ('Orange', 'オレンジ', '橙', 'Naranja', 'Laranja', 'Orange', 'Orange'), 'GREEN': ('Green', '緑', '綠', 'Verde', 'Verde', 'Vert', 'Grün'),
         'FLYING': ('Flying', 'ひこう') + _gk('pokemon_type_flying'), 'UNOWN': ('', ''), 'GALARIAN': ('Galarian', 'ガラル') + _gk('pokedex_info_form_galarian', _region_case)}
# 일본어 자료가 없는 낱말은 영어 그대로 쓴다 — 여기 모아 보고한다
JA_FALLBACK = set()


# 게임 폼 키가 없는 것 (한국어판 교환리스트/폼이름_한국어.py OVERRIDE와 짝)
#   APEX = 게임 문구 masterwork_lugiahoohs_dialogue_*(영어 Apex, 일본어 APEX) · 아머드 뮤츠 = 고정명칭(일본어는 게임 문구 없어 영어 음차)
#   새 언어: 아머드는 게임 문구가 없어 영어 그대로 · APEX는 게임 문구 masterwork_lugiahoohs(至尊 · Ápex · Apex)
_APEX = ('Apex', 'APEX', '至尊', 'Ápex', 'Apex', 'Apex', 'Apex')
OVERRIDE = {(150, 'A'): ('Armored', 'アーマード'), (249, 'S'): _APEX, (250, 'S'): _APEX}


def _form_name(dex, code, li):
    if (dex, code) in OVERRIDE: return _t(OVERRIDE[(dex, code)], li)
    en = _load('english')
    if code in REGION:
        v = L(li)[REGION[code]].strip()
        return v.capitalize() if li == 0 else v if li == 1 else _region_case(v)
    sp = norm(en.get(f'pokemon_name_{dex:04d}', ''))
    for k in ([FIXED_KEY[(dex, code)]] if (dex, code) in FIXED_KEY else []) + [f'form_{sp}_{code.lower()}', f'form_{code.lower()}']:
        if k in KO() and k in L(li):
            v = L(li)[k]
            if li >= 2:  # 독일어 게임 문구의 줄바꿈용 붙임표(Kavaliers-\nschnitt → Kavaliersschnitt, Kabuki-\nSchnitt → Kabuki-Schnitt)
                v = re.sub(r'-\n(?=[a-zäöüß])', '', v).replace('-\n', '-')
            return ' '.join(v.split())
    return None


def label(mid, dex, li):
    f = re.search(r'-f([A-Za-z0-9_]+)', mid); c = re.search(r'-c([A-Za-z0-9_]+)', mid)
    parts = []
    for key in (f and f.group(1), c and c.group(1)):
        if not key: continue
        key = key.replace('_NOEVOLVE', '')
        if key in SPECIAL: parts.append(_t(SPECIAL[key], li)); continue
        if key == 'GALARIAN_STANDARD': parts.append(_form_name(dex, 'GALARIAN', li)); continue
        if key == 'GALARIAN_ZEN': parts.append(_form_name(dex, 'GALARIAN', li) + ' · ' + _form_name(dex, 'ZEN', li)); continue
        if not re.search(r'20\d\d', key):
            off = _form_name(dex, key, li)
            if off: parts.append(off); continue
        for p, tr in PHRASE.items(): key = key.replace(p, f'<{_t(tr, li)}>')
        words = []
        for tok in re.findall(r'<[^>]*>|[A-Za-z0-9]+', key):
            if tok.startswith('<'): words.append(tok[1:-1])
            elif tok in TOKEN: words.append(_t(TOKEN[tok], li))
            elif tok.isdigit() or len(tok) <= 2: words.append(tok)
            else:
                words.append(tok.capitalize())
                if li == 1: JA_FALLBACK.add(tok.capitalize())
        parts.append(' '.join(w for w in words if w))
    return ' · '.join(parts)


def bg_names():
    table = json.loads((ASSET / '배경/_배경.json').read_text(encoding='utf-8'))
    out = {f'b{i:03d}': e['name'] for i, e in enumerate(table)}
    # _배경.json 뒤에 붙인 달맞이 배경(에셋만들기.py extra) — 게임 문구에 이름이 없어 그림 파일 이름 sb_MidAutumn 그대로
    out[f'b{len(table):03d}'] = 'Mid-Autumn 2026'
    return out


from ._이름 import pokemon

def extra(src, li):
    a = src.index('const DATA = ') + len('const DATA = '); b = src.index(';\n', a)
    d = json.loads(src[a:b])
    lang = L(li); names = json.loads((ASSET / '_names.json').read_text(encoding='utf-8'))
    for m in d['mons']:
        n = pokemon(m[1], li) or names[str(m[1])]['en']
        m[2] = ' '.join(n.split())
        m[3] = label(m[0], m[1], li) if m[3] else ''
    bn = bg_names()
    for g in d['bgs']:
        n = bn[g[0]]
        g[1] = n if isinstance(n, str) else n[li]
    return src[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + src[b:]


def fit_cells(src):
    # 새 언어: 목록 칸 아래 이름이 긴 한 낱말(독일어 Weltmeisterschaften 2026 등)이면 칸이 넓어져 375px에서 가로로 넘친다 → 칸 안에서 줄을 바꾼다
    a = '.cell small { display: block;'
    assert src.count(a) == 1
    return src.replace(a, '.cell, .cell > * { min-width: 0; overflow-wrap: anywhere; }\n  ' + a)


def post(src, li):
    # 영어 이름은 대소문자 없이 찾게
    src = src.replace('const q = S.q.trim();\n    if (q) return MONS.filter((r) => r[2].includes(q) || r[3].includes(q));',
                      'const q = S.q.trim().toLowerCase();\n    if (q) return MONS.filter((r) => r[2].toLowerCase().includes(q) || r[3].toLowerCase().includes(q));')
    lang = CODES[li]
    assert src.count('id="ebglink" href="../bg/"') == 1
    src = src.replace('id="ebglink" href="../bg/"', f'id="ebglink" href="/{lang}/bg/"')  # 배경 입혀보기는 그 언어판으로(스크립트의 BGTOOL과 짝)
    src = src.replace('"shinypokemongo.github.io/trade"', f'"shinypokemongo.github.io/{lang}/trade"')
    if li >= 2:
        # 원본 스크립트의 BGTOOL은 en·ja만 안다 → 새 언어는 그 언어판 주소를 바로 적는다
        a = '{ en: "/en/bg/", ja: "/ja/bg/" }[(document.documentElement.lang || "").slice(0, 2)] || "../bg/"'
        assert src.count(a) == 1
        src = src.replace(a, f'"/{lang}/bg/"')
        src = fit_cells(src)
        # 규칙 칸 제목이 길어 왼쪽 72px 칸에 안 들어간다(독일어 Hintergründe … 등) → 제목을 위로 (배경 입혀보기 번역판과 같은 보정)
        for a, b in (('.rule { display: grid; grid-template-columns: 72px 1fr; gap: 12px;', '.rule { display: grid; grid-template-columns: 1fr; gap: 4px;'), ('.rule { grid-template-columns: 60px 1fr; }', '')):
            assert src.count(a) == 1
            src = src.replace(a, b)
    return src


SM, SJ = 'Spacial Rend, Roar of Time', 'あくうせつだん、ときのほうこう'  # 게임 기술 이름 move_name
TABLE = {
    '<title>이로치수집가 포켓몬 교환 리스트</title>': ('<title>Pokémon Trade List Maker · Shiny Collector Tools</title>', '<title>ポケモン交換リストメーカー · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">교환</span>': ('<span class="here">Trade</span>', '<span class="here">交換</span>'),
    '<h1>포켓몬 교환 리스트 만들기</h1>': ('<h1>Pokémon Trade List Maker</h1>', '<h1>ポケモン交換リストを作る</h1>'),
    '>교환 리스트<': ('>Trade list<', '>交換リスト<'),
    'aria-label="구해요와 드려요 목록을 담은 교환 리스트 카드. 칸을 누르면 고칠 수 있습니다."': ('aria-label="Trade list card with Looking for and Can give lists. Tap a slot to edit it."', 'aria-label="ほしい・あげられるリストの交換リストカード。マスをタップすると編集できます。"'),
    '>이미지로 저장<': ('>Save as image<', '>画像で保存<'),
    'aria-label="칸 크기"': ('aria-label="Slot size"', 'aria-label="マスの大きさ"'),
    '>크게<': ('>Large<', '>大<'), '>보통<': ('>Medium<', '>中<'), '>작게<': ('>Small<', '>小<'),
    '고른 칸 빼기': ('Remove selected', '選んだマスを外す'),
    '전부 지우기': ('Clear all', 'すべて消す'),
    # 2026-11-27 반응 키트(fx) 붙이며 새로 넣은 문구
    '꾹 눌러 전부 지우기': ('Hold to clear all', '長押しですべて消す'),
    '>이로치</button>': ('>Shiny</button>', '>色違い</button>'),
    '>일반</button>': ('>Normal</button>', '>通常</button>'),
    '아래 목록에서 포켓몬을 누르면 카드에 들어가요': ('Tap Pokémon in the list below to add them to the card', '下のリストでポケモンをタップするとカードに入ります'),
    '찾는 포켓몬이 없어요. 다른 이름으로 찾아 보세요.': ('No Pokémon found. Try another name.', '見つかりませんでした。別の名前で探してみてください。'),
    '<span class="rlab">최근</span>': ('<span class="rlab">Recent</span>', '<span class="rlab">最近</span>'),
    '`「${MON.get(t.id)[2]}」 칸을 뺐어요`': ('`Removed "${MON.get(t.id)[2]}"`', '`「${MON.get(t.id)[2]}」のマスを外しました`'),
    'aria-label="이로치 또는 일반"': ('aria-label="Shiny or normal"', 'aria-label="色違いか通常か"'),
    '<button type="button" data-v="1">이로치</button><button type="button" data-v="0">일반</button>': ('<button type="button" data-v="1">Shiny</button><button type="button" data-v="0">Normal</button>', '<button type="button" data-v="1">色違い</button><button type="button" data-v="0">通常</button>'),
    '칸 아래에 적을 말 (기술 이름 등, 비워도 돼요)': ('Text under the slot (move name etc., optional)', 'マスの下に書く文字（わざの名前など、空でもOK）'),
    'placeholder="예: 공간절단, 시간의포효"': (f'placeholder="e.g. {SM}"', f'placeholder="例: {SJ}"'),
    '<button type="button">레거시 기술</button><button type="button">배경 있음</button>': ('<button type="button">Legacy move</button><button type="button">Background</button>', '<button type="button">レガシー技</button><button type="button">背景あり</button>'),
    '`배경: ${BGM.get(t.bg)[1]}` : "배경 고르기"': ('`Background: ${BGM.get(t.bg)[1]}` : "Pick a background"', '`背景: ${BGM.get(t.bg)[1]}` : "背景を選ぶ"'),
    '>배경 고르기<': ('>Pick a background<', '>背景を選ぶ<'),
    'aria-label="앞으로 옮기기"': ('aria-label="Move earlier"', 'aria-label="前へ移動"'),
    'aria-label="뒤로 옮기기"': ('aria-label="Move later"', 'aria-label="後ろへ移動"'),
    '고른 포켓몬이 들어갈 곳': ('Add picked Pokémon to', '選んだポケモンの入れ先'),
    'aria-label="고른 포켓몬이 들어갈 목록"': ('aria-label="List that picked Pokémon go into"', 'aria-label="選んだポケモンが入るリスト"'),
    '<button type="button" data-v="want">구해요</button><button type="button" data-v="give">드려요</button>': ('<button type="button" data-v="want">Looking for</button><button type="button" data-v="give">Can give</button>', '<button type="button" data-v="want">ほしい</button><button type="button" data-v="give">あげられる</button>'),
    '카드 위에 적을 말 (닉네임, 지역 등. 비워도 돼요)': ('Text at the top of the card (nickname, area, etc. Optional)', 'カードの上に書く文字（ニックネーム・地域など。空でもOK）'),
    'placeholder="예: 이로치수집가 · 서울 · 100km 이상 환영"': ('placeholder="e.g. ShinyCollector · Seoul · 100km+ welcome"', 'placeholder="例: 色違いコレクター · 東京 · 100km以上歓迎"'),
    '>포켓몬 추가<': ('>Add Pokémon<', '>ポケモンを追加<'),
    '>고른 칸의 배경<': ('>Background for slot<', '>選んだマスの背景<'),
    '목록에 보일 그림 · 새로 넣을 칸': ('Pictures in the list · new slots', 'リストの絵 · 新しく入れるマス'),
    'aria-label="목록에 보일 그림"': ('aria-label="Pictures in the list"', 'aria-label="リストの絵"'),
    'placeholder="이름으로 찾기 (예: 펄기아, 한복, 할로윈)" aria-label="포켓몬 이름으로 찾기"': ('placeholder="Search by name (e.g. Palkia, Hanbok, Halloween)" aria-label="Search Pokémon by name"', 'placeholder="名前で探す（例: パルキア、韓服、ハロウィン）" aria-label="ポケモンの名前で探す"'),
    '>더 보기</button>': ('>Show more</button>', '>もっと見る</button>'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>이로치 영상 보러 가기</b><span>한복 피카츄, 고글 파이리, 성도 이로치 100마리</span>': ('<b>Shiny videos (Korean)</b><span>Hanbok Pikachu, Goggles Charmander, 100 Johto shinies</span>', '<b>色違い動画（韓国語）</b><span>韓服ピカチュウ、ゴーグルヒトカゲ、ジョウト色違い100匹</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': ('<b>One-page guides (Korean)</b><span>Save them from the blog</span>', '<b>1枚まとめ（韓国語）</b><span>ブログで保存して見る</span>'),
    '>알아 두면 좋은 것<': ('>Good to know<', '>知っておくと便利なこと<'),
    '<b>칸 아래 글씨</b><div>공간절단·시간의포효처럼 <b>지금은 배울 수 없는 기술</b>을 가진 포켓몬은 값어치가 달라요. 칸을 누르고 아래에 기술 이름을 적어 두면 한눈에 보입니다. 개체값은 교환하면 새로 정해지니 적을 필요가 없어요.</div>': (
        '<b>Text under slots</b><div>Pokémon with <b>moves they can\'t learn now</b>, like Spacial Rend or Roar of Time, are worth more. Tap a slot and write the move under it so it stands out. No need to write IVs — they are rerolled when you trade.</div>',
        '<b>マスの下の文字</b><div>あくうせつだん・ときのほうこうのように<b>今は覚えられない技</b>を持つポケモンは価値が違います。マスをタップして下に技の名前を書いておくと一目でわかります。個体値は交換すると新しく決まるので書く必要はありません。</div>'),
    '<b>그림이 있다고 나온 건 아니에요</b><div>여기 있는 이로치는 <b>게임 파일에 그림이 들어 있는 것</b> 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<b>A picture doesn\'t mean it\'s released</b><div>The shinies here are <b>every shiny that has a picture in the game files</b>. Pictures sometimes arrive weeks before an event, and some are in the files but not released yet.</div>',
        '<b>絵があっても実装済みとは限りません</b><div>ここにある色違いは<b>ゲームファイルに絵が入っているもの</b>すべてです。絵はイベントの数週間前に先に入ることもあり、入っているだけでまだ出ていないものもあります。</div>'),
    '<b>나온 적 있는 배경</b><div>초록 표시는 <b>그 포켓몬이 그 배경으로 나온 기록</b>이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요. 「바탕만」은 달·무늬 같은 효과가 게임 안에서 따로 얹히는 배경이라 실제 화면보다 단순하게 보여요.</div>': (
        '<b>Backgrounds it has appeared with</b><div>A green tag means <b>there is a record of that Pokémon appearing with that background</b>. Records only list the species number, so costumes share the tag, but other forms like Galarian, Alolan, Armored or Apex don\'t get it. "Base only" backgrounds get extra effects like moons or patterns in the game, so they look simpler here than on screen.</div>',
        '<b>出たことのある背景</b><div>緑の表示は<b>そのポケモンがその背景で出た記録</b>があるという意味です。記録は図鑑番号だけなので、コスチュームには同じく表示し、ガラル・アローラなどの別の姿やアーマード・APEXなどのフォルムには表示しません。「下地のみ」は月や模様などの効果がゲーム内で別に重なる背景なので、実際の画面より簡単に見えます。</div>'),
    '<b>내 목록은 이 기기에만</b><div>만든 목록은 이 브라우저에만 저장돼요. 서버로 보내지 않습니다. 다른 기기에서는 처음부터 다시 만들어야 해요.</div>': (
        '<b>Your list stays on this device</b><div>Your list is saved only in this browser and never sent to a server. On another device you\'ll need to make it again.</div>',
        '<b>リストはこの端末だけに</b><div>作ったリストはこのブラウザだけに保存され、サーバーには送られません。ほかの端末では最初から作り直す必要があります。</div>'),
    '<em>구해요·드려요</em>를 한 장으로': ('<em>Looking for · Can give</em> on one card', '<em>ほしい・あげられる</em>を1枚に'),
    '교환 구할 때 글로 길게 쓰는 대신 그림 한 장으로 보여 주세요. 이로치·코스튬을 고르고, 배경이 붙은 개체는 배경까지 입히고, 레거시 기술은 칸 아래에 적으면 됩니다. 서울·인천·제주 같은 한국 배경도 있어요.': (
        'Instead of writing a long post when you look for trades, show it in one picture. Pick shinies and costumes, add backgrounds to the ones that have them, and write legacy moves under the slots. Korean backgrounds like Seoul, Incheon and Jeju are included too.',
        '交換相手を探すとき、長い文章の代わりに1枚の画像で見せましょう。色違い・コスチュームを選び、背景つきの個体は背景も付けて、レガシー技はマスの下に書くだけ。ソウル・仁川・済州など韓国の背景もあります。'),
    '<a href="../">도구함</a>': ('<a href="../">Tools (Korean)</a>', '<a href="../">ツール（韓国語）</a>'),
    '포켓몬 그림: Pokémon GO 게임 파일(PokeMiners 정리본). 배경 그림과 "나온 적 있음" 기록: Bulbapedia · pogokit.com 정리본. 폼·코스튬 이름은 게임 파일의 이름을 풀어 쓴 것이라 공식 명칭과 다를 수 있어요. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        'Pokémon pictures: Pokémon GO game files (compiled by PokeMiners). Background pictures and "has appeared" records: Bulbapedia · pogokit.com. Costume names are spelled out from the game file names and may differ from official names. A fan-made tool, not affiliated with Nintendo or Niantic.',
        'ポケモンの絵：Pokémon GOゲームファイル（PokeMiners整理版）。背景の絵と「出たことあり」の記録：Bulbapedia・pogokit.com。コスチューム名はゲームファイルの名前をもとに書いたもので、公式名と異なる場合があります。背景名は英語表記です。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    '[["want", "구해요", "#6BF2A6"], ["give", "드려요", "#FFD86B"]]': ('[["want", "Looking for", "#6BF2A6"], ["give", "Can give", "#FFD86B"]]', '[["want", "ほしい", "#6BF2A6"], ["give", "あげられる", "#FFD86B"]]'),
    'ctx.fillText("포켓몬 교환 리스트", CW / 2, 96)': ('ctx.fillText("Pokémon Trade List", CW / 2, 96)', 'ctx.fillText("ポケモン交換リスト", CW / 2, 96)'),
    '"아래에서 포켓몬을 고르면 여기에 들어가요" : "비어 있어요"': ('"Pick Pokémon below to add them here" : "Empty"', '"下でポケモンを選ぶとここに入ります" : "空です"'),
    'ctx.fillText("포켓몬고 이로치 수집가", PAD, CH - 34)': ('ctx.fillText("Pokémon GO Shiny Collector", PAD, CH - 34)', 'ctx.fillText("ポケモンGO 色違いコレクター", PAD, CH - 34)'),
    '[["c", "코스튬"], ["l", "전설·환상"], ...GENS.map((_, i) => [String(i), `${i + 1}세대`])]': ('[["c", "Costumes"], ["l", "Legendary · Mythical"], ...GENS.map((_, i) => [String(i), `Gen ${i + 1}`])]', '[["c", "コスチューム"], ["l", "伝説・幻"], ...GENS.map((_, i) => [String(i), `第${i + 1}世代`])]'),
    '`${S.q ? `"${S.q}" ` : ""}${rows.length}개 · 누르면 「${S.target === "want" ? "구해요" : "드려요"}」에 들어가요`': (
        '`${S.q ? `"${S.q}" ` : ""}${rows.length} · tap to add to "${S.target === "want" ? "Looking for" : "Can give"}"`',
        '`${S.q ? `「${S.q}」 ` : ""}${rows.length}件 · タップで「${S.target === "want" ? "ほしい" : "あげられる"}」に入ります`'),
    '`더 보기 (${rows.length - S.limit}개 남음)`': ('`Show more (${rows.length - S.limit} left)`', '`もっと見る（残り${rows.length - S.limit}件）`'),
    '"먼저 위 카드에서 칸을 눌러 고르세요."': ('"First tap a slot on the card above."', '"まず上のカードでマスをタップして選んでください。"'),
    '`${r[2]} 나온 적 있는 배경 ${real.length}`': ('`${r[2]} has appeared with ${real.length}`', '`${r[2]}が出た背景 ${real.length}`'),
    '`한국 ${BGS.filter((b) => b[3]).length}`': ('`Korea ${BGS.filter((b) => b[3]).length}`', '`韓国 ${BGS.filter((b) => b[3]).length}`'),
    '`특별 ${BGS.filter((b) => b[2] === "특별").length}`': ('`Special ${BGS.filter((b) => b[2] === "특별").length}`', '`スペシャル ${BGS.filter((b) => b[2] === "특별").length}`'),
    '`지역 ${BGS.filter((b) => b[2] === "지역").length}`': ('`Location ${BGS.filter((b) => b[2] === "지역").length}`', '`ロケーション ${BGS.filter((b) => b[2] === "지역").length}`'),
    '"종 단위 기록이에요. 코스튬은 알 수 없고, 다른 모습(가라르 등)은 빼고 보여 줘요." : `${rows.length}장`': ('"Records are per species. Costumes are unknown, and other forms (Galarian etc.) are left out." : `${rows.length}`', '"種類ごとの記録です。コスチュームはわからず、別の姿（ガラルなど）は除いています。" : `${rows.length}枚`'),
    '>배경 없음</button>': ('>No background</button>', '>背景なし</button>'),
    '"이로치로 나옴" : "나온 적 있음"': ('"Appeared shiny" : "Has appeared"', '"色違いで出た" : "出たことあり"'),
    '<span class="tag plain">바탕만</span>': ('<span class="tag plain">Base only</span>', '<span class="tag plain">下地のみ</span>'),
    '"「드려요」로" : "「구해요」로"': ('"Move to Can give" : "Move to Looking for"', '"「あげられる」へ" : "「ほしい」へ"'),
    'toast("한 장에 96칸까지만 넣을 수 있어요")': ('toast("Up to 96 slots per card")', 'toast("1枚に入るのは96マスまでです")'),
    'toast(`「${S.target === "want" ? "구해요" : "드려요"}」에 넣었어요`)': ('toast(`Added to "${S.target === "want" ? "Looking for" : "Can give"}"`)', 'toast(`「${S.target === "want" ? "ほしい" : "あげられる"}」に入れました`)'),
    '"한 번 더 누르면 지워요"': ('"Tap again to clear"', '"もう一度押すと消えます"'),
    'toast("전부 지웠어요")': ('toast("Cleared")', 'toast("すべて消しました")'),
    'toast("먼저 포켓몬을 골라 주세요")': ('toast("Pick some Pokémon first")', 'toast("先にポケモンを選んでください")'),
    '"포켓몬_교환_리스트.png"': ('"pokemon_trade_list.png"', '"ポケモン交換リスト.png"'),
    'toast("이미지를 저장했어요")': ('toast("Image saved")', 'toast("画像を保存しました")'),
    '"포켓몬 교환"), document.fonts.load(\'700 26px "IBM Plex Sans KR"\', "공간절단")': ('"Pokemon Trade"), document.fonts.load(\'700 26px "IBM Plex Sans KR"\', "Spacial Rend")', '"ポケモン交換"), document.fonts.load(\'700 26px "IBM Plex Sans KR"\', "あくうせつだん")'),
    # 2026-11-28 활용성 2차: 주소로 받은 목록 · 배경 입혀보기 링크 · 자주 묻는 질문
    '<p>주소로 받은 목록을 보고 있어요. 저장해 둔 내 목록은 그대로 있고, 여기서 고친 것은 저장되지 않아요.</p>': (
        '<p>You are viewing a list from a link. Your saved list is untouched, and changes made here are not saved.</p>',
        '<p>リンクのリストを表示しています。保存してあるリストはそのままで、ここでの変更は保存されません。</p>'),
    '>내 목록으로 돌아가기<': ('>Back to my list<', '>自分のリストに戻る<'),
    '>이 목록을 내 목록으로<': ('>Use this as my list<', '>このリストを自分のリストにする<'),
    'FX.toast("이 목록을 내 목록으로 바꿨어요"': ('FX.toast("This is now your list"', 'FX.toast("このリストを自分のリストにしました"'),
    'toast("잠시 뒤에 다시 눌러 주세요")': ('toast("Please tap again in a moment")', 'toast("少ししてからもう一度押してください")'),
    '>배경 입혀보기에서 보기<': ('>See in Background Preview<', '>背景きせかえで見る<'),
    '<summary>포켓몬고 교환 리스트 이미지는 어떻게 만드나요?</summary><div>아래 목록에서 포켓몬을 누르면 카드의 「구해요」나 「드려요」에 들어가요. 이로치·코스튬을 고르고, 배경이 붙은 개체는 배경까지 입히고, 레거시 기술은 칸 아래에 적은 다음 「이미지로 저장」을 누르면 그림 한 장이 됩니다. 한 장에 96칸까지 넣을 수 있어요.</div>': (
        '<summary>How do I make a Pokémon GO trade list image?</summary><div>Tap Pokémon in the list below to add them to "Looking for" or "Can give" on the card. Pick shinies and costumes, add backgrounds to the ones that have them, write legacy moves under the slots, then tap "Save as image" to get one picture. A card holds up to 96 slots.</div>',
        '<summary>ポケモンGOの交換リスト画像はどうやって作りますか？</summary><div>下のリストでポケモンをタップすると、カードの「ほしい」か「あげられる」に入ります。色違い・コスチュームを選び、背景つきの個体は背景も付けて、レガシー技をマスの下に書いてから「画像で保存」を押すと1枚の画像になります。1枚に入るのは96マスまでです。</div>'),
    '<summary>만든 교환 리스트는 어디에 저장되나요?</summary><div>만든 목록은 이 브라우저에만 저장돼요. 서버로 보내지 않습니다. 다른 기기에서는 처음부터 다시 만들어야 해요.</div>': (
        '<summary>Where is my trade list saved?</summary><div>Your list is saved only in this browser and never sent to a server. On another device you\'ll need to make it again.</div>',
        '<summary>作った交換リストはどこに保存されますか？</summary><div>作ったリストはこのブラウザだけに保存され、サーバーには送られません。ほかの端末では最初から作り直す必要があります。</div>'),
    '<summary>목록에 있는 이로치는 전부 게임에 나온 포켓몬인가요?</summary><div>그렇지 않아요. 여기 있는 이로치는 게임 파일에 그림이 들어 있는 것 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<summary>Has every shiny in the list been released in the game?</summary><div>No. The shinies here are every shiny that has a picture in the game files. Pictures sometimes arrive weeks before an event, and some are in the files but not released yet.</div>',
        '<summary>リストにある色違いはすべてゲームに実装済みですか？</summary><div>いいえ。ここにある色違いはゲームファイルに絵が入っているものすべてです。絵はイベントの数週間前に先に入ることもあり、入っているだけでまだ出ていないものもあります。</div>'),
    '<summary>배경에 붙는 초록 표시는 무슨 뜻인가요?</summary><div>그 포켓몬이 그 배경으로 나온 기록이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요.</div>': (
        '<summary>What does the green tag on a background mean?</summary><div>It means there is a record of that Pokémon appearing with that background. Records only list the species number, so costumes share the tag, but other forms like Galarian, Alolan, Armored or Apex don\'t get it.</div>',
        '<summary>背景に付く緑の表示はどういう意味ですか？</summary><div>そのポケモンがその背景で出た記録があるという意味です。記録は図鑑番号だけなので、コスチュームには同じく表示し、ガラル・アローラなどの別の姿やアーマード・APEXなどのフォルムには表示しません。</div>'),
    # 배경 종류: 데이터와 스크립트에서 같은 낱말로 바꾼다
    '"특별"': ('"Special"', '"スペシャル"'),
    '"지역"': ('"Location"', '"ロケーション"'),
}

# ── 새 언어 5개 (2026-11-28): MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어(브라질), 프랑스어, 독일어)} ──
# 게임 용어는 게임 문구 그대로: 색이 다른 filter_label_shiny(異色·Variocolor·Brilhante·Chromatique·Schillernd) · 교환 friendship_detail_trade
#   배경 filter_key_any_background(背卡·fondo·fundo·fond·Hintergrund) · 스페셜/로케이션 배경 special_background_filter_header / filter_label_location_card
#   전설·환상 filter_label_legendary / filter_label_mythical · 기술 이름 move_name_0388(공간절단)·move_name_0394(시간의포효) · 지역 이름 badge_pokedex_entries_gen7/8_title
# 호칭은 게임 문구 문체: 스페인어 tú · 프랑스어 tu · 독일어 du · 포르투갈어 você
_g5 = lambda key: tuple(' '.join(game(i)[key].split()) for i in range(2, 7))
_p5 = lambda no: tuple(pokemon(no, i) for i in range(2, 7))
_SM, _RT = _g5('move_name_0388'), _g5('move_name_0394')
_PAL, _PIKA, _CHAR = _p5(484), _p5(25), _p5(4)
_GAL, _ALO, _JOH = _g5('badge_pokedex_entries_gen8_title'), _g5('badge_pokedex_entries_gen7_title'), _g5('badge_pokedex_entries_gen2_title')
_HW = TOKEN['HALLOWEEN'][2:]
_LEG, _MYT = _g5('filter_label_legendary'), _g5('filter_label_mythical')
# 여러 번 쓰는 낱말: 구해요 / 드려요 / 이로치 / 배경 종류(특별·지역)
WANT5 = ('徵求', 'Busco', 'Procuro', 'Cherche', 'Suche')
GIVE5 = ('提供', 'Ofrezco', 'Ofereço', 'Offre', 'Biete')
SH5 = ('異色', 'Variocolor', 'Brilhante', 'Chromatique', 'Schillernd')
SP5 = ('特別', 'Especial', 'Especial', 'Spécial', 'Spezial')
LOC5 = ('紀念', 'Lugar', 'Localidade', 'Lieu', 'Ort')
_f = lambda *tpl: tuple(t.format(W=WANT5[i], G=GIVE5[i], SH=SH5[i], SP=SP5[i], LOC=LOC5[i], SM=_SM[i], RT=_RT[i], PAL=_PAL[i], PIKA=_PIKA[i], CHAR=_CHAR[i],
                                 GAL=_GAL[i], ALO=_ALO[i], JOH=_JOH[i], HW=_HW[i], LEG=_LEG[i], MYT=_MYT[i], L=CODES[i + 2]) for i, t in enumerate(tpl))
# _f 안에서는 { } 가 자리 표시라, 스크립트의 ${...} 는 ${{...}} 로 적는다

MORE = {
    '<title>이로치수집가 포켓몬 교환 리스트</title>': (
        '<title>寶可夢交換清單製作器 · Shiny Collector Tools</title>', '<title>Creador de listas de intercambio Pokémon · Shiny Collector Tools</title>',
        '<title>Criador de lista de trocas Pokémon · Shiny Collector Tools</title>', '<title>Créateur de liste d’échange Pokémon · Shiny Collector Tools</title>',
        '<title>Pokémon-Tauschliste erstellen · Shiny Collector Tools</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>異色收藏家</b> 工具箱', 'Pokémon GO <b>Shiny Collector</b> · Herramientas', 'Pokémon GO <b>Shiny Collector</b> · Ferramentas',
                                 'Pokémon GO <b>Shiny Collector</b> · Outils', 'Pokémon GO <b>Shiny Collector</b> Tools'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>異色收藏家</b>',) + ('Pokémon GO <b>Shiny Collector</b>',) * 4,
    '<span class="here">교환</span>': _f(*['<span class="here">%s</span>' % w for w in ('交換', 'Intercambio', 'Troca', 'Échange', 'Tausch')]),
    '<h1>포켓몬 교환 리스트 만들기</h1>': ('<h1>製作寶可夢交換清單</h1>', '<h1>Crea tu lista de intercambio Pokémon</h1>', '<h1>Crie sua lista de trocas Pokémon</h1>',
                                '<h1>Crée ta liste d’échange Pokémon</h1>', '<h1>Pokémon-Tauschliste erstellen</h1>'),
    '>교환 리스트<': ('>交換清單<', '>Lista de intercambio<', '>Lista de trocas<', '>Liste d’échange<', '>Tauschliste<'),
    'aria-label="구해요와 드려요 목록을 담은 교환 리스트 카드. 칸을 누르면 고칠 수 있습니다."': _f(
        'aria-label="列出「{W}」與「{G}」的交換清單卡片。點選格子即可編輯。"', 'aria-label="Tarjeta de intercambio con las listas {W} y {G}. Toca una casilla para editarla."',
        'aria-label="Cartão de trocas com as listas {W} e {G}. Toque em um espaço para editar."', 'aria-label="Carte d’échange avec les listes {W} et {G}. Touche une case pour la modifier."',
        'aria-label="Tauschkarte mit den Listen {W} und {G}. Tippe auf ein Feld, um es zu bearbeiten."'),
    '>이미지로 저장<': ('>儲存為圖片<', '>Guardar imagen<', '>Salvar imagem<', '>Enregistrer l’image<', '>Als Bild speichern<'),
    'aria-label="칸 크기"': ('aria-label="格子大小"', 'aria-label="Tamaño de las casillas"', 'aria-label="Tamanho dos espaços"', 'aria-label="Taille des cases"', 'aria-label="Feldgröße"'),
    '>크게<': ('>大<', '>Grande<', '>Grande<', '>Grand<', '>Groß<'), '>보통<': ('>中<', '>Mediano<', '>Médio<', '>Moyen<', '>Mittel<'), '>작게<': ('>小<', '>Pequeño<', '>Pequeno<', '>Petit<', '>Klein<'),
    '고른 칸 빼기': ('移除所選格子', 'Quitar casilla', 'Remover espaço', 'Retirer la case', 'Feld entfernen'),
    '전부 지우기': ('全部清除', 'Borrar todo', 'Limpar tudo', 'Tout effacer', 'Alles löschen'),
    '꾹 눌러 전부 지우기': ('長按全部清除', 'Mantén para borrar todo', 'Segure para limpar tudo', 'Maintiens pour tout effacer', 'Halten: alles löschen'),
    '>이로치</button>': _f(*['>{SH}</button>'] * 5),
    '>일반</button>': ('>一般</button>',) + ('>Normal</button>',) * 4,
    '아래 목록에서 포켓몬을 누르면 카드에 들어가요': ('點選下方清單裡的寶可夢，就會加入卡片', 'Toca un Pokémon de la lista de abajo para añadirlo a la tarjeta', 'Toque em um Pokémon da lista abaixo para colocá-lo no cartão',
                                'Touche un Pokémon dans la liste ci-dessous pour l’ajouter à la carte', 'Tippe unten in der Liste auf ein Pokémon, um es zur Karte hinzuzufügen'),
    '찾는 포켓몬이 없어요. 다른 이름으로 찾아 보세요.': ('找不到寶可夢。請試試其他名稱。', 'No se ha encontrado ningún Pokémon. Prueba con otro nombre.', 'Nenhum Pokémon encontrado. Tente outro nome.',
                                    'Aucun Pokémon trouvé. Essaie un autre nom.', 'Kein Pokémon gefunden. Versuche es mit einem anderen Namen.'),
    '<span class="rlab">최근</span>': tuple('<span class="rlab">%s</span>' % w for w in ('最近', 'Recientes', 'Recentes', 'Récents', 'Zuletzt')),
    '`「${MON.get(t.id)[2]}」 칸을 뺐어요`': ('`已移除「${MON.get(t.id)[2]}」`', '`Has quitado a ${MON.get(t.id)[2]}`', '`${MON.get(t.id)[2]} removido`', '`${MON.get(t.id)[2]} retiré`', '`${MON.get(t.id)[2]} entfernt`'),
    'aria-label="이로치 또는 일반"': ('aria-label="異色或一般"', 'aria-label="Variocolor o normal"', 'aria-label="Brilhante ou normal"', 'aria-label="Chromatique ou normal"', 'aria-label="Schillernd oder normal"'),
    '<button type="button" data-v="1">이로치</button><button type="button" data-v="0">일반</button>': _f(
        '<button type="button" data-v="1">{SH}</button><button type="button" data-v="0">一般</button>', *['<button type="button" data-v="1">{SH}</button><button type="button" data-v="0">Normal</button>'] * 4),
    '칸 아래에 적을 말 (기술 이름 등, 비워도 돼요)': ('格子下方的文字（招式名稱等，可留空）', 'Texto bajo la casilla (nombre del ataque, etc.; opcional)', 'Texto abaixo do espaço (nome do ataque etc.; opcional)',
                                     'Texte sous la case (nom d’attaque, etc. ; facultatif)', 'Text unter dem Feld (z. B. Attackenname; optional)'),
    'placeholder="예: 공간절단, 시간의포효"': _f('placeholder="例如：{SM}、{RT}"', 'placeholder="p. ej.: {SM}, {RT}"', 'placeholder="ex.: {SM}, {RT}"', 'placeholder="ex. : {SM}, {RT}"', 'placeholder="z. B. {SM}, {RT}"'),
    # 칩 글자는 그대로 칸 아래 글씨가 된다(16자까지 저장) → 16자 안으로
    '<button type="button">레거시 기술</button><button type="button">배경 있음</button>': tuple('<button type="button">%s</button><button type="button">%s</button>' % w for w in (
        ('絕版招式', '有背卡'), ('Ataque legado', 'Con fondo'), ('Ataque legado', 'Com fundo'), ('Attaque héritage', 'Avec fond'), ('Legacy-Attacke', 'Mit Hintergrund'))),
    '`배경: ${BGM.get(t.bg)[1]}` : "배경 고르기"': ('`背卡：${BGM.get(t.bg)[1]}` : "選擇背卡"', '`Fondo: ${BGM.get(t.bg)[1]}` : "Elegir fondo"', '`Fundo: ${BGM.get(t.bg)[1]}` : "Escolher fundo"',
                                           '`Fond : ${BGM.get(t.bg)[1]}` : "Choisir un fond"', '`Hintergrund: ${BGM.get(t.bg)[1]}` : "Hintergrund wählen"'),
    '>배경 고르기<': ('>選擇背卡<', '>Elegir fondo<', '>Escolher fundo<', '>Choisir un fond<', '>Hintergrund wählen<'),
    'aria-label="앞으로 옮기기"': ('aria-label="往前移"', 'aria-label="Mover hacia delante"', 'aria-label="Mover para a frente"', 'aria-label="Déplacer vers l’avant"', 'aria-label="Nach vorne verschieben"'),
    'aria-label="뒤로 옮기기"': ('aria-label="往後移"', 'aria-label="Mover hacia atrás"', 'aria-label="Mover para trás"', 'aria-label="Déplacer vers l’arrière"', 'aria-label="Nach hinten verschieben"'),
    '고른 포켓몬이 들어갈 곳': ('加入到', 'Añadir a', 'Adicionar a', 'Ajouter à', 'Hinzufügen zu'),
    'aria-label="고른 포켓몬이 들어갈 목록"': ('aria-label="所選寶可夢要加入的清單"', 'aria-label="Lista a la que se añaden los Pokémon elegidos"', 'aria-label="Lista em que os Pokémon escolhidos entram"',
                                   'aria-label="Liste où vont les Pokémon choisis"', 'aria-label="Liste, in die gewählte Pokémon kommen"'),
    '<button type="button" data-v="want">구해요</button><button type="button" data-v="give">드려요</button>': _f(*['<button type="button" data-v="want">{W}</button><button type="button" data-v="give">{G}</button>'] * 5),
    '카드 위에 적을 말 (닉네임, 지역 등. 비워도 돼요)': ('卡片上方的文字（暱稱、地區等，可留空）', 'Texto en la parte superior de la tarjeta (apodo, zona, etc.; opcional)', 'Texto no topo do cartão (apelido, região etc.; opcional)',
                                       'Texte en haut de la carte (pseudo, région, etc. ; facultatif)', 'Text oben auf der Karte (Spitzname, Region usw.; optional)'),
    'placeholder="예: 이로치수집가 · 서울 · 100km 이상 환영"': ('placeholder="例如：ShinyCollector · 首爾 · 歡迎100km以上"', 'placeholder="p. ej.: ShinyCollector · Seúl · 100 km o más"', 'placeholder="ex.: ShinyCollector · Seul · 100 km ou mais"',
                                                'placeholder="ex. : ShinyCollector · Séoul · 100 km et plus"', 'placeholder="z. B. ShinyCollector · Seoul · gern 100 km+"'),
    '>포켓몬 추가<': ('>新增寶可夢<', '>Añadir Pokémon<', '>Adicionar Pokémon<', '>Ajouter des Pokémon<', '>Pokémon hinzufügen<'),
    '>고른 칸의 배경<': ('>所選格子的背卡<', '>Fondo de la casilla<', '>Fundo do espaço<', '>Fond de la case<', '>Hintergrund fürs Feld<'),
    '목록에 보일 그림 · 새로 넣을 칸': ('清單圖片 · 新增的格子', 'Imágenes de la lista · casillas nuevas', 'Imagens da lista · novos espaços', 'Images de la liste · nouvelles cases', 'Bilder in der Liste · neue Felder'),
    'aria-label="목록에 보일 그림"': ('aria-label="清單顯示的圖片"', 'aria-label="Imágenes de la lista"', 'aria-label="Imagens da lista"', 'aria-label="Images de la liste"', 'aria-label="Bilder in der Liste"'),
    'placeholder="이름으로 찾기 (예: 펄기아, 한복, 할로윈)" aria-label="포켓몬 이름으로 찾기"': _f(
        'placeholder="用名稱搜尋（例如：{PAL}、Hanbok、{HW}）" aria-label="用名稱搜尋寶可夢"', 'placeholder="Buscar por nombre (p. ej.: {PAL}, Hanbok, {HW})" aria-label="Buscar Pokémon por nombre"',
        'placeholder="Buscar por nome (ex.: {PAL}, Hanbok, {HW})" aria-label="Buscar Pokémon por nome"', 'placeholder="Rechercher par nom (ex. : {PAL}, Hanbok, {HW})" aria-label="Rechercher un Pokémon par son nom"',
        'placeholder="Nach Namen suchen (z. B. {PAL}, Hanbok, {HW})" aria-label="Pokémon nach Namen suchen"'),
    '>더 보기</button>': ('>顯示更多</button>', '>Ver más</button>', '>Ver mais</button>', '>Voir plus</button>', '>Mehr anzeigen</button>'),
    'aria-label="더 보기"': ('aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    '<b>이로치 영상 보러 가기</b><span>한복 피카츄, 고글 파이리, 성도 이로치 100마리</span>': _f(
        '<b>異色影片（韓文）</b><span>Hanbok{PIKA}、Goggles{CHAR}、{JOH}異色100隻</span>', '<b>Vídeos de variocolores (en coreano)</b><span>{PIKA} Hanbok, {CHAR} Goggles, 100 variocolores de {JOH}</span>',
        '<b>Vídeos de Brilhantes (em coreano)</b><span>{PIKA} Hanbok, {CHAR} Goggles, 100 Brilhantes de {JOH}</span>', '<b>Vidéos de chromatiques (en coréen)</b><span>{PIKA} Hanbok, {CHAR} Goggles, 100 chromatiques de {JOH}</span>',
        '<b>Videos zu Schillernden (Koreanisch)</b><span>Hanbok-{PIKA}, Goggles-{CHAR}, 100 Schillernde aus {JOH}</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>一頁整理（韓文）</b><span>在部落格存下來看</span>', '<b>Guías de una página (en coreano)</b><span>Guárdalas desde el blog</span>', '<b>Guias de uma página (em coreano)</b><span>Salve pelo blog</span>',
        '<b>Guides en une page (en coréen)</b><span>À enregistrer depuis le blog</span>', '<b>Übersichten auf einer Seite (Koreanisch)</b><span>Im Blog speichern und ansehen</span>'),
    '>알아 두면 좋은 것<': ('>值得知道的事<', '>Conviene saber<', '>Bom saber<', '>Bon à savoir<', '>Gut zu wissen<'),
    '<b>칸 아래 글씨</b><div>공간절단·시간의포효처럼 <b>지금은 배울 수 없는 기술</b>을 가진 포켓몬은 값어치가 달라요. 칸을 누르고 아래에 기술 이름을 적어 두면 한눈에 보입니다. 개체값은 교환하면 새로 정해지니 적을 필요가 없어요.</div>': _f(
        '<b>格子下方的文字</b><div>擁有{SM}、{RT}這類<b>現在學不到的招式</b>的寶可夢，價值不一樣。點選格子，在下方寫上招式名稱，就能一眼看出來。個體值在交換後會重新決定，所以不用寫。</div>',
        '<b>Texto bajo las casillas</b><div>Los Pokémon con <b>ataques que ya no se pueden aprender</b>, como {SM} o {RT}, valen más. Toca una casilla y escribe debajo el nombre del ataque para que se vea de un vistazo. No hace falta apuntar los IV: se vuelven a determinar al intercambiar.</div>',
        '<b>Texto abaixo dos espaços</b><div>Pokémon com <b>ataques que não podem mais ser aprendidos</b>, como {SM} ou {RT}, valem mais. Toque em um espaço e escreva o nome do ataque embaixo para ver de relance. Não precisa anotar os IVs: eles são definidos de novo na troca.</div>',
        '<b>Texte sous les cases</b><div>Les Pokémon qui ont des <b>attaques qu’on ne peut plus apprendre</b>, comme {SM} ou {RT}, valent plus. Touche une case et écris le nom de l’attaque en dessous pour le voir d’un coup d’œil. Inutile de noter les IV : ils sont redéfinis lors de l’échange.</div>',
        '<b>Text unter den Feldern</b><div>Pokémon mit <b>Attacken, die sich derzeit nicht erlernen lassen</b>, etwa {SM} oder {RT}, sind mehr wert. Tippe auf ein Feld und schreibe den Attackennamen darunter, dann sieht man es auf einen Blick. IV-Werte brauchst du nicht zu notieren: Sie werden beim Tausch neu festgelegt.</div>'),
    '<b>그림이 있다고 나온 건 아니에요</b><div>여기 있는 이로치는 <b>게임 파일에 그림이 들어 있는 것</b> 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<b>有圖片不代表已經登場</b><div>這裡的異色是<b>遊戲檔案裡有圖片的</b>全部。圖片有時會在活動前幾週先加入，也有只在檔案裡、還沒開放的。</div>',
        '<b>Que haya imagen no significa que haya salido</b><div>Los variocolores de aquí son <b>todos los que tienen imagen en los archivos del juego</b>. A veces las imágenes llegan semanas antes de un evento, y algunas están en los archivos pero aún no se han lanzado.</div>',
        '<b>Ter imagem não significa que já foi lançado</b><div>Os Brilhantes daqui são <b>todos os que têm imagem nos arquivos do jogo</b>. Às vezes as imagens chegam semanas antes de um evento, e algumas estão nos arquivos mas ainda não foram lançadas.</div>',
        '<b>Une image ne veut pas dire qu’il est sorti</b><div>Les chromatiques présentés ici sont <b>tous ceux qui ont une image dans les fichiers du jeu</b>. Les images arrivent parfois des semaines avant un évènement, et certaines sont dans les fichiers sans être encore sorties.</div>',
        '<b>Ein Bild heißt nicht, dass es erschienen ist</b><div>Die Schillernden hier sind <b>alle, zu denen es in den Spieldateien ein Bild gibt</b>. Bilder kommen manchmal Wochen vor einem Event dazu, und manche sind nur in den Dateien und noch nicht veröffentlicht.</div>'),
    '<b>나온 적 있는 배경</b><div>초록 표시는 <b>그 포켓몬이 그 배경으로 나온 기록</b>이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요. 「바탕만」은 달·무늬 같은 효과가 게임 안에서 따로 얹히는 배경이라 실제 화면보다 단순하게 보여요.</div>': _f(
        '<b>曾經登場的背卡</b><div>綠色標示代表<b>有那隻寶可夢以那張背卡登場的紀錄</b>。紀錄只留下圖鑑編號，所以造型寶可夢也會一起標示，但{GAL}、{ALO}等其他樣子，或Armored、至尊等型態不會標示。「僅底圖」是月亮、花紋等效果在遊戲內另外疊加的背卡，所以看起來比實際畫面簡單。</div>',
        '<b>Fondos con los que ha aparecido</b><div>La marca verde significa que <b>hay constancia de que ese Pokémon ha aparecido con ese fondo</b>. Los registros solo guardan el número de especie, así que también se marca en los disfraces, pero no en otras formas como las de {GAL} o {ALO}, ni en Armored o Ápex. «Solo base» son fondos a los que el juego añade aparte efectos como lunas o motivos, por eso aquí se ven más sencillos que en pantalla.</div>',
        '<b>Fundos com que já apareceu</b><div>A marca verde significa que <b>há registro de que aquele Pokémon apareceu com aquele fundo</b>. Os registros só guardam o número da espécie, então os fantasiados também recebem a marca, mas outras formas, como as de {GAL} ou {ALO}, e Armored ou Apex não recebem. «Só base» são fundos em que o jogo aplica à parte efeitos como luas ou padrões, por isso aqui parecem mais simples do que na tela.</div>',
        '<b>Fonds avec lesquels il est apparu</b><div>La marque verte signifie qu’<b>il existe une trace de ce Pokémon apparu avec ce fond</b>. Les relevés ne donnent que le numéro d’espèce : les costumes ont donc aussi la marque, mais pas les autres formes comme celles de {GAL} ou d’{ALO}, ni Armored ou Apex. « Base seule » désigne les fonds auxquels le jeu ajoute à part des effets comme des lunes ou des motifs ; ils paraissent donc plus simples ici qu’à l’écran.</div>',
        '<b>Hintergründe, mit denen es schon erschienen ist</b><div>Die grüne Markierung bedeutet, dass <b>es einen Beleg gibt, dass dieses Pokémon mit diesem Hintergrund erschienen ist</b>. Die Belege nennen nur die Artnummer, deshalb gilt die Markierung auch für Kostüme, nicht aber für andere Formen wie {GAL}- oder {ALO}-Formen oder für Armored und Apex. „Nur Basis“ sind Hintergründe, auf die das Spiel Effekte wie Monde oder Muster separat legt; sie sehen hier deshalb schlichter aus als im Spiel.</div>'),
    '<b>내 목록은 이 기기에만</b><div>만든 목록은 이 브라우저에만 저장돼요. 서버로 보내지 않습니다. 다른 기기에서는 처음부터 다시 만들어야 해요.</div>': (
        '<b>清單只存在這台裝置</b><div>製作的清單只會儲存在這個瀏覽器，不會傳到伺服器。在其他裝置上需要從頭重新製作。</div>',
        '<b>Tu lista se queda en este dispositivo</b><div>La lista solo se guarda en este navegador y no se envía a ningún servidor. En otro dispositivo tendrás que hacerla de nuevo.</div>',
        '<b>Sua lista fica só neste aparelho</b><div>A lista é salva apenas neste navegador e não é enviada a nenhum servidor. Em outro aparelho você precisará fazê-la de novo.</div>',
        '<b>Ta liste reste sur cet appareil</b><div>La liste est enregistrée uniquement dans ce navigateur et n’est envoyée à aucun serveur. Sur un autre appareil, il faudra la refaire depuis le début.</div>',
        '<b>Deine Liste bleibt auf diesem Gerät</b><div>Die Liste wird nur in diesem Browser gespeichert und nicht an einen Server gesendet. Auf einem anderen Gerät musst du sie neu erstellen.</div>'),
    '<em>구해요·드려요</em>를 한 장으로': _f('<em>{W}·{G}</em>，一張圖搞定', '<em>{W} · {G}</em> en una sola imagen', '<em>{W} · {G}</em> em uma só imagem', '<em>{W} · {G}</em> en une seule image', '<em>{W} · {G}</em> auf einer Karte'),
    '교환 구할 때 글로 길게 쓰는 대신 그림 한 장으로 보여 주세요. 이로치·코스튬을 고르고, 배경이 붙은 개체는 배경까지 입히고, 레거시 기술은 칸 아래에 적으면 됩니다. 서울·인천·제주 같은 한국 배경도 있어요.': (
        '找人交換時，不用寫一大段文字，用一張圖就能說明。選好異色和造型寶可夢，有背卡的就加上背卡，絕版招式寫在格子下方就行。也有首爾、仁川、濟州等韓國的背卡。',
        'Cuando busques intercambios, enséñalo en una sola imagen en vez de escribir un texto largo. Elige variocolores y disfraces, pon el fondo a los que lo tienen y escribe los ataques legado bajo las casillas. También hay fondos de Corea, como Seúl, Incheon y Jeju.',
        'Ao procurar trocas, mostre tudo em uma só imagem em vez de escrever um texto longo. Escolha Brilhantes e fantasiados, aplique o fundo nos que têm e escreva os ataques legado abaixo dos espaços. Também há fundos da Coreia, como Seul, Incheon e Jeju.',
        'Quand tu cherches des échanges, montre tout en une seule image au lieu d’écrire un long message. Choisis des chromatiques et des costumes, ajoute le fond à ceux qui en ont un et note les attaques héritage sous les cases. Il y a aussi des fonds de Corée comme Séoul, Incheon et Jeju.',
        'Zeig bei der Tauschsuche alles auf einem Bild, statt einen langen Text zu schreiben. Wähle Schillernde und Kostüme, gib Exemplaren mit Hintergrund ihren Hintergrund und schreibe Legacy-Attacken unter die Felder. Auch koreanische Hintergründe wie Seoul, Incheon und Jeju sind dabei.'),
    '<a href="../">도구함</a>': _f('<a href="/{L}/">工具箱</a>', '<a href="/{L}/">Herramientas</a>', '<a href="/{L}/">Ferramentas</a>', '<a href="/{L}/">Outils</a>', '<a href="/{L}/">Tools</a>'),
    '포켓몬 그림: Pokémon GO 게임 파일(PokeMiners 정리본). 배경 그림과 "나온 적 있음" 기록: Bulbapedia · pogokit.com 정리본. 폼·코스튬 이름은 게임 파일의 이름을 풀어 쓴 것이라 공식 명칭과 다를 수 있어요. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        '寶可夢圖片：Pokémon GO遊戲檔案（PokeMiners整理版）。背卡圖片與「曾經登場」紀錄：Bulbapedia、pogokit.com。造型名稱是依遊戲檔案名稱寫成，可能與官方名稱不同。背卡名稱為英文。這是與任天堂、Niantic無關的粉絲工具。',
        'Imágenes de Pokémon: archivos del juego Pokémon GO (recopilados por PokeMiners). Imágenes de fondos y registros de «ha aparecido»: Bulbapedia · pogokit.com. Los nombres de disfraces salen de los nombres de archivo del juego y pueden no coincidir con los oficiales. Los nombres de los fondos están en inglés. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
        'Imagens de Pokémon: arquivos do jogo Pokémon GO (compilados por PokeMiners). Imagens de fundos e registros de «já apareceu»: Bulbapedia · pogokit.com. Os nomes dos trajes vêm dos nomes de arquivo do jogo e podem diferir dos oficiais. Os nomes dos fundos estão em inglês. Ferramenta feita por fãs, sem ligação com a Nintendo ou a Niantic.',
        'Images de Pokémon : fichiers du jeu Pokémon GO (compilés par PokeMiners). Images des fonds et relevés « déjà apparu » : Bulbapedia · pogokit.com. Les noms de costumes viennent des noms de fichiers du jeu et peuvent différer des noms officiels. Les noms des fonds sont en anglais. Outil de fans, sans lien avec Nintendo ni Niantic.',
        'Pokémon-Bilder: Spieldateien von Pokémon GO (zusammengestellt von PokeMiners). Hintergrundbilder und Belege für „schon erschienen“: Bulbapedia · pogokit.com. Kostümnamen sind aus den Dateinamen des Spiels abgeleitet und können von den offiziellen Namen abweichen. Hintergrundnamen sind englisch. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    '[["want", "구해요", "#6BF2A6"], ["give", "드려요", "#FFD86B"]]': _f(*['[["want", "{W}", "#6BF2A6"], ["give", "{G}", "#FFD86B"]]'] * 5),
    'ctx.fillText("포켓몬 교환 리스트", CW / 2, 96)': tuple('ctx.fillText("%s", CW / 2, 96)' % w for w in ('寶可夢交換清單', 'Lista de intercambio Pokémon', 'Lista de trocas Pokémon', 'Liste d’échange Pokémon', 'Pokémon-Tauschliste')),
    '"아래에서 포켓몬을 고르면 여기에 들어가요" : "비어 있어요"': (
        '"在下方選擇寶可夢，就會加到這裡" : "空的"', '"Elige Pokémon abajo para añadirlos aquí" : "Vacío"', '"Escolha Pokémon abaixo para colocá-los aqui" : "Vazio"',
        '"Choisis des Pokémon ci-dessous pour les ajouter ici" : "Vide"', '"Wähle unten Pokémon aus, um sie hier hinzuzufügen" : "Leer"'),
    'ctx.fillText("포켓몬고 이로치 수집가", PAD, CH - 34)': ('ctx.fillText("Pokémon GO 異色收藏家", PAD, CH - 34)',) + ('ctx.fillText("Pokémon GO Shiny Collector", PAD, CH - 34)',) * 4,
    '[["c", "코스튬"], ["l", "전설·환상"], ...GENS.map((_, i) => [String(i), `${i + 1}세대`])]': _f(
        '[["c", "造型"], ["l", "{LEG}·{MYT}"], ...GENS.map((_, i) => [String(i), `第${{i + 1}}世代`])]',
        '[["c", "Disfraces"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]',
        '[["c", "Fantasiados"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]',
        '[["c", "Costumes"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gén. ${{i + 1}}`])]',
        '[["c", "Kostüme"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]'),
    '`${S.q ? `"${S.q}" ` : ""}${rows.length}개 · 누르면 「${S.target === "want" ? "구해요" : "드려요"}」에 들어가요`': _f(
        '`${{S.q ? `「${{S.q}}」 ` : ""}}${{rows.length}}個 · 點選即可加入「${{S.target === "want" ? "{W}" : "{G}"}}」`',
        '`${{S.q ? `"${{S.q}}" ` : ""}}${{rows.length}} · toca para añadir a «${{S.target === "want" ? "{W}" : "{G}"}}»`',
        '`${{S.q ? `"${{S.q}}" ` : ""}}${{rows.length}} · toque para adicionar a «${{S.target === "want" ? "{W}" : "{G}"}}»`',
        '`${{S.q ? `"${{S.q}}" ` : ""}}${{rows.length}} · touche pour ajouter à « ${{S.target === "want" ? "{W}" : "{G}"}} »`',
        '`${{S.q ? `"${{S.q}}" ` : ""}}${{rows.length}} · tippen, um zu „${{S.target === "want" ? "{W}" : "{G}"}}“ hinzuzufügen`'),
    '`더 보기 (${rows.length - S.limit}개 남음)`': ('`顯示更多（還有${rows.length - S.limit}個）`', '`Ver más (quedan ${rows.length - S.limit})`', '`Ver mais (restam ${rows.length - S.limit})`',
                                           '`Voir plus (${rows.length - S.limit} restants)`', '`Mehr anzeigen (noch ${rows.length - S.limit})`'),
    '"먼저 위 카드에서 칸을 눌러 고르세요."': ('"請先點選上方卡片的格子。"', '"Primero toca una casilla de la tarjeta de arriba."', '"Primeiro toque em um espaço do cartão acima."',
                                '"Touche d’abord une case de la carte ci-dessus."', '"Tippe zuerst oben auf ein Feld der Karte."'),
    '`${r[2]} 나온 적 있는 배경 ${real.length}`': ('`${r[2]}登場過的背卡 ${real.length}`', '`${r[2]} ha aparecido con ${real.length}`', '`${r[2]} já apareceu com ${real.length}`',
                                           '`${r[2]} est apparu avec ${real.length}`', '`${r[2]}: erschienen mit ${real.length}`'),
    '`한국 ${BGS.filter((b) => b[3]).length}`': tuple('`%s ${BGS.filter((b) => b[3]).length}`' % w for w in ('韓國', 'Corea', 'Coreia', 'Corée', 'Korea')),
    '`특별 ${BGS.filter((b) => b[2] === "특별").length}`': tuple('`%s ${BGS.filter((b) => b[2] === "특별").length}`' % w for w in SP5),
    '`지역 ${BGS.filter((b) => b[2] === "지역").length}`': tuple('`%s ${BGS.filter((b) => b[2] === "지역").length}`' % w for w in LOC5),
    '"종 단위 기록이에요. 코스튬은 알 수 없고, 다른 모습(가라르 등)은 빼고 보여 줘요." : `${rows.length}장`': _f(
        '"這是以種類為單位的紀錄。無法得知造型，其他樣子（{GAL}等）不列入。" : `${{rows.length}}張`',
        '"Los registros son por especie. No se sabe el disfraz y se excluyen otras formas ({GAL}, etc.)." : `${{rows.length}}`',
        '"Os registros são por espécie. Não se sabe o traje, e outras formas ({GAL} etc.) ficam de fora." : `${{rows.length}}`',
        '"Les relevés sont par espèce. Le costume n’est pas connu et les autres formes ({GAL}, etc.) sont exclues." : `${{rows.length}}`',
        '"Die Belege gelten pro Art. Kostüme sind nicht bekannt, andere Formen ({GAL} usw.) sind ausgenommen." : `${{rows.length}}`'),
    '>배경 없음</button>': ('>無背卡</button>', '>Sin fondo</button>', '>Sem fundo</button>', '>Sans fond</button>', '>Kein Hintergrund</button>'),
    '"이로치로 나옴" : "나온 적 있음"': ('"以異色登場" : "曾經登場"', '"Salió variocolor" : "Ha aparecido"', '"Saiu Brilhante" : "Já apareceu"', '"Apparu chromatique" : "Déjà apparu"', '"Schillernd erschienen" : "Schon erschienen"'),
    '<span class="tag plain">바탕만</span>': tuple('<span class="tag plain">%s</span>' % w for w in ('僅底圖', 'Solo base', 'Só base', 'Base seule', 'Nur Basis')),
    '"「드려요」로" : "「구해요」로"': _f('"移到「{G}」" : "移到「{W}」"', '"Pasar a {G}" : "Pasar a {W}"', '"Mover para {G}" : "Mover para {W}"', '"Vers {G}" : "Vers {W}"', '"Zu „{G}“" : "Zu „{W}“"'),
    'toast("한 장에 96칸까지만 넣을 수 있어요")': ('toast("一張最多只能放96格")', 'toast("Caben hasta 96 casillas por tarjeta")', 'toast("Cabem até 96 espaços por cartão")', 'toast("96 cases maximum par carte")', 'toast("Höchstens 96 Felder pro Karte")'),
    'toast(`「${S.target === "want" ? "구해요" : "드려요"}」에 넣었어요`)': _f(
        'toast(`已加入「${{S.target === "want" ? "{W}" : "{G}"}}」`)', 'toast(`Añadido a «${{S.target === "want" ? "{W}" : "{G}"}}»`)', 'toast(`Adicionado a «${{S.target === "want" ? "{W}" : "{G}"}}»`)',
        'toast(`Ajouté à « ${{S.target === "want" ? "{W}" : "{G}"}} »`)', 'toast(`Zu „${{S.target === "want" ? "{W}" : "{G}"}}“ hinzugefügt`)'),
    '"한 번 더 누르면 지워요"': ('"再按一次就會清除"', '"Toca otra vez para borrar"', '"Toque de novo para limpar"', '"Touche encore pour effacer"', '"Zum Löschen erneut tippen"'),
    'toast("전부 지웠어요")': ('toast("已全部清除")', 'toast("Todo borrado")', 'toast("Tudo limpo")', 'toast("Tout est effacé")', 'toast("Alles gelöscht")'),
    'toast("먼저 포켓몬을 골라 주세요")': ('toast("請先選擇寶可夢")', 'toast("Elige primero algún Pokémon")', 'toast("Escolha algum Pokémon primeiro")', 'toast("Choisis d’abord des Pokémon")', 'toast("Wähle zuerst Pokémon aus")'),
    '"포켓몬_교환_리스트.png"': ('"寶可夢交換清單.png"', '"lista_de_intercambio_pokemon.png"', '"lista_de_trocas_pokemon.png"', '"liste_echange_pokemon.png"', '"pokemon_tauschliste.png"'),
    'toast("이미지를 저장했어요")': ('toast("已儲存圖片")', 'toast("Imagen guardada")', 'toast("Imagem salva")', 'toast("Image enregistrée")', 'toast("Bild gespeichert")'),
    '"포켓몬 교환"), document.fonts.load(\'700 26px "IBM Plex Sans KR"\', "공간절단")': tuple(
        '"%s"), document.fonts.load(\'700 26px "IBM Plex Sans KR"\', "%s")' % w for w in zip(('寶可夢交換', 'Pokemon intercambio', 'Pokemon trocas', 'Pokemon echange', 'Pokemon Tausch'), _SM)),
    # 주소로 받은 목록 · 배경 입혀보기 링크 · 자주 묻는 질문
    '<p>주소로 받은 목록을 보고 있어요. 저장해 둔 내 목록은 그대로 있고, 여기서 고친 것은 저장되지 않아요.</p>': (
        '<p>你正在看從連結開啟的清單。你儲存的清單沒有變動，在這裡修改的內容不會儲存。</p>',
        '<p>Estás viendo una lista abierta desde un enlace. Tu lista guardada sigue igual y los cambios que hagas aquí no se guardan.</p>',
        '<p>Você está vendo uma lista aberta por um link. Sua lista salva continua igual, e as alterações feitas aqui não são salvas.</p>',
        '<p>Tu regardes une liste ouverte depuis un lien. Ta liste enregistrée reste intacte et les modifications faites ici ne sont pas enregistrées.</p>',
        '<p>Du siehst eine Liste aus einem Link. Deine gespeicherte Liste bleibt unverändert, und Änderungen hier werden nicht gespeichert.</p>'),
    '>내 목록으로 돌아가기<': ('>回到我的清單<', '>Volver a mi lista<', '>Voltar à minha lista<', '>Revenir à ma liste<', '>Zurück zu meiner Liste<'),
    '>이 목록을 내 목록으로<': ('>把這份清單設為我的清單<', '>Usar esta como mi lista<', '>Usar esta como minha lista<', '>En faire ma liste<', '>Als meine Liste übernehmen<'),
    'FX.toast("이 목록을 내 목록으로 바꿨어요"': ('FX.toast("已把這份清單設為你的清單"', 'FX.toast("Esta es ahora tu lista"', 'FX.toast("Esta agora é a sua lista"', 'FX.toast("C’est maintenant ta liste"', 'FX.toast("Das ist jetzt deine Liste"'),
    'toast("잠시 뒤에 다시 눌러 주세요")': ('toast("請稍後再按一次")', 'toast("Vuelve a tocar dentro de un momento")', 'toast("Toque de novo daqui a pouco")', 'toast("Réessaie dans un instant")', 'toast("Tippe gleich noch einmal")'),
    '>배경 입혀보기에서 보기<': ('>在背卡預覽中查看<', '>Ver en Vista previa de fondos<', '>Ver na Prévia de fundos<', '>Voir dans l’Aperçu des fonds<', '>In der Hintergrund-Vorschau ansehen<'),
    '<summary>포켓몬고 교환 리스트 이미지는 어떻게 만드나요?</summary><div>아래 목록에서 포켓몬을 누르면 카드의 「구해요」나 「드려요」에 들어가요. 이로치·코스튬을 고르고, 배경이 붙은 개체는 배경까지 입히고, 레거시 기술은 칸 아래에 적은 다음 「이미지로 저장」을 누르면 그림 한 장이 됩니다. 한 장에 96칸까지 넣을 수 있어요.</div>': _f(
        '<summary>Pokémon GO的交換清單圖片要怎麼製作？</summary><div>點選下方清單裡的寶可夢，就會加入卡片的「{W}」或「{G}」。選好異色和造型寶可夢，有背卡的就加上背卡，把絕版招式寫在格子下方，再按「儲存為圖片」，就會變成一張圖。一張最多可以放96格。</div>',
        '<summary>¿Cómo se hace una imagen de lista de intercambio de Pokémon GO?</summary><div>Toca un Pokémon de la lista de abajo y entrará en «{W}» o en «{G}» de la tarjeta. Elige variocolores y disfraces, pon el fondo a los que lo tienen, escribe los ataques legado bajo las casillas y toca «Guardar imagen» para obtener una sola imagen. En una tarjeta caben hasta 96 casillas.</div>',
        '<summary>Como faço uma imagem de lista de trocas do Pokémon GO?</summary><div>Toque em um Pokémon da lista abaixo e ele entra em «{W}» ou «{G}» no cartão. Escolha Brilhantes e fantasiados, aplique o fundo nos que têm, escreva os ataques legado abaixo dos espaços e toque em «Salvar imagem» para ter uma só imagem. Cabem até 96 espaços em um cartão.</div>',
        '<summary>Comment créer une image de liste d’échange Pokémon GO ?</summary><div>Touche un Pokémon dans la liste ci-dessous : il entre dans « {W} » ou « {G} » sur la carte. Choisis des chromatiques et des costumes, ajoute le fond à ceux qui en ont un, note les attaques héritage sous les cases, puis touche « Enregistrer l’image » pour obtenir une seule image. Une carte contient jusqu’à 96 cases.</div>',
        '<summary>Wie erstelle ich ein Tauschlisten-Bild für Pokémon GO?</summary><div>Tippe unten in der Liste auf ein Pokémon, dann kommt es auf der Karte zu „{W}“ oder „{G}“. Wähle Schillernde und Kostüme, gib Exemplaren mit Hintergrund ihren Hintergrund, schreibe Legacy-Attacken unter die Felder und tippe auf „Als Bild speichern“ – so entsteht ein einziges Bild. Auf eine Karte passen bis zu 96 Felder.</div>'),
    '<summary>만든 교환 리스트는 어디에 저장되나요?</summary><div>만든 목록은 이 브라우저에만 저장돼요. 서버로 보내지 않습니다. 다른 기기에서는 처음부터 다시 만들어야 해요.</div>': (
        '<summary>製作的交換清單會儲存在哪裡？</summary><div>製作的清單只會儲存在這個瀏覽器，不會傳到伺服器。在其他裝置上需要從頭重新製作。</div>',
        '<summary>¿Dónde se guarda mi lista de intercambio?</summary><div>La lista solo se guarda en este navegador y no se envía a ningún servidor. En otro dispositivo tendrás que hacerla de nuevo.</div>',
        '<summary>Onde minha lista de trocas fica salva?</summary><div>A lista é salva apenas neste navegador e não é enviada a nenhum servidor. Em outro aparelho você precisará fazê-la de novo.</div>',
        '<summary>Où ma liste d’échange est-elle enregistrée ?</summary><div>La liste est enregistrée uniquement dans ce navigateur et n’est envoyée à aucun serveur. Sur un autre appareil, il faudra la refaire depuis le début.</div>',
        '<summary>Wo wird meine Tauschliste gespeichert?</summary><div>Die Liste wird nur in diesem Browser gespeichert und nicht an einen Server gesendet. Auf einem anderen Gerät musst du sie neu erstellen.</div>'),
    '<summary>목록에 있는 이로치는 전부 게임에 나온 포켓몬인가요?</summary><div>그렇지 않아요. 여기 있는 이로치는 게임 파일에 그림이 들어 있는 것 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<summary>清單裡的異色都已經在遊戲中登場了嗎？</summary><div>不是。這裡的異色是遊戲檔案裡有圖片的全部。圖片有時會在活動前幾週先加入，也有只在檔案裡、還沒開放的。</div>',
        '<summary>¿Todos los variocolores de la lista han salido ya en el juego?</summary><div>No. Los variocolores de aquí son todos los que tienen imagen en los archivos del juego. A veces las imágenes llegan semanas antes de un evento, y algunas están en los archivos pero aún no se han lanzado.</div>',
        '<summary>Todos os Brilhantes da lista já foram lançados no jogo?</summary><div>Não. Os Brilhantes daqui são todos os que têm imagem nos arquivos do jogo. Às vezes as imagens chegam semanas antes de um evento, e algumas estão nos arquivos mas ainda não foram lançadas.</div>',
        '<summary>Tous les chromatiques de la liste sont-ils déjà sortis dans le jeu ?</summary><div>Non. Les chromatiques présentés ici sont tous ceux qui ont une image dans les fichiers du jeu. Les images arrivent parfois des semaines avant un évènement, et certaines sont dans les fichiers sans être encore sorties.</div>',
        '<summary>Sind alle Schillernden in der Liste schon im Spiel erschienen?</summary><div>Nein. Die Schillernden hier sind alle, zu denen es in den Spieldateien ein Bild gibt. Bilder kommen manchmal Wochen vor einem Event dazu, und manche sind nur in den Dateien und noch nicht veröffentlicht.</div>'),
    '<summary>배경에 붙는 초록 표시는 무슨 뜻인가요?</summary><div>그 포켓몬이 그 배경으로 나온 기록이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요.</div>': _f(
        '<summary>背卡上的綠色標示是什麼意思？</summary><div>代表有那隻寶可夢以那張背卡登場的紀錄。紀錄只留下圖鑑編號，所以造型寶可夢也會一起標示，但{GAL}、{ALO}等其他樣子，或Armored、至尊等型態不會標示。</div>',
        '<summary>¿Qué significa la marca verde de un fondo?</summary><div>Significa que hay constancia de que ese Pokémon ha aparecido con ese fondo. Los registros solo guardan el número de especie, así que también se marca en los disfraces, pero no en otras formas como las de {GAL} o {ALO}, ni en Armored o Ápex.</div>',
        '<summary>O que significa a marca verde em um fundo?</summary><div>Significa que há registro de que aquele Pokémon apareceu com aquele fundo. Os registros só guardam o número da espécie, então os fantasiados também recebem a marca, mas outras formas, como as de {GAL} ou {ALO}, e Armored ou Apex não recebem.</div>',
        '<summary>Que signifie la marque verte sur un fond ?</summary><div>Elle signifie qu’il existe une trace de ce Pokémon apparu avec ce fond. Les relevés ne donnent que le numéro d’espèce : les costumes ont donc aussi la marque, mais pas les autres formes comme celles de {GAL} ou d’{ALO}, ni Armored ou Apex.</div>',
        '<summary>Was bedeutet die grüne Markierung an einem Hintergrund?</summary><div>Sie bedeutet, dass es einen Beleg gibt, dass dieses Pokémon mit diesem Hintergrund erschienen ist. Die Belege nennen nur die Artnummer, deshalb gilt die Markierung auch für Kostüme, nicht aber für andere Formen wie {GAL}- oder {ALO}-Formen oder für Armored und Apex.</div>'),
    # 배경 종류: 데이터와 스크립트에서 같은 낱말로 바꾼다
    '"특별"': tuple('"%s"' % w for w in SP5),
    '"지역"': tuple('"%s"' % w for w in LOC5),
}
DESC = ('Make a Pokémon GO trade list image: pick "Looking for" and "Can give" shinies and costumes, add location backgrounds and legacy moves, then save it as one picture.',
        'ポケモンGOの交換リスト画像を作るツール。「ほしい」「あげられる」の色違い・コスチュームを選び、背景やレガシー技を付けて1枚の画像で保存できます。',
        '製作Pokémon GO交換清單圖片的工具。選好「徵求」「提供」的異色和造型寶可夢，加上背卡和絕版招式，就能存成一張圖。',
        'Crea una imagen con tu lista de intercambio de Pokémon GO: elige los variocolores y disfraces que buscas y ofreces, añade fondos y ataques legado y guárdalo todo en una sola imagen.',
        'Crie uma imagem com sua lista de trocas do Pokémon GO: escolha os Brilhantes e fantasiados que você procura e oferece, adicione fundos e ataques legado e salve tudo em uma só imagem.',
        'Crée une image de ta liste d’échange Pokémon GO : choisis les chromatiques et costumes que tu cherches et que tu offres, ajoute des fonds et des attaques héritage, puis enregistre le tout en une seule image.',
        'Erstelle ein Bild deiner Pokémon GO-Tauschliste: Wähle Schillernde und Kostüme, die du suchst und bietest, ergänze Hintergründe und Legacy-Attacken und speichere alles als ein Bild.')
