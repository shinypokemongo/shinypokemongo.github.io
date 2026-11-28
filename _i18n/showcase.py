# 쇼케이스 점수 계산기 /showcase/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 2026-11-28: 새 언어 5개 — MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)}. li 0·1(영어·일본어) 결과는 그대로
# 포켓몬 이름은 도감번호로 게임 문구(pokemon_name_XXXX)에서 찾는다. 지역 폼 앞말은 게임 문구 근거:
#   영어 Galarian Farfetch’d·Hisuian Growlithe(아바타 문구), 일본어 ガラルカモネギ·ヒスイガーディ·アローラナッシー(같은 문구)
# 쇼케이스 = 일본어 게임 문구 「おひろめ」(contest_open_contest·contest_reward_header)
import json, re
from _i18n._이름 import by_key, pokemon, CODES

REGION = {'알로라': ('-a', 'Alolan', 'アローラ'), '가라르': ('-g', 'Galarian', 'ガラル'),
          '히스이': ('-h', 'Hisuian', 'ヒスイ'), '팔데아': ('-p', 'Paldean', 'パルデア')}

# 포켓몬고 게임 문구에 아직 없는 종(1009~1025): 영어 = 포고에셋/_names.json, 일본어 = PokeAPI pokemon-species ja-Hrkt
# (2026-10-21 받음, PokeAPI의 한국어·영어 이름이 우리 표와 17종 모두 같은 것 확인)
LATE = {1009: ('Walking Wake', 'ウネルミナモ'), 1010: ('Iron Leaves', 'テツノイサハ'), 1011: ('Dipplin', 'カミッチュ'),
        1012: ('Poltchageist', 'チャデス'), 1013: ('Sinistcha', 'ヤバソチャ'), 1014: ('Okidogi', 'イイネイヌ'),
        1015: ('Munkidori', 'マシマシラ'), 1016: ('Fezandipiti', 'キチキギス'), 1017: ('Ogerpon', 'オーガポン'),
        1018: ('Archaludon', 'ブリジュラス'), 1019: ('Hydrapple', 'カミツオロチ'), 1020: ('Gouging Fire', 'ウガツホムラ'),
        1021: ('Raging Bolt', 'タケルライコ'), 1022: ('Iron Boulder', 'テツノイワオ'), 1023: ('Iron Crown', 'テツノカシラ'),
        1024: ('Terapagos', 'テラパゴス'), 1025: ('Pecharunt', 'モモワロウ')}

# 새 언어의 지역 폼 이름 — 게임 문구 근거(아바타 문구): 伽勒爾大蔥鴨·洗翠卡蒂狗 / Farfetch'd de Galar·Exeggutor de Alola(스페인어·포르투갈어) /
#   Canarticho de Galar·Noadkoko d’Alola(프랑스어) / Galar-Porenta·Alola-Kokowei(독일어)
REGION_MORE = {'알로라': ('阿羅拉{}', '{} de Alola', '{} de Alola', '{} d’Alola', 'Alola-{}'), '가라르': ('伽勒爾{}', '{} de Galar', '{} de Galar', '{} de Galar', 'Galar-{}'),
               '히스이': ('洗翠{}', '{} de Hisui', '{} de Hisui', '{} de Hisui', 'Hisui-{}'), '팔데아': ('帕底亞{}', '{} de Paldea', '{} de Paldea', '{} de Paldea', 'Paldea-{}')}

def _data_more(src, li):
    a = src.index('const DATA = ') + len('const DATA = ')
    b = src.index(';\n', a)
    out = []
    for r in json.loads(src[a:b]):
        dex, ko = r[0], r[1]
        base = pokemon(dex, li)
        if not base:
            raise SystemExit(f'이름 없음: {dex} {ko}')
        suf, name = '', base
        if ' ' in ko:
            reg = ko.split(' ')[0]
            suf = REGION[reg][0]
            name = REGION_MORE[reg][li - 2].format(base)
        out.append(r[:1] + [name] + r[2:6] + [suf, base])
    return src[:a] + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + src[b:]

def _data(src, li):
    if li >= 2:
        return _data_more(src, li)
    a = src.index('const DATA = ') + len('const DATA = ')
    b = src.index(';\n', a)
    rows = json.loads(src[a:b])
    out = []
    for r in rows:
        dex, ko = r[0], r[1]
        base = (by_key(f'pokemon_name_{dex:04d}')[1 + li] or LATE.get(dex, ('', ''))[li]).strip()
        if not base:
            raise SystemExit(f'이름 없음: {dex} {ko}')
        suf, pre = '', ''
        if ' ' in ko:
            reg = ko.split(' ')[0]
            suf = REGION[reg][0]
            pre = REGION[reg][1 + li]
        name = (f'{pre} {base}' if li == 0 else f'{pre}{base}') if pre else base
        # 끝에 [아이콘 접미사, 정렬·검색용 원래 이름]을 붙인다(영어 이름엔 띄어쓰기가 있어 한국어판처럼 공백으로 못 가른다)
        out.append(r[:1] + [name] + r[2:6] + [suf, base])
    return src[:a] + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + src[b:]

# 글자 순 목록: 영어는 첫 글자 A~Z, 일본어는 五十音 행
PICK_EN = '''  const KANA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");
  const choOf = (n) => { const c = baseName(n).normalize("NFD")[0].toUpperCase(); return KANA.includes(c) ? c : "Z"; };'''
PICK_JA = '''  const KANA = ["ア", "カ", "サ", "タ", "ナ", "ハ", "マ", "ヤ", "ラ", "ワ"];
  const ROWS = ["アイウエオァィゥェォ", "カキクケコ", "サシスセソ", "タチツテトッ", "ナニヌネノ", "ハヒフヘホ", "マミムメモ", "ヤユヨャュョ", "ラリルレロ", "ワヲン"];
  const choOf = (n) => { const c = baseName(n).normalize("NFD")[0]; const i = ROWS.findIndex((r) => r.includes(c)); return KANA[i < 0 ? 0 : i]; };'''

# 중국어: 이름 순(브라우저 zh-TW 정렬)으로 줄 세운 뒤 첫 글자가 바뀌는 자리에서 12묶음 안팎으로 나눈다. 묶음 이름은 '첫 글자–끝 글자'
PICK_ZH = '''  const KANA = [], BUCKET = new Map();
  const choOf = (n) => BUCKET.get(baseName(n)) || KANA[0];'''
PICK_ZH_FILL = '''  { const per = Math.ceil(SORTED.length / 12), fc = (k) => baseName(SORTED[k][1])[0]; let i = 0;
    while (i < SORTED.length) { let j = Math.min(SORTED.length, i + per); while (j < SORTED.length && fc(j) === fc(j - 1)) j++;
      const key = fc(i) + "–" + fc(j - 1); KANA.push(key); for (let k = i; k < j; k++) BUCKET.set(baseName(SORTED[k][1]), key); i = j; } }
'''
# 새 언어: 이름 찾기에서 대소문자·악센트를 가리지 않는다(elekable → Élekable)
FOLD = '  const fold = (t) => t.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();\n'

def _swap(src, a, b):
    assert src.count(a) == 1, f'showcase: 원본이 바뀜 — {a[:60]}'
    return src.replace(a, b)

