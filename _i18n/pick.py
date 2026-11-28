# 뭘 키울까 /pick/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 내장 데이터(data_all.json)의 포켓몬·폼·타입·기술 이름은 extra에서 JSON째 바꾼다 — 게임 문구(_이름.py) 그대로
# 검색: 영어는 대소문자 무시, 일본어는 히라가나로 쳐도 가타카나 이름이 걸리게. 가나다순 → A–Z / 50음순
import json, re
from pathlib import Path
from ._이름 import by_key, names, CODES, LATE as LATE7

SRC_DIR = Path('C:/Users/user/OneDrive/바탕 화면/클로드/2_블로그/예전원고/개체값비교')
# build_all.py와 같은 폼 키(도감번호 → 키). 테오키스는 한글 키(form_attack…)의 일본어에 'A' 같은 글자가 붙어 있어서
# 같은 폼의 form_deoxys_* 키를 쓴다(한국어판은 그대로)
SP = {
    386: ['form_deoxys_normal', 'form_attack', 'form_defense', 'form_speed'],
    413: ['form_plant_cloak', 'form_sandy_cloak', 'form_trash_cloak'],
    479: ['form_rotom_normal', 'form_rotom_heat', 'form_rotom_wash', 'form_rotom_frost', 'form_rotom_fan', 'form_rotom_mow'],
    483: ['form_dialga_normal', 'form_dialga_origin'], 484: ['form_palkia_normal', 'form_palkia_origin'],
    487: ['form_giratina_altered', 'form_giratina_origin'], 492: ['form_shaymin_land', 'form_shaymin_sky'],
    641: ['form_tornadus_incarnate', 'form_tornadus_therian'], 642: ['form_thundurus_incarnate', 'form_thundurus_therian'],
    645: ['form_landorus_incarnate', 'form_landorus_therian'], 905: ['form_incarnate', 'form_therian'],
    646: ['form_kyurem_normal', 'form_kyurem_black', 'form_kyurem_white'], 720: ['form_hoopa_confined', 'form_hoopa_unbound'],
    745: ['form_lycanroc_midday', 'form_lycanroc_midnight', 'form_lycanroc_dusk'],
    800: ['form_necrozma_normal', 'form_necrozma_dusk_mane', 'form_necrozma_dawn_wings'],
    888: ['form_zacian_hero', 'form_zacian_crowned_sword'], 889: ['form_zamazenta_hero', 'form_zamazenta_crowned_shield'],
    710: [f'form_pumpkaboo_{s}' for s in ('small', 'average', 'large', 'super')],
    711: [f'form_gourgeist_{s}' for s in ('small', 'average', 'large', 'super')],
    718: ['form_zygarde_ten_percent', 'form_zygarde_fifty_percent', 'form_zygarde_complete'],
    876: ['form_male', 'form_female'], 916: ['form_oinkologne_male', 'form_oinkologne_female'],
    128: ['form_paldea_combat', 'form_paldea_blaze', 'form_paldea_aqua'],
}
FIX = {'form_attack': 'form_deoxys_attack', 'form_defense': 'form_deoxys_defense', 'form_speed': 'form_deoxys_speed'}
# 지역 폼: 영어는 'Alolan Raichu'(도감 머리글 Alolan Form 등), 일본어는 'ライチュウ（アローラのすがた）'(alola_pokedex_header 등)
REG = {'알로라': 'alola', '가라르': 'galarian', '히스이': 'hisuian', '팔데아': 'paldean'}
def _reg(r):
    # 영어는 앞에 붙는 말(Alolan), 일본어부터는 괄호에 넣을 말(アローラのすがた · Forma de Alola · Alola-Form) — 게임 도감 머리글 그대로
    # 히스이만 게임 문구가 전부 대문자(FORMA DE HISUI · HISUI-FORM)라 다른 지방과 같은 모양으로 맞춘다
    t = by_key(f'{r}_pokedex_header')
    out = [t[1].split()[0].capitalize(), t[2].strip()]
    for li in range(2, 7):
        v = ' '.join(t[1 + li].split())
        if v.isupper(): v = v.title() if li == 6 else v.capitalize().replace('hisui', 'Hisui')
        out.append(v)
    return tuple(out)
# 1009~1025는 게임 문구(i18n)에 아직 없다 → PokeAPI pokemon_species_names.csv(2026-10-21).
# 같은 표의 1~1008번이 게임 문구와 일본어·한국어 1,008/1,008 일치, 영어도 일치(' 모양만 2건 차이) · 영어는 포고에셋/_names.json과도 같음
LATE = {1009: ('Walking Wake', 'ウネルミナモ'), 1010: ('Iron Leaves', 'テツノイサハ'), 1011: ('Dipplin', 'カミッチュ'),
        1012: ('Poltchageist', 'チャデス'), 1013: ('Sinistcha', 'ヤバソチャ'), 1014: ('Okidogi', 'イイネイヌ'),
        1015: ('Munkidori', 'マシマシラ'), 1016: ('Fezandipiti', 'キチキギス'), 1017: ('Ogerpon', 'オーガポン'),
        1018: ('Archaludon', 'ブリジュラス'), 1019: ('Hydrapple', 'カミツオロチ'), 1020: ('Gouging Fire', 'ウガツホムラ'),
        1021: ('Raging Bolt', 'タケルライコ'), 1022: ('Iron Boulder', 'テツノイワオ'), 1023: ('Iron Crown', 'テツノカシラ'),
        1024: ('Terapagos', 'テラパゴス'), 1025: ('Pecharunt', 'モモワロウ')}
LATE_KO = {1009: '굽이치는물결', 1010: '무쇠잎새', 1011: '과미르', 1012: '차데스', 1013: '그우린차', 1014: '조타구', 1015: '이야후',
           1016: '기로치', 1017: '오거폰', 1018: '브리두라스', 1019: '과미드라', 1020: '꿰뚫는화염', 1021: '날뛰는우레',
           1022: '무쇠암석', 1023: '무쇠감투', 1024: '테라파고스', 1025: '복숭악동'}
def _sp(d):
    # (영어, 일본어, 중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어). 새 5개 언어의 1009~1025번은 _이름.py LATE(PokeAPI, 포르투갈어는 자료 없어 영어)
    if d in LATE: return LATE[d] + LATE7[d][2:]
    t = by_key(f'pokemon_name_{d:04d}')
    return (t[1].strip(),) + tuple(' '.join(x.split()) for x in t[2:])
def _form(k):
    t = by_key(FIX.get(k, k))
    out = [t[1].strip()] + [' '.join(x.split()) for x in t[2:]]
    # 중국어 번체·프랑스어는 form_deoxys_*·form_zygarde_* 값이 영어('Attack Forme'·'10% Forme') 그대로다 → 같은 폼의 다른 게임 문구 키를 쓴다
    # (form_attack 攻擊形態/Attaque · form_zygarde_complete_ten_percent １０％形態/Forme 10 %). 지가르데 퍼펙트폼은 두 언어 다 영어 문구뿐이라 영어로 남는다
    if k in ALT_ZH_FR:
        t2 = by_key(ALT_ZH_FR[k])
        for li in (2, 5): out[li] = ' '.join(t2[1 + li].split())
    return tuple(out)
ALT_ZH_FR = {'form_attack': 'form_attack', 'form_defense': 'form_defense', 'form_speed': 'form_speed',
             'form_zygarde_ten_percent': 'form_zygarde_complete_ten_percent', 'form_zygarde_fifty_percent': 'form_zygarde_complete_fifty_percent'}
# 괄호: 영어·스페인어·포르투갈어·프랑스어·독일어는 'Giratina (Origin Forme)', 일본어·중국어는 'ギラティナ（オリジンフォルム）'
def _par(sp, lab, li): return f'{sp}（{lab}）' if li in (1, 2) else f'{sp} ({lab})'

def mon_name(dex, n, li):
    sp = _sp(dex)[li]
    reg = n.split(' ', 1)[0]
    if reg in REG and ' ' in n:
        r = _reg(REG[reg])[li]
        m = re.fullmatch(r'\S+ \S+ \((.+)\)', n)  # 팔데아 켄타로스 (컴뱃종)
        if m:
            k = next(k for k in SP[dex] if by_key(k)[0].strip() == m[1])
            lab = _form(k)[li]
            return f'{r} {sp} ({lab})' if li == 0 else _par(sp, lab, li)
        return f'{r} {sp}' if li == 0 else _par(sp, r, li)
    if dex in SP:
        for k in SP[dex]:
            lab_ko = by_key(k)[0].strip()
            if n == lab_ko:
                return _form(k)[li]
            if n == f'{_sp_ko(dex)} ({lab_ko})':
                lab = _form(k)[li]
                return _par(sp, lab, li)
    if n == _sp_ko(dex):
        return sp
    raise SystemExit(f'pick: 이름을 못 바꿈 {dex} {n}')
def _sp_ko(d):
    return LATE_KO[d] if d in LATE_KO else by_key(f'pokemon_name_{d:04d}')[0].strip()

TYPES = ['normal', 'fire', 'water', 'grass', 'electric', 'ice', 'fighting', 'poison', 'ground', 'flying', 'psychic', 'bug', 'rock', 'ghost', 'dragon', 'dark', 'steel', 'fairy']

def extra(src, li):
    raw = (SRC_DIR / 'data_all.json').read_text(encoding='utf-8')
    assert src.count(raw) == 1, 'pick: 내장 데이터를 못 찾음(만들기.py 다시 돌릴 것)'
    d = json.loads(raw)
    for row in d['mons']:
        row[1] = mon_name(row[0], row[1], li)
        row[2] = _sp(row[0])[li]
    if li == 2:
        miss = sorted({r[2][0] for r in d['mons']} - set(''.join(ZH_OF)))
        if miss: raise SystemExit(f'pick: 注音 묶음표(ZH_OF)에 없는 첫 글자 {miss}')
    assert [by_key(f'pokemon_type_{t}')[0] for t in TYPES] == d['types']
    d['types'] = [by_key(f'pokemon_type_{t}')[1 + li] for t in TYPES]
    mv = names('move_name_')
    miss = [x for x in d['moves'] if x not in mv]
    if miss: raise SystemExit(f'pick: 기술 이름 없음 {miss}')
    d['moves'] = [mv[x][li] for x in d['moves']]
    dup = {r[1] for r in d['mons'] if [x[1] for x in d['mons']].count(r[1]) > 1}
    if dup: print('pick: 이름 중복', sorted(dup))
    # indent=0: 항목마다 줄을 나눠 둔다 — 한 줄 4MB면 엔진의 주석 정규식(//…줄 끝)이 그림 base64 속 '//'마다 줄 끝까지 훑어 몇 분 걸린다
    return src.replace(raw, json.dumps(d, ensure_ascii=False, indent=0, separators=(',', ':')))

# 검색·정렬 코드(언어마다 다름) — 표 치환 뒤 post에서 바꾼다
SEARCH_KO = [
    "const head = idx.filter(i => M[i].ko.startsWith(q) || M[i].b.startsWith(q));",
    "const named = [...head, ...idx.filter(i => !head.includes(i) && M[i].ko.includes(q))];",
    "const ty = D.types.findIndex(x => x === qq);",
    "const moves = qq.length >= 2 ? D.moves.map((x, k) => [x, k]).filter(([x]) => x.startsWith(qq)).slice(0, 3) : [];",
]
SEARCH_NEW = [
    "const nq = nz(q); const head = idx.filter(i => nz(M[i].ko).startsWith(nq) || nz(M[i].b).startsWith(nq));",
    "const named = [...head, ...idx.filter(i => !head.includes(i) && nz(M[i].ko).includes(nq))];",
    "const ty = D.types.findIndex(x => nz(x) === nz(qq));",
    "const moves = qq.length >= 2 ? D.moves.map((x, k) => [x, k]).filter(([x]) => nz(x).startsWith(nz(qq))).slice(0, 3) : [];",
]
NZ = ("const nz = s => s.normalize('NFKC').toLowerCase()"
      ".replace(/[\\u3041-\\u3096]/g, c => String.fromCharCode(c.charCodeAt(0) + 0x60)).replace(/[\\s・·.'’:-]/g, '');\n")
SORT_KO = """const CHO = ['ㄱ', 'ㄱ', 'ㄴ', 'ㄷ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅂ', 'ㅅ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'];
const KANA = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'];
const choOf = m => { const c = m.b.charCodeAt(0) - 0xAC00; return c >= 0 && c < 11172 ? CHO[Math.floor(c / 588)] : 'ㅎ'; };"""
SORT_EN = """const KANA = ['A–C', 'D–F', 'G–I', 'J–L', 'M–O', 'P–R', 'S', 'T–V', 'W–Z'];
const KANA_OF = ['ABC', 'DEF', 'GHI', 'JKL', 'MNO', 'PQR', 'S', 'TUV', 'WXYZ'];
const choOf = m => { const c = m.b.normalize('NFD')[0].toUpperCase(); const k = KANA_OF.findIndex(x => x.includes(c)); return KANA[k < 0 ? KANA.length - 1 : k]; };"""
SORT_JA = """const KANA = ['ア', 'カ', 'サ', 'タ', 'ナ', 'ハ', 'マ', 'ヤ', 'ラ', 'ワ'];
const KANA_OF = ['アイウエオヴァィゥェォ', 'カキクケコ', 'サシスセソ', 'タチツテト', 'ナニヌネノ', 'ハヒフヘホ', 'マミムメモ', 'ヤユヨャュョ', 'ラリルレロ', 'ワヲン'];
const choOf = m => { const c = m.b.normalize('NFD')[0]; const k = KANA_OF.findIndex(x => x.includes(c)); return KANA[k < 0 ? KANA.length - 1 : k]; };"""