def extra(src, li):
    src = _data(src, li)
    loc = ('en', 'ja', 'zh-TW', 'es', 'pt', 'fr', 'de')[li]
    # 지역 폼 아이콘 접미사·원래 이름은 데이터 끝 두 칸에서
    src = re.sub(r'  const SUF = \{[^\n]*\n', '', src)
    src = src.replace('const icon = (r) => `mon/${r[0]}${r[1].includes(" ") ? SUF[r[1].split(" ")[0]] : ""}.webp`;',
                      'const icon = (r) => `mon/${r[0]}${r[6]}.webp`;')
    src = src.replace('const baseName = (n) => n.slice(n.lastIndexOf(" ") + 1);',
                      'const baseName = (n) => (byName.get(n) || [])[7] || n;')
    a = src.index('  const CHO = [')
    b = src.index('\n', src.index('  const choOf = (n) =>')) + 1
    src = src[:a] + (PICK_EN, PICK_JA, PICK_ZH, PICK_EN, PICK_EN, PICK_EN, PICK_EN)[li] + '\n' + src[src.index('  const genOf', a):]
    # 위에서 baseName 정의 줄까지 지웠으니 다시 넣는다
    src = src.replace('  const genOf =', '  const baseName = (n) => (byName.get(n) || [])[7] || n;\n  const genOf =', 1)
    src = src.replace('localeCompare(baseName(y[1]), "ko") || x[1].localeCompare(y[1], "ko")',
                      f'localeCompare(baseName(y[1]), "{loc}") || x[1].localeCompare(y[1], "{loc}")')
    if li >= 2:
        if li == 2:
            src = _swap(src, '  let pickMode = "gen", pickKey = 0;\n', PICK_ZH_FILL + '  let pickMode = "gen", pickKey = 0;\n')
        src = _swap(src, '  function find() {\n', FOLD + '  function find() {\n')
        src = _swap(src, 'const hit = DATA.find((r) => r[1].startsWith(q) && q.length > 0);', 'const hit = q.length > 0 && DATA.find((r) => fold(r[1]).startsWith(fold(q)));')
        src = _swap(src, 'const head = DATA.filter((r) => r[1].startsWith(q) || baseName(r[1]).startsWith(q));',
                    'const fq = fold(q), head = DATA.filter((r) => fold(r[1]).startsWith(fq) || fold(baseName(r[1])).startsWith(fq));')
        src = _swap(src, '!head.includes(r) && r[1].includes(q))', '!head.includes(r) && fold(r[1]).includes(fq))')
        # 뭘 키울까는 그 언어판으로
        src = _swap(src, 'const PICK = LANG2 === "en" || LANG2 === "ja" ? `/${LANG2}/pick/` : "../pick/";', f'const PICK = "/{CODES[li]}/pick/";')
        # 주소 ?mon= 에 다른 언어 이름: 지역 이름이 뒤에 붙는 언어(Vulpix de Alola · Goupix d’Alola)와 중국어 앞말도 푼다
        for jp, zh in (('アローラ', '阿羅拉'), ('ガラル', '伽勒爾'), ('ヒスイ', '洗翠'), ('パルデア', '帕底亞')):
            src = _swap(src, f'"{jp}"]', f'"{jp}", "{zh}"]')
        src = _swap(src, 'for (const [k, ...pre] of REG) { const p = pre.map(norm).find((x) => n.startsWith(x) && n.length > x.length); if (p) { reg = k; n = n.slice(p.length); break; } }',
                    'for (const [k, ...pre] of REG) { const ps = pre.map(norm), p = ps.find((x) => n.startsWith(x) && n.length > x.length); if (p) { reg = k; n = n.slice(p.length); break; }'
                    ' const t = ps.flatMap((x) => ["de" + x, "d" + x]).find((x) => n.endsWith(x) && n.length > x.length); if (t) { reg = k; n = n.slice(0, -t.length); break; } }')
    return src

def post(src, li):
    # 기본 예시(에레키블)
    ele = by_key('pokemon_name_0466')[1 + li]
    for ko in ('알로라', '가라르', '히스이', '팔데아'):
        src = src.replace(f'"{ko}", "', '"' + ''.join(chr(92) + 'u%04x' % ord(c) for c in ko) + '", "')
    eg = ('(e.g. {})', '（例：{}）', '（例：{}）', '(p. ej., {})', '(ex.: {})', '(ex.\u00a0: {})', '(z. B. {})')[li].format(ele)
    if li >= 2:
        # HP는 한국어 원본에 글자 그대로라 표에 없다 — 게임 문구(general_hp: PS·PV·KP)
        src = src.replace('<label for="s">HP</label>', f'<label for="s">{by_key("general_hp")[1 + li]}</label>')
        # 숫자 표기(표시만, 계산은 그대로): 천 단위·소수점을 그 언어 식으로
        loc = ('en', 'ja', 'zh-TW', 'es-ES', 'pt-BR', 'fr-FR', 'de-DE')[li]
        assert src.count('.toLocaleString()') == 3
        src = src.replace('.toLocaleString()', f'.toLocaleString("{loc}")')
        if li >= 3:
            for a in ('p.h.toFixed(1)', 'p.w.toFixed(1)', 'p.i.toFixed(1)', 'wMax.toFixed(2)'):
                src = _swap(src, '${' + a + '}', '${' + a + '.replace(".", ",")}')
            for a in ('XX', 'XL'):
                src = _swap(src, '${' + a + '}', '${String(' + a + ').replace(".", ",")}')
    return src.replace('value="에레키블"', f'value="{ele}"').replace('(예: 에레키블)', eg)

TABLE = {
    '<title>이로치수집가 쇼케이스 계산기</title>': ('<title>Showcase Score Calculator · Shiny Collector Tools</title>', '<title>おひろめスコア計算機 · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">쇼케이스</span>': ('<span class="here">Showcase</span>', '<span class="here">おひろめ</span>'),
    '<h1>쇼케이스 점수 계산기</h1>': ('<h1>Showcase Score Calculator</h1>', '<h1>おひろめスコア計算機</h1>'),
    '>점수 계산<': ('>Score calculator<', '>スコア計算<'),
    '<label for="mon">포켓몬</label>': ('<label for="mon">Pokémon</label>', '<label for="mon">ポケモン</label>'),
    'placeholder="이름 입력 ': ('placeholder="Type a name ', 'placeholder="名前を入力'),
    '>목록에서 고르기<': ('>Pick from list<', '>リストから選ぶ<'),
    'aria-label="이름이 비슷한 포켓몬"': ('aria-label="Similar names"', 'aria-label="似た名前のポケモン"'),
    'aria-label="목록 나누는 기준"': ('aria-label="Group by"', 'aria-label="並べ方"'),
    '>세대별<': ('>By generation<', '>世代別<'),
    '>가나다순<': ('>A–Z<', '>五十音順<'),
    'aria-label="묶음 고르기"': ('aria-label="Pick a group"', 'aria-label="グループを選ぶ"'),
    '<label for="h">키 (m)</label>': ('<label for="h">Height (m)</label>', '<label for="h">高さ (m)</label>'),
    '<label for="w">몸무게 (kg)</label>': ('<label for="w">Weight (kg)</label>', '<label for="w">重さ (kg)</label>'),
    '<label for="a">공격</label>': ('<label for="a">Attack</label>', '<label for="a">こうげき</label>'),
    '<label for="d">방어</label>': ('<label for="d">Defense</label>', '<label for="d">ぼうぎょ</label>'),
    ' 크기에 XXL이라고 떠요 ': (' Its size shows XXL ', ' サイズにXXLと表示される '),
    '키·몸무게는 포켓몬 정보 화면, 개체값은 평가 화면의 값을 그대로 넣으세요.': (
        'Enter height and weight from the Pokémon info screen, and IVs from the appraisal screen, exactly as shown.',
        '高さ・重さはポケモンの詳細画面、個体値はポケモン評価の画面の値をそのまま入れてください。'),
    'aria-label="계산 결과"': ('aria-label="Result"', 'aria-label="計算結果"'),
    '0<small>점</small>': ('0<small>pts</small>', '0<small>点</small>'),
    '<span>키</span>': ('<span>Height</span>', '<span>高さ</span>'),
    '<span>몸무게</span>': ('<span>Weight</span>', '<span>重さ</span>'),
    '<span>개체값</span>': ('<span>IVs</span>', '<span>個体値</span>'),
    '<span>XXL 보너스</span>': ('<span>XXL bonus</span>', '<span>XXLボーナス</span>'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>쇼케이스, 영상으로 보기</b><span>점수 구조·참가 규칙·메달 보상까지</span>': (
        '<b>Watch the video (Korean)</b><span>How scoring, entry rules and medal rewards work</span>',
        '<b>動画で見る（韓国語）</b><span>スコアの仕組み・参加ルール・メダル報酬まで</span>'),
    '<b>한 장으로 보는 쇼케이스</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>Showcases on one page (Korean)</b><span>Save it from the blog</span>',
        '<b>1枚でわかるおひろめ（韓国語）</b><span>ブログで保存して見る</span>'),
    '>점수는 이렇게 나와요<': ('>How the score works<', '>スコアの決まり方<'),
    '만점은 1,178점. 게임 데이터(CONTEST_SETTINGS)에 적힌 배분 그대로입니다.': (
        'The maximum is 1,178 points, split exactly as written in the game data (CONTEST_SETTINGS).',
        '満点は1,178点。ゲームデータ（CONTEST_SETTINGS）に書かれた配分そのままです。'),
    '800<small>키</small>': ('800<small>Height</small>', '800<small>高さ</small>'),
    '그 포켓몬이 가질 수 있는 <b>가장 큰 키</b>에 얼마나 가까운지. 가장 큰 키는 도감 키의 1.55배·1.75배·2배 중 하나로 종마다 정해져 있어요. 점수의 거의 전부라 쇼케이스는 사실상 키 싸움입니다.': (
        'How close it is to the <b>largest height</b> that Pokémon can have. That maximum is 1.55×, 1.75× or 2× the Pokédex height, fixed per species. It is almost the whole score, so a Showcase is really a height contest.',
        'そのポケモンがなれる<b>最大の高さ</b>にどれだけ近いか。最大の高さは図鑑の高さの1.55倍・1.75倍・2倍のどれかで、種類ごとに決まっています。スコアのほとんどなので、おひろめは実質的に高さ勝負です。'),
    '150<small>몸무게</small>': ('150<small>Weight</small>', '150<small>重さ</small>'),
    '그 포켓몬의 최대 몸무게에 얼마나 가까운지. 최대 몸무게 = 도감 몸무게 × (키 배율 + 0.5).': (
        'How close it is to that Pokémon\'s maximum weight. Maximum weight = Pokédex weight × (height multiplier + 0.5).',
        'そのポケモンの最大の重さにどれだけ近いか。最大の重さ = 図鑑の重さ × (高さの倍率 + 0.5)。'),
    '50<small>개체값</small>': ('50<small>IVs</small>', '50<small>個体値</small>'),
    '세 값의 합 ÷ 45 × 50. 100%여도 50점이라 비중이 작아요.': (
        'Sum of the three IVs ÷ 45 × 50. Even a 100% Pokémon only gets 50 points, so it matters little.',
        '3つの値の合計 ÷ 45 × 50。100%でも50点なので比重は小さめです。'),
    '크기가 XXL이면 따로 더해져요. XXL이 아니면 아무리 커도 1,000점을 못 넘습니다.': (
        'Added separately when the size is XXL. Without XXL, no Pokémon can pass 1,000 points however big it is.',
        'サイズがXXLなら別に加算されます。XXLでなければ、どんなに大きくても1,000点を超えません。'),
    '±3<small>오차</small>': ('±3<small>Margin</small>', '±3<small>誤差</small>'),
    '화면의 키·몸무게는 소수 둘째 자리에서 반올림된 값이라, 점수는 몇 점 범위로만 맞힐 수 있어요. 타입 쇼케이스도 종마다 자기 기준으로 계산해서 작은 종과 큰 종이 공평하게 붙습니다.': (
        'The height and weight on screen are rounded to two decimals, so the score can only be pinned down to a range of a few points. Type Showcases also score each species against its own limits, so small and large species compete fairly.',
        '画面の高さ・重さは小数第2位で四捨五入された値なので、スコアは数点の幅でしか当てられません。タイプ別のおひろめも種類ごとの基準で計算するので、小さい種類と大きい種類が公平に競えます。'),
    '내 포켓몬, 쇼케이스 <em>몇 점</em>일까': ('How many points will my Pokémon <em>score</em>?', 'わたしのポケモン、おひろめで<em>何点</em>？'),
    '포켓몬을 고르고 키·몸무게·개체값을 넣으면 점수를 계산합니다. 점수 공식은 게임 데이터에서 직접 꺼냈고, 실제 쇼케이스 점수 3건과 맞춰 봤어요.': (
        'Pick a Pokémon and enter its height, weight and IVs to get its Showcase score. The formula comes straight from the game data and was checked against 3 real Showcase scores.',
        'ポケモンを選んで高さ・重さ・個体値を入れると、おひろめのスコアを計算します。計算式はゲームデータから直接取り出し、実際のおひろめのスコア3件と照らし合わせました。'),
    '점수 배분·최대 키: Pokémon GO 게임 데이터 (2026.9.1판) · XXL 보너스 178: 실제 쇼케이스 점수 3건 역산 + pokemondb. 특수 폼(오리진·지가르데 등)은 아직 목록에 없어요. 아이콘은 게임 아이콘이고, 포켓몬고에 아직 안 나온 종은 포켓몬 홈 그림으로 대신했습니다. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        'Score split and max height: Pokémon GO game data (Sept 1, 2026) · XXL bonus 178: worked back from 3 real Showcase scores + pokemondb. Special forms (Origin, Zygarde, etc.) are not in the list yet. Icons are game icons; species not yet in Pokémon GO use Pokémon HOME art. A fan-made tool, not affiliated with Nintendo or Niantic.',
        'スコア配分・最大の高さ：Pokémon GO ゲームデータ（2026.9.1版）· XXLボーナス178：実際のおひろめのスコア3件から逆算 + pokemondb。特別なフォルム（オリジン・ジガルデなど）はまだリストにありません。アイコンはゲームのアイコンで、ポケモンGOに未登場の種類はPokémon HOMEの絵で代用しています。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    '`${i + 1}세대`': ('`Gen ${i + 1}`', '`第${i + 1}世代`'),
    '"목록에 없는 이름이에요. 한글 정식 이름으로 입력해 보세요."': ('"That name is not in the list. Try the official English name."', '"リストにない名前です。正式な日本語名で入力してください。"'),
    '`(${name}은 ${XL}m 넘으면 XXL)` : `(${name}은 XXL이 없어요)`': (
        '`(${name}: XXL above ${XL}m)` : `(${name} has no XXL)`',
        '`（${name}は${XL}mを超えるとXXL）` : `（${name}にはXXLがありません）`'),
    '${no(r)} ${name} · 키 만점 <b>${XX}m</b> · 몸무게 만점 <b>${wMax.toFixed(2)}kg</b>': (
        '${no(r)} ${name} · full-score height <b>${XX}m</b> · full-score weight <b>${wMax.toFixed(2)}kg</b>',
        '${no(r)} ${name} · 高さの満点 <b>${XX}m</b> · 重さの満点 <b>${wMax.toFixed(2)}kg</b>'),
    '`${Math.round(T(p)).toLocaleString()}<small>점</small>`': ('`${Math.round(T(p)).toLocaleString()}<small>pts</small>`', '`${Math.round(T(p)).toLocaleString()}<small>点</small>`'),
    '`화면 반올림 때문에 ${a.toLocaleString()}~${b.toLocaleString()}점 사이`': (
        '`Between ${a.toLocaleString()} and ${b.toLocaleString()} pts because of on-screen rounding`',
        '`画面の四捨五入のため ${a.toLocaleString()}～${b.toLocaleString()}点の間`'),
    '[["키", 800 - p.h], ["몸무게", 150 - p.w], ["개체값", 50 - p.i]]': (
        '[["Height", 800 - p.h], ["Weight", 150 - p.w], ["IVs", 50 - p.i]]',
        '[["高さ", 800 - p.h], ["重さ", 150 - p.w], ["個体値", 50 - p.i]]'),
    'lost.push(["XXL 보너스", 178])': ('lost.push(["XXL bonus", 178])', 'lost.push(["XXLボーナス", 178])'),
    '"거의 만점이에요. 이 포켓몬으로는 더 올릴 데가 없어요."': ('"Almost a perfect score. There is nothing left to gain with this Pokémon."', '"ほぼ満点です。このポケモンではもう伸ばせるところがありません。"'),
    '`가장 많이 흘린 건 ${k}: ${v.toFixed(0)}점. ${k === "키" ? "같은 종에서 더 큰 걸 찾는 게 제일 빨라요." : k === "XXL 보너스" ? "XXL 한 마리가 이 차이를 한 번에 뒤집어요." : k === "몸무게" ? "키가 같다면 더 무거운 쪽이 이겨요." : "개체값은 최대 50점이라 키·몸무게가 먼저예요."}`': (
        '`Most points lost: ${k}, ${v.toFixed(0)} pts. ${k === "Height" ? "Finding a bigger one of the same species is the fastest fix." : k === "XXL bonus" ? "One XXL Pokémon closes this gap in one go." : k === "Weight" ? "At the same height, the heavier one wins." : "IVs are worth 50 points at most, so height and weight come first."}`',
        '`一番多く逃しているのは ${k}：${v.toFixed(0)}点。${k === "高さ" ? "同じ種類でもっと大きい個体を探すのが一番の近道です。" : k === "XXLボーナス" ? "XXLが1匹いればこの差を一気に逆転できます。" : k === "重さ" ? "高さが同じなら重い方が勝ちます。" : "個体値は最大50点なので、高さ・重さが先です。"}`'),
    # 2026-11-27 화면 반응(fx) — 결과 링크·개체값 범위 안내·최근 고른 포켓몬
    '이 결과 링크 복사': ('Copy link to this result', 'この結果のリンクをコピー'),
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="IVs go from 0 to 15"', 'data-fx-msg="個体値は0〜15です"'),
    '<span class="rlab">최근</span>': ('<span class="rlab">Recent</span>', '<span class="rlab">最近</span>'),
    # 2026-11-28 활용성 — 뭘 키울까로 넘기기 · 자주 묻는 질문
    '이 포켓몬 뭘 키울까에서 보기': ('Open this Pokémon in Which to Power Up?', 'このポケモンを「どれを育てる？」で見る'),
    '쇼케이스 점수는 어떻게 계산하나요?': ('How is a Showcase score calculated?', 'おひろめのスコアはどう計算しますか？'),
    '만점은 1,178점입니다. 키 800점 + 몸무게 150점 + 개체값 50점에, 크기가 XXL이면 178점이 따로 더해져요. 키는 그 포켓몬이 가질 수 있는 가장 큰 키에 얼마나 가까운지, 몸무게는 최대 몸무게에 얼마나 가까운지로 정해지고, 개체값은 세 값의 합 ÷ 45 × 50입니다.': (
        'The maximum is 1,178 points: 800 for height + 150 for weight + 50 for IVs, plus a separate 178 when the size is XXL. Height is scored by how close it is to the largest height that Pokémon can have, weight by how close it is to its maximum weight, and IVs are the sum of the three values ÷ 45 × 50.',
        '満点は1,178点です。高さ800点 + 重さ150点 + 個体値50点に、サイズがXXLなら178点が別に加算されます。高さはそのポケモンがなれる最大の高さにどれだけ近いか、重さは最大の重さにどれだけ近いかで決まり、個体値は3つの値の合計 ÷ 45 × 50です。'),
    '이 계산기에는 무엇을 넣으면 되나요?': ('What do I enter in this calculator?', 'この計算機には何を入れればいいですか？'),
    '포켓몬을 고르고 키·몸무게·개체값을 넣으면 점수를 계산합니다. 키·몸무게는 포켓몬 정보 화면, 개체값은 평가 화면의 값을 그대로 넣으세요. 크기에 XXL이라고 뜨면 XXL 칸을 체크합니다.': (
        'Pick a Pokémon and enter its height, weight and IVs to get the score. Enter height and weight from the Pokémon info screen, and IVs from the appraisal screen, exactly as shown. If its size shows XXL, tick the XXL box.',
        'ポケモンを選んで高さ・重さ・個体値を入れるとスコアを計算します。高さ・重さはポケモンの詳細画面、個体値はポケモン評価の画面の値をそのまま入れてください。サイズにXXLと表示されるなら、XXLの欄にチェックを入れます。'),
    '개체값 100%면 쇼케이스에서 유리한가요?': ('Does a 100% IV Pokémon do better in a Showcase?', '個体値100%ならおひろめで有利ですか？'),
    '개체값은 100%여도 50점이라 비중이 작아요. 키가 800점으로 점수의 거의 전부라 쇼케이스는 사실상 키 싸움입니다. XXL이 아니면 아무리 커도 1,000점을 못 넘습니다.': (
        'Even a 100% Pokémon only gets 50 points for IVs, so it matters little. Height is worth 800 points, almost the whole score, so a Showcase is really a height contest. Without XXL, no Pokémon can pass 1,000 points however big it is.',
        '個体値は100%でも50点なので比重は小さめです。高さが800点でスコアのほとんどなので、おひろめは実質的に高さ勝負です。XXLでなければ、どんなに大きくても1,000点を超えません。'),
    '계산한 점수가 게임 점수와 몇 점 다른 이유는 무엇인가요?': ('Why is the calculated score a few points off the in-game score?', '計算したスコアがゲームのスコアと数点ずれるのはなぜですか？'),
    '화면의 키·몸무게는 소수 둘째 자리에서 반올림된 값이라, 점수는 몇 점 범위로만 맞힐 수 있어요. 그래서 결과에 점수 범위를 같이 보여 줍니다.': (
        'The height and weight on screen are rounded to two decimals, so the score can only be pinned down to a range of a few points. That is why the result also shows a score range.',
        '画面の高さ・重さは小数第2位で四捨五入された値なので、スコアは数点の幅でしか当てられません。そのため結果にスコアの幅も一緒に表示します。'),
}