# 중국어 번체: 注音(ㄅㄆㄇ) 첫소리로 묶는다 — 대만에서 쓰는 순서. 종 이름 첫 글자 490자의 첫소리는 ICU zh-TW-u-co-zhuyin 정렬(Node Intl.Collator)로 뽑아 둔 것(2026-11-28)
# 새 포켓몬이 들어와 표에 없는 글자가 생기면 extra가 알려 주고 멈춘다 → 그 글자를 맞는 묶음에 넣을 것
ZH_OF = ["不仆佛保八冰劈咩啪喵噗噴墓墨夢妙姆密寶巴布帕幕彷怖扒搬摩敏敗斑斧普暴木步比毛泡波派浮焚煤爆爬猛班瑪畢白百皮盆砰破磨米粉綿美胖芭芳莫萌蔓蘋蘑蜂蜜謎變豐貓負費迷霏霸霹風飄飛飯魅魔鳳麻龐", "代來倫偷六冷凍列利力勒南吞呆咚喇單嘟圖團土地坦垃堵塗壘多大天太奈尼帝念怒懶戴打托投拉拖探提搗斗暖東桃樂毒泥洛流涼淚溜滴炭烈燈狃獨獵甜盾禿童納綠羅老肋脫膽萊落蒂蓮蕾藍藤蘭蛋蝶螺袋豆貪路跳踏達鈴銅鋁鐮鐵陸隆雷電霓露靈頓頭騰鯉鯰鱗黏龍", "光克凱功勾化卡口古可含吼呱咕哈哥哭啃嘎固壺夠好快怪戽故晃果河浩海混滑滾火灰狂狐狗狠猴盔科紅耿聒肯胡花蓋裹詭護豪赫轟過酷鋼骨高鬼黑龜", "七下九仙信修傑具千吉向君圈基堅奇小尖巧巨席幸幾強心急恰戟拳捲捷掘敲新晶朽棄橡毽熊狙狡球甲眷結菊虛蜥蜻裙西角請謝象輕酋金鉗鍬雄雪青駒騎驚麒", "人叉吃哲噬始屬差師弱戰振摔時智朝杖榛樹正水沙沼溶潤炒炙熔熱熾燃燒燭狩珍直睡石稚種穿章紙紳纏臭茸蛇蟲蟾觸詐赤超車逐醜重銃長閃雙霜顫食齒", "三傘催刺四坐彩操斯森死滋索自草蒼蔥薩藏詛賽走鑽隨鬃鰓", "偶傲厄哎奧安惡愛獒艾阿", "一亞以伊偽優勇原咬嗡圓夜妖尾岩幼引怨搖月未椰櫻武泳湧炎烏無焰牙瓦由腕舞萬葉蚊蜈螢遠野銀鑰雨音頑願鴨鹽"]
SORT_ZH = """const KANA = ['ㄅㄆㄇㄈ', 'ㄉㄊㄋㄌ', 'ㄍㄎㄏ', 'ㄐㄑㄒ', 'ㄓㄔㄕㄖ', 'ㄗㄘㄙ', 'ㄚ～ㄦ', 'ㄧㄨㄩ'];
const KANA_OF = """ + json.dumps(ZH_OF, ensure_ascii=False) + """;
const choOf = m => { const k = KANA_OF.findIndex(x => x.includes(m.b[0])); return KANA[k < 0 ? KANA.length - 1 : k]; };"""
# 새 5개 언어의 검색: 악센트 없이 쳐도 걸리게(evoli → Évoli, dragon → Dragón). 영어·일본어는 지금 코드 그대로
NZ_MORE = ("const nz = s => s.normalize('NFKD').replace(/\\p{M}/gu, '').toLowerCase()"
           ".replace(/ß/g, 'ss').replace(/[\\s・·.'’:-]/g, '');\n")
LOC = ('en', 'ja', 'zh-TW-u-co-zhuyin', 'es', 'pt', 'fr', 'de')
TYPE_RE = ("q.replace(/\\s*type$/i, '')", "q.replace(/\\s*タイプ$/, '')", "q.replace(/\\s*屬性$/, '')", "q.replace(/^tipo\\s+/i, '')", "q.replace(/^tipo\\s+/i, '')",
           "q.replace(/^type\\s+/i, '')", "q.replace(/^typ\\s+|[\\s-]*typ$/i, '')")
BASE_KO = "base = lang === 'en' || lang === 'ja' ? '/' + lang : '..';"

def post(src, li):
    for a, b in zip(SEARCH_KO, SEARCH_NEW):
        assert src.count(a) == 1, a
        src = src.replace(a, b)
    src = src.replace('const $ = id => document.getElementById(id);\n', 'const $ = id => document.getElementById(id);\n' + (NZ if li < 2 else NZ_MORE), 1)
    assert SORT_KO in src
    src = src.replace(SORT_KO, SORT_JA if li == 1 else SORT_ZH if li == 2 else SORT_EN)
    src = src.replace(".localeCompare(M[y].b, 'ko')", f".localeCompare(M[y].b, '{LOC[li]}')").replace(".localeCompare(M[y].ko, 'ko')", f".localeCompare(M[y].ko, '{LOC[li]}')")
    src = src.replace("q.replace(/\\s*타입$/, '')", TYPE_RE[li])
    if li >= 2:
        # 다음 도구 링크(강화·메가)는 그 언어판으로. 영어·일본어판은 원본 코드가 이미 처리한다(한 글자도 안 바뀌게 그대로 둠)
        assert src.count(BASE_KO) == 1
        src = src.replace(BASE_KO, f"base = '/{CODES[li]}';")
    # 코드 뒤에 붙은 한글 주석(줄째 지우면 코드가 사라지므로 주석만)
    src = re.sub(r'(?<=[;{}),\s])//[^\n]*[가-힣][^\n]*', '', src)
    return src