# ── 새 언어 5개 (2026-11-28): 값은 (중국어 번체, 스페인어, 포르투갈어 브라질, 프랑스어, 독일어)
# 게임 문구 그대로 쓴 용어: 쇼케이스 = contest_open_contest(選秀會·Exhibición·Vitrine·Concours·Showcase), 포켓스톱 쇼케이스 = contest_reward_header,
#   키·몸무게 = pokemon_info_height·weight, 공격·방어 = general_attack·defense(독일어는 combat_stat_attack·defense 'Angriff'·'Verteidigung'), HP = general_hp,
#   평가 = pokemon_info_appraise·appraisal_filter_group_key, 오리진폼 = form_origin, 지가르데 = pokemon_name_0718, 타입 = pokemon_info_type, 강화 = pokemon_info_powerup_button
# 호칭은 게임 문구 문체(스페인어 tú · 프랑스어 tu · 독일어 du · 포르투갈어 você)
_ORI = by_key('form_origin')[3:]
_ZYG = by_key('pokemon_name_0718')[3:]
_G = lambda k: by_key(k)[3:]
_H, _W = _G('pokemon_info_height'), _G('pokemon_info_weight')
_A, _D = _G('general_attack')[:4] + (by_key('combat_stat_attack')[7],), _G('general_defense')[:4] + (by_key('combat_stat_defense')[7],)
_IV = ('個體值', 'IV', 'IVs', 'IV', 'IV')
_XB = ('XXL加分', 'Bonificación XXL', 'Bônus XXL', 'Bonus XXL', 'XXL-Bonus')
_PT = ('分', 'pts', 'pts', 'pts', 'Pkt.')
_each = lambda f: tuple(f(i) for i in range(5))

MORE = {
    '<title>이로치수집가 쇼케이스 계산기</title>': (
        '<title>選秀會分數計算機 · Shiny Collector</title>', '<title>Calculadora de puntuación de Exhibiciones · Shiny Collector</title>',
        '<title>Calculadora de pontuação de Vitrines · Shiny Collector</title>', '<title>Calculateur de score de Concours PokéStop · Shiny Collector</title>',
        '<title>Showcase-Punkterechner · Shiny Collector</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> 工具箱', 'Herramientas <b>Shiny Collector</b>', 'Ferramentas <b>Shiny Collector</b>', 'Outils <b>Shiny Collector</b>', '<b>Shiny Collector</b> Tools'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>',) * 5,
    '<span class="here">쇼케이스</span>': _each(lambda i: f'<span class="here">{_G("contest_open_contest")[i]}</span>'),
    '<h1>쇼케이스 점수 계산기</h1>': ('<h1>選秀會分數計算機</h1>', '<h1>Calculadora de puntuación de Exhibiciones</h1>', '<h1>Calculadora de pontuação de Vitrines</h1>',
                              '<h1>Calculateur de score de Concours</h1>', '<h1>Showcase-Punkterechner</h1>'),
    '>점수 계산<': ('>分數計算<', '>Calcular puntuación<', '>Calcular pontuação<', '>Calcul du score<', '>Punkte berechnen<'),
    '<label for="mon">포켓몬</label>': ('<label for="mon">寶可夢</label>',) + ('<label for="mon">Pokémon</label>',) * 4,
    'placeholder="이름 입력 ': ('placeholder="輸入名稱', 'placeholder="Escribe un nombre ', 'placeholder="Digite um nome ', 'placeholder="Saisis un nom ', 'placeholder="Name eingeben '),
    '>목록에서 고르기<': ('>從清單選擇<', '>Elegir de la lista<', '>Escolher da lista<', '>Choisir dans la liste<', '>Aus Liste wählen<'),
    'aria-label="이름이 비슷한 포켓몬"': ('aria-label="名稱相近的寶可夢"', 'aria-label="Pokémon con nombre parecido"', 'aria-label="Pokémon com nome parecido"',
                                  'aria-label="Pokémon au nom proche"', 'aria-label="Pokémon mit ähnlichem Namen"'),
    'aria-label="목록 나누는 기준"': ('aria-label="分組方式"', 'aria-label="Agrupar por"', 'aria-label="Agrupar por"', 'aria-label="Regrouper par"', 'aria-label="Gruppieren nach"'),
    '>세대별<': ('>依世代<', '>Por generación<', '>Por geração<', '>Par génération<', '>Nach Generation<'),
    '>가나다순<': ('>依名稱<', '>A–Z<', '>A–Z<', '>A–Z<', '>A–Z<'),
    'aria-label="묶음 고르기"': ('aria-label="選擇分組"', 'aria-label="Elige un grupo"', 'aria-label="Escolha um grupo"', 'aria-label="Choisis un groupe"', 'aria-label="Gruppe wählen"'),
    '<label for="h">키 (m)</label>': _each(lambda i: f'<label for="h">{_H[i]} (m)</label>'),
    '<label for="w">몸무게 (kg)</label>': _each(lambda i: f'<label for="w">{_W[i]} (kg)</label>'),
    '<label for="a">공격</label>': _each(lambda i: f'<label for="a">{_A[i]}</label>'),
    '<label for="d">방어</label>': _each(lambda i: f'<label for="d">{_D[i]}</label>'),
    ' 크기에 XXL이라고 떠요 ': (' 大小顯示為XXL ', ' Su tamaño indica XXL ', ' O tamanho mostra XXL ', ' Sa taille affiche XXL ', ' Als Größe wird XXL angezeigt '),
    '키·몸무게는 포켓몬 정보 화면, 개체값은 평가 화면의 값을 그대로 넣으세요.': (
        '身高、體重請照寶可夢資訊畫面，個體值請照調查畫面顯示的數值輸入。',
        'Introduce la altura y el peso tal como aparecen en la pantalla del Pokémon, y los IV tal como aparecen al valorarlo.',
        'Digite a altura e o peso como aparecem na tela do Pokémon, e os IVs como aparecem na avaliação.',
        'Saisis la taille et le poids tels qu’ils apparaissent sur l’écran du Pokémon, et les IV tels qu’ils apparaissent dans l’évaluation.',
        'Gib Größe und Gewicht genau so ein, wie sie im Pokémon-Bildschirm stehen, und die IV so, wie sie die Bewertung zeigt.'),
    'aria-label="계산 결과"': ('aria-label="計算結果"', 'aria-label="Resultado"', 'aria-label="Resultado"', 'aria-label="Résultat"', 'aria-label="Ergebnis"'),
    '0<small>점</small>': _each(lambda i: f'0<small>{_PT[i]}</small>'),
    '<span>키</span>': _each(lambda i: f'<span>{_H[i]}</span>'),
    '<span>몸무게</span>': _each(lambda i: f'<span>{_W[i]}</span>'),
    '<span>개체값</span>': _each(lambda i: f'<span>{_IV[i]}</span>'),
    '<span>XXL 보너스</span>': _each(lambda i: f'<span>{_XB[i]}</span>'),
    'aria-label="더 보기"': ('aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    '<b>쇼케이스, 영상으로 보기</b><span>점수 구조·참가 규칙·메달 보상까지</span>': (
        '<b>用影片看選秀會（韓文）</b><span>分數結構、參加規則到獎牌獎勵</span>',
        '<b>Ver el vídeo (en coreano)</b><span>Puntuación, reglas de participación y recompensas de medalla</span>',
        '<b>Ver o vídeo (em coreano)</b><span>Pontuação, regras de participação e recompensas de medalha</span>',
        '<b>Voir la vidéo (en coréen)</b><span>Score, règles de participation et récompenses de médaille</span>',
        '<b>Video ansehen (Koreanisch)</b><span>Punkteaufbau, Teilnahmeregeln und Medaillen-Belohnungen</span>'),
    '<b>한 장으로 보는 쇼케이스</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>一張圖看懂選秀會（韓文）</b><span>到部落格儲存起來看</span>',
        '<b>Las Exhibiciones en una página (en coreano)</b><span>Guárdala desde el blog</span>',
        '<b>Vitrines em uma página (em coreano)</b><span>Salve pelo blog</span>',
        '<b>Les Concours en une page (en coréen)</b><span>À enregistrer depuis le blog</span>',
        '<b>Showcases auf einer Seite (Koreanisch)</b><span>Im Blog speichern und nachschlagen</span>'),
    '>점수는 이렇게 나와요<': ('>分數是這樣算的<', '>Así se calcula la puntuación<', '>Como a pontuação é calculada<', '>Comment le score est calculé<', '>So entstehen die Punkte<'),
    '만점은 1,178점. 게임 데이터(CONTEST_SETTINGS)에 적힌 배분 그대로입니다.': (
        '滿分是1,178分，完全依照遊戲資料（CONTEST_SETTINGS）中的配分。',
        'El máximo es 1178 puntos, repartidos tal como figura en los datos del juego (CONTEST_SETTINGS).',
        'O máximo é 1.178 pontos, divididos exatamente como está nos dados do jogo (CONTEST_SETTINGS).',
        'Le maximum est de 1 178 points, répartis exactement comme dans les données du jeu (CONTEST_SETTINGS).',
        'Das Maximum sind 1.178 Punkte, aufgeteilt genau wie in den Spieldaten (CONTEST_SETTINGS).'),
    '800<small>키</small>': _each(lambda i: f'800<small>{_H[i]}</small>'),
    '그 포켓몬이 가질 수 있는 <b>가장 큰 키</b>에 얼마나 가까운지. 가장 큰 키는 도감 키의 1.55배·1.75배·2배 중 하나로 종마다 정해져 있어요. 점수의 거의 전부라 쇼케이스는 사실상 키 싸움입니다.': (
        '有多接近該寶可夢所能達到的<b>最大身高</b>。最大身高是圖鑑身高的1.55倍、1.75倍或2倍其中之一，每個種類都是固定的。這幾乎佔了全部分數，所以選秀會實際上就是比身高。',
        'Lo cerca que está de la <b>altura máxima</b> que puede tener ese Pokémon. Esa altura máxima es 1,55, 1,75 o 2 veces la altura de la Pokédex, y es fija para cada especie. Es casi toda la puntuación, así que una Exhibición es en realidad una competición de altura.',
        'O quanto ele se aproxima da <b>altura máxima</b> que esse Pokémon pode ter. Essa altura máxima é 1,55, 1,75 ou 2 vezes a altura da Pokédex, fixa para cada espécie. É quase toda a pontuação, então uma Vitrine é, na prática, uma disputa de altura.',
        'À quel point il s’approche de la <b>taille maximale</b> que ce Pokémon peut atteindre. Cette taille maximale vaut 1,55, 1,75 ou 2 fois la taille du Pokédex, fixée pour chaque espèce. C’est presque tout le score : un Concours est en réalité une affaire de taille.',
        'Wie nah es an die <b>maximale Größe</b> herankommt, die dieses Pokémon haben kann. Diese maximale Größe ist das 1,55-, 1,75- oder 2-Fache der Pokédex-Größe und für jede Art festgelegt. Das ist fast die gesamte Punktzahl – ein Showcase ist also praktisch ein Größenwettbewerb.'),
    '150<small>몸무게</small>': _each(lambda i: f'150<small>{_W[i]}</small>'),
    '그 포켓몬의 최대 몸무게에 얼마나 가까운지. 최대 몸무게 = 도감 몸무게 × (키 배율 + 0.5).': (
        '有多接近該寶可夢的最大體重。最大體重 = 圖鑑體重 × (身高倍率 + 0.5)。',
        'Lo cerca que está del peso máximo de ese Pokémon. Peso máximo = peso de la Pokédex × (multiplicador de altura + 0,5).',
        'O quanto ele se aproxima do peso máximo desse Pokémon. Peso máximo = peso da Pokédex × (multiplicador de altura + 0,5).',
        'À quel point il s’approche du poids maximal de ce Pokémon. Poids maximal = poids du Pokédex × (multiplicateur de taille + 0,5).',
        'Wie nah es an das maximale Gewicht dieses Pokémon herankommt. Maximales Gewicht = Pokédex-Gewicht × (Größenfaktor + 0,5).'),
    '50<small>개체값</small>': _each(lambda i: f'50<small>{_IV[i]}</small>'),
    '세 값의 합 ÷ 45 × 50. 100%여도 50점이라 비중이 작아요.': (
        '三項數值的總和 ÷ 45 × 50。就算是100%也只有50分，所以比重很小。',
        'Suma de los tres valores ÷ 45 × 50. Incluso un Pokémon 100 % solo obtiene 50 puntos, así que pesa poco.',
        'Soma dos três valores ÷ 45 × 50. Mesmo um Pokémon 100% só ganha 50 pontos, então pesa pouco.',
        'Somme des trois valeurs ÷ 45 × 50. Même un Pokémon 100 % n’obtient que 50 points : cela compte peu.',
        'Summe der drei Werte ÷ 45 × 50. Selbst ein 100-%-Pokémon bekommt nur 50 Punkte, das fällt also kaum ins Gewicht.'),
    '크기가 XXL이면 따로 더해져요. XXL이 아니면 아무리 커도 1,000점을 못 넘습니다.': (
        '大小為XXL時會另外加分。不是XXL的話，再怎麼大也無法超過1,000分。',
        'Se suma aparte cuando el tamaño es XXL. Sin XXL, ningún Pokémon supera los 1000 puntos por grande que sea.',
        'É somado à parte quando o tamanho é XXL. Sem XXL, nenhum Pokémon passa de 1.000 pontos, por maior que seja.',
        'Ajouté à part quand la taille est XXL. Sans XXL, aucun Pokémon ne dépasse 1 000 points, aussi grand soit-il.',
        'Wird extra addiert, wenn die Größe XXL ist. Ohne XXL kommt kein Pokémon über 1.000 Punkte, egal wie groß es ist.'),
    '±3<small>오차</small>': ('±3<small>誤差</small>', '±3<small>Margen</small>', '±3<small>Margem</small>', '±3<small>Marge</small>', '±3<small>Toleranz</small>'),
    '화면의 키·몸무게는 소수 둘째 자리에서 반올림된 값이라, 점수는 몇 점 범위로만 맞힐 수 있어요. 타입 쇼케이스도 종마다 자기 기준으로 계산해서 작은 종과 큰 종이 공평하게 붙습니다.': (
        '畫面上的身高、體重是四捨五入到小數第二位的數值，所以分數只能推算到幾分的範圍內。屬性選秀會也是依每個種類各自的基準計算，所以小型種類和大型種類能公平競爭。',
        'La altura y el peso que ves en pantalla están redondeados a dos decimales, así que la puntuación solo se puede acotar a un margen de unos pocos puntos. Las Exhibiciones por tipo también puntúan a cada especie según sus propios límites, así que las especies pequeñas y las grandes compiten en igualdad.',
        'A altura e o peso na tela são arredondados para duas casas decimais, então a pontuação só pode ser definida dentro de uma faixa de poucos pontos. As Vitrines por tipo também pontuam cada espécie pelos próprios limites, então espécies pequenas e grandes competem de forma justa.',
        'La taille et le poids affichés sont arrondis à deux décimales : le score ne peut donc être estimé qu’à quelques points près. Les Concours par type évaluent aussi chaque espèce selon ses propres limites, si bien que petites et grandes espèces s’affrontent à égalité.',
        'Größe und Gewicht auf dem Bildschirm sind auf zwei Nachkommastellen gerundet, deshalb lässt sich die Punktzahl nur auf wenige Punkte genau bestimmen. Auch Typ-Showcases bewerten jede Art nach ihren eigenen Grenzen, sodass kleine und große Arten fair gegeneinander antreten.'),
    '내 포켓몬, 쇼케이스 <em>몇 점</em>일까': (
        '我的寶可夢在選秀會能拿<em>幾分</em>？', '¿<em>Cuántos puntos</em> sacará mi Pokémon en una Exhibición?', '<em>Quantos pontos</em> meu Pokémon faz em uma Vitrine?',
        '<em>Combien de points</em> mon Pokémon obtient-il en Concours ?', '<em>Wie viele Punkte</em> holt mein Pokémon im Showcase?'),
    '포켓몬을 고르고 키·몸무게·개체값을 넣으면 점수를 계산합니다. 점수 공식은 게임 데이터에서 직접 꺼냈고, 실제 쇼케이스 점수 3건과 맞춰 봤어요.': (
        '選擇寶可夢並輸入身高、體重、個體值，就能算出選秀會分數。計算公式直接取自遊戲資料，並已和3筆實際的選秀會分數核對過。',
        'Elige un Pokémon e introduce su altura, peso e IV para calcular su puntuación de Exhibición. La fórmula sale directamente de los datos del juego y se ha comprobado con 3 puntuaciones reales de Exhibiciones.',
        'Escolha um Pokémon e digite altura, peso e IVs para calcular a pontuação de Vitrine. A fórmula vem direto dos dados do jogo e foi conferida com 3 pontuações reais de Vitrines.',
        'Choisis un Pokémon et saisis sa taille, son poids et ses IV pour calculer son score de Concours. La formule vient directement des données du jeu et a été vérifiée avec 3 scores réels de Concours.',
        'Wähle ein Pokémon und gib Größe, Gewicht und IV ein, um seine Showcase-Punktzahl zu berechnen. Die Formel stammt direkt aus den Spieldaten und wurde mit 3 echten Showcase-Punktzahlen abgeglichen.'),
    '점수 배분·최대 키: Pokémon GO 게임 데이터 (2026.9.1판) · XXL 보너스 178: 실제 쇼케이스 점수 3건 역산 + pokemondb. 특수 폼(오리진·지가르데 등)은 아직 목록에 없어요. 아이콘은 게임 아이콘이고, 포켓몬고에 아직 안 나온 종은 포켓몬 홈 그림으로 대신했습니다. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        f'配分、最大身高：Pokémon GO 遊戲資料（2026.9.1版）· XXL加分178：由3筆實際的選秀會分數反推 + pokemondb。特殊型態（{_ORI[0]}、{_ZYG[0]}等）尚未收錄在清單中。圖示為遊戲圖示，尚未在Pokémon GO登場的種類則以Pokémon HOME的圖片代替。本工具為粉絲自製，與任天堂、Niantic無關。',
        f'Reparto de puntos y altura máxima: datos del juego Pokémon GO (versión del 1/9/2026) · Bonificación XXL de 178: deducida de 3 puntuaciones reales de Exhibiciones + pokemondb. Las formas especiales ({_ORI[1]}, {_ZYG[1]}, etc.) aún no están en la lista. Los iconos son los del juego; las especies que aún no han salido en Pokémon GO usan ilustraciones de Pokémon HOME. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
        f'Divisão de pontos e altura máxima: dados do jogo Pokémon GO (versão de 1/9/2026) · Bônus XXL de 178: deduzido de 3 pontuações reais de Vitrines + pokemondb. Formas especiais ({_ORI[2]}, {_ZYG[2]} etc.) ainda não estão na lista. Os ícones são os do jogo; espécies que ainda não saíram no Pokémon GO usam a arte do Pokémon HOME. Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic.',
        f'Répartition des points et taille maximale : données du jeu Pokémon GO (version du 01/09/2026) · Bonus XXL de 178 : déduit de 3 scores réels de Concours + pokemondb. Les formes spéciales ({_ORI[3]}, {_ZYG[3]}, etc.) ne sont pas encore dans la liste. Les icônes sont celles du jeu ; les espèces pas encore sorties dans Pokémon GO utilisent les illustrations de Pokémon HOME. Outil créé par des fans, sans lien avec Nintendo ni Niantic.',
        f'Punkteverteilung und maximale Größe: Pokémon GO-Spieldaten (Stand 01.09.2026) · XXL-Bonus 178: aus 3 echten Showcase-Punktzahlen zurückgerechnet + pokemondb. Spezielle Formen ({_ORI[4]}, {_ZYG[4]} usw.) sind noch nicht in der Liste. Die Icons stammen aus dem Spiel; Arten, die es in Pokémon GO noch nicht gibt, zeigen Bilder aus Pokémon HOME. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    '`${i + 1}세대`': ('`第${i + 1}世代`', '`Gen. ${i + 1}`', '`Ger. ${i + 1}`', '`Gén. ${i + 1}`', '`Gen. ${i + 1}`'),
    '"목록에 없는 이름이에요. 한글 정식 이름으로 입력해 보세요."': (
        '"清單中沒有這個名稱。請輸入正式的中文名稱。"', '"Ese nombre no está en la lista. Prueba con el nombre oficial en español."',
        '"Esse nome não está na lista. Tente o nome oficial do Pokémon."', '"Ce nom n’est pas dans la liste. Essaie le nom officiel français."',
        '"Dieser Name steht nicht in der Liste. Versuch es mit dem offiziellen deutschen Namen."'),
    '`(${name}은 ${XL}m 넘으면 XXL)` : `(${name}은 XXL이 없어요)`': (
        '`（${name}超過${XL}m就是XXL）` : `（${name}沒有XXL）`',
        '`(${name}: XXL por encima de ${XL} m)` : `(${name} no tiene XXL)`',
        '`(${name}: XXL acima de ${XL} m)` : `(${name} não tem XXL)`',
        '`(${name} : XXL au-dessus de ${XL} m)` : `(${name} n’a pas de XXL)`',
        '`(${name}: XXL ab über ${XL} m)` : `(${name} hat kein XXL)`'),
    '${no(r)} ${name} · 키 만점 <b>${XX}m</b> · 몸무게 만점 <b>${wMax.toFixed(2)}kg</b>': (
        '${no(r)} ${name} · 身高滿分 <b>${XX}m</b> · 體重滿分 <b>${wMax.toFixed(2)}kg</b>',
        '${no(r)} ${name} · altura máxima <b>${XX} m</b> · peso máximo <b>${wMax.toFixed(2)} kg</b>',
        '${no(r)} ${name} · altura máxima <b>${XX} m</b> · peso máximo <b>${wMax.toFixed(2)} kg</b>',
        '${no(r)} ${name} · taille max. <b>${XX} m</b> · poids max. <b>${wMax.toFixed(2)} kg</b>',
        '${no(r)} ${name} · max. Größe <b>${XX} m</b> · max. Gewicht <b>${wMax.toFixed(2)} kg</b>'),
    '`${Math.round(T(p)).toLocaleString()}<small>점</small>`': _each(lambda i: '`${Math.round(T(p)).toLocaleString()}<small>' + _PT[i] + '</small>`'),
    '`화면 반올림 때문에 ${a.toLocaleString()}~${b.toLocaleString()}점 사이`': (
        '`因畫面四捨五入，介於${a.toLocaleString()}～${b.toLocaleString()}分之間`',
        '`Entre ${a.toLocaleString()} y ${b.toLocaleString()} pts por el redondeo en pantalla`',
        '`Entre ${a.toLocaleString()} e ${b.toLocaleString()} pts por causa do arredondamento na tela`',
        '`Entre ${a.toLocaleString()} et ${b.toLocaleString()} pts à cause de l’arrondi à l’écran`',
        '`Wegen der Rundung auf dem Bildschirm zwischen ${a.toLocaleString()} und ${b.toLocaleString()} Pkt.`'),
    '[["키", 800 - p.h], ["몸무게", 150 - p.w], ["개체값", 50 - p.i]]': _each(lambda i: f'[["{_H[i]}", 800 - p.h], ["{_W[i]}", 150 - p.w], ["{_IV[i]}", 50 - p.i]]'),
    'lost.push(["XXL 보너스", 178])': _each(lambda i: f'lost.push(["{_XB[i]}", 178])'),
    '"거의 만점이에요. 이 포켓몬으로는 더 올릴 데가 없어요."': (
        '"幾乎滿分了。這隻寶可夢已經沒有可以再提升的地方。"', '"Casi la puntuación máxima. Con este Pokémon ya no queda nada por ganar."',
        '"Quase a pontuação máxima. Com este Pokémon não há mais o que ganhar."', '"Presque le score maximal. Il n’y a plus rien à gagner avec ce Pokémon."',
        '"Fast die volle Punktzahl. Mit diesem Pokémon ist nichts mehr herauszuholen."'),
    '`가장 많이 흘린 건 ${k}: ${v.toFixed(0)}점. ${k === "키" ? "같은 종에서 더 큰 걸 찾는 게 제일 빨라요." : k === "XXL 보너스" ? "XXL 한 마리가 이 차이를 한 번에 뒤집어요." : k === "몸무게" ? "키가 같다면 더 무거운 쪽이 이겨요." : "개체값은 최대 50점이라 키·몸무게가 먼저예요."}`': (
        '`失分最多的是${k}：${v.toFixed(0)}分。${k === "' + _H[0] + '" ? "找同種類中更大的個體是最快的方法。" : k === "' + _XB[0] + '" ? "只要有一隻XXL就能一口氣補回這個差距。" : k === "' + _W[0] + '" ? "身高相同時，較重的一方獲勝。" : "個體值最多只有50分，所以先看身高和體重。"}`',
        '`Donde más puntos se pierden: ${k}, ${v.toFixed(0)} pts. ${k === "' + _H[1] + '" ? "Lo más rápido es buscar uno más grande de la misma especie." : k === "' + _XB[1] + '" ? "Un solo Pokémon XXL recupera esta diferencia de golpe." : k === "' + _W[1] + '" ? "A igual altura, gana el más pesado." : "Los IV valen 50 puntos como máximo, así que la altura y el peso van primero."}`',
        '`Onde mais se perdem pontos: ${k}, ${v.toFixed(0)} pts. ${k === "' + _H[2] + '" ? "O caminho mais rápido é achar um maior da mesma espécie." : k === "' + _XB[2] + '" ? "Um único Pokémon XXL vira essa diferença de uma vez." : k === "' + _W[2] + '" ? "Com a mesma altura, o mais pesado vence." : "Os IVs valem no máximo 50 pontos, então altura e peso vêm primeiro."}`',
        '`Le plus de points perdus : ${k}, ${v.toFixed(0)} pts. ${k === "' + _H[3] + '" ? "Le plus rapide est de trouver un spécimen plus grand de la même espèce." : k === "' + _XB[3] + '" ? "Un seul Pokémon XXL comble cet écart d’un coup." : k === "' + _W[3] + '" ? "À taille égale, le plus lourd l’emporte." : "Les IV valent 50 points au maximum : la taille et le poids passent d’abord."}`',
        '`Die meisten Punkte fehlen bei ${k}: ${v.toFixed(0)} Pkt. ${k === "' + _H[4] + '" ? "Am schnellsten hilft ein größeres Exemplar derselben Art." : k === "' + _XB[4] + '" ? "Ein einziges XXL-Pokémon holt diesen Rückstand auf einen Schlag auf." : k === "' + _W[4] + '" ? "Bei gleicher Größe gewinnt das schwerere." : "Die IV bringen höchstens 50 Punkte, Größe und Gewicht gehen also vor."}`'),
    # 화면 반응(fx) — 결과 링크·개체값 범위 안내·최근 고른 포켓몬
    '이 결과 링크 복사': ('複製此結果的連結', 'Copiar enlace del resultado', 'Copiar link do resultado', 'Copier le lien du résultat', 'Ergebnis-Link kopieren'),
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="個體值為0～15"', 'data-fx-msg="Los IV van de 0 a 15"', 'data-fx-msg="Os IVs vão de 0 a 15"',
                                    'data-fx-msg="Les IV vont de 0 à 15"', 'data-fx-msg="IV gehen von 0 bis 15"'),
    '<span class="rlab">최근</span>': ('<span class="rlab">最近</span>', '<span class="rlab">Recientes</span>', '<span class="rlab">Recentes</span>', '<span class="rlab">Récents</span>', '<span class="rlab">Zuletzt</span>'),
    # 뭘 키울까로 넘기기 · 자주 묻는 질문
    '이 포켓몬 뭘 키울까에서 보기': ('在「該培養哪隻？」查看這隻寶可夢', 'Ver este Pokémon en «¿A cuál dar más poder?»', 'Ver este Pokémon em “Qual fortalecer?”',
                           'Voir ce Pokémon dans « Lequel recharger ? »', 'Dieses Pokémon in „Welches lohnt sich?“ ansehen'),
    '쇼케이스 점수는 어떻게 계산하나요?': ('選秀會分數是怎麼計算的？', '¿Cómo se calcula la puntuación de una Exhibición?', 'Como é calculada a pontuação de uma Vitrine?',
                              'Comment le score d’un Concours est-il calculé ?', 'Wie wird die Showcase-Punktzahl berechnet?'),
    '만점은 1,178점입니다. 키 800점 + 몸무게 150점 + 개체값 50점에, 크기가 XXL이면 178점이 따로 더해져요. 키는 그 포켓몬이 가질 수 있는 가장 큰 키에 얼마나 가까운지, 몸무게는 최대 몸무게에 얼마나 가까운지로 정해지고, 개체값은 세 값의 합 ÷ 45 × 50입니다.': (
        '滿分是1,178分。身高800分 + 體重150分 + 個體值50分，大小為XXL時再另外加178分。身高看有多接近該寶可夢所能達到的最大身高，體重看有多接近最大體重，個體值則是三項數值的總和 ÷ 45 × 50。',
        'El máximo es 1178 puntos: 800 de altura + 150 de peso + 50 de IV, más 178 aparte cuando el tamaño es XXL. La altura puntúa según lo cerca que esté de la altura máxima que puede tener ese Pokémon, el peso según lo cerca que esté de su peso máximo, y los IV son la suma de los tres valores ÷ 45 × 50.',
        'O máximo é 1.178 pontos: 800 de altura + 150 de peso + 50 de IVs, mais 178 à parte quando o tamanho é XXL. A altura pontua pelo quanto se aproxima da altura máxima que esse Pokémon pode ter, o peso pelo quanto se aproxima do peso máximo, e os IVs são a soma dos três valores ÷ 45 × 50.',
        'Le maximum est de 1 178 points : 800 pour la taille + 150 pour le poids + 50 pour les IV, plus 178 à part quand la taille est XXL. La taille est notée selon sa proximité avec la taille maximale que ce Pokémon peut atteindre, le poids selon sa proximité avec son poids maximal, et les IV valent la somme des trois valeurs ÷ 45 × 50.',
        'Das Maximum sind 1.178 Punkte: 800 für die Größe + 150 für das Gewicht + 50 für die IV, dazu extra 178, wenn die Größe XXL ist. Die Größe zählt danach, wie nah sie an der maximalen Größe liegt, die dieses Pokémon haben kann, das Gewicht danach, wie nah es am maximalen Gewicht liegt, und die IV sind die Summe der drei Werte ÷ 45 × 50.'),
    '이 계산기에는 무엇을 넣으면 되나요?': ('這個計算機要輸入什麼？', '¿Qué hay que introducir en esta calculadora?', 'O que eu coloco nesta calculadora?',
                              'Que faut-il saisir dans ce calculateur ?', 'Was muss ich in diesen Rechner eingeben?'),
    '포켓몬을 고르고 키·몸무게·개체값을 넣으면 점수를 계산합니다. 키·몸무게는 포켓몬 정보 화면, 개체값은 평가 화면의 값을 그대로 넣으세요. 크기에 XXL이라고 뜨면 XXL 칸을 체크합니다.': (
        '選擇寶可夢並輸入身高、體重、個體值，就能算出分數。身高、體重請照寶可夢資訊畫面，個體值請照調查畫面顯示的數值輸入。大小顯示為XXL時，請勾選XXL。',
        'Elige un Pokémon e introduce su altura, peso e IV para calcular la puntuación. Introduce la altura y el peso tal como aparecen en la pantalla del Pokémon, y los IV tal como aparecen al valorarlo. Si su tamaño indica XXL, marca la casilla XXL.',
        'Escolha um Pokémon e digite altura, peso e IVs para calcular a pontuação. Digite a altura e o peso como aparecem na tela do Pokémon, e os IVs como aparecem na avaliação. Se o tamanho mostrar XXL, marque a caixa XXL.',
        'Choisis un Pokémon et saisis sa taille, son poids et ses IV pour calculer le score. Saisis la taille et le poids tels qu’ils apparaissent sur l’écran du Pokémon, et les IV tels qu’ils apparaissent dans l’évaluation. Si sa taille affiche XXL, coche la case XXL.',
        'Wähle ein Pokémon und gib Größe, Gewicht und IV ein, um die Punktzahl zu berechnen. Gib Größe und Gewicht genau so ein, wie sie im Pokémon-Bildschirm stehen, und die IV so, wie sie die Bewertung zeigt. Wird als Größe XXL angezeigt, setz den Haken bei XXL.'),
    '개체값 100%면 쇼케이스에서 유리한가요?': ('個體值100%在選秀會比較有利嗎？', '¿Un Pokémon con IV 100 % tiene ventaja en una Exhibición?', 'Um Pokémon com IVs 100% leva vantagem em uma Vitrine?',
                                 'Un Pokémon aux IV 100 % est-il avantagé en Concours ?', 'Ist ein Pokémon mit 100 % IV im Showcase im Vorteil?'),
    '개체값은 100%여도 50점이라 비중이 작아요. 키가 800점으로 점수의 거의 전부라 쇼케이스는 사실상 키 싸움입니다. XXL이 아니면 아무리 커도 1,000점을 못 넘습니다.': (
        '個體值就算是100%也只有50分，所以比重很小。身高佔800分，幾乎是全部分數，所以選秀會實際上就是比身高。不是XXL的話，再怎麼大也無法超過1,000分。',
        'Incluso con IV 100 % solo se obtienen 50 puntos, así que pesa poco. La altura vale 800 puntos, casi toda la puntuación, así que una Exhibición es en realidad una competición de altura. Sin XXL, ningún Pokémon supera los 1000 puntos por grande que sea.',
        'Mesmo com IVs 100% são só 50 pontos, então pesa pouco. A altura vale 800 pontos, quase toda a pontuação, então uma Vitrine é, na prática, uma disputa de altura. Sem XXL, nenhum Pokémon passa de 1.000 pontos, por maior que seja.',
        'Même à 100 %, les IV ne rapportent que 50 points : cela compte peu. La taille vaut 800 points, presque tout le score : un Concours est en réalité une affaire de taille. Sans XXL, aucun Pokémon ne dépasse 1 000 points, aussi grand soit-il.',
        'Selbst 100 % IV bringen nur 50 Punkte, das fällt also kaum ins Gewicht. Die Größe zählt 800 Punkte und damit fast die gesamte Punktzahl – ein Showcase ist also praktisch ein Größenwettbewerb. Ohne XXL kommt kein Pokémon über 1.000 Punkte, egal wie groß es ist.'),
    '계산한 점수가 게임 점수와 몇 점 다른 이유는 무엇인가요?': ('為什麼算出來的分數和遊戲中的分數差了幾分？', '¿Por qué la puntuación calculada difiere en unos puntos de la del juego?',
                                          'Por que a pontuação calculada difere alguns pontos da do jogo?', 'Pourquoi le score calculé diffère-t-il de quelques points de celui du jeu ?',
                                          'Warum weicht die berechnete Punktzahl um ein paar Punkte vom Spiel ab?'),
    '화면의 키·몸무게는 소수 둘째 자리에서 반올림된 값이라, 점수는 몇 점 범위로만 맞힐 수 있어요. 그래서 결과에 점수 범위를 같이 보여 줍니다.': (
        '畫面上的身高、體重是四捨五入到小數第二位的數值，所以分數只能推算到幾分的範圍內。因此結果會一併顯示分數範圍。',
        'La altura y el peso que ves en pantalla están redondeados a dos decimales, así que la puntuación solo se puede acotar a un margen de unos pocos puntos. Por eso el resultado muestra también un intervalo de puntuación.',
        'A altura e o peso na tela são arredondados para duas casas decimais, então a pontuação só pode ser definida dentro de uma faixa de poucos pontos. Por isso o resultado também mostra uma faixa de pontuação.',
        'La taille et le poids affichés sont arrondis à deux décimales : le score ne peut donc être estimé qu’à quelques points près. C’est pourquoi le résultat affiche aussi une fourchette de score.',
        'Größe und Gewicht auf dem Bildschirm sind auf zwei Nachkommastellen gerundet, deshalb lässt sich die Punktzahl nur auf wenige Punkte genau bestimmen. Darum zeigt das Ergebnis auch einen Punktebereich an.'),
}
DESC = ('Pokémon GO PokéStop Showcase score calculator: enter height, weight and IVs to get the score, using the formula from the game data.',
        'ポケモンGOのポケストップおひろめスコア計算機。高さ・重さ・個体値を入れると、ゲームデータの計算式でスコアがわかります。',
        'Pokémon GO 寶可補給站選秀會分數計算機：輸入身高、體重、個體值，就能用遊戲資料中的公式算出分數。',
        'Calculadora de puntuación de Exhibiciones de Poképarada de Pokémon GO: introduce altura, peso e IV y obtén la puntuación con la fórmula de los datos del juego.',
        'Calculadora de pontuação de Vitrines de Poképarada do Pokémon GO: digite altura, peso e IVs e veja a pontuação com a fórmula dos dados do jogo.',
        'Calculateur de score des Concours PokéStop de Pokémon GO : saisis la taille, le poids et les IV pour obtenir le score avec la formule issue des données du jeu.',
        'Punkterechner für PokéStop-Showcases in Pokémon GO: Größe, Gewicht und IV eingeben und die Punktzahl mit der Formel aus den Spieldaten berechnen.')