_ex = names('move_name_')['코멧펀치']
_dratini, _dragon = _sp(147), by_key('pokemon_type_dragon')[1:]
TABLE = {
    "M.findIndex(m => m.ko === '망나뇽')": ("M.findIndex(m => m.dex === 149)", "M.findIndex(m => m.dex === 149)"),
    '<title>이로치수집가 뭘 키울까</title>': ('<title>Which to Power Up? · Shiny Collector Tools</title>', '<title>どれを育てる？ · 色違いコレクター</title>'),
    '<a class="home" href="https://shinypokemongo.github.io/">포켓몬고 <b>이로치 수집가</b> 도구함</a>': (
        '<a class="home" href="/en/">Pokémon GO <b>Shiny Collector</b> Tools</a>', '<a class="home" href="/ja/">ポケモンGO <b>色違いコレクター</b> ツール</a>'),
    '<span class="here">개체값 비교</span>': ('<span class="here">IV compare</span>', '<span class="here">個体値比較</span>'),
    '<h1>뭘 키울까? 같은 포켓몬 개체값 비교</h1>': ('<h1>Which one to power up? Compare IVs of the same Pokémon</h1>', '<h1>どれを育てる？ 同じポケモンの個体値比較</h1>'),
    '>입력<': ('>Input<', '>入力<'),
    '<i>1</i>어떤 포켓몬인가요': ('<i>1</i>Which Pokémon?', '<i>1</i>どのポケモン？'),
    '"포켓몬 이름, 타입 또는 기술 이름"': ('"Pokémon name, type or move name"', '"ポケモンの名前、タイプ、わざの名前"'),
    'placeholder="이름·타입·기술 (예: 미뇽, 드래곤, 코멧펀치)"': (
        f'placeholder="Name, type or move (e.g. {_dratini[0]}, {_dragon[0]}, {_ex[0]})"', f'placeholder="名前・タイプ・わざ（例：{_dratini[1]}、{_dragon[1]}、{_ex[1]}）"'),
    '>목록</button>': ('>List</button>', '>リスト</button>'),
    '"이름이 비슷한 포켓몬"': ('"Pokémon with similar names"', '"名前が似ているポケモン"'),
    '"목록 나누는 기준"': ('"How to group the list"', '"リストの分け方"'),
    '>세대별<': ('>By generation<', '>世代別<'),
    '>가나다순<': ('>A–Z<', '>50音順<'),
    '"묶음 고르기"': ('"Pick a group"', '"グループを選ぶ"'),
    '어떤 모습으로 비교할까요': ('Compare as which form?', 'どの姿で比べる？'),
    '"비교할 진화 모습"': ('"Evolution to compare"', '"比べる進化の姿"'),
    '<i>2</i>어디에 쓸 건가요': ('<i>2</i>Where will you use it?', '<i>2</i>どこで使う？'),
    '"쓰는 곳"': ('"Where it will be used"', '"使う場所"'),
    '>레이드</button>': ('>Raids</button>', '>レイド</button>'),
    '>배틀리그</button>': ('>GO Battle League</button>', '>GOバトルリーグ</button>'),
    '"레이드 인원"': ('"Raid group size"', '"レイドの人数"'),
    '>여럿이 (5명 이상)<': ('>Big group (5+)<', '>大人数（5人以上）<'),
    '>소수·솔로<': ('>Small group · solo<', '>少人数・ソロ<'),
    'aria-label="리그"': ('aria-label="League"', 'aria-label="リーグ"'),
    '>슈퍼리그 1,500<': ('>Great League 1,500<', '>スーパーリーグ 1,500<'),
    '>하이퍼리그 2,500<': ('>Ultra League 2,500<', '>ハイパーリーグ 2,500<'),
    '>마스터리그<': ('>Master League<', '>マスターリーグ<'),
    '<i>3</i>어디까지 키울 건가요': ('<i>3</i>How far will you power it up?', '<i>3</i>どこまで育てる？'),
    '"목표 레벨"': ('"Target level"', '"目標レベル"'),
    '>레벨 40<': ('>Level 40<', '>レベル40<'),
    '>레벨 50 (사탕XL)<': ('>Level 50 (Candy XL)<', '>レベル50（アメXL）<'),
    '"레벨 상한"': ('"Level cap"', '"レベル上限"'),
    '>레벨 50까지<': ('>Up to level 50<', '>レベル50まで<'),
    '>51까지 (베스트 파트너)<': ('>Up to 51 (Best Buddy)<', '>51まで（最高の相棒）<'),
    '배틀리그는 CP 한도 안에서 <b>올릴 수 있는 가장 높은 레벨</b>까지 키운다고 보고 계산해요.': (
        'For GO Battle League, it assumes you power up to <b>the highest level that fits under the CP cap</b>.',
        'GOバトルリーグは、CP上限の中で<b>上げられるいちばん高いレベル</b>まで育てるとして計算します。'),
    '<i>4</i>가진 개체를 넣어 주세요': ('<i>4</i>Enter the Pokémon you have', '<i>4</i>持っている個体を入れてください'),
    '공격·방어·체력은 0~15. <b>CP까지 넣으면</b> 야생·레이드·교환 어디서 잡았든 지금 레벨을 알아내서, 목표 레벨까지 드는 별의모래를 정확히 계산해요. 비워 두면 레벨 20으로 가정해요.': (
        'Attack, Defense and HP are 0–15. <b>Add the CP too</b> and it works out the current level — wild, raid or trade — to give the exact Stardust to the target level. Left blank, level 20 is assumed.',
        'こうげき・ぼうぎょ・HPは0〜15。<b>CPまで入れると</b>、野生・レイド・交換のどれで手に入れても今のレベルを割り出し、目標レベルまでのほしのすなを正確に計算します。空欄ならレベル20と仮定します。'),
    '>+ 개체 추가<': ('>+ Add a Pokémon<', '>+ 個体を追加<'),
    '>결과<': ('>Results<', '>結果<'),
    '이 개체를 키우세요': ('Power up this one', 'この個体を育てよう'),
    '성능 차이 1% 안쪽 · 거의 같아요': ('Within 1% · about the same', '性能差1%以内 · ほぼ同じ'),
    '<h2>이렇게 골라요</h2>': ('<h2>How it picks</h2>', '<h2>選び方</h2>'),
    '<li>같은 포켓몬이라 기술은 같다고 보고, <b>목표 레벨에서의 공격·방어·체력</b>만 비교해요.</li>': (
        '<li>Since it is the same Pokémon, moves are assumed to be the same; only <b>Attack, Defense and HP at the target level</b> are compared.</li>',
        '<li>同じポケモンなので技は同じとみなし、<b>目標レベルでのこうげき・ぼうぎょ・HP</b>だけを比べます。</li>'),
    '<li>이름 칸에 <b>타입</b>(예: 드래곤)이나 <b>기술 이름</b>(예: 코멧펀치)을 쳐도 해당 포켓몬 목록이 나와요. 이름을 치면 같은 진화 줄도 같이 보여요.</li>': (
        f'<li>Type a <b>type</b> (e.g. {_dragon[0]}) or a <b>move name</b> (e.g. {_ex[0]}) in the name box to get a list of matching Pokémon. Typing a name also shows its evolution family.</li>',
        f'<li>名前の欄に<b>タイプ</b>（例：{_dragon[1]}）や<b>わざの名前</b>（例：{_ex[1]}）を入れても、当てはまるポケモンの一覧が出ます。名前を入れると同じ進化の仲間も一緒に出ます。</li>'),
    '<li>진화 전 포켓몬을 고르면 <b>진화한 모습</b>으로 비교할 수 있어요. 개체값은 진화해도 그대로라, 미뇽 중 어느 걸 망나뇽으로 키울지 고를 때 쓰면 돼요. 진화에 드는 사탕은 별의모래 칸에 넣지 않았어요.</li>': (
        f'<li>Pick a Pokémon before evolution and you can compare it as <b>its evolved form</b>. IVs stay the same when it evolves, so use this to decide which {_dratini[0]} to raise into {_sp(149)[0]}. Candy for evolving is not included in the Stardust column.</li>',
        f'<li>進化前のポケモンを選ぶと<b>進化後の姿</b>で比べられます。個体値は進化しても変わらないので、どの{_dratini[1]}を{_sp(149)[1]}に育てるか決めるときに使えます。進化に使うアメは、ほしのすなの欄に入れていません。</li>'),
    '<li><b>여럿이</b> 하는 레이드는 빨리 끝내는 게 중요해서 공격을 크게 쳐요. <b>소수·솔로</b>는 오래 버티는 힘도 같이 쳐요.</li>': (
        '<li>In <b>big-group</b> raids, finishing fast matters, so Attack is weighted heavily. For <b>small groups and solo</b>, staying power counts too.</li>',
        '<li><b>大人数</b>のレイドは早く倒すことが大事なので、こうげきを重く見ます。<b>少人数・ソロ</b>は長く耐える力も一緒に見ます。</li>'),
    '<li>그림자는 주는 피해 1.2배, 받는 피해 1.2배로 계산해요.</li>': (
        '<li>Shadow Pokémon are calculated as dealing 1.2× damage and taking 1.2× damage.</li>',
        '<li>シャドウポケモンは与えるダメージ1.2倍、受けるダメージ1.2倍で計算します。</li>'),
    '<li>성능 차이가 1% 안쪽이면 <b>별의모래가 덜 드는 쪽</b>(반짝반짝, 이미 키운 개체)을 골라요.</li>': (
        '<li>If the difference is within 1%, it picks <b>the one that needs less Stardust</b> (Lucky, or already powered up).</li>',
        '<li>性能差が1%以内なら<b>ほしのすなが少なくて済む方</b>（キラ、すでに育てた個体）を選びます。</li>'),
    '<li>특정 보스 상대로 한 대당 피해가 같게 나오는 경우(브레이크포인트)는 아직 반영하지 않아요.</li>': (
        '<li>Cases where the damage per hit against a specific boss comes out the same (breakpoints) are not reflected yet.</li>',
        '<li>特定のボスに対して1回あたりのダメージが同じになる場合（ブレイクポイント）はまだ反映していません。</li>'),
    '<li><b>배틀리그</b>는 CP 한도 안에서 가장 높은 레벨에 맞췄을 때의 <b>공격×방어×체력(스탯 곱)</b>으로 비교해요. 순위는 같은 포켓몬 개체값 4,096가지 중 몇 위인지예요.</li>': (
        '<li><b>GO Battle League</b> compares <b>Attack × Defense × HP (stat product)</b> at the highest level under the CP cap. The rank is its place among all 4,096 IV combinations of the same Pokémon.</li>',
        '<li><b>GOバトルリーグ</b>は、CP上限の中でいちばん高いレベルに合わせたときの<b>こうげき×ぼうぎょ×HP（ステータス積）</b>で比べます。順位は同じポケモンの個体値4,096通りの中で何位かです。</li>'),
    '<li>배틀리그에서 공격이 같을 때 누가 먼저 쓰나(공격 우선권), 특정 상대와의 브레이크포인트는 반영하지 않아요.</li>': (
        '<li>Who moves first when Attack ties (CMP) and breakpoints against specific opponents are not reflected.</li>',
        '<li>GOバトルリーグでこうげきが同じときにどちらが先に撃つか（CMP）、特定の相手とのブレイクポイントは反映していません。</li>'),
    '<li>지금 CP가 이미 리그 한도를 넘은 개체는 레벨을 내릴 수 없어서 그 리그엔 못 써요.</li>': (
        '<li>A Pokémon whose current CP is already over the league cap cannot go down in level, so it cannot be used in that league.</li>',
        '<li>今のCPがすでにリーグ上限を超えている個体は、レベルを下げられないのでそのリーグでは使えません。</li>'),
    # 2026-11-27 누름 반응·발밑 링크
    'data-fx-step="포켓몬"': ('data-fx-step="Pokémon"', 'data-fx-step="ポケモン"'),
    'data-fx-step="쓰는 곳"': ('data-fx-step="Use"', 'data-fx-step="用途"'),
    'data-fx-step="레벨"': ('data-fx-step="Level"', 'data-fx-step="レベル"'),
    'data-fx-step="개체"': ('data-fx-step="IVs"', 'data-fx-step="個体"'),
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="IVs go from 0 to 15"', 'data-fx-msg="個体値は0〜15です"'),
    '개체값 세 칸을 다 넣으면 여기에 결과가 나와요': ('Fill in all three IVs and the result shows up here', '個体値を3つとも入れると、ここに結果が出ます'),
    '이 결과 링크 복사': ('Copy link to this result', 'この結果のリンクをコピー'),
    '`${iv} 개체를 뺐어요`': ('`Removed ${iv}`', '`${iv}を外しました`'),
    "'링크를 복사했어요'": ("'Link copied'", "'リンクをコピーしました'"),
    "'주소창의 링크를 복사해 주세요'": ("'Copy the link from the address bar'", "'アドレスバーのリンクをコピーしてください'"),
    '<div class="who">포켓몬고 <b>이로치 수집가</b></div>': ('<div class="who">Pokémon GO <b>Shiny Collector</b></div>', '<div class="who">ポケモンGO <b>色違いコレクター</b></div>'),
    '<a href="/">도구함</a>': ('<a href="/en/">Tools</a>', '<a href="/ja/">ツール</a>'),
    '닌텐도·나이언틱과 무관한 팬 도구입니다.': ('A fan-made tool, not affiliated with Nintendo or Niantic.', '任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    '· 종족값 공 ${m.a} / 방 ${m.d} / 체 ${m.s}`': ('· Base Attack ${m.a} / Defense ${m.d} / HP ${m.s}`', '· 種族値 こうげき ${m.a} / ぼうぎょ ${m.d} / HP ${m.s}`'),
    '`지금 모습(${M[i].ko})`': ('`Now (${M[i].ko})`', '`今の姿（${M[i].ko}）`'),
    "'진화시킬 생각이면 진화한 모습을 눌러 보세요. 진화해도 개체값은 그대로예요.'": (
        "'If you plan to evolve it, tap the evolved form. IVs stay the same when it evolves.'", "'進化させるつもりなら、進化後の姿を押してください。個体値は進化しても変わりません。'"),
    "`개체값은 진화해도 그대로라, ${e.ko}${jo(e.ko, '이', '가')} 됐을 때 기준으로 비교해요. CP는 지금 모습(${m.ko})의 CP를 넣으면 돼요.`": (
        '`IVs stay the same after evolving, so this compares them as ${e.ko}. Enter the CP of its current form (${m.ko}).`',
        '`個体値は進化しても変わらないので、${e.ko}になったときで比べます。CPは今の姿（${m.ko}）のCPを入れてください。`'),
    "const jo = (w, a, b) => { const c = w.charCodeAt(w.length - 1) - 0xAC00; return c >= 0 && c < 11172 && c % 28 ? a : b; };": ('', ''),
    '`${D.types[ty]} 타입`': ('`${D.types[ty]} type`', '`${D.types[ty]}タイプ`'),
    '`기술 ‘${x}’`': ('`move “${x}”`', '`わざ「${x}」`'),
    '${s.more.label} 포켓몬 보기': ('See ${s.more.label} Pokémon', '${s.more.label}のポケモンを見る'),
    '${s.more.list.length}마리': ('${s.more.list.length}', '${s.more.list.length}匹'),
    '`${FOUND.label} · ${FOUND.list.length}마리`': ('`${FOUND.label} · ${FOUND.list.length}`', '`${FOUND.label} · ${FOUND.list.length}匹`'),
    '`${i + 1}세대`': ('`Gen ${i + 1}`', '`第${i + 1}世代`'),
    '<label>공격<input': ('<label>Attack<input', '<label>こうげき<input'),
    '<label>방어<input': ('<label>Defense<input', '<label>ぼうぎょ<input'),
    '<label>체력<input': ('<label>HP<input', '<label>HP<input'),
    '<label>지금 CP<input': ('<label>Current CP<input', '<label>今のCP<input'),
    'placeholder="선택"': ('placeholder="optional"', 'placeholder="任意"'),
    'aria-label="종류"': ('aria-label="Kind"', 'aria-label="種類"'),
    '>일반</option>': ('>Regular</option>', '>通常</option>'),
    '>그림자</option>': ('>Shadow</option>', '>シャドウ</option>'),
    '>정화</option>': ('>Purified</option>', '>ライト</option>'),
    '>반짝반짝</label>': ('>Lucky</label>', '>キラ</label>'),
    'aria-label="${k + 1}번 개체 빼기"': ('aria-label="Remove #${k + 1}"', 'aria-label="${k + 1}番目を外す"'),
    "`${mc.ko}의 `": ('`${mc.ko}: `', '`${mc.ko}の`'),
    "'CP가 이 개체값과 안 맞아요. 포켓몬·개체값·CP를 다시 확인해 주세요. (일단 레벨 20으로 계산)'": (
        "'This CP does not match these IVs. Check the Pokémon, IVs and CP again. (Calculated as level 20 for now)'",
        "'CPがこの個体値と合いません。ポケモン・個体値・CPをもう一度確認してください。（ひとまずレベル20で計算）'"),
    '`이 CP는 레벨 ${ls[0]}~${ls[ls.length - 1]}에서 똑같이 나와요. 가장 낮은 레벨 ${ls[0]}로 계산했어요.`': (
        '`This CP comes out the same at levels ${ls[0]}–${ls[ls.length - 1]}. Calculated with the lowest, level ${ls[0]}.`',
        '`このCPはレベル${ls[0]}〜${ls[ls.length - 1]}で同じになります。いちばん低いレベル${ls[0]}で計算しました。`'),
    "`지금 CP ${fmt(r.cp)}가 이미 ${capCp ? fmt(capCp) : ''} 한도를 넘었어요. 레벨은 내릴 수 없어서 이 리그엔 못 써요.`": (
        "`Its current CP ${fmt(r.cp)} is already over the ${capCp ? fmt(capCp) : ''} cap. Levels cannot be lowered, so it cannot be used in this league.`",
        "`今のCP ${fmt(r.cp)}がすでに${capCp ? fmt(capCp) : ''}の上限を超えています。レベルは下げられないので、このリーグでは使えません。`"),
    "r.kind === 'shadow' ? '그림자' : r.kind === 'purified' ? '정화' : '', r.lucky ? '반짝반짝' : ''": (
        "r.kind === 'shadow' ? 'Shadow' : r.kind === 'purified' ? 'Purified' : '', r.lucky ? 'Lucky' : ''",
        "r.kind === 'shadow' ? 'シャドウ' : r.kind === 'purified' ? 'ライト' : '', r.lucky ? 'キラ' : ''"),
    "S.league === 1500 ? '슈퍼리그' : S.league === 2500 ? '하이퍼리그' : '마스터리그'": (
        "S.league === 1500 ? 'Great League' : S.league === 2500 ? 'Ultra League' : 'Master League'",
        "S.league === 1500 ? 'スーパーリーグ' : S.league === 2500 ? 'ハイパーリーグ' : 'マスターリーグ'"),
    '`CP ${fmt(S.league)} 안에서 버티는 힘이 중요해요. 공격이 조금 낮아도 방어·체력이 높은 개체가 순위가 높아요.`': (
        '`Under the ${fmt(S.league)} CP cap, bulk matters. A Pokémon with slightly lower Attack but higher Defense and HP ranks higher.`',
        '`CP ${fmt(S.league)}以内では耐える力が大事です。こうげきが少し低くても、ぼうぎょ・HPが高い個体が上位になります。`'),
    "'마스터리그는 CP 한도가 없어서 레벨 끝까지 키운 뒤 공격·방어·체력이 다 높은 개체가 좋아요.'": (
        "'Master League has no CP cap, so after maxing the level, the one high in Attack, Defense and HP all round is best.'",
        "'マスターリーグはCP上限がないので、レベルを最後まで上げたうえでこうげき・ぼうぎょ・HPがすべて高い個体が有利です。'"),
    '<tr><th>개체</th><th>${lname} 순위</th><th>스탯 곱</th><th>맞출 레벨 · CP</th><th>별의모래</th></tr>': (
        '<tr><th>Pokémon</th><th>${lname} rank</th><th>Stat product</th><th>Level · CP</th><th>Stardust</th></tr>',
        '<tr><th>個体</th><th>${lname}順位</th><th>ステータス積</th><th>合わせるレベル · CP</th><th>ほしのすな</th></tr>'),
    '`넣은 개체 모두 지금 CP가 ${fmt(S.league)}를 넘어서 ${lname}엔 못 써요.`': (
        '`Every Pokémon you entered is already over ${fmt(S.league)} CP, so none can be used in ${lname}.`',
        '`入れた個体はすべて今のCPが${fmt(S.league)}を超えているので、${lname}では使えません。`'),
    '`스탯 곱 차이가 1% 안쪽이라 거의 같아요. 굳이 고르면 ${pick.r.a}/${pick.r.d}/${pick.r.s}가 ${lname} ${fmt(pick.rank)}위로 조금 앞서요.`': (
        '`The stat products are within 1%, so they are about the same. If you must pick, ${pick.r.a}/${pick.r.d}/${pick.r.s} is slightly ahead at ${lname} rank ${fmt(pick.rank)}.`',
        '`ステータス積の差が1%以内なので、ほぼ同じです。あえて選ぶなら${pick.r.a}/${pick.r.d}/${pick.r.s}が${lname} ${fmt(pick.rank)}位で少し上です。`'),
    '`스탯 곱 차이가 1% 안쪽이라 거의 같아요. 대신 맞출 레벨까지 별의모래가 ${fmt(other.cost.dust - pick.cost.dust)} 덜 들어서 이쪽이 이득이에요.`': (
        '`The stat products are within 1%, so they are about the same. But this one needs ${fmt(other.cost.dust - pick.cost.dust)} less Stardust to reach its level, so it is the better deal.`',
        '`ステータス積の差が1%以内なので、ほぼ同じです。そのかわり、合わせるレベルまでのほしのすなが${fmt(other.cost.dust - pick.cost.dust)}少なくて済むので、こちらがお得です。`'),
    '`${lname} 4,096가지 중 ${fmt(pick.rank)}위예요. 다음 개체(${second.r.a}/${second.r.d}/${second.r.s}, ${fmt(second.rank)}위)보다 스탯 곱이 ${((pick.sp / second.sp - 1) * 100).toFixed(1)}% 높아요.`': (
        '`Rank ${fmt(pick.rank)} of 4,096 in ${lname}. Its stat product is ${((pick.sp / second.sp - 1) * 100).toFixed(1)}% higher than the next one (${second.r.a}/${second.r.d}/${second.r.s}, rank ${fmt(second.rank)}).`',
        '`${lname}で4,096通り中${fmt(pick.rank)}位です。次の個体（${second.r.a}/${second.r.d}/${second.r.s}、${fmt(second.rank)}位）よりステータス積が${((pick.sp / second.sp - 1) * 100).toFixed(1)}%高いです。`'),
    '`${lname} 4,096가지 중 ${fmt(pick.rank)}위예요. 나머지는 CP가 한도를 넘어 못 써요.`': (
        '`Rank ${fmt(pick.rank)} of 4,096 in ${lname}. The others are over the CP cap and cannot be used.`',
        '`${lname}で4,096通り中${fmt(pick.rank)}位です。ほかはCPが上限を超えていて使えません。`'),
    "' 배틀리그는 공격이 낮아야 레벨을 더 올릴 수 있어서 순위가 높아지는 경우가 많아요.'": (
        "' In GO Battle League, lower Attack lets you raise the level further, so it often ranks higher.'",
        "' GOバトルリーグでは、こうげきが低いほどレベルを上げられるので、順位が高くなることが多いです。'"),
    '<span class="tag">지금 Lv ${x.lv}</span>': ('<span class="tag">Now Lv ${x.lv}</span>', '<span class="tag">今 Lv ${x.lv}</span>'),
    '<span class="tag">Lv 20 가정</span>': ('<span class="tag">Lv 20 assumed</span>', '<span class="tag">Lv 20と仮定</span>'),
    'CP 한도를 넘어 못 씀': ('Over the CP cap', 'CP上限を超えて使えない'),
    '<td>${fmt(x.rank)}위<span': ('<td>#${fmt(x.rank)}<span', '<td>${fmt(x.rank)}位<span'),
    '<tr><th>개체</th><th>레이드 성능</th><th>공격</th><th>튼튼함</th><th id="costh">별의모래</th></tr>': (
        '<tr><th>Pokémon</th><th>Raid performance</th><th>Attack</th><th>Bulk</th><th id="costh">Stardust</th></tr>',
        '<tr><th>個体</th><th>レイド性能</th><th>こうげき</th><th>耐久</th><th id="costh">ほしのすな</th></tr>'),
    "'사람이 많으면 빨리 깨는 게 중요해요. 공격을 크게 쳐요.'": (
        "'With many players, winning fast matters most, so Attack is weighted heavily.'", "'人数が多いときは早く倒すことが大事なので、こうげきを重く見ます。'"),
    "'사람이 적으면 기절하고 다시 들어가는 시간이 아까워요. 버티는 힘도 같이 쳐요.'": (
        "'With few players, the time lost fainting and rejoining adds up, so staying power counts too.'", "'人数が少ないと、ひんしになって入り直す時間がもったいないので、耐える力も一緒に見ます。'"),
    '`성능 차이가 1% 안쪽이라 레이드에서 체감되지 않아요. 아무거나 키워도 되고, 굳이 고르면 ${pick.r.a}/${pick.r.d}/${pick.r.s} 쪽이 조금 앞서요.`': (
        '`The difference is within 1%, so you will not feel it in raids. Either is fine; if you must pick, ${pick.r.a}/${pick.r.d}/${pick.r.s} is slightly ahead.`',
        '`性能差が1%以内なので、レイドでは体感できません。どれを育ててもよく、あえて選ぶなら${pick.r.a}/${pick.r.d}/${pick.r.s}の方が少し上です。`'),
    '`성능 차이가 1% 안쪽이라 체감되지 않아요. 대신 레벨 ${S.target}까지 별의모래가 ${fmt(save)} 덜 들어서 이쪽이 이득이에요.`': (
        '`The difference is within 1%, so you will not feel it. But this one needs ${fmt(save)} less Stardust to reach level ${S.target}, so it is the better deal.`',
        '`性能差が1%以内なので体感できません。そのかわり、レベル${S.target}までのほしのすなが${fmt(save)}少なくて済むので、こちらがお得です。`'),
    "'그림자라 주는 피해가 1.2배예요.'": ("'It is a Shadow Pokémon, so it deals 1.2× damage.'", "'シャドウなので与えるダメージが1.2倍です。'"),
    "'공격도 튼튼함도 앞서요.'": ("'Ahead in both Attack and bulk.'", "'こうげきも耐久も上です。'"),
    '`튼튼함은 ${pct(b)}지만 공격이 ${pct(a)} 앞서요.`': ('`Bulk is ${pct(b)}, but Attack is ${pct(a)} ahead.`', '`耐久は${pct(b)}ですが、こうげきが${pct(a)}上です。`'),
    "`공격은 ${pct(a)}지만 튼튼함이 ${pct(b)} 앞서서, ${S.mode === 'few' ? '소수 레이드에선' : '결과적으로'} 이쪽이 나아요.`": (
        "`Attack is ${pct(a)}, but bulk is ${pct(b)} ahead, so ${S.mode === 'few' ? 'in small raids' : 'overall'} this one is better.`",
        "`こうげきは${pct(a)}ですが、耐久が${pct(b)}上なので、${S.mode === 'few' ? '少人数レイドでは' : '結果的に'}こちらが有利です。`"),
    '`다음 개체(${second.r.a}/${second.r.d}/${second.r.s})보다 레이드 성능이 ${gap}% 높아요. ${reason}`': (
        '`Raid performance is ${gap}% higher than the next one (${second.r.a}/${second.r.d}/${second.r.s}). ${reason}`',
        '`次の個体（${second.r.a}/${second.r.d}/${second.r.s}）よりレイド性能が${gap}%高いです。${reason}`'),
    '`별의모래 (→레벨 ${S.target})`': ('`Stardust (→Lv ${S.target})`', '`ほしのすな（→レベル${S.target}）`'),
    "'기준'": ("'Base'", "'基準'"),
    # 2026-11-28 활용성: 다음 도구 링크 · 자주 묻는 질문
    '강화 비용 보기</a>': ('See power-up cost</a>', '強化コストを見る</a>'),
    '메가 배틀리그 CP 보기</a>': ('See Mega CP for GO Battle League</a>', 'メガシンカのGOバトルリーグCPを見る</a>'),
    '<h2>자주 묻는 질문</h2>': ('<h2>Frequently asked questions</h2>', '<h2>よくある質問</h2>'),
    '<summary>뭘 키울까에는 무엇을 넣으면 되나요?</summary><div>포켓몬을 고르고, 가진 개체마다 공격·방어·체력 개체값(0~15)을 넣으면 돼요. CP까지 넣으면 지금 레벨을 알아내서 목표 레벨까지 드는 별의모래를 계산하고, 비워 두면 레벨 20으로 가정해요.</div>': (
        '<summary>What do I enter in this IV comparison tool?</summary><div>Pick a Pokémon, then enter the Attack, Defense and HP IVs (0–15) of each one you have. Add the CP too and it works out the current level to give the Stardust needed to the target level; left blank, level 20 is assumed.</div>',
        '<summary>この個体値比較ツールには何を入れればいいですか？</summary><div>ポケモンを選び、持っている個体ごとにこうげき・ぼうぎょ・HPの個体値（0〜15）を入れます。CPまで入れると今のレベルを割り出して目標レベルまでのほしのすなを計算し、空欄ならレベル20と仮定します。</div>'),
    '<summary>레이드에 쓸 개체는 어떻게 비교하나요?</summary><div>같은 포켓몬이라 기술은 같다고 보고, 목표 레벨에서의 공격·방어·체력만 비교해요. 여럿이 하는 레이드는 공격을 크게 치고, 소수·솔로는 오래 버티는 힘도 같이 쳐요. 그림자는 주는 피해 1.2배, 받는 피해 1.2배로 계산해요.</div>': (
        '<summary>How does it compare Pokémon for raids?</summary><div>Since it is the same Pokémon, moves are assumed to be the same; only Attack, Defense and HP at the target level are compared. In big-group raids Attack is weighted heavily, and for small groups and solo, staying power counts too. Shadow Pokémon are calculated as dealing 1.2× damage and taking 1.2× damage.</div>',
        '<summary>レイドで使う個体はどうやって比べますか？</summary><div>同じポケモンなので技は同じとみなし、目標レベルでのこうげき・ぼうぎょ・HPだけを比べます。大人数のレイドはこうげきを重く見て、少人数・ソロは長く耐える力も一緒に見ます。シャドウポケモンは与えるダメージ1.2倍、受けるダメージ1.2倍で計算します。</div>'),
    '<summary>배틀리그 개체값 순위는 어떻게 계산하나요?</summary><div>CP 한도 안에서 가장 높은 레벨에 맞췄을 때의 공격×방어×체력(스탯 곱)으로 비교해요. 순위는 같은 포켓몬 개체값 4,096가지 중 몇 위인지예요. 공격 우선권과 특정 상대와의 브레이크포인트는 반영하지 않아요.</div>': (
        '<summary>How is the GO Battle League IV rank calculated?</summary><div>It compares Attack × Defense × HP (stat product) at the highest level under the CP cap. The rank is its place among all 4,096 IV combinations of the same Pokémon. CMP and breakpoints against specific opponents are not reflected.</div>',
        '<summary>GOバトルリーグの個体値順位はどうやって計算しますか？</summary><div>CP上限の中でいちばん高いレベルに合わせたときのこうげき×ぼうぎょ×HP（ステータス積）で比べます。順位は同じポケモンの個体値4,096通りの中で何位かです。CMPと特定の相手とのブレイクポイントは反映していません。</div>'),
    '<summary>성능이 거의 같으면 어느 개체를 고르나요?</summary><div>성능 차이가 1% 안쪽이면 별의모래가 덜 드는 쪽(반짝반짝, 이미 키운 개체)을 골라요.</div>': (
        '<summary>Which one does it pick when they are about the same?</summary><div>If the difference is within 1%, it picks the one that needs less Stardust (Lucky, or already powered up).</div>',
        '<summary>性能がほぼ同じときはどちらを選びますか？</summary><div>性能差が1%以内なら、ほしのすなが少なくて済む方（キラ、すでに育てた個体）を選びます。</div>'),
}
# ── 2026-11-28 새 언어 5개: 값은 (중국어 번체, 스페인어, 포르투갈어 브라질, 프랑스어, 독일어) — TABLE과 같은 키 ──
# 게임 문구(i18n_*.json) 그대로 쓴 용어:
#   공격·방어·HP 攻擊·防禦·HP / Ataque·Defensa·PS / Ataque·Defesa·PS / Attaque·Défense·PV / Angriff·Verteidigung·KP (combat_stat_* · general_hp) · CP CP / PC / PC / PC / WP
#   레이드 團體戰 / Incursión / Reide / Raid / Raid · GO배틀리그 GO對戰聯盟 / Liga Combates GO / Liga de Batalha GO / Ligue Combat GO / GO-Kampfliga
#   슈퍼·하이퍼·마스터리그 combat_great_league · combat_ultra_league · combat_master_league · 베스트 파트너 buddy_level_4
#   별의모래·사탕XL·강화·그림자·정화·반짝반짝은 powerup.py 머리글과 같다 · 타입 屬性 / tipo / tipo / type / Typ · 기술 招式 / ataque / ataque / attaque / Attacke
# 게임 문구에 없어 직접 옮긴 것(확인 필요): 개체값 個體值 / IV · 스탯 곱 能力值乘積 / producto de estadísticas / produto de atributos / produit des stats / Statprodukt
#   튼튼함 耐久 / aguante / resistência / endurance / Ausdauer · 종족값 種族值 / Base / Base / Base / Basiswerte · 브레이크포인트·CMP는 영어 그대로
_D5, _G5, _X5, _N5 = _dratini[2:], _dragon[2:], _ex[2:], _sp(149)[2:]
def _five(*tpl): return tuple(t.format(D=_D5[i], G=_G5[i], X=_X5[i], N=_N5[i]) for i, t in enumerate(tpl))
def _plain(t): return tuple(re.sub(r'</?(?:li|b)>', '', x) for x in t)
_HOME5 = ('<a class="home" href="/zh/">Pokémon GO <b>異色收藏家</b> 工具箱</a>', '<a class="home" href="/es/">Herramientas <b>Shiny Collector</b></a>',
          '<a class="home" href="/pt/">Ferramentas <b>Shiny Collector</b></a>', '<a class="home" href="/fr/">Outils <b>Shiny Collector</b></a>',
          '<a class="home" href="/de/">Pokémon GO <b>Shiny Collector</b> Tools</a>')
_L_SAME = ('<li>因為是同種寶可夢，視為招式相同，只比較<b>目標等級時的攻擊、防禦、HP</b>。</li>',
           '<li>Al ser el mismo Pokémon, se supone que los ataques son iguales; solo se comparan <b>Ataque, Defensa y PS en el nivel objetivo</b>.</li>',
           '<li>Por ser o mesmo Pokémon, supõe-se que os ataques são iguais; só se comparam <b>Ataque, Defesa e PS no nível alvo</b>.</li>',
           '<li>Comme il s’agit du même Pokémon, les attaques sont supposées identiques ; seuls <b>l’Attaque, la Défense et les PV au niveau visé</b> sont comparés.</li>',
           '<li>Da es dasselbe Pokémon ist, gelten die Attacken als gleich; verglichen werden nur <b>Angriff, Verteidigung und KP auf dem Ziel-Level</b>.</li>')
_L_SHADOW = ('<li>暗影寶可夢以造成的傷害 1.2 倍、受到的傷害 1.2 倍計算。</li>',
             '<li>Los Pokémon oscuros se calculan con 1,2× de daño infligido y 1,2× de daño recibido.</li>',
             '<li>Pokémon Sombrosos são calculados com 1,2× de dano causado e 1,2× de dano recebido.</li>',
             '<li>Les Pokémon Obscurs sont calculés avec 1,2× de dégâts infligés et 1,2× de dégâts subis.</li>',
             '<li>Crypto-Pokémon werden mit 1,2× verursachtem und 1,2× erlittenem Schaden berechnet.</li>')
_L_TIE = ('<li>性能差距在 1% 以內時，會選<b>星星沙子花比較少的那隻</b>（亮晶晶、已經培養過的個體）。</li>',
          '<li>Si la diferencia es inferior al 1 %, elige <b>el que gasta menos Polvos Estelares</b> (con suerte o ya subido de nivel).</li>',
          '<li>Se a diferença for menor que 1%, escolhe <b>o que gasta menos Poeira Estelar</b> (sortudo ou já fortalecido).</li>',
          '<li>Si l’écart est inférieur à 1 %, il choisit <b>celui qui coûte le moins de Poussières Étoiles</b> (Chanceux ou déjà rechargé).</li>',
          '<li>Liegt der Unterschied unter 1 %, wird <b>das mit dem geringeren Sternenstaub-Bedarf</b> gewählt (Glücks-Pokémon oder schon hochgelevelt).</li>')
_F_MID = ('多人團體戰時攻擊的比重很大，少數・單刷則會把撐得久的能力也算進去。',
          ' En incursiones con grupo grande el Ataque pesa mucho; con pocos o en solitario también cuenta aguantar. ',
          ' Em Reides com grupo grande o Ataque pesa muito; com poucos ou solo, aguentar mais tempo também conta. ',
          ' En Raid en grand groupe, l’Attaque pèse lourd ; en petit groupe ou en solo, l’endurance compte aussi. ',
          ' Bei Raids in großer Gruppe wird der Angriff stark gewichtet; in kleiner Gruppe oder solo zählt auch das Durchhalten. ')
_SHARE5 = ('複製這個結果的連結', 'Copiar enlace a este resultado', 'Copiar link deste resultado', 'Copier le lien de ce résultat', 'Link zu diesem Ergebnis kopieren')
_PAIR = "${pick.r.a}/${pick.r.d}/${pick.r.s}"
_SEC = "${second.r.a}/${second.r.d}/${second.r.s}"
_GAPSP = "${((pick.sp / second.sp - 1) * 100).toFixed(1)}"
_SAVE = "${fmt(other.cost.dust - pick.cost.dust)}"
MORE = {
    "M.findIndex(m => m.ko === '망나뇽')": ("M.findIndex(m => m.dex === 149)",) * 5,
    '<title>이로치수집가 뭘 키울까</title>': (
        '<title>該培養哪隻？個體值比較 · 異色收藏家 工具箱</title>', '<title>¿A cuál dar más poder? Comparador de IV · Shiny Collector</title>',
        '<title>Qual fortalecer? Comparador de IV · Shiny Collector</title>', '<title>Lequel recharger ? Comparateur d’IV · Shiny Collector</title>',
        '<title>Welches lohnt sich? IV-Vergleich · Shiny Collector Tools</title>'),
    '<a class="home" href="https://shinypokemongo.github.io/">포켓몬고 <b>이로치 수집가</b> 도구함</a>': _HOME5,
    '<span class="here">개체값 비교</span>': ('<span class="here">個體值比較</span>', '<span class="here">Comparar IV</span>', '<span class="here">Comparar IV</span>',
                                          '<span class="here">Comparer les IV</span>', '<span class="here">IV-Vergleich</span>'),
    '<h1>뭘 키울까? 같은 포켓몬 개체값 비교</h1>': (
        '<h1>該培養哪隻？同種寶可夢個體值比較</h1>', '<h1>¿A cuál dar más poder? Compara los IV del mismo Pokémon</h1>', '<h1>Qual fortalecer? Compare os IV do mesmo Pokémon</h1>',
        '<h1>Lequel recharger ? Compare les IV d’un même Pokémon</h1>', '<h1>Welches lohnt sich? IV-Vergleich für dasselbe Pokémon</h1>'),
    '>입력<': ('>輸入<', '>Datos<', '>Dados<', '>Saisie<', '>Eingabe<'),
    '<i>1</i>어떤 포켓몬인가요': ('<i>1</i>是哪隻寶可夢？', '<i>1</i>¿Qué Pokémon es?', '<i>1</i>Qual Pokémon é?', '<i>1</i>Quel Pokémon ?', '<i>1</i>Welches Pokémon?'),
    '"포켓몬 이름, 타입 또는 기술 이름"': ('"寶可夢名稱、屬性或招式名稱"', '"Nombre de Pokémon, tipo o ataque"', '"Nome do Pokémon, tipo ou ataque"', '"Nom de Pokémon, type ou attaque"', '"Pokémon-Name, Typ oder Attacke"'),
    'placeholder="이름·타입·기술 (예: 미뇽, 드래곤, 코멧펀치)"': _five(
        'placeholder="名稱、屬性、招式（例：{D}、{G}、{X}）"', 'placeholder="Nombre, tipo o ataque (p. ej.: {D}, {G}, {X})"', 'placeholder="Nome, tipo ou ataque (ex.: {D}, {G}, {X})"',
        'placeholder="Nom, type ou attaque (ex. : {D}, {G}, {X})"', 'placeholder="Name, Typ oder Attacke (z. B. {D}, {G}, {X})"'),
    '>목록</button>': ('>列表</button>', '>Lista</button>', '>Lista</button>', '>Liste</button>', '>Liste</button>'),
    '"이름이 비슷한 포켓몬"': ('"名稱相近的寶可夢"', '"Pokémon de nombre parecido"', '"Pokémon de nome parecido"', '"Pokémon au nom proche"', '"Pokémon mit ähnlichem Namen"'),
    '"목록 나누는 기준"': ('"列表分組方式"', '"Cómo agrupar la lista"', '"Como agrupar a lista"', '"Regroupement de la liste"', '"Gruppierung der Liste"'),
    '>세대별<': ('>依世代<', '>Por generación<', '>Por geração<', '>Par génération<', '>Nach Generation<'),
    '>가나다순<': ('>注音順<', '>A–Z<', '>A–Z<', '>A–Z<', '>A–Z<'),
    '"묶음 고르기"': ('"選擇分組"', '"Elegir grupo"', '"Escolher grupo"', '"Choisir un groupe"', '"Gruppe wählen"'),
    '어떤 모습으로 비교할까요': ('要用哪個樣子比較？', '¿Con qué forma comparar?', 'Comparar em qual forma?', 'Comparer sous quelle forme ?', 'In welcher Form vergleichen?'),
    '"비교할 진화 모습"': ('"要比較的進化型"', '"Evolución que comparar"', '"Evolução a comparar"', '"Évolution à comparer"', '"Entwicklung zum Vergleichen"'),
    '<i>2</i>어디에 쓸 건가요': ('<i>2</i>要用在哪裡？', '<i>2</i>¿Dónde lo vas a usar?', '<i>2</i>Onde você vai usar?', '<i>2</i>Où vas-tu l’utiliser ?', '<i>2</i>Wo setzt du es ein?'),
    '"쓰는 곳"': ('"用途"', '"Uso"', '"Uso"', '"Usage"', '"Einsatz"'),
    '>레이드</button>': ('>團體戰</button>', '>Incursiones</button>', '>Reides</button>', '>Raids</button>', '>Raids</button>'),
    '>배틀리그</button>': ('>GO對戰聯盟</button>', '>Liga Combates GO</button>', '>Liga de Batalha GO</button>', '>Ligue Combat GO</button>', '>GO-Kampfliga</button>'),
    '"레이드 인원"': ('"團體戰人數"', '"Tamaño del grupo de incursión"', '"Tamanho do grupo de Reide"', '"Taille du groupe de Raid"', '"Größe der Raid-Gruppe"'),
    '>여럿이 (5명 이상)<': ('>多人（5人以上）<', '>Grupo grande (5+)<', '>Grupo grande (5+)<', '>Grand groupe (5+)<', '>Große Gruppe (5+)<'),
    '>소수·솔로<': ('>少數・單刷<', '>Pocos · en solitario<', '>Poucos · solo<', '>Petit groupe · solo<', '>Kleine Gruppe · solo<'),
    'aria-label="리그"': ('aria-label="聯盟"', 'aria-label="Liga"', 'aria-label="Liga"', 'aria-label="Ligue"', 'aria-label="Liga"'),
    '>슈퍼리그 1,500<': ('>超級聯盟 1,500<', '>Liga Super Ball 1500<', '>Grande Liga 1.500<', '>Ligue Super 1 500<', '>Superliga 1.500<'),
    '>하이퍼리그 2,500<': ('>高級聯盟 2,500<', '>Liga Ultra Ball 2500<', '>Ultra-liga 2.500<', '>Ligue Hyper 2 500<', '>Hyperliga 2.500<'),
    '>마스터리그<': ('>大師聯盟<', '>Liga Master Ball<', '>Liga Mestra<', '>Ligue Master<', '>Meisterliga<'),
    '<i>3</i>어디까지 키울 건가요': ('<i>3</i>要培養到哪裡？', '<i>3</i>¿Hasta dónde lo vas a subir?', '<i>3</i>Até onde você vai subir?', '<i>3</i>Jusqu’où veux-tu le monter ?', '<i>3</i>Wie weit soll es gehen?'),
    '"목표 레벨"': ('"目標等級"', '"Nivel objetivo"', '"Nível alvo"', '"Niveau visé"', '"Ziel-Level"'),
    '>레벨 40<': ('>等級 40<', '>Nivel 40<', '>Nível 40<', '>Niveau 40<', '>Level 40<'),
    '>레벨 50 (사탕XL)<': ('>等級 50（糖果XL）<', '>Nivel 50 (Caramelos ++)<', '>Nível 50 (Doces GG)<', '>Niveau 50 (Bonbons L)<', '>Level 50 (Bonbons XL)<'),
    '"레벨 상한"': ('"等級上限"', '"Límite de nivel"', '"Limite de nível"', '"Niveau maximum"', '"Level-Obergrenze"'),
    '>레벨 50까지<': ('>到等級 50<', '>Hasta el nivel 50<', '>Até o nível 50<', '>Jusqu’au niveau 50<', '>Bis Level 50<'),
    '>51까지 (베스트 파트너)<': ('>到 51（正港好夥伴）<', '>Hasta 51 (Mejor Compañero)<', '>Até 51 (Melhor companheiro)<', '>Jusqu’à 51 (Meilleur Copain)<', '>Bis 51 (Bester Kumpel)<'),
    '배틀리그는 CP 한도 안에서 <b>올릴 수 있는 가장 높은 레벨</b>까지 키운다고 보고 계산해요.': (
        'GO對戰聯盟會假設你培養到 CP 上限內<b>能升到的最高等級</b>來計算。',
        'Para la Liga Combates GO se supone que lo subes hasta <b>el nivel más alto que cabe en el límite de PC</b>.',
        'Para a Liga de Batalha GO, supõe-se que você sobe até <b>o nível mais alto que cabe no limite de PC</b>.',
        'Pour la Ligue Combat GO, le calcul suppose que tu montes jusqu’au <b>niveau le plus élevé possible sous la limite de PC</b>.',
        'Für die GO-Kampfliga wird angenommen, dass du bis zum <b>höchsten Level innerhalb des WP-Limits</b> gehst.'),
    '<i>4</i>가진 개체를 넣어 주세요': ('<i>4</i>請輸入你擁有的個體', '<i>4</i>Introduce los Pokémon que tienes', '<i>4</i>Informe os Pokémon que você tem',
                                 '<i>4</i>Indique les Pokémon que tu as', '<i>4</i>Gib deine Pokémon ein'),
    '공격·방어·체력은 0~15. <b>CP까지 넣으면</b> 야생·레이드·교환 어디서 잡았든 지금 레벨을 알아내서, 목표 레벨까지 드는 별의모래를 정확히 계산해요. 비워 두면 레벨 20으로 가정해요.': (
        '攻擊、防禦、HP 為 0～15。<b>連 CP 也輸入的話</b>，不管是野生、團體戰還是交換得到的，都能算出目前等級，並精確計算到目標等級需要的星星沙子。留空則假設為等級 20。',
        'Ataque, Defensa y PS van de 0 a 15. <b>Si añades también los PC</b>, averigua el nivel actual —salvaje, de incursión o de intercambio— y calcula con exactitud los Polvos Estelares hasta el nivel objetivo. Si lo dejas vacío, se supone nivel 20.',
        'Ataque, Defesa e PS vão de 0 a 15. <b>Se informar também os PC</b>, ele descobre o nível atual — selvagem, de Reide ou de troca — e calcula com exatidão a Poeira Estelar até o nível alvo. Em branco, supõe nível 20.',
        'Attaque, Défense et PV vont de 0 à 15. <b>Si tu ajoutes aussi les PC</b>, l’outil retrouve le niveau actuel — sauvage, Raid ou échange — et calcule précisément les Poussières Étoiles jusqu’au niveau visé. Laissé vide, le niveau 20 est supposé.',
        'Angriff, Verteidigung und KP gehen von 0 bis 15. <b>Gibst du auch die WP an</b>, wird das aktuelle Level ermittelt – egal ob wild, aus Raids oder getauscht – und der Sternenstaub bis zum Ziel-Level genau berechnet. Leer gelassen wird Level 20 angenommen.'),
    '>+ 개체 추가<': ('>+ 新增個體<', '>+ Añadir Pokémon<', '>+ Adicionar Pokémon<', '>+ Ajouter un Pokémon<', '>+ Pokémon hinzufügen<'),
    '>결과<': ('>結果<', '>Resultado<', '>Resultado<', '>Résultat<', '>Ergebnis<'),
    '이 개체를 키우세요': ('培養這隻吧', 'Dale más poder a este', 'Fortaleça este', 'Recharge celui-ci', 'Dieses lohnt sich'),
    '성능 차이 1% 안쪽 · 거의 같아요': ('性能差距 1% 以內 · 幾乎一樣', 'Menos de un 1 % de diferencia · casi iguales', 'Menos de 1% de diferença · quase iguais',
                               'Moins de 1 % d’écart · presque pareil', 'Unter 1 % Unterschied · fast gleich'),
    '<h2>이렇게 골라요</h2>': ('<h2>挑選方式</h2>', '<h2>Cómo elige</h2>', '<h2>Como ele escolhe</h2>', '<h2>Comment il choisit</h2>', '<h2>So wird ausgewählt</h2>'),
    '<li>같은 포켓몬이라 기술은 같다고 보고, <b>목표 레벨에서의 공격·방어·체력</b>만 비교해요.</li>': _L_SAME,
    '<li>이름 칸에 <b>타입</b>(예: 드래곤)이나 <b>기술 이름</b>(예: 코멧펀치)을 쳐도 해당 포켓몬 목록이 나와요. 이름을 치면 같은 진화 줄도 같이 보여요.</li>': _five(
        '<li>在名稱欄輸入<b>屬性</b>（例：{G}）或<b>招式名稱</b>（例：{X}），也會列出符合的寶可夢。輸入名稱時，同一進化鏈的寶可夢也會一起顯示。</li>',
        '<li>Escribe un <b>tipo</b> (p. ej.: {G}) o el <b>nombre de un ataque</b> (p. ej.: {X}) en la casilla del nombre y saldrá la lista de Pokémon que coinciden. Al escribir un nombre también aparece su línea evolutiva.</li>',
        '<li>Digite um <b>tipo</b> (ex.: {G}) ou o <b>nome de um ataque</b> (ex.: {X}) no campo do nome para ver a lista de Pokémon correspondentes. Ao digitar um nome, a linha evolutiva também aparece.</li>',
        '<li>Saisis un <b>type</b> (ex. : {G}) ou un <b>nom d’attaque</b> (ex. : {X}) dans le champ du nom pour obtenir la liste des Pokémon concernés. En saisissant un nom, sa lignée d’évolution s’affiche aussi.</li>',
        '<li>Gib im Namensfeld einen <b>Typ</b> (z. B. {G}) oder einen <b>Attackennamen</b> (z. B. {X}) ein, dann erscheint die Liste der passenden Pokémon. Bei einem Namen wird auch die Entwicklungsreihe angezeigt.</li>'),
    '<li>진화 전 포켓몬을 고르면 <b>진화한 모습</b>으로 비교할 수 있어요. 개체값은 진화해도 그대로라, 미뇽 중 어느 걸 망나뇽으로 키울지 고를 때 쓰면 돼요. 진화에 드는 사탕은 별의모래 칸에 넣지 않았어요.</li>': _five(
        '<li>選擇進化前的寶可夢時，可以用<b>進化後的樣子</b>來比較。個體值進化後不會變，所以可以用來決定要把哪隻{D}培養成{N}。進化需要的糖果沒有算進星星沙子欄。</li>',
        '<li>Si eliges un Pokémon sin evolucionar, puedes compararlo con <b>su forma evolucionada</b>. Los IV no cambian al evolucionar, así que sirve para decidir qué {D} convertir en {N}. Los Caramelos para evolucionar no están incluidos en la columna de Polvos Estelares.</li>',
        '<li>Se escolher um Pokémon antes de evoluir, dá para compará-lo na <b>forma evoluída</b>. Os IV não mudam ao evoluir; use isto para decidir qual {D} transformar em {N}. Os Doces para evoluir não entram na coluna de Poeira Estelar.</li>',
        '<li>Si tu choisis un Pokémon non évolué, tu peux le comparer sous <b>sa forme évoluée</b>. Les IV ne changent pas à l’évolution : pratique pour décider quel {D} faire évoluer en {N}. Les Bonbons d’évolution ne sont pas comptés dans la colonne Poussières Étoiles.</li>',
        '<li>Wählst du ein noch nicht entwickeltes Pokémon, kannst du es in <b>seiner entwickelten Form</b> vergleichen. Die IV bleiben bei der Entwicklung gleich – so entscheidest du, welches {D} zu {N} werden soll. Bonbons für die Entwicklung sind in der Sternenstaub-Spalte nicht enthalten.</li>'),
    '<li><b>여럿이</b> 하는 레이드는 빨리 끝내는 게 중요해서 공격을 크게 쳐요. <b>소수·솔로</b>는 오래 버티는 힘도 같이 쳐요.</li>': (
        '<li><b>多人</b>團體戰重點是快速打完，所以攻擊的比重很大。<b>少數・單刷</b>則會把撐得久的能力也算進去。</li>',
        '<li>En incursiones con <b>grupo grande</b> importa acabar rápido, así que el Ataque pesa mucho. Con <b>pocos o en solitario</b> también cuenta aguantar.</li>',
        '<li>Em Reides com <b>grupo grande</b> o que importa é terminar rápido; por isso o Ataque pesa muito. Com <b>poucos ou solo</b>, aguentar mais tempo também conta.</li>',
        '<li>En Raid en <b>grand groupe</b>, il faut finir vite : l’Attaque pèse lourd. En <b>petit groupe ou en solo</b>, l’endurance compte aussi.</li>',
        '<li>Bei Raids in <b>großer Gruppe</b> zählt Tempo, deshalb wird der Angriff stark gewichtet. In <b>kleiner Gruppe oder solo</b> zählt auch das Durchhalten.</li>'),
    '<li>그림자는 주는 피해 1.2배, 받는 피해 1.2배로 계산해요.</li>': _L_SHADOW,
    '<li>성능 차이가 1% 안쪽이면 <b>별의모래가 덜 드는 쪽</b>(반짝반짝, 이미 키운 개체)을 골라요.</li>': _L_TIE,
    '<li>특정 보스 상대로 한 대당 피해가 같게 나오는 경우(브레이크포인트)는 아직 반영하지 않아요.</li>': (
        '<li>對特定頭目每一擊傷害相同的情況（Breakpoint）目前尚未納入。</li>',
        '<li>Los casos en que el daño por golpe contra un jefe concreto sale igual (breakpoints) aún no se tienen en cuenta.</li>',
        '<li>Os casos em que o dano por golpe contra um chefe específico sai igual (breakpoints) ainda não são considerados.</li>',
        '<li>Les cas où les dégâts par coup contre un Boss précis sont identiques (breakpoints) ne sont pas encore pris en compte.</li>',
        '<li>Fälle, in denen der Schaden pro Treffer gegen einen bestimmten Boss gleich ausfällt (Breakpoints), sind noch nicht berücksichtigt.</li>'),
    '<li><b>배틀리그</b>는 CP 한도 안에서 가장 높은 레벨에 맞췄을 때의 <b>공격×방어×체력(스탯 곱)</b>으로 비교해요. 순위는 같은 포켓몬 개체값 4,096가지 중 몇 위인지예요.</li>': (
        '<li><b>GO對戰聯盟</b>以 CP 上限內升到最高等級時的<b>攻擊×防禦×HP（能力值乘積）</b>來比較。排名是指在同種寶可夢的 4,096 種個體值組合中排第幾名。</li>',
        '<li>La <b>Liga Combates GO</b> compara <b>Ataque × Defensa × PS (producto de estadísticas)</b> en el nivel más alto dentro del límite de PC. El puesto es su lugar entre las 4096 combinaciones de IV del mismo Pokémon.</li>',
        '<li>A <b>Liga de Batalha GO</b> compara <b>Ataque × Defesa × PS (produto de atributos)</b> no nível mais alto dentro do limite de PC. A posição é o lugar entre as 4.096 combinações de IV do mesmo Pokémon.</li>',
        '<li>La <b>Ligue Combat GO</b> compare <b>Attaque × Défense × PV (produit des stats)</b> au niveau le plus élevé sous la limite de PC. Le rang est sa place parmi les 4 096 combinaisons d’IV du même Pokémon.</li>',
        '<li>Die <b>GO-Kampfliga</b> vergleicht <b>Angriff × Verteidigung × KP (Statprodukt)</b> auf dem höchsten Level innerhalb des WP-Limits. Der Rang ist der Platz unter allen 4.096 IV-Kombinationen desselben Pokémon.</li>'),
    '<li>배틀리그에서 공격이 같을 때 누가 먼저 쓰나(공격 우선권), 특정 상대와의 브레이크포인트는 반영하지 않아요.</li>': (
        '<li>GO對戰聯盟中攻擊相同時誰先出招（CMP）、以及對特定對手的 Breakpoint 都沒有納入。</li>',
        '<li>No se tiene en cuenta quién ataca primero cuando el Ataque empata (CMP) ni los breakpoints contra rivales concretos.</li>',
        '<li>Não entram no cálculo quem ataca primeiro quando o Ataque empata (CMP) nem os breakpoints contra adversários específicos.</li>',
        '<li>Ne sont pas pris en compte : qui attaque en premier quand l’Attaque est égale (CMP) et les breakpoints contre des adversaires précis.</li>',
        '<li>Nicht berücksichtigt: wer bei gleichem Angriff zuerst angreift (CMP) und Breakpoints gegen bestimmte Gegner.</li>'),
    '<li>지금 CP가 이미 리그 한도를 넘은 개체는 레벨을 내릴 수 없어서 그 리그엔 못 써요.</li>': (
        '<li>目前 CP 已經超過聯盟上限的個體無法降低等級，所以不能用在該聯盟。</li>',
        '<li>Un Pokémon cuyos PC actuales ya superan el límite de la liga no puede bajar de nivel, así que no sirve para esa liga.</li>',
        '<li>Um Pokémon cujos PC atuais já passam do limite da liga não pode baixar de nível; portanto não serve para essa liga.</li>',
        '<li>Un Pokémon dont les PC actuels dépassent déjà la limite de la ligue ne peut pas baisser de niveau : il n’est pas utilisable dans cette ligue.</li>',
        '<li>Ein Pokémon, dessen aktuelle WP schon über dem Liga-Limit liegen, kann nicht im Level sinken und ist in dieser Liga nicht einsetzbar.</li>'),
    'data-fx-step="포켓몬"': ('data-fx-step="寶可夢"',) + ('data-fx-step="Pokémon"',) * 4,
    'data-fx-step="쓰는 곳"': ('data-fx-step="用途"', 'data-fx-step="Uso"', 'data-fx-step="Uso"', 'data-fx-step="Usage"', 'data-fx-step="Einsatz"'),
    'data-fx-step="레벨"': ('data-fx-step="等級"', 'data-fx-step="Nivel"', 'data-fx-step="Nível"', 'data-fx-step="Niveau"', 'data-fx-step="Level"'),
    'data-fx-step="개체"': ('data-fx-step="個體"',) + ('data-fx-step="IV"',) * 4,
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="個體值是 0～15"', 'data-fx-msg="Los IV van de 0 a 15"', 'data-fx-msg="Os IV vão de 0 a 15"',
                                     'data-fx-msg="Les IV vont de 0 à 15"', 'data-fx-msg="IV gehen von 0 bis 15"'),
    '개체값 세 칸을 다 넣으면 여기에 결과가 나와요': ('三個個體值都輸入後，結果會顯示在這裡', 'Rellena los tres IV y el resultado aparecerá aquí', 'Preencha os três IV e o resultado aparece aqui',
                                     'Remplis les trois IV et le résultat s’affiche ici', 'Trag alle drei IV ein, dann erscheint hier das Ergebnis'),
    '이 결과 링크 복사': _SHARE5,
    '`${iv} 개체를 뺐어요`': ('`已移除 ${iv}`', '`Quitado: ${iv}`', '`Removido: ${iv}`', '`Retiré : ${iv}`', '`${iv} entfernt`'),
    "'링크를 복사했어요'": ("'已複製連結'", "'Enlace copiado'", "'Link copiado'", "'Lien copié'", "'Link kopiert'"),
    "'주소창의 링크를 복사해 주세요'": ("'請複製網址列的連結'", "'Copia el enlace de la barra de direcciones'", "'Copie o link da barra de endereços'",
                             "'Copie le lien dans la barre d’adresse'", "'Kopiere den Link aus der Adressleiste'"),
    '<div class="who">포켓몬고 <b>이로치 수집가</b></div>': ('<div class="who">Pokémon GO <b>異色收藏家</b></div>',) + ('<div class="who">Pokémon GO <b>Shiny Collector</b></div>',) * 4,
    '<a href="/">도구함</a>': ('<a href="/zh/">工具箱</a>', '<a href="/es/">Herramientas</a>', '<a href="/pt/">Ferramentas</a>', '<a href="/fr/">Outils</a>', '<a href="/de/">Tools</a>'),
    '닌텐도·나이언틱과 무관한 팬 도구입니다.': ('本工具為粉絲自製，與任天堂、Niantic 無關。', 'Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
                                'Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic.', 'Outil créé par des fans, sans lien avec Nintendo ni Niantic.',
                                'Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    '· 종족값 공 ${m.a} / 방 ${m.d} / 체 ${m.s}`': (
        '· 種族值 攻擊 ${m.a} / 防禦 ${m.d} / HP ${m.s}`', '· Base: Ataque ${m.a} / Defensa ${m.d} / PS ${m.s}`', '· Base: Ataque ${m.a} / Defesa ${m.d} / PS ${m.s}`',
        '· Base : Attaque ${m.a} / Défense ${m.d} / PV ${m.s}`', '· Basiswerte: Angriff ${m.a} / Verteidigung ${m.d} / KP ${m.s}`'),
    '`지금 모습(${M[i].ko})`': ('`目前的樣子（${M[i].ko}）`', '`Ahora (${M[i].ko})`', '`Agora (${M[i].ko})`', '`Actuel (${M[i].ko})`', '`Jetzt (${M[i].ko})`'),
    "'진화시킬 생각이면 진화한 모습을 눌러 보세요. 진화해도 개체값은 그대로예요.'": (
        "'如果打算進化，請點進化後的樣子。進化後個體值不會變。'", "'Si piensas evolucionarlo, toca la forma evolucionada. Los IV no cambian al evolucionar.'",
        "'Se pretende evoluir, toque na forma evoluída. Os IV não mudam ao evoluir.'", "'Si tu comptes le faire évoluer, touche la forme évoluée. Les IV ne changent pas à l’évolution.'",
        "'Willst du es entwickeln, tippe auf die entwickelte Form. Die IV bleiben bei der Entwicklung gleich.'"),
    "`개체값은 진화해도 그대로라, ${e.ko}${jo(e.ko, '이', '가')} 됐을 때 기준으로 비교해요. CP는 지금 모습(${m.ko})의 CP를 넣으면 돼요.`": (
        '`個體值進化後不會變，所以以進化成${e.ko}時為準來比較。CP 請輸入目前樣子（${m.ko}）的 CP。`',
        '`Los IV no cambian al evolucionar, así que se comparan como ${e.ko}. Introduce los PC de su forma actual (${m.ko}).`',
        '`Os IV não mudam ao evoluir; por isso a comparação é feita como ${e.ko}. Informe os PC da forma atual (${m.ko}).`',
        '`Les IV ne changent pas à l’évolution : la comparaison se fait en tant que ${e.ko}. Indique les PC de sa forme actuelle (${m.ko}).`',
        '`Die IV bleiben bei der Entwicklung gleich, daher wird als ${e.ko} verglichen. Gib die WP der aktuellen Form (${m.ko}) ein.`'),
    "const jo = (w, a, b) => { const c = w.charCodeAt(w.length - 1) - 0xAC00; return c >= 0 && c < 11172 && c % 28 ? a : b; };": ('',) * 5,
    '`${D.types[ty]} 타입`': ('`${D.types[ty]}屬性`', '`tipo ${D.types[ty]}`', '`tipo ${D.types[ty]}`', '`type ${D.types[ty]}`', '`Typ ${D.types[ty]}`'),
    '`기술 ‘${x}’`': ('`招式「${x}」`', '`ataque «${x}»`', '`ataque “${x}”`', '`attaque « ${x} »`', '`Attacke „${x}“`'),
    '${s.more.label} 포켓몬 보기': ('查看${s.more.label}的寶可夢', 'Ver Pokémon: ${s.more.label}', 'Ver Pokémon: ${s.more.label}', 'Voir les Pokémon : ${s.more.label}', 'Pokémon ansehen: ${s.more.label}'),
    '${s.more.list.length}마리': ('${s.more.list.length}隻',) + ('${s.more.list.length}',) * 4,
    '`${FOUND.label} · ${FOUND.list.length}마리`': ('`${FOUND.label} · ${FOUND.list.length}隻`',) + ('`${FOUND.label} · ${FOUND.list.length}`',) * 4,
    '`${i + 1}세대`': ('`第${i + 1}世代`', '`Gen. ${i + 1}`', '`Ger. ${i + 1}`', '`Gén. ${i + 1}`', '`Gen. ${i + 1}`'),
    '<label>공격<input': ('<label>攻擊<input', '<label>Ataque<input', '<label>Ataque<input', '<label>Attaque<input', '<label>Angriff<input'),
    '<label>방어<input': ('<label>防禦<input', '<label>Defensa<input', '<label>Defesa<input', '<label>Défense<input', '<label>Verteidigung<input'),
    '<label>체력<input': ('<label>HP<input', '<label>PS<input', '<label>PS<input', '<label>PV<input', '<label>KP<input'),
    '<label>지금 CP<input': ('<label>目前 CP<input', '<label>PC actuales<input', '<label>PC atuais<input', '<label>PC actuels<input', '<label>Aktuelle WP<input'),
    'placeholder="선택"': ('placeholder="選填"', 'placeholder="opcional"', 'placeholder="opcional"', 'placeholder="facultatif"', 'placeholder="optional"'),
    'aria-label="종류"': ('aria-label="種類"', 'aria-label="Clase"', 'aria-label="Categoria"', 'aria-label="Catégorie"', 'aria-label="Art"'),
    '>일반</option>': ('>一般</option>',) + ('>Normal</option>',) * 4,
    '>그림자</option>': ('>暗影</option>', '>Oscuro</option>', '>Sombroso</option>', '>Obscur</option>', '>Crypto</option>'),
    '>정화</option>': ('>淨化</option>', '>Purificado</option>', '>Purificado</option>', '>Purifié</option>', '>Erlöst</option>'),
    '>반짝반짝</label>': ('>亮晶晶</label>', '>Con suerte</label>', '>Sortudo</label>', '>Chanceux</label>', '>Glücks-Pokémon</label>'),
    'aria-label="${k + 1}번 개체 빼기"': ('aria-label="移除第 ${k + 1} 隻"', 'aria-label="Quitar el n.º ${k + 1}"', 'aria-label="Remover o n.º ${k + 1}"',
                                    'aria-label="Retirer le n° ${k + 1}"', 'aria-label="Nr. ${k + 1} entfernen"'),
    "`${mc.ko}의 `": ('`${mc.ko}：`', '`${mc.ko}: `', '`${mc.ko}: `', '`${mc.ko} : `', '`${mc.ko}: `'),
    "'CP가 이 개체값과 안 맞아요. 포켓몬·개체값·CP를 다시 확인해 주세요. (일단 레벨 20으로 계산)'": (
        "'CP 和這組個體值對不上。請再確認寶可夢、個體值和 CP。（先以等級 20 計算）'",
        "'Estos PC no cuadran con estos IV. Revisa el Pokémon, los IV y los PC. (De momento se calcula como nivel 20)'",
        "'Estes PC não batem com estes IV. Confira o Pokémon, os IV e os PC. (Por enquanto calculado como nível 20)'",
        "'Ces PC ne correspondent pas à ces IV. Vérifie le Pokémon, les IV et les PC. (Calculé au niveau 20 pour l’instant)'",
        "'Diese WP passen nicht zu diesen IV. Prüfe Pokémon, IV und WP noch einmal. (Vorerst mit Level 20 berechnet)'"),
    '`이 CP는 레벨 ${ls[0]}~${ls[ls.length - 1]}에서 똑같이 나와요. 가장 낮은 레벨 ${ls[0]}로 계산했어요.`': (
        '`這個 CP 在等級 ${ls[0]}～${ls[ls.length - 1]} 都一樣。已用最低的等級 ${ls[0]} 計算。`',
        '`Estos PC salen igual en los niveles ${ls[0]}–${ls[ls.length - 1]}. Se ha calculado con el más bajo, el nivel ${ls[0]}.`',
        '`Estes PC são iguais nos níveis ${ls[0]}–${ls[ls.length - 1]}. Calculado com o mais baixo, o nível ${ls[0]}.`',
        '`Ces PC sont identiques aux niveaux ${ls[0]}–${ls[ls.length - 1]}. Calculé avec le plus bas, le niveau ${ls[0]}.`',
        '`Diese WP ergeben sich auf Level ${ls[0]}–${ls[ls.length - 1]} gleich. Berechnet mit dem niedrigsten, Level ${ls[0]}.`'),
    "`지금 CP ${fmt(r.cp)}가 이미 ${capCp ? fmt(capCp) : ''} 한도를 넘었어요. 레벨은 내릴 수 없어서 이 리그엔 못 써요.`": (
        "`目前 CP ${fmt(r.cp)} 已經超過 ${capCp ? fmt(capCp) : ''} 上限。等級無法降低，所以不能用在這個聯盟。`",
        "`Sus PC actuales (${fmt(r.cp)}) ya superan el límite de ${capCp ? fmt(capCp) : ''}. El nivel no se puede bajar, así que no sirve para esta liga.`",
        "`Os PC atuais (${fmt(r.cp)}) já passam do limite de ${capCp ? fmt(capCp) : ''}. O nível não pode baixar; não serve para esta liga.`",
        "`Ses PC actuels (${fmt(r.cp)}) dépassent déjà la limite de ${capCp ? fmt(capCp) : ''}. Le niveau ne peut pas baisser : inutilisable dans cette ligue.`",
        "`Die aktuellen WP (${fmt(r.cp)}) liegen schon über dem Limit von ${capCp ? fmt(capCp) : ''}. Das Level lässt sich nicht senken – in dieser Liga nicht einsetzbar.`"),
    "r.kind === 'shadow' ? '그림자' : r.kind === 'purified' ? '정화' : '', r.lucky ? '반짝반짝' : ''": (
        "r.kind === 'shadow' ? '暗影' : r.kind === 'purified' ? '淨化' : '', r.lucky ? '亮晶晶' : ''",
        "r.kind === 'shadow' ? 'Oscuro' : r.kind === 'purified' ? 'Purificado' : '', r.lucky ? 'Con suerte' : ''",
        "r.kind === 'shadow' ? 'Sombroso' : r.kind === 'purified' ? 'Purificado' : '', r.lucky ? 'Sortudo' : ''",
        "r.kind === 'shadow' ? 'Obscur' : r.kind === 'purified' ? 'Purifié' : '', r.lucky ? 'Chanceux' : ''",
        "r.kind === 'shadow' ? 'Crypto' : r.kind === 'purified' ? 'Erlöst' : '', r.lucky ? 'Glücks-Pokémon' : ''"),
    "S.league === 1500 ? '슈퍼리그' : S.league === 2500 ? '하이퍼리그' : '마스터리그'": (
        "S.league === 1500 ? '超級聯盟' : S.league === 2500 ? '高級聯盟' : '大師聯盟'",
        "S.league === 1500 ? 'Liga Super Ball' : S.league === 2500 ? 'Liga Ultra Ball' : 'Liga Master Ball'",
        "S.league === 1500 ? 'Grande Liga' : S.league === 2500 ? 'Ultra-liga' : 'Liga Mestra'",
        "S.league === 1500 ? 'Ligue Super' : S.league === 2500 ? 'Ligue Hyper' : 'Ligue Master'",
        "S.league === 1500 ? 'Superliga' : S.league === 2500 ? 'Hyperliga' : 'Meisterliga'"),
    '`CP ${fmt(S.league)} 안에서 버티는 힘이 중요해요. 공격이 조금 낮아도 방어·체력이 높은 개체가 순위가 높아요.`': (
        '`在 CP ${fmt(S.league)} 以內，耐久很重要。攻擊稍低但防禦、HP 高的個體排名比較高。`',
        '`Dentro del límite de ${fmt(S.league)} PC importa aguantar. Un Pokémon con algo menos de Ataque pero más Defensa y PS queda más arriba.`',
        '`Dentro do limite de ${fmt(S.league)} PC, aguentar é o que conta. Um Pokémon com um pouco menos de Ataque e mais Defesa e PS fica mais acima.`',
        '`Sous la limite de ${fmt(S.league)} PC, c’est l’endurance qui compte. Un Pokémon avec un peu moins d’Attaque mais plus de Défense et de PV est mieux classé.`',
        '`Innerhalb von ${fmt(S.league)} WP zählt Ausdauer. Ein Pokémon mit etwas weniger Angriff, aber mehr Verteidigung und KP steht weiter oben.`'),
    "'마스터리그는 CP 한도가 없어서 레벨 끝까지 키운 뒤 공격·방어·체력이 다 높은 개체가 좋아요.'": (
        "'大師聯盟沒有 CP 上限，所以等級練滿後，攻擊、防禦、HP 都高的個體最好。'",
        "'La Liga Master Ball no tiene límite de PC, así que, con el nivel al máximo, lo mejor es tener Ataque, Defensa y PS altos.'",
        "'A Liga Mestra não tem limite de PC; com o nível no máximo, o melhor é ter Ataque, Defesa e PS altos.'",
        "'La Ligue Master n’a pas de limite de PC : une fois au niveau max, le mieux est d’avoir Attaque, Défense et PV élevés.'",
        "'Die Meisterliga hat kein WP-Limit: Auf Maximal-Level ist am besten, wer bei Angriff, Verteidigung und KP überall hoch liegt.'"),
    '<tr><th>개체</th><th>${lname} 순위</th><th>스탯 곱</th><th>맞출 레벨 · CP</th><th>별의모래</th></tr>': (
        '<tr><th>個體</th><th>${lname}排名</th><th>能力值乘積</th><th>目標等級 · CP</th><th>星星沙子</th></tr>',
        '<tr><th>Pokémon</th><th>Puesto en ${lname}</th><th>Producto de estadísticas</th><th>Nivel · PC</th><th>Polvos Estelares</th></tr>',
        '<tr><th>Pokémon</th><th>Posição na ${lname}</th><th>Produto de atributos</th><th>Nível · PC</th><th>Poeira Estelar</th></tr>',
        '<tr><th>Pokémon</th><th>Rang en ${lname}</th><th>Produit des stats</th><th>Niveau · PC</th><th>Poussières Étoiles</th></tr>',
        '<tr><th>Pokémon</th><th>Rang ${lname}</th><th>Statprodukt</th><th>Level · WP</th><th>Sternenstaub</th></tr>'),
    '`넣은 개체 모두 지금 CP가 ${fmt(S.league)}를 넘어서 ${lname}엔 못 써요.`': (
        '`輸入的個體目前 CP 全都超過 ${fmt(S.league)}，不能用在${lname}。`',
        '`Todos los Pokémon introducidos superan ya ${fmt(S.league)} PC, así que ninguno sirve para la ${lname}.`',
        '`Todos os Pokémon informados já passam de ${fmt(S.league)} PC; nenhum serve para a ${lname}.`',
        '`Tous les Pokémon saisis dépassent déjà ${fmt(S.league)} PC : aucun n’est utilisable en ${lname}.`',
        '`Alle eingegebenen Pokémon liegen schon über ${fmt(S.league)} WP und sind in der ${lname} nicht einsetzbar.`'),
    '`스탯 곱 차이가 1% 안쪽이라 거의 같아요. 굳이 고르면 ${pick.r.a}/${pick.r.d}/${pick.r.s}가 ${lname} ${fmt(pick.rank)}위로 조금 앞서요.`': (
        '`能力值乘積差距在 1% 以內，幾乎一樣。硬要選的話，' + _PAIR + ' 以${lname}第 ${fmt(pick.rank)} 名稍微領先。`',
        '`Los productos de estadísticas difieren menos de un 1 %: son casi iguales. Si hay que elegir, ' + _PAIR + ' va un poco por delante, en el puesto ${fmt(pick.rank)} de la ${lname}.`',
        '`Os produtos de atributos diferem menos de 1%: são quase iguais. Se tiver que escolher, ' + _PAIR + ' fica um pouco à frente, na posição ${fmt(pick.rank)} da ${lname}.`',
        '`Les produits des stats diffèrent de moins de 1 % : c’est presque pareil. S’il faut choisir, ' + _PAIR + ' est légèrement devant, au rang ${fmt(pick.rank)} en ${lname}.`',
        '`Die Statprodukte liegen weniger als 1 % auseinander, also fast gleich. Wenn du wählen musst: ' + _PAIR + ' liegt mit Rang ${fmt(pick.rank)} in der ${lname} leicht vorn.`'),
    '`스탯 곱 차이가 1% 안쪽이라 거의 같아요. 대신 맞출 레벨까지 별의모래가 ${fmt(other.cost.dust - pick.cost.dust)} 덜 들어서 이쪽이 이득이에요.`': (
        '`能力值乘積差距在 1% 以內，幾乎一樣。不過到目標等級的星星沙子少 ' + _SAVE + '，所以選這隻比較划算。`',
        '`Los productos de estadísticas difieren menos de un 1 %: son casi iguales. Pero este necesita ' + _SAVE + ' Polvos Estelares menos para llegar a su nivel, así que sale más a cuenta.`',
        '`Os produtos de atributos diferem menos de 1%: são quase iguais. Mas este precisa de ' + _SAVE + ' a menos de Poeira Estelar para chegar ao nível; por isso compensa mais.`',
        '`Les produits des stats diffèrent de moins de 1 % : c’est presque pareil. Mais celui-ci demande ' + _SAVE + ' Poussières Étoiles de moins pour atteindre son niveau : il est plus avantageux.`',
        '`Die Statprodukte liegen weniger als 1 % auseinander, also fast gleich. Dieses braucht aber ' + _SAVE + ' Sternenstaub weniger bis zu seinem Level und lohnt sich daher mehr.`'),
    '`${lname} 4,096가지 중 ${fmt(pick.rank)}위예요. 다음 개체(${second.r.a}/${second.r.d}/${second.r.s}, ${fmt(second.rank)}위)보다 스탯 곱이 ${((pick.sp / second.sp - 1) * 100).toFixed(1)}% 높아요.`': (
        '`在${lname}的 4,096 種組合中排第 ${fmt(pick.rank)} 名。能力值乘積比下一隻（' + _SEC + '，第 ${fmt(second.rank)} 名）高 ' + _GAPSP + '%。`',
        '`Puesto ${fmt(pick.rank)} de 4096 en la ${lname}. Su producto de estadísticas es un ' + _GAPSP + ' % mayor que el del siguiente (' + _SEC + ', puesto ${fmt(second.rank)}).`',
        '`Posição ${fmt(pick.rank)} de 4.096 na ${lname}. O produto de atributos é ' + _GAPSP + '% maior que o do seguinte (' + _SEC + ', posição ${fmt(second.rank)}).`',
        '`Rang ${fmt(pick.rank)} sur 4 096 en ${lname}. Son produit des stats est supérieur de ' + _GAPSP + ' % à celui du suivant (' + _SEC + ', rang ${fmt(second.rank)}).`',
        '`Rang ${fmt(pick.rank)} von 4.096 in der ${lname}. Das Statprodukt ist ' + _GAPSP + ' % höher als beim nächsten (' + _SEC + ', Rang ${fmt(second.rank)}).`'),
    '`${lname} 4,096가지 중 ${fmt(pick.rank)}위예요. 나머지는 CP가 한도를 넘어 못 써요.`': (
        '`在${lname}的 4,096 種組合中排第 ${fmt(pick.rank)} 名。其他的 CP 超過上限，無法使用。`',
        '`Puesto ${fmt(pick.rank)} de 4096 en la ${lname}. Los demás superan el límite de PC y no sirven.`',
        '`Posição ${fmt(pick.rank)} de 4.096 na ${lname}. Os outros passam do limite de PC e não servem.`',
        '`Rang ${fmt(pick.rank)} sur 4 096 en ${lname}. Les autres dépassent la limite de PC et sont inutilisables.`',
        '`Rang ${fmt(pick.rank)} von 4.096 in der ${lname}. Die anderen liegen über dem WP-Limit und sind nicht einsetzbar.`'),
    "' 배틀리그는 공격이 낮아야 레벨을 더 올릴 수 있어서 순위가 높아지는 경우가 많아요.'": (
        "'在GO對戰聯盟中，攻擊低才能把等級升得更高，所以排名往往比較高。'",
        "' En la Liga Combates GO, con menos Ataque se puede subir más de nivel, así que suele quedar más arriba.'",
        "' Na Liga de Batalha GO, com menos Ataque dá para subir mais de nível; por isso costuma ficar mais acima.'",
        "' En Ligue Combat GO, moins d’Attaque permet de monter plus haut en niveau, d’où souvent un meilleur rang.'",
        "' In der GO-Kampfliga erlaubt weniger Angriff ein höheres Level, deshalb ist der Rang oft besser.'"),
    '<span class="tag">지금 Lv ${x.lv}</span>': ('<span class="tag">目前 Lv ${x.lv}</span>', '<span class="tag">Ahora Nv. ${x.lv}</span>', '<span class="tag">Agora Nv. ${x.lv}</span>',
                                              '<span class="tag">Actuel Niv. ${x.lv}</span>', '<span class="tag">Jetzt Lv. ${x.lv}</span>'),
    '<span class="tag">Lv 20 가정</span>': ('<span class="tag">假設 Lv 20</span>', '<span class="tag">Nv. 20 supuesto</span>', '<span class="tag">Nv. 20 suposto</span>',
                                          '<span class="tag">Niv. 20 supposé</span>', '<span class="tag">Lv. 20 angenommen</span>'),
    'CP 한도를 넘어 못 씀': ('超過 CP 上限', 'Supera el límite de PC', 'Acima do limite de PC', 'Au-dessus de la limite de PC', 'Über dem WP-Limit'),
    '<td>${fmt(x.rank)}위<span': ('<td>第 ${fmt(x.rank)} 名<span',) + ('<td>#${fmt(x.rank)}<span',) * 4,
    '<tr><th>개체</th><th>레이드 성능</th><th>공격</th><th>튼튼함</th><th id="costh">별의모래</th></tr>': (
        '<tr><th>個體</th><th>團體戰性能</th><th>攻擊</th><th>耐久</th><th id="costh">星星沙子</th></tr>',
        '<tr><th>Pokémon</th><th>Rendimiento en incursión</th><th>Ataque</th><th>Aguante</th><th id="costh">Polvos Estelares</th></tr>',
        '<tr><th>Pokémon</th><th>Desempenho em Reide</th><th>Ataque</th><th>Resistência</th><th id="costh">Poeira Estelar</th></tr>',
        '<tr><th>Pokémon</th><th>Performance en Raid</th><th>Attaque</th><th>Endurance</th><th id="costh">Poussières Étoiles</th></tr>',
        '<tr><th>Pokémon</th><th>Raid-Leistung</th><th>Angriff</th><th>Ausdauer</th><th id="costh">Sternenstaub</th></tr>'),
    "'사람이 많으면 빨리 깨는 게 중요해요. 공격을 크게 쳐요.'": (
        "'人多的時候，快速打倒最重要，所以攻擊的比重很大。'", "'Con mucha gente lo importante es ganar rápido, así que el Ataque pesa mucho.'",
        "'Com muita gente, o importante é vencer rápido; por isso o Ataque pesa muito.'", "'À plusieurs, l’important est de gagner vite : l’Attaque pèse lourd.'",
        "'Mit vielen Leuten zählt vor allem Tempo, deshalb wird der Angriff stark gewichtet.'"),
    "'사람이 적으면 기절하고 다시 들어가는 시간이 아까워요. 버티는 힘도 같이 쳐요.'": (
        "'人少的時候，瀕死後重新進場的時間很浪費，所以也把耐久算進去。'",
        "'Con poca gente se pierde tiempo cada vez que se debilita y hay que volver a entrar, así que aguantar también cuenta.'",
        "'Com pouca gente, perde-se tempo ao desmaiar e entrar de novo; por isso aguentar também conta.'",
        "'À peu de joueurs, on perd du temps à chaque K.O. suivi d’un retour au combat : l’endurance compte aussi.'",
        "'Mit wenigen Leuten kostet es Zeit, wenn es kampfunfähig wird und du neu einsteigen musst – Ausdauer zählt also mit.'"),
    '`성능 차이가 1% 안쪽이라 레이드에서 체감되지 않아요. 아무거나 키워도 되고, 굳이 고르면 ${pick.r.a}/${pick.r.d}/${pick.r.s} 쪽이 조금 앞서요.`': (
        '`性能差距在 1% 以內，在團體戰中感覺不出來。培養哪隻都可以，硬要選的話 ' + _PAIR + ' 稍微領先。`',
        '`La diferencia es inferior al 1 %: en incursiones no se nota. Vale cualquiera; si hay que elegir, ' + _PAIR + ' va un poco por delante.`',
        '`A diferença é menor que 1%: em Reides não dá para sentir. Qualquer um serve; se tiver que escolher, ' + _PAIR + ' fica um pouco à frente.`',
        '`L’écart est inférieur à 1 % : en Raid, tu ne le sentiras pas. N’importe lequel convient ; s’il faut choisir, ' + _PAIR + ' est légèrement devant.`',
        '`Der Unterschied liegt unter 1 % und ist im Raid nicht spürbar. Beide gehen; wenn du wählen musst, liegt ' + _PAIR + ' leicht vorn.`'),
    '`성능 차이가 1% 안쪽이라 체감되지 않아요. 대신 레벨 ${S.target}까지 별의모래가 ${fmt(save)} 덜 들어서 이쪽이 이득이에요.`': (
        '`性能差距在 1% 以內，感覺不出來。不過到等級 ${S.target} 的星星沙子少 ${fmt(save)}，所以選這隻比較划算。`',
        '`La diferencia es inferior al 1 %: no se nota. Pero este necesita ${fmt(save)} Polvos Estelares menos hasta el nivel ${S.target}, así que sale más a cuenta.`',
        '`A diferença é menor que 1%: não dá para sentir. Mas este precisa de ${fmt(save)} a menos de Poeira Estelar até o nível ${S.target}; por isso compensa mais.`',
        '`L’écart est inférieur à 1 % : tu ne le sentiras pas. Mais celui-ci demande ${fmt(save)} Poussières Étoiles de moins jusqu’au niveau ${S.target} : il est plus avantageux.`',
        '`Der Unterschied liegt unter 1 % und ist nicht spürbar. Dieses braucht aber ${fmt(save)} Sternenstaub weniger bis Level ${S.target} und lohnt sich daher mehr.`'),
    "'그림자라 주는 피해가 1.2배예요.'": ("'因為是暗影寶可夢，造成的傷害是 1.2 倍。'", "'Al ser oscuro, inflige 1,2× de daño.'", "'Por ser Sombroso, causa 1,2× de dano.'",
                              "'Comme il est Obscur, il inflige 1,2× de dégâts.'", "'Als Crypto-Pokémon verursacht es 1,2× Schaden.'"),
    "'공격도 튼튼함도 앞서요.'": ("'攻擊和耐久都領先。'", "'Va por delante en Ataque y en aguante.'", "'Está à frente em Ataque e em resistência.'",
                         "'Devant en Attaque comme en endurance.'", "'Vorn bei Angriff und Ausdauer.'"),
    '`튼튼함은 ${pct(b)}지만 공격이 ${pct(a)} 앞서요.`': (
        '`耐久是 ${pct(b)}，但攻擊領先 ${pct(a)}。`', '`El aguante es ${pct(b)}, pero el Ataque va ${pct(a)} por delante.`', '`A resistência é ${pct(b)}, mas o Ataque está ${pct(a)} à frente.`',
        '`L’endurance est à ${pct(b)}, mais l’Attaque est devant de ${pct(a)}.`', '`Die Ausdauer liegt bei ${pct(b)}, der Angriff ist aber ${pct(a)} voraus.`'),
    "`공격은 ${pct(a)}지만 튼튼함이 ${pct(b)} 앞서서, ${S.mode === 'few' ? '소수 레이드에선' : '결과적으로'} 이쪽이 나아요.`": (
        "`攻擊是 ${pct(a)}，但耐久領先 ${pct(b)}，所以${S.mode === 'few' ? '在少數團體戰中' : '整體來說'}這隻比較好。`",
        "`El Ataque es ${pct(a)}, pero el aguante va ${pct(b)} por delante, así que ${S.mode === 'few' ? 'en incursiones con pocos' : 'en conjunto'} este es mejor.`",
        "`O Ataque é ${pct(a)}, mas a resistência está ${pct(b)} à frente; ${S.mode === 'few' ? 'em Reides com poucos' : 'no geral'} este é melhor.`",
        "`L’Attaque est à ${pct(a)}, mais l’endurance est devant de ${pct(b)} : ${S.mode === 'few' ? 'en Raid à peu de joueurs' : 'au final'}, celui-ci est meilleur.`",
        "`Der Angriff liegt bei ${pct(a)}, die Ausdauer ist aber ${pct(b)} voraus – ${S.mode === 'few' ? 'in kleinen Raids' : 'unterm Strich'} ist dieses besser.`"),
    '`다음 개체(${second.r.a}/${second.r.d}/${second.r.s})보다 레이드 성능이 ${gap}% 높아요. ${reason}`': (
        '`團體戰性能比下一隻（' + _SEC + '）高 ${gap}%。${reason}`', '`Rinde un ${gap} % más en incursiones que el siguiente (' + _SEC + '). ${reason}`',
        '`Rende ${gap}% a mais em Reides que o seguinte (' + _SEC + '). ${reason}`', '`Sa performance en Raid dépasse de ${gap} % celle du suivant (' + _SEC + '). ${reason}`',
        '`Die Raid-Leistung ist ${gap} % höher als beim nächsten (' + _SEC + '). ${reason}`'),
    '`별의모래 (→레벨 ${S.target})`': ('`星星沙子（→等級 ${S.target}）`', '`Polvos Estelares (→Nv. ${S.target})`', '`Poeira Estelar (→Nv. ${S.target})`',
                                 '`Poussières Étoiles (→Niv. ${S.target})`', '`Sternenstaub (→Lv. ${S.target})`'),
    "'기준'": ("'基準'", "'Base'", "'Base'", "'Base'", "'Basis'"),
    # 2026-11-28 활용성: 다음 도구 링크 · 자주 묻는 질문
    '강화 비용 보기</a>': ('查看強化費用</a>', 'Ver el coste de dar más poder</a>', 'Ver o custo para fortalecer</a>', 'Voir le coût de recharge</a>', 'Power-up-Kosten ansehen</a>'),
    '메가 배틀리그 CP 보기</a>': ('查看超級進化的GO對戰聯盟 CP</a>', 'Ver PC de la megaevolución en Liga Combates GO</a>', 'Ver PC da megaevolução na Liga de Batalha GO</a>',
                          'Voir les PC de la Méga-Évolution en Ligue Combat GO</a>', 'WP der Mega-Entwicklung für die GO-Kampfliga</a>'),
    '<h2>자주 묻는 질문</h2>': ('<h2>常見問題</h2>', '<h2>Preguntas frecuentes</h2>', '<h2>Perguntas frequentes</h2>', '<h2>Questions fréquentes</h2>', '<h2>Häufige Fragen</h2>'),
    '<summary>뭘 키울까에는 무엇을 넣으면 되나요?</summary><div>포켓몬을 고르고, 가진 개체마다 공격·방어·체력 개체값(0~15)을 넣으면 돼요. CP까지 넣으면 지금 레벨을 알아내서 목표 레벨까지 드는 별의모래를 계산하고, 비워 두면 레벨 20으로 가정해요.</div>': (
        '<summary>這個個體值比較工具要輸入什麼？</summary><div>先選寶可夢，再輸入每隻的攻擊、防禦、HP 個體值（0～15）。連 CP 也輸入的話，會算出目前等級並計算到目標等級需要的星星沙子；留空則假設為等級 20。</div>',
        '<summary>¿Qué hay que introducir en este comparador de IV?</summary><div>Elige un Pokémon e introduce los IV de Ataque, Defensa y PS (0–15) de cada uno que tengas. Si añades también los PC, averigua el nivel actual y calcula los Polvos Estelares hasta el nivel objetivo; si lo dejas vacío, se supone nivel 20.</div>',
        '<summary>O que devo informar neste comparador de IV?</summary><div>Escolha um Pokémon e informe os IV de Ataque, Defesa e PS (0–15) de cada um que você tem. Se informar também os PC, ele descobre o nível atual e calcula a Poeira Estelar até o nível alvo; em branco, supõe nível 20.</div>',
        '<summary>Que faut-il saisir dans ce comparateur d’IV ?</summary><div>Choisis un Pokémon, puis saisis les IV d’Attaque, de Défense et de PV (0–15) de chacun de ceux que tu as. Si tu ajoutes aussi les PC, l’outil retrouve le niveau actuel et calcule les Poussières Étoiles jusqu’au niveau visé ; laissé vide, le niveau 20 est supposé.</div>',
        '<summary>Was gebe ich in diesen IV-Vergleich ein?</summary><div>Wähle ein Pokémon und gib für jedes, das du hast, die IV für Angriff, Verteidigung und KP (0–15) ein. Mit den WP wird auch das aktuelle Level ermittelt und der Sternenstaub bis zum Ziel-Level berechnet; leer gelassen wird Level 20 angenommen.</div>'),
    '<summary>레이드에 쓸 개체는 어떻게 비교하나요?</summary><div>같은 포켓몬이라 기술은 같다고 보고, 목표 레벨에서의 공격·방어·체력만 비교해요. 여럿이 하는 레이드는 공격을 크게 치고, 소수·솔로는 오래 버티는 힘도 같이 쳐요. 그림자는 주는 피해 1.2배, 받는 피해 1.2배로 계산해요.</div>': tuple(
        f'<summary>{q}</summary><div>{a}{m}{s}</div>' for q, a, m, s in zip((
            '用在團體戰的個體是怎麼比較的？', '¿Cómo se comparan los Pokémon para incursiones?', 'Como os Pokémon são comparados para Reides?',
            'Comment les Pokémon sont-ils comparés pour les Raids ?', 'Wie werden Pokémon für Raids verglichen?'), _plain(_L_SAME), _F_MID, _plain(_L_SHADOW))),
    '<summary>배틀리그 개체값 순위는 어떻게 계산하나요?</summary><div>CP 한도 안에서 가장 높은 레벨에 맞췄을 때의 공격×방어×체력(스탯 곱)으로 비교해요. 순위는 같은 포켓몬 개체값 4,096가지 중 몇 위인지예요. 공격 우선권과 특정 상대와의 브레이크포인트는 반영하지 않아요.</div>': (
        '<summary>GO對戰聯盟的個體值排名是怎麼算的？</summary><div>以 CP 上限內升到最高等級時的攻擊×防禦×HP（能力值乘積）來比較。排名是指在同種寶可夢的 4,096 種個體值組合中排第幾名。CMP 和對特定對手的 Breakpoint 沒有納入。</div>',
        '<summary>¿Cómo se calcula el puesto de IV en la Liga Combates GO?</summary><div>Se compara Ataque × Defensa × PS (producto de estadísticas) en el nivel más alto dentro del límite de PC. El puesto es su lugar entre las 4096 combinaciones de IV del mismo Pokémon. No se tienen en cuenta el CMP ni los breakpoints contra rivales concretos.</div>',
        '<summary>Como é calculada a posição de IV na Liga de Batalha GO?</summary><div>Compara-se Ataque × Defesa × PS (produto de atributos) no nível mais alto dentro do limite de PC. A posição é o lugar entre as 4.096 combinações de IV do mesmo Pokémon. O CMP e os breakpoints contra adversários específicos não entram no cálculo.</div>',
        '<summary>Comment le rang d’IV en Ligue Combat GO est-il calculé ?</summary><div>On compare Attaque × Défense × PV (produit des stats) au niveau le plus élevé sous la limite de PC. Le rang est sa place parmi les 4 096 combinaisons d’IV du même Pokémon. Le CMP et les breakpoints contre des adversaires précis ne sont pas pris en compte.</div>',
        '<summary>Wie wird der IV-Rang für die GO-Kampfliga berechnet?</summary><div>Verglichen wird Angriff × Verteidigung × KP (Statprodukt) auf dem höchsten Level innerhalb des WP-Limits. Der Rang ist der Platz unter allen 4.096 IV-Kombinationen desselben Pokémon. CMP und Breakpoints gegen bestimmte Gegner sind nicht berücksichtigt.</div>'),
    '<summary>성능이 거의 같으면 어느 개체를 고르나요?</summary><div>성능 차이가 1% 안쪽이면 별의모래가 덜 드는 쪽(반짝반짝, 이미 키운 개체)을 골라요.</div>': tuple(
        f'<summary>{q}</summary><div>{a}</div>' for q, a in zip((
            '性能幾乎一樣時會選哪隻？', '¿Cuál elige cuando rinden casi igual?', 'Qual ele escolhe quando rendem quase igual?',
            'Lequel choisit-il quand ils se valent presque ?', 'Welches wird gewählt, wenn beide fast gleich gut sind?'), _plain(_L_TIE))),
}
# 프랑스어 천 단위 띄어쓰기는 화면 숫자(toLocaleString fr-FR)와 같은 좁은 띄어쓰기(U+202F)로
MORE = {k: v[:3] + (re.sub(r'(?<=\d) (?=\d{3}(?!\d))', ' ', v[3]),) + v[4:] for k, v in MORE.items()}
DESC = ('Pokémon GO IV comparison: pick which of the same Pokémon to power up for raids or GO Battle League, with the Stardust needed.',
        'ポケモンGOの個体値比較。同じポケモンのどれをレイド・GOバトルリーグ用に育てるか、必要なほしのすなと一緒にわかります。',
        'Pokémon GO 個體值比較：同種寶可夢該培養哪隻來打團體戰或GO對戰聯盟，連同需要的星星沙子一次看懂。',
        'Comparador de IV de Pokémon GO: elige a cuál de tus Pokémon iguales dar más poder para incursiones o la Liga Combates GO, con los Polvos Estelares necesarios.',
        'Comparador de IV do Pokémon GO: escolha qual dos seus Pokémon iguais fortalecer para Reides ou para a Liga de Batalha GO, com a Poeira Estelar necessária.',
        'Comparateur d’IV Pokémon GO : choisis lequel de tes Pokémon identiques recharger pour les Raids ou la Ligue Combat GO, avec les Poussières Étoiles nécessaires.',
        'IV-Vergleich für Pokémon GO: Welches von mehreren gleichen Pokémon lohnt sich für Raids oder die GO-Kampfliga – samt benötigtem Sternenstaub.')
