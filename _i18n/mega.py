# 메가 배틀리그 CP 계산기 /mega/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 내장 데이터(data.json)의 포켓몬·메가 폼·타입 이름은 extra에서 JSON째 바꾼다 — 게임 문구(_이름.py) 그대로
#   포켓몬 이름 = pokemon_name_XXXX, 메가·원시 폼 이름 = pokemon_name_XXXX_0001(메가)·0002(메가X)·0003(메가Y)·0004(원시)
#   게임 문구에 아직 없는 메가 폼(포켓몬 GO 미출시)은 영어 'Mega <영어 이름>' 그대로 둔다(일본어판도) → NO_GAME_TEXT에 모인다
#   리그 이름 = combat_great_league · combat_ultra_league · combat_master_league, 능력치 = general_attack · general_defense · general_hp
# 2026-11-28: 새 언어 5개 — MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)}. li 0·1(영어·일본어) 결과는 그대로
# 주소 ?mon= 은 번역판에서도 한국어·영어·일본어 이름을 받는다 — 한국어 이름은 \uXXXX로 적어 둔다(화면에는 안 나옴)
import json, re
from pathlib import Path
from ._이름 import by_key, pokemon, CODES

SRC_DIR = Path('C:/Users/user/OneDrive/바탕 화면/클로드/2_블로그/예전원고/메가리그CP')
FORM = {'TEMP_EVOLUTION_MEGA': (1, 'Mega', 'メガ', '{}', '{}'), 'TEMP_EVOLUTION_MEGA_X': (2, 'Mega X', 'メガＸ', '{} X', '{} X'),
        'TEMP_EVOLUTION_MEGA_Y': (3, 'Mega Y', 'メガＹ', '{} Y', '{} Y'), 'TEMP_EVOLUTION_PRIMAL': (4, 'Primal', 'ゲンシ', '{}', '{}')}
TYPE_KEYS = ['normal', 'fire', 'water', 'grass', 'electric', 'ice', 'fighting', 'poison', 'ground', 'flying', 'psychic', 'bug', 'rock',
             'ghost', 'dragon', 'dark', 'steel', 'fairy']
TYPES = {by_key(f'pokemon_type_{t}')[0]: by_key(f'pokemon_type_{t}')[1:] for t in TYPE_KEYS}
NO_GAME_TEXT = []   # 게임 문구에 없어 영어로 둔 메가 폼 이름
# 새 언어의 메가 종류 짧은 이름(목록 칸 아래 작은 글씨) — 게임 문구 메가·원시 이름의 앞말: 超級噴火龍Ｘ·原始固拉多 / Mega-Charizard X·Groudon Primigenio /
#   Mega Charizard X·Groudon Primitivo / Méga-Dracaufeu X·Primo-Groudon / Mega-Glurak X·Proto-Groudon
FORM_MORE = {1: ('超級', 'Mega', 'Mega', 'Méga', 'Mega'), 2: ('超級Ｘ', 'Mega X', 'Mega X', 'Méga X', 'Mega X'),
             3: ('超級Ｙ', 'Mega Y', 'Mega Y', 'Méga Y', 'Mega Y'), 4: ('原始', 'Primigenio', 'Primitivo', 'Primo', 'Proto')}

def _uesc(s):
    return ''.join(f'\\u{ord(c):04x}' for c in s)

def extra(src, li):
    raw = (SRC_DIR / 'data.json').read_text(encoding='utf-8')
    assert src.count(raw) == 1, 'mega: 내장 데이터를 못 찾음(만들기.py 다시 돌릴 것)'
    d = json.loads(raw)
    marks = {}
    if li >= 2:
        for m in d['mons']:
            ko = m['ko']
            loc = [pokemon(m['dex'], i) for i in range(7)]
            if not all(loc): raise SystemExit(f'mega: 이름 없음 {m["dex"]} {ko}')
            for f in m['megas']:
                no, _, _, pat_en, _ = FORM[f['id']]
                g = by_key(f'pokemon_name_{m["dex"]:04d}_{no:04d}')
                if g[1 + li]:
                    full = ' '.join(g[1 + li].split())
                else:
                    # 게임 문구에 없는 메가(포켓몬 GO 미출시)는 영어 그대로
                    full = pat_en.format(('Primal ' if no == 4 else 'Mega ') + loc[0])
                    if (full, ko) not in NO_GAME_TEXT: NO_GAME_TEXT.append((full, ko))
                f['ko'] = FORM_MORE[no][li - 2]
                f['full'] = full
                f['types'] = [TYPES[t][li] for t in f['types']]
            m['types'] = [TYPES[t][li] for t in m['types']]
            mark = f'@@KO{m["dex"]}@@'
            marks[mark] = _uesc(ko)
            m['ko'] = loc[li]
            m['en'] = loc[0]
            # 주소 ?mon= 은 한국어와 나머지 여섯 언어 이름도 받는다
            m['alt'] = [mark] + [n for n in dict.fromkeys(loc[1:]) if n not in (loc[li], loc[0])]
        out = json.dumps(d, ensure_ascii=False, indent=0, separators=(',', ':'))
        for k, v in marks.items():
            out = out.replace(k, v)
        return src.replace(raw, out)
    for m in d['mons']:
        ko, en = m['ko'], m['en']
        loc = [pokemon(m['dex'], 0), pokemon(m['dex'], 1)]
        if not all(loc): raise SystemExit(f'mega: 이름 없음 {m["dex"]} {ko}')
        for f in m['megas']:
            no, s_en, s_ja, pat_en, _ = FORM[f['id']]
            g = by_key(f'pokemon_name_{m["dex"]:04d}_{no:04d}')
            if g[1 + li]:
                full = ' '.join(g[1 + li].split())
            else:
                full = pat_en.format(('Primal ' if no == 4 else 'Mega ') + loc[0])
                if (full, ko) not in NO_GAME_TEXT: NO_GAME_TEXT.append((full, ko))
            f['ko'] = (s_en, s_ja)[li]
            f['full'] = full
            f['types'] = [TYPES[t][li] for t in f['types']]
        m['types'] = [TYPES[t][li] for t in m['types']]
        mark = f'@@KO{m["dex"]}@@'
        marks[mark] = _uesc(ko)
        m['ko'] = loc[li]
        m['en'] = loc[0]
        m['alt'] = [mark, loc[1]] if li == 0 else [mark]
    out = json.dumps(d, ensure_ascii=False, indent=0, separators=(',', ':'))
    for k, v in marks.items():
        out = out.replace(k, v)
    return src.replace(raw, out)

def post(src, li):
    # 메가 폼 이름은 데이터의 full(게임 문구)로
    a = '<b>${f.ko}${m.ko}</b>'
    assert src.count(a) == 1
    src = src.replace(a, '<b>${f.full}</b>')
    if li == 1:
        # 히라가나로 쳐도 가타카나 이름이 걸리게
        a = "const q = $('q').value.trim();"
        assert src.count(a) == 1
        src = src.replace(a, "const q = $('q').value.trim().replace(/[\\u3041-\\u3096]/g, c => String.fromCharCode(c.charCodeAt(0) + 0x60));")
    if li >= 2:
        def swap(a, b):
            nonlocal src
            assert src.count(a) == 1, f'mega: 원본이 바뀜 — {a[:60]}'
            src = src.replace(a, b)
        # 이름 찾기: 대소문자·악센트를 가리지 않는다(sepiatroce → Sepiatroce, elekable → Élekable)
        swap("const hits = D.mons.filter(m => !q || m.ko.includes(q) || m.en.toLowerCase().includes(q.toLowerCase()) || String(m.dex) === q);",
             "const fold = t => t.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase(), fq = fold(q);\n"
             "  const hits = D.mons.filter(m => !q || fold(m.ko).includes(fq) || fold(m.en).includes(fq) || String(m.dex) === q);")
        # CP 약자는 게임 문구(pokemon_info_cp): 스페인어·포르투갈어·프랑스어 PC, 독일어 WP
        cp = by_key('pokemon_info_cp')[1 + li]
        if cp != 'CP':
            swap('<b>CP ${fmt(megaCp)}</b>', '<b>${fmt(megaCp)} ' + cp + '</b>')
        if li >= 3:
            # 숫자 표기(표시만, 계산은 그대로): 반 레벨·백분율의 소수점을 쉼표로
            swap("const fl = L => Number.isInteger(L) ? String(L) : L.toFixed(1);", "const fl = L => Number.isInteger(L) ? String(L) : L.toFixed(1).replace('.', ',');")
            swap("(${r.pct.toFixed(1)}%)", "(${r.pct.toFixed(1).replace('.', ',')}" + ('' if li == 4 else '\u00a0') + "%)")
    return src

_mal = (pokemon(687, 0), pokemon(687, 1))
_bee = (pokemon(15, 0), pokemon(15, 1))
_ttar = by_key('pokemon_name_0248_0001')[1:]
_m2y = tuple(' '.join(x.split()) for x in by_key('pokemon_name_0150_0003')[1:])
_GL, _UL, _ML = (by_key(f'combat_{k}_league')[1:] for k in ('great', 'ultra', 'master'))
_ATK, _DEF, _HP = by_key('general_attack')[1:], by_key('general_defense')[1:], by_key('general_hp')[1:]
_ty = lambda k: by_key(f'pokemon_type_{k}')[1:]
_cup = by_key('halloween_cup_title')[1:]
_ML_LVL = by_key('mega_level_tutorial_page5_title')[1:]

TABLE = {
    '<title>이로치수집가 메가 배틀리그 CP</title>': ('<title>Mega GO Battle League CP Calculator · Shiny Collector Tools</title>', '<title>メガシンカ GOバトルリーグCP計算機 · 色違いコレクター</title>'),
    '<a class="home" href="https://shinypokemongo.github.io/">포켓몬고 <b>이로치 수집가</b> 도구함</a>': (
        '<a class="home" href="/en/">Pokémon GO <b>Shiny Collector</b> Tools</a>', '<a class="home" href="/ja/">ポケモンGO <b>色違いコレクター</b> ツール</a>'),
    '<span class="here">메가 배틀리그 CP</span>': ('<span class="here">Mega battle CP</span>', '<span class="here">メガのバトルCP</span>'),
    '<h1>메가 배틀리그 CP 계산기</h1>': ('<h1>Mega GO Battle League CP Calculator</h1>', '<h1>メガシンカ GOバトルリーグCP計算機</h1>'),
    'data-fx-step="포켓몬"': ('data-fx-step="Pokémon"', 'data-fx-step="ポケモン"'),
    'data-fx-step="개체값"': ('data-fx-step="IVs"', 'data-fx-step="個体値"'),
    'data-fx-step="지금 CP"': ('data-fx-step="Current CP"', 'data-fx-step="今のCP"'),
    '<i>1</i> 포켓몬 <': ('<i>1</i> Pokémon <', '<i>1</i> ポケモン <'),
    '>예시로 채워 보기<': ('>Fill in an example<', '>例を入れてみる<'),
    'placeholder="이름으로 찾기 (예: 칼라마네로)"': (f'placeholder="Search by name (e.g. {_mal[0]})"', f'placeholder="名前で探す（例：{_mal[1]}）"'),
    'aria-label="포켓몬 이름 검색"': ('aria-label="Search Pokémon by name"', 'aria-label="ポケモンの名前で検索"'),
    'aria-label="메가진화할 수 있는 포켓몬"': ('aria-label="Pokémon that can Mega Evolve"', 'aria-label="メガシンカできるポケモン"'),
    '<i>2</i> 개체값 <span class="hint">공격 / 방어 / 체력, 0~15</span>': (
        f'<i>2</i> IVs <span class="hint">{_ATK[0]} / {_DEF[0]} / {_HP[0]}, 0–15</span>', f'<i>2</i> 個体値 <span class="hint">{_ATK[1]} / {_DEF[1]} / {_HP[1]}、0〜15</span>'),
    '<span>공격</span>': (f'<span>{_ATK[0]}</span>', f'<span>{_ATK[1]}</span>'),
    '<span>방어</span>': (f'<span>{_DEF[0]}</span>', f'<span>{_DEF[1]}</span>'),
    '<span>체력</span>': (f'<span>{_HP[0]}</span>', f'<span>{_HP[1]}</span>'),
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="IVs go from 0 to 15"', 'data-fx-msg="個体値は0〜15です"'),
    '<i>3</i> 지금 CP <span class="hint">또는 레벨</span>': ('<i>3</i> Current CP <span class="hint">or level</span>', '<i>3</i> 今のCP <span class="hint">またはレベル</span>'),
    'aria-label="입력 방식"': ('aria-label="Input type"', 'aria-label="入力のしかた"'),
    '>일반 모습 CP</button>': ('>Regular form CP</button>', '>通常の姿のCP</button>'),
    '>메가진화한 모습 CP</button>': ('>Mega-Evolved CP</button>', '>メガシンカした姿のCP</button>'),
    '>레벨로</button>': ('>By level</button>', '>レベルで</button>'),
    'placeholder="예: 1496"': ('placeholder="e.g. 1496"', 'placeholder="例：1496"'),
    'aria-label="지금 CP"': ('aria-label="Current CP"', 'aria-label="今のCP"'),
    'aria-label="레벨"': ('aria-label="Level"', 'aria-label="レベル"'),
    '>이 포켓몬 뭘 키울까에서 보기<': ('>Open this Pokémon in Which to Power Up?<', '>このポケモンを「どれを育てる？」で見る<'),
    '>이 결과 링크 복사<': ('>Copy link to this result<', '>この結果のリンクをコピー<'),
    # 설명
    '<h2>메가진화하면 배틀리그 CP가 얼마가 될까</h2>': ('<h2>What CP does a Mega-Evolved Pokémon get in GO Battle League?</h2>', '<h2>メガシンカするとGOバトルリーグのCPはいくつになる？</h2>'),
    '메가 포켓몬은 리그 상한에 맞게 레벨이 저절로 내려가요. 개체값·지금 CP를 넣으면 슈퍼·하이퍼·마스터리그에서 보일 CP를 계산해요.': (
        f'A Mega-Evolved Pokémon has its level lowered automatically to fit the league CP limit. Enter its IVs and current CP to see the CP it will show in the {_GL[0]}, {_UL[0]} and {_ML[0]}.',
        f'メガシンカしたポケモンは、リーグのCP上限に合わせてレベルが自動で下がります。個体値と今のCPを入れると、{_GL[1]}・{_UL[1]}・{_ML[1]}で表示されるCPを計算します。'),
    '<h2>어떻게 계산하나요</h2>': ('<h2>How it is calculated</h2>', '<h2>計算のしかた</h2>'),
    '<li>메가진화한 포켓몬은 <b>메가 종족값</b>으로 CP를 다시 계산해요. 그래서 메가진화하면 CP가 크게 올라요.</li>': (
        '<li>A Mega-Evolved Pokémon has its CP recalculated from its <b>Mega base stats</b>, which is why CP jumps when it Mega Evolves.</li>',
        '<li>メガシンカしたポケモンは<b>メガの種族値</b>でCPを計算し直します。そのためメガシンカするとCPが大きく上がります。</li>'),
    '<li>배틀리그에 넣을 때 CP가 리그 상한(슈퍼 1,500 · 하이퍼 2,500)을 넘으면, <b>상한 아래로 내려올 때까지 레벨을 반 레벨씩 낮춰요</b>. 개체값은 그대로예요. 마스터리그는 상한이 없어 조정하지 않아요.</li>': (
        f'<li>When it enters a league and its CP is over the limit ({_GL[0]} 1,500 · {_UL[0]} 2,500), <b>its level is lowered half a level at a time until the CP is at or under the limit</b>. IVs stay the same. The {_ML[0]} has no limit, so nothing is adjusted.</li>',
        f'<li>リーグに出すときにCPが上限（{_GL[1]} 1,500 · {_UL[1]} 2,500）を超えていると、<b>上限以下になるまでレベルを0.5ずつ下げます</b>。個体値はそのままです。{_ML[1]}は上限がないので調整しません。</li>'),
    '<li>반 레벨 단위라 딱 상한에 맞지 않고 조금 아래에 멈춰요. 그래서 일반 모습일 때 1,496이던 칼라마네로 1/15/14가 메가로는 <b>1,469</b>(레벨 24 → 17.5)가 돼요. 슈퍼리그용으로 맞춰 둔 개체라도 메가진화하면 CP를 다시 봐야 해요.</li>': (
        f'<li>Because it moves in half levels, it does not land exactly on the limit but stops a little below. A 1/15/14 {_mal[0]} that is 1,496 CP in its regular form becomes <b>1,469</b> as a Mega (level 24 → 17.5). Even a Pokémon tuned for the {_GL[0]} needs its CP checked again once it Mega Evolves.</li>',
        f'<li>0.5レベル刻みなので、上限ぴったりにはならず少し下で止まります。通常の姿で1,496だった{_mal[1]} 1/15/14は、メガでは<b>1,469</b>（レベル24 → 17.5）になります。{_GL[1]}用に合わせた個体でも、メガシンカしたらCPを見直す必要があります。</li>'),
    '<li>실기기로 맞춰 본 사례 4건: 칼라마네로 1/15/14 → 슈퍼리그 1,469 · 독침붕 15/15/15 → 1,498 · 메가 마기라스 14/12/12 → 1,426(레벨 9.5) · 메가뮤츠Y 100% → 하이퍼리그 2,479(레벨 13.5). 모두 계산과 같았어요(2026-11-02 · 11-05).</li>': (
        f'<li>4 cases checked on a real device: {_mal[0]} 1/15/14 → {_GL[0]} 1,469 · {_bee[0]} 15/15/15 → 1,498 · {_ttar[0]} 14/12/12 → 1,426 (level 9.5) · {_m2y[0]} 100% → {_UL[0]} 2,479 (level 13.5). All matched the calculation (2026-11-02 · 11-05).</li>',
        f'<li>実機で確かめた例4件：{_mal[1]} 1/15/14 → {_GL[1]} 1,469 · {_bee[1]} 15/15/15 → 1,498 · {_ttar[1]} 14/12/12 → 1,426（レベル9.5）· {_m2y[1]} 100% → {_UL[1]} 2,479（レベル13.5）。すべて計算と同じでした（2026-11-02 · 11-05）。</li>'),
    '<li>이 방식은 공식 설명이 아니라 게임 문구(메가레벨 안내)와 실기기 확인을 바탕으로 한 거예요. 다른 결과가 나오면 아래 메일로 알려 주세요.</li>': (
        f'<li>This method is not an official explanation; it is based on in-game text (the {_ML_LVL[0]} guide) and checks on a real device. If you get a different result, please write to the email below.</li>',
        f'<li>この方法は公式の説明ではなく、ゲーム内の文（{_ML_LVL[1]}の案内）と実機での確認にもとづくものです。違う結果が出たら、下のメールでお知らせください。</li>'),
    '<li>개체값 순위는 같은 메가 모습의 개체값 4,096가지를 <b>리그 상한 안에서 가장 높은 레벨</b>로 맞췄을 때의 공격×방어×체력 곱으로 매겼어요(같은 점수는 공동 순위). 메가는 종족값이 달라서 <b>일반 모습의 1위 개체값과 다를 수 있어요</b>.</li>': (
        f'<li>IV rank compares all 4,096 IV combinations of the same Mega form, each set to the <b>highest level that fits the league limit</b>, by {_ATK[0]} × {_DEF[0]} × {_HP[0]} (equal scores share a rank). A Mega has different base stats, so <b>its rank 1 IVs can differ from the regular form’s</b>.</li>',
        f'<li>個体値の順位は、同じメガの姿の個体値4,096通りを<b>リーグ上限内でいちばん高いレベル</b>に合わせたときの{_ATK[1]}×{_DEF[1]}×{_HP[1]}の積で付けています（同じ点数は同率）。メガは種族値が違うので、<b>通常の姿の1位の個体値とは違うことがあります</b>。</li>'),
    '<li>목록은 게임 데이터에 메가·원시 종족값이 들어 있는 포켓몬 전부예요. 포켓몬 GO에 아직 안 나온 메가도 들어 있어요.</li>': (
        '<li>The list has every Pokémon whose Mega or Primal base stats are in the game data, including Mega forms not yet released in Pokémon GO.</li>',
        '<li>リストは、ゲームデータにメガ・ゲンシの種族値が入っているポケモンすべてです。ポケモンGOにまだ登場していないメガも入っています。</li>'),
    '<li>리그마다 타입 제한(예: 메가 핼러윈컵은 벌레·독·악·페어리·고스트만)은 따로 확인해야 해요. 여기서는 CP만 계산해요.</li>': (
        f'<li>Type restrictions of each league (for example, the Mega {_cup[0]} allows only {_ty("bug")[0]}, {_ty("poison")[0]}, {_ty("dark")[0]}, {_ty("fairy")[0]} and {_ty("ghost")[0]}) need to be checked separately. This tool only calculates CP.</li>',
        f'<li>リーグごとのタイプ制限（例：メガ{_cup[1]}は{_ty("bug")[1]}・{_ty("poison")[1]}・{_ty("dark")[1]}・{_ty("fairy")[1]}・{_ty("ghost")[1]}のみ）は別に確認してください。ここではCPだけを計算します。</li>'),
    # 자주 묻는 질문
    '<h2>자주 묻는 질문</h2>': ('<h2>Frequently asked questions</h2>', '<h2>よくある質問</h2>'),
    '<summary>메가진화한 포켓몬은 배틀리그에서 CP가 어떻게 정해지나요?</summary>': (
        '<summary>How is the CP of a Mega-Evolved Pokémon decided in GO Battle League?</summary>', '<summary>メガシンカしたポケモンのGOバトルリーグでのCPはどう決まりますか？</summary>'),
    '<div>메가 종족값으로 CP를 다시 계산해요. 그 CP가 리그 상한(슈퍼 1,500 · 하이퍼 2,500)을 넘으면 상한 아래로 내려올 때까지 레벨을 반 레벨씩 낮추고, 개체값은 그대로예요. 마스터리그는 상한이 없어 조정하지 않아요. 공식 설명이 아니라 게임 문구(메가레벨 안내)와 실기기 확인을 바탕으로 한 방식이에요.</div>': (
        f'<div>CP is recalculated from the Mega base stats. If that CP is over the league limit ({_GL[0]} 1,500 · {_UL[0]} 2,500), the level is lowered half a level at a time until the CP is at or under the limit, and IVs stay the same. The {_ML[0]} has no limit, so nothing is adjusted. This is not an official explanation; it is based on in-game text (the {_ML_LVL[0]} guide) and checks on a real device.</div>',
        f'<div>メガの種族値でCPを計算し直します。そのCPがリーグ上限（{_GL[1]} 1,500 · {_UL[1]} 2,500）を超えると、上限以下になるまでレベルを0.5ずつ下げ、個体値はそのままです。{_ML[1]}は上限がないので調整しません。公式の説明ではなく、ゲーム内の文（{_ML_LVL[1]}の案内）と実機での確認にもとづく方法です。</div>'),
    '<summary>이 계산기에는 무엇을 넣으면 되나요?</summary>': ('<summary>What do I enter in this calculator?</summary>', '<summary>この計算機には何を入れればいいですか？</summary>'),
    '<div>메가진화할 수 있는 포켓몬을 고르고, 개체값(공격 / 방어 / 체력, 0~15)과 지금 CP를 넣으면 돼요. CP는 일반 모습 CP나 메가진화한 모습 CP 중 하나를 넣고, 레벨을 알면 레벨로 넣어도 돼요. 슈퍼·하이퍼·마스터리그에서 보일 CP와 레벨이 나와요.</div>': (
        f'<div>Pick a Pokémon that can Mega Evolve, then enter its IVs ({_ATK[0]} / {_DEF[0]} / {_HP[0]}, 0–15) and its current CP. For CP, enter either the regular form CP or the Mega-Evolved CP; if you know the level, you can enter the level instead. You get the CP and level it will show in the {_GL[0]}, {_UL[0]} and {_ML[0]}.</div>',
        f'<div>メガシンカできるポケモンを選び、個体値（{_ATK[1]} / {_DEF[1]} / {_HP[1]}、0〜15）と今のCPを入れてください。CPは通常の姿のCPかメガシンカした姿のCPのどちらかを入れ、レベルがわかるならレベルで入れてもかまいません。{_GL[1]}・{_UL[1]}・{_ML[1]}で表示されるCPとレベルが出ます。</div>'),
    '<summary>슈퍼리그에 맞춰 둔 포켓몬을 메가진화하면 CP가 1,500에 딱 맞나요?</summary>': (
        f'<summary>If I Mega Evolve a Pokémon tuned for the {_GL[0]}, will its CP be exactly 1,500?</summary>', f'<summary>{_GL[1]}用に合わせたポケモンをメガシンカすると、CPは1,500ぴったりになりますか？</summary>'),
    '<div>딱 맞지 않을 수 있어요. 레벨이 반 레벨 단위로 내려가서 상한 조금 아래에 멈춰요. 일반 모습일 때 1,496이던 칼라마네로 1/15/14는 메가로는 1,469(레벨 24 → 17.5)가 돼요. 슈퍼리그용으로 맞춰 둔 개체라도 메가진화하면 CP를 다시 봐야 해요.</div>': (
        f'<div>Not necessarily. The level drops in half-level steps, so it stops a little below the limit. A 1/15/14 {_mal[0]} that is 1,496 CP in its regular form becomes 1,469 as a Mega (level 24 → 17.5). Even a Pokémon tuned for the {_GL[0]} needs its CP checked again once it Mega Evolves.</div>',
        f'<div>ぴったりにならないことがあります。レベルが0.5刻みで下がるので、上限の少し下で止まります。通常の姿で1,496だった{_mal[1]} 1/15/14は、メガでは1,469（レベル24 → 17.5）になります。{_GL[1]}用に合わせた個体でも、メガシンカしたらCPを見直す必要があります。</div>'),
    '<summary>메가 모습의 개체값 1위는 일반 모습의 1위와 같은가요?</summary>': (
        '<summary>Are the rank 1 IVs of a Mega form the same as the regular form’s?</summary>', '<summary>メガの姿の個体値1位は、通常の姿の1位と同じですか？</summary>'),
    '<div>다를 수 있어요. 순위는 같은 메가 모습의 개체값 4,096가지를 리그 상한 안에서 가장 높은 레벨로 맞췄을 때의 공격×방어×체력 곱으로 매겨요. 메가는 종족값이 달라서 일반 모습의 1위 개체값과 다를 수 있어요.</div>': (
        f'<div>They can differ. The rank compares all 4,096 IV combinations of the same Mega form, each set to the highest level that fits the league limit, by {_ATK[0]} × {_DEF[0]} × {_HP[0]}. A Mega has different base stats, so its rank 1 IVs can differ from the regular form’s.</div>',
        f'<div>違うことがあります。順位は、同じメガの姿の個体値4,096通りをリーグ上限内でいちばん高いレベルに合わせたときの{_ATK[1]}×{_DEF[1]}×{_HP[1]}の積で付けます。メガは種族値が違うので、通常の姿の1位の個体値とは違うことがあります。</div>'),
    # 발밑
    '>유튜브 이로치 수집가</a>': ('>YouTube: Shiny Collector (Korean)</a>', '>YouTube 色違いコレクター（韓国語）</a>'),
    '>네이버 블로그</a>': ('>Naver Blog (Korean)</a>', '>NAVERブログ（韓国語）</a>'),
    '<a href="https://shinypokemongo.github.io/pick/">뭘 키울까 (개체값 비교)</a>': (
        '<a href="https://shinypokemongo.github.io/en/pick/">Which to Power Up? (IV compare)</a>', '<a href="https://shinypokemongo.github.io/ja/pick/">どれを育てる？（個体値比較）</a>'),
    '<a href="https://shinypokemongo.github.io/">도구함</a>': ('<a href="https://shinypokemongo.github.io/en/">Tools</a>', '<a href="https://shinypokemongo.github.io/ja/">ツール</a>'),
    '문의 · 질문 · 요청 사항은 <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>으로 연락 주세요.': (
        'Questions and requests: <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>', 'お問い合わせ・質問・リクエストは <a href="mailto:back6845@gmail.com">back6845@gmail.com</a> まで。'),
    '닌텐도·나이언틱과 무관한 팬 도구입니다. 종족값·CP 배율은 게임 데이터(2026-11-02) 기준.': (
        'A fan-made tool, not affiliated with Nintendo or Niantic. Base stats and CP multipliers are from the game data (2026-11-02).',
        '任天堂・Nianticとは関係のないファン製ツールです。種族値・CP補正値はゲームデータ（2026-11-02）にもとづきます。'),
    # 스크립트 안 문구
    "`고른 포켓몬: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — 결과는 아래 표에 나와요`": (
        "`Picked: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — results are in the table below`",
        "`選んだポケモン：<b>${S.mon.ko}</b>（${S.mon.megas.map(x => x.ko).join(' · ')}）— 結果は下の表に出ます`"),
    '<div class="none">메가진화할 수 있는 포켓몬 중에 없어요. 진화 전 이름이면 최종 진화형 이름으로 찾아 보세요.</div>': (
        '<div class="none">No match among Pokémon that can Mega Evolve. If that is a pre-evolution, search for the final evolution instead.</div>',
        '<div class="none">メガシンカできるポケモンの中にありません。進化前の名前なら、最終進化形の名前で探してください。</div>'),
    "'예: 2015 (메가진화한 상태의 CP)' : '예: 1496'": ("'e.g. 2015 (CP while Mega-Evolved)' : 'e.g. 1496'", "'例：2015（メガシンカした状態のCP）' : '例：1496'"),
    "o.textContent = '레벨 ' + fl(L);": ("o.textContent = 'Level ' + fl(L);", "o.textContent = 'レベル ' + fl(L);"),
    '위에서 포켓몬을 고르면 결과가 여기 나와요.': ('Pick a Pokémon above and the result will show here.', '上でポケモンを選ぶと、ここに結果が出ます。'),
    '지금 CP를 넣어 주세요. 레벨을 알면 「레벨로」를 눌러도 돼요.': (
        'Enter the current CP. If you know the level, you can tap “By level” instead.', '今のCPを入れてください。レベルがわかるなら「レベルで」を押してもかまいません。'),
    "`${m.ko} ${iv.join('/')}로는 CP ${fmt(target)}이 나오지 않아요. 개체값이나 CP를 다시 확인해 주세요.`": (
        "`${m.ko} ${iv.join('/')} cannot have CP ${fmt(target)}. Please check the IVs or the CP again.`",
        "`${m.ko} ${iv.join('/')} ではCP ${fmt(target)}になりません。個体値かCPをもう一度確認してください。`"),
    "'이 CP가 나오는 레벨이 여럿이에요: '": ("'More than one level gives this CP: '", "'このCPになるレベルが複数あります：'"),
    "· 레벨 <b>${fl(L0)}</b> · 일반 모습 CP <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · 메가 모습이 둘이라 각각 계산했어요' : ''}": (
        "· Level <b>${fl(L0)}</b> · Regular form CP <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · It has two Mega forms, so each is calculated' : ''}",
        "· レベル <b>${fl(L0)}</b> · 通常の姿のCP <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · メガの姿が2つあるので、それぞれ計算しました' : ''}"),
    "[['great', '슈퍼리그', 1500], ['ultra', '하이퍼리그', 2500], ['master', '마스터리그', null]]": (
        f"[['great', '{_GL[0]}', 1500], ['ultra', '{_UL[0]}', 2500], ['master', '{_ML[0]}', null]]",
        f"[['great', '{_GL[1]}', 1500], ['ultra', '{_UL[1]}', 2500], ['master', '{_ML[1]}', null]]"),
    '<span class="same">조정 없음</span><span>상한이 없어 메가진화한 CP 그대로</span>': (
        '<span class="same">No change</span><span>No limit, so the Mega-Evolved CP is kept</span>', '<span class="same">調整なし</span><span>上限がないのでメガシンカしたCPのまま</span>'),
    '<small>레벨 ${fl(Lf)}</small>': ('<small>Level ${fl(Lf)}</small>', '<small>レベル ${fl(Lf)}</small>'),
    '<small>레벨 ${fl(L)}</small>': ('<small>Level ${fl(L)}</small>', '<small>レベル ${fl(L)}</small>'),
    '<span class="down">레벨 ${fl(Lf)} → ${fl(L)} 내려감</span><span>레벨 ${fl(L + 0.5)}이면 CP ${fmt(cp(f, iv, L + 0.5))} → 상한 초과</span>': (
        '<span class="down">Level ${fl(Lf)} → ${fl(L)} lowered</span><span>At level ${fl(L + 0.5)} it would be CP ${fmt(cp(f, iv, L + 0.5))} → over the limit</span>',
        '<span class="down">レベル ${fl(Lf)} → ${fl(L)} に下がる</span><span>レベル ${fl(L + 0.5)} だとCP ${fmt(cp(f, iv, L + 0.5))} → 上限オーバー</span>'),
    '<span class="same">조정 없음</span><span>메가진화한 CP가 이미 상한 아래</span>': (
        '<span class="same">No change</span><span>The Mega-Evolved CP is already under the limit</span>', '<span class="same">調整なし</span><span>メガシンカしたCPがすでに上限以下</span>'),
    "이 개체값 메가 순위 <b>${r.tie ? '공동 ' : ''}${r.rank}위</b>/4,096": (
        "Mega rank of these IVs <b>${r.tie ? 'tied ' : ''}#${r.rank}</b>/4,096", "この個体値のメガ順位 <b>${r.tie ? '同率' : ''}${r.rank}位</b>/4,096"),
    "· 메가 1위 <b>${r.best.iv.join('/')}</b> · 일반 모습 1위 <b>${rr.best.iv.join('/')}</b>": (
        "· Mega rank 1 <b>${r.best.iv.join('/')}</b> · Regular form rank 1 <b>${rr.best.iv.join('/')}</b>",
        "· メガ1位 <b>${r.best.iv.join('/')}</b> · 通常の姿1位 <b>${rr.best.iv.join('/')}</b>"),
    "'제한 없음'": ("'No limit'", "'制限なし'"),
    "${f.types.join('·')} · 메가 종족값 공 ${f.atk} / 방 ${f.def} / 체 ${f.sta}": (
        "${f.types.join(' · ')} · Mega base stats: " + f"{_ATK[0]}" + " ${f.atk} / " + f"{_DEF[0]}" + " ${f.def} / " + f"{_HP[0]}" + " ${f.sta}",
        "${f.types.join('・')} · メガの種族値 " + f"{_ATK[1]}" + " ${f.atk} / " + f"{_DEF[1]}" + " ${f.def} / " + f"{_HP[1]}" + " ${f.sta}"),
    '<span>메가진화 직후 (레벨 ${fl(Lf)}, 리그 밖)</span>': (
        '<span>Right after Mega Evolving (level ${fl(Lf)}, outside leagues)</span>', '<span>メガシンカ直後（レベル ${fl(Lf)}、リーグの外）</span>'),
    '<span class="rlab">최근</span>': ('<span class="rlab">Recent</span>', '<span class="rlab">最近</span>'),
}

# ── 새 언어 5개 (2026-11-28): 값은 (중국어 번체, 스페인어, 포르투갈어 브라질, 프랑스어, 독일어)
# 게임 문구 그대로 쓴 용어: 리그 이름 combat_*_league, GO배틀리그 battle_hub_category_league, CP pokemon_info_cp(PC·WP), 공격·방어 general_attack·defense
#   (독일어는 combat_stat_attack·defense 'Angriff'·'Verteidigung'), HP general_hp(PS·PV·KP), 레벨 profile_player_level, 메가진화 mega_evolution, 메가레벨 mega_level_tutorial_page5_title,
#   원시회귀 primal_revert, 제한 없음 no_cp_limit, 타입 pokemon_type_*, 핼러윈 컵 halloween_cup_title, 강화 pokemon_info_powerup_button, 메가 이름 pokemon_name_XXXX_000N
# 호칭은 게임 문구 문체(스페인어 tú · 프랑스어 tu · 독일어 du · 포르투갈어 você)
_g5 = lambda k: tuple(' '.join(x.split()) for x in by_key(k)[3:])
_e = lambda f: tuple(f(i) for i in range(5))
_GL5, _UL5, _ML5 = (_g5(f'combat_{k}_league') for k in ('great', 'ultra', 'master'))
_GBL5 = _g5('battle_hub_category_league')
_A5 = _g5('general_attack')[:4] + (by_key('combat_stat_attack')[7],)
_D5 = _g5('general_defense')[:4] + (by_key('combat_stat_defense')[7],)
_HP5 = _g5('general_hp')
_CP5 = _g5('pokemon_info_cp')
_LV5 = _g5('profile_player_level')
_MAL5 = tuple(pokemon(687, i) for i in range(2, 7))
_BEE5 = tuple(pokemon(15, i) for i in range(2, 7))
_TT5, _M2Y5 = _g5('pokemon_name_0248_0001'), _g5('pokemon_name_0150_0003')
_CUP5, _MLV5, _PR5, _NOLIM5 = _g5('halloween_cup_title'), _g5('mega_level_tutorial_page5_title'), _g5('primal_revert'), _g5('no_cp_limit')
_ty5 = lambda k: _g5(f'pokemon_type_{k}')
_BUG, _POI, _DRK, _FAI, _GHO = (_ty5(k) for k in ('bug', 'poison', 'dark', 'fairy', 'ghost'))
_IV5 = ('個體值', 'IV', 'IVs', 'IV', 'IV')
_NOW5 = ('目前CP', 'PC actuales', 'PC atuais', 'PC actuels', 'Aktuelle WP')
_PICK5 = ('該培養哪隻？', '¿A cuál dar más poder?', 'Qual fortalecer?', 'Lequel recharger ?', 'Welches lohnt sich?')
_TOPICK5 = ('在「該培養哪隻？」查看這隻寶可夢', 'Ver este Pokémon en «¿A cuál dar más poder?»', 'Ver este Pokémon em “Qual fortalecer?”',
            'Voir ce Pokémon dans « Lequel recharger ? »', 'Dieses Pokémon in „Welches lohnt sich?“ ansehen')
_HOME5 = ('Pokémon GO <b>Shiny Collector</b> 工具箱', 'Herramientas <b>Shiny Collector</b>', 'Ferramentas <b>Shiny Collector</b>', 'Outils <b>Shiny Collector</b>', '<b>Shiny Collector</b> Tools')
_C = CODES[2:]

MORE = {
    '<title>이로치수집가 메가 배틀리그 CP</title>': (
        f'<title>超級進化 {_GBL5[0]}CP計算機 · Shiny Collector</title>',
        f'<title>Calculadora de PC de megaevoluciones en {_GBL5[1]} · Shiny Collector</title>',
        f'<title>Calculadora de PC de Megaevoluções na {_GBL5[2]} · Shiny Collector</title>',
        f'<title>Calculateur de PC des Méga-Évolutions en {_GBL5[3]} · Shiny Collector</title>',
        f'<title>Mega-WP-Rechner für die {_GBL5[4]} · Shiny Collector</title>'),
    '<a class="home" href="https://shinypokemongo.github.io/">포켓몬고 <b>이로치 수집가</b> 도구함</a>': _e(lambda i: f'<a class="home" href="/{_C[i]}/">{_HOME5[i]}</a>'),
    '<span class="here">메가 배틀리그 CP</span>': ('<span class="here">超級進化對戰CP</span>', '<span class="here">PC de megas</span>', '<span class="here">PC de Megas</span>',
                                             '<span class="here">PC des Méga</span>', '<span class="here">Mega-WP</span>'),
    '<h1>메가 배틀리그 CP 계산기</h1>': (
        f'<h1>超級進化 {_GBL5[0]}CP計算機</h1>', f'<h1>Calculadora de PC de megaevoluciones en {_GBL5[1]}</h1>', f'<h1>Calculadora de PC de Megaevoluções na {_GBL5[2]}</h1>',
        f'<h1>Calculateur de PC des Méga-Évolutions en {_GBL5[3]}</h1>', f'<h1>Mega-WP-Rechner für die {_GBL5[4]}</h1>'),
    'data-fx-step="포켓몬"': ('data-fx-step="寶可夢"',) + ('data-fx-step="Pokémon"',) * 4,
    'data-fx-step="개체값"': _e(lambda i: f'data-fx-step="{_IV5[i]}"'),
    'data-fx-step="지금 CP"': _e(lambda i: f'data-fx-step="{_NOW5[i]}"'),
    '<i>1</i> 포켓몬 <': ('<i>1</i> 寶可夢 <',) + ('<i>1</i> Pokémon <',) * 4,
    '>예시로 채워 보기<': ('>填入範例<', '>Rellenar con un ejemplo<', '>Preencher com um exemplo<', '>Remplir avec un exemple<', '>Beispiel einsetzen<'),
    'placeholder="이름으로 찾기 (예: 칼라마네로)"': (
        f'placeholder="用名稱搜尋（例：{_MAL5[0]}）"', f'placeholder="Busca por nombre (p. ej., {_MAL5[1]})"', f'placeholder="Busque pelo nome (ex.: {_MAL5[2]})"',
        f'placeholder="Cherche par nom (ex. : {_MAL5[3]})"', f'placeholder="Nach Namen suchen (z. B. {_MAL5[4]})"'),
    'aria-label="포켓몬 이름 검색"': ('aria-label="用名稱搜尋寶可夢"', 'aria-label="Buscar Pokémon por nombre"', 'aria-label="Buscar Pokémon pelo nome"',
                               'aria-label="Chercher un Pokémon par nom"', 'aria-label="Pokémon nach Namen suchen"'),
    'aria-label="메가진화할 수 있는 포켓몬"': ('aria-label="可以超級進化的寶可夢"', 'aria-label="Pokémon que pueden megaevolucionar"', 'aria-label="Pokémon que podem megaevoluir"',
                                    'aria-label="Pokémon pouvant méga-évoluer"', 'aria-label="Pokémon mit Mega-Entwicklung"'),
    '<i>2</i> 개체값 <span class="hint">공격 / 방어 / 체력, 0~15</span>': (
        f'<i>2</i> {_IV5[0]} <span class="hint">{_A5[0]} / {_D5[0]} / {_HP5[0]}，0～15</span>',) + tuple(
        f'<i>2</i> {_IV5[i]} <span class="hint">{_A5[i]} / {_D5[i]} / {_HP5[i]}, 0–15</span>' for i in range(1, 5)),
    '<span>공격</span>': _e(lambda i: f'<span>{_A5[i]}</span>'),
    '<span>방어</span>': _e(lambda i: f'<span>{_D5[i]}</span>'),
    '<span>체력</span>': _e(lambda i: f'<span>{_HP5[i]}</span>'),
    'data-fx-msg="개체값은 0~15까지예요"': ('data-fx-msg="個體值為0～15"', 'data-fx-msg="Los IV van de 0 a 15"', 'data-fx-msg="Os IVs vão de 0 a 15"',
                                    'data-fx-msg="Les IV vont de 0 à 15"', 'data-fx-msg="IV gehen von 0 bis 15"'),
    '<i>3</i> 지금 CP <span class="hint">또는 레벨</span>': (
        f'<i>3</i> {_NOW5[0]} <span class="hint">或{_LV5[0]}</span>', f'<i>3</i> {_NOW5[1]} <span class="hint">o nivel</span>', f'<i>3</i> {_NOW5[2]} <span class="hint">ou nível</span>',
        f'<i>3</i> {_NOW5[3]} <span class="hint">ou niveau</span>', f'<i>3</i> {_NOW5[4]} <span class="hint">oder Level</span>'),
    'aria-label="입력 방식"': ('aria-label="輸入方式"', 'aria-label="Tipo de dato"', 'aria-label="Tipo de entrada"', 'aria-label="Type de saisie"', 'aria-label="Eingabeart"'),
    '>일반 모습 CP</button>': ('>一般樣子的CP</button>', '>PC forma normal</button>', '>PC forma normal</button>', '>PC forme normale</button>', '>WP normale Form</button>'),
    '>메가진화한 모습 CP</button>': ('>超級進化後的CP</button>', '>PC megaevolucionado</button>', '>PC Megaevoluído</button>', '>PC méga-évolué</button>', '>WP als Mega</button>'),
    '>레벨로</button>': ('>用等級</button>', '>Por nivel</button>', '>Por nível</button>', '>Par niveau</button>', '>Nach Level</button>'),
    'placeholder="예: 1496"': ('placeholder="例：1496"', 'placeholder="p. ej., 1496"', 'placeholder="ex.: 1496"', 'placeholder="ex. : 1496"', 'placeholder="z. B. 1496"'),
    'aria-label="지금 CP"': _e(lambda i: f'aria-label="{_NOW5[i]}"'),
    'aria-label="레벨"': _e(lambda i: f'aria-label="{_LV5[i]}"'),
    '>이 포켓몬 뭘 키울까에서 보기<': _e(lambda i: f'>{_TOPICK5[i]}<'),
    '>이 결과 링크 복사<': ('>複製此結果的連結<', '>Copiar enlace del resultado<', '>Copiar link do resultado<', '>Copier le lien du résultat<', '>Ergebnis-Link kopieren<'),
    # 설명
    '<h2>메가진화하면 배틀리그 CP가 얼마가 될까</h2>': (
        f'<h2>超級進化後，在{_GBL5[0]}的CP會變成多少？</h2>', f'<h2>¿Cuántos PC tiene un Pokémon megaevolucionado en la {_GBL5[1]}?</h2>',
        f'<h2>Quantos PC um Pokémon Megaevoluído tem na {_GBL5[2]}?</h2>', f'<h2>Combien de PC a un Pokémon méga-évolué en {_GBL5[3]} ?</h2>',
        f'<h2>Wie viele WP hat ein Mega-Pokémon in der {_GBL5[4]}?</h2>'),
    '메가 포켓몬은 리그 상한에 맞게 레벨이 저절로 내려가요. 개체값·지금 CP를 넣으면 슈퍼·하이퍼·마스터리그에서 보일 CP를 계산해요.': (
        f'超級進化後的寶可夢會配合聯盟的CP上限自動降低等級。輸入個體值和目前CP，就能算出在{_GL5[0]}、{_UL5[0]}、{_ML5[0]}中顯示的CP。',
        f'A un Pokémon megaevolucionado se le baja el nivel automáticamente para ajustarse al límite de PC de la liga. Introduce sus IV y sus PC actuales para ver los PC que mostrará en la {_GL5[1]}, la {_UL5[1]} y la {_ML5[1]}.',
        f'Um Pokémon Megaevoluído tem o nível reduzido automaticamente para caber no limite de PC da liga. Digite os IVs e os PC atuais para ver os PC que ele vai mostrar na {_GL5[2]}, na {_UL5[2]} e na {_ML5[2]}.',
        f'Le niveau d’un Pokémon méga-évolué baisse automatiquement pour respecter la limite de PC de la ligue. Saisis ses IV et ses PC actuels pour voir les PC qu’il affichera en {_GL5[3]}, {_UL5[3]} et {_ML5[3]}.',
        f'Bei einem Mega-Pokémon sinkt das Level automatisch, bis es zum WP-Limit der Liga passt. Gib IV und aktuelle WP ein und sieh, welche WP es in der {_GL5[4]}, {_UL5[4]} und {_ML5[4]} hat.'),
    '<h2>어떻게 계산하나요</h2>': ('<h2>計算方式</h2>', '<h2>Cómo se calcula</h2>', '<h2>Como é calculado</h2>', '<h2>Comment c’est calculé</h2>', '<h2>So wird gerechnet</h2>'),
    '<li>메가진화한 포켓몬은 <b>메가 종족값</b>으로 CP를 다시 계산해요. 그래서 메가진화하면 CP가 크게 올라요.</li>': (
        '<li>超級進化後的寶可夢會用<b>超級進化的種族值</b>重新計算CP，所以超級進化後CP會大幅上升。</li>',
        '<li>Los PC de un Pokémon megaevolucionado se recalculan con sus <b>estadísticas base de mega</b>; por eso los PC suben mucho al megaevolucionar.</li>',
        '<li>Os PC de um Pokémon Megaevoluído são recalculados com os <b>atributos base da Mega</b>; por isso os PC sobem muito ao megaevoluir.</li>',
        '<li>Les PC d’un Pokémon méga-évolué sont recalculés avec ses <b>stats de base de Méga</b> : c’est pourquoi les PC grimpent nettement quand il méga-évolue.</li>',
        '<li>Die WP eines Mega-Pokémon werden mit seinen <b>Mega-Basiswerten</b> neu berechnet. Deshalb steigen die WP bei der Mega-Entwicklung stark an.</li>'),
    '<li>배틀리그에 넣을 때 CP가 리그 상한(슈퍼 1,500 · 하이퍼 2,500)을 넘으면, <b>상한 아래로 내려올 때까지 레벨을 반 레벨씩 낮춰요</b>. 개체값은 그대로예요. 마스터리그는 상한이 없어 조정하지 않아요.</li>': (
        f'<li>參加聯盟時，如果CP超過聯盟上限（{_GL5[0]} 1,500 · {_UL5[0]} 2,500），<b>就會以每次半級的方式降低等級，直到CP降到上限以內</b>。個體值不變。{_ML5[0]}沒有上限，所以不會調整。</li>',
        f'<li>Al entrar en una liga, si sus PC superan el límite ({_GL5[1]} 1500 · {_UL5[1]} 2500), <b>se le baja el nivel de medio en medio hasta que los PC quedan dentro del límite</b>. Los IV no cambian. La {_ML5[1]} no tiene límite, así que no se ajusta nada.</li>',
        f'<li>Ao entrar em uma liga, se os PC passarem do limite ({_GL5[2]} 1.500 · {_UL5[2]} 2.500), <b>o nível é reduzido de meio em meio até os PC ficarem dentro do limite</b>. Os IVs continuam iguais. A {_ML5[2]} não tem limite, então nada é ajustado.</li>',
        f'<li>Quand il entre dans une ligue, si ses PC dépassent la limite ({_GL5[3]} 1 500 · {_UL5[3]} 2 500), <b>son niveau baisse par demi-niveau jusqu’à ce que les PC ne dépassent plus la limite</b>. Les IV ne changent pas. La {_ML5[3]} n’a pas de limite : rien n’est ajusté.</li>',
        f'<li>Liegen die WP beim Einsatz in einer Liga über dem Limit ({_GL5[4]} 1.500 · {_UL5[4]} 2.500), <b>wird das Level in halben Schritten gesenkt, bis die WP das Limit nicht mehr überschreiten</b>. Die IV bleiben gleich. Die {_ML5[4]} hat kein Limit, dort wird nichts angepasst.</li>'),
    '<li>반 레벨 단위라 딱 상한에 맞지 않고 조금 아래에 멈춰요. 그래서 일반 모습일 때 1,496이던 칼라마네로 1/15/14가 메가로는 <b>1,469</b>(레벨 24 → 17.5)가 돼요. 슈퍼리그용으로 맞춰 둔 개체라도 메가진화하면 CP를 다시 봐야 해요.</li>': (
        f'<li>因為以半級為單位，所以不會剛好等於上限，而是停在稍低的位置。因此一般樣子時CP 1,496的{_MAL5[0]} 1/15/14，超級進化後會變成<b>1,469</b>（等級24 → 17.5）。就算是為{_GL5[0]}調整好的個體，超級進化後也要重新確認CP。</li>',
        f'<li>Como baja de medio en medio nivel, no cae justo en el límite, sino que se queda un poco por debajo. Así, un {_MAL5[1]} 1/15/14 con 1496 PC en su forma normal pasa a tener <b>1469</b> como mega (nivel 24 → 17,5). Aunque un Pokémon esté ajustado para la {_GL5[1]}, hay que volver a mirar sus PC al megaevolucionar.</li>',
        f'<li>Como desce de meio em meio nível, não para exatamente no limite, e sim um pouco abaixo. Assim, um {_MAL5[2]} 1/15/14 com 1.496 PC na forma normal fica com <b>1.469</b> como Mega (nível 24 → 17,5). Mesmo um Pokémon ajustado para a {_GL5[2]} precisa ter os PC conferidos de novo ao megaevoluir.</li>',
        f'<li>Comme il descend par demi-niveau, il ne tombe pas pile sur la limite mais s’arrête un peu en dessous. Ainsi, un {_MAL5[3]} 1/15/14 à 1 496 PC sous sa forme normale passe à <b>1 469</b> en Méga (niveau 24 → 17,5). Même un Pokémon ajusté pour la {_GL5[3]} doit voir ses PC revérifiés une fois méga-évolué.</li>',
        f'<li>Weil es in halben Leveln geht, landet es nicht genau auf dem Limit, sondern knapp darunter. So hat ein {_MAL5[4]} 1/15/14 mit 1.496 WP in normaler Form als Mega <b>1.469</b> (Level 24 → 17,5). Auch bei einem für die {_GL5[4]} abgestimmten Pokémon musst du die WP nach der Mega-Entwicklung noch einmal prüfen.</li>'),
    '<li>실기기로 맞춰 본 사례 4건: 칼라마네로 1/15/14 → 슈퍼리그 1,469 · 독침붕 15/15/15 → 1,498 · 메가 마기라스 14/12/12 → 1,426(레벨 9.5) · 메가뮤츠Y 100% → 하이퍼리그 2,479(레벨 13.5). 모두 계산과 같았어요(2026-11-02 · 11-05).</li>': (
        f'<li>用實機核對過的4個例子：{_MAL5[0]} 1/15/14 → {_GL5[0]} 1,469 · {_BEE5[0]} 15/15/15 → 1,498 · {_TT5[0]} 14/12/12 → 1,426（等級9.5）· {_M2Y5[0]} 100% → {_UL5[0]} 2,479（等級13.5）。全部和計算結果相同（2026-11-02 · 11-05）。</li>',
        f'<li>4 casos comprobados en un dispositivo real: {_MAL5[1]} 1/15/14 → {_GL5[1]} 1469 · {_BEE5[1]} 15/15/15 → 1498 · {_TT5[1]} 14/12/12 → 1426 (nivel 9,5) · {_M2Y5[1]} 100 % → {_UL5[1]} 2479 (nivel 13,5). Todos coincidieron con el cálculo (2026-11-02 · 11-05).</li>',
        f'<li>4 casos conferidos em um aparelho real: {_MAL5[2]} 1/15/14 → {_GL5[2]} 1.469 · {_BEE5[2]} 15/15/15 → 1.498 · {_TT5[2]} 14/12/12 → 1.426 (nível 9,5) · {_M2Y5[2]} 100% → {_UL5[2]} 2.479 (nível 13,5). Todos bateram com o cálculo (2026-11-02 · 11-05).</li>',
        f'<li>4 cas vérifiés sur un vrai appareil : {_MAL5[3]} 1/15/14 → {_GL5[3]} 1 469 · {_BEE5[3]} 15/15/15 → 1 498 · {_TT5[3]} 14/12/12 → 1 426 (niveau 9,5) · {_M2Y5[3]} 100 % → {_UL5[3]} 2 479 (niveau 13,5). Tous correspondaient au calcul (2026-11-02 · 11-05).</li>',
        f'<li>4 auf einem echten Gerät geprüfte Fälle: {_MAL5[4]} 1/15/14 → {_GL5[4]} 1.469 · {_BEE5[4]} 15/15/15 → 1.498 · {_TT5[4]} 14/12/12 → 1.426 (Level 9,5) · {_M2Y5[4]} 100 % → {_UL5[4]} 2.479 (Level 13,5). Alle stimmten mit der Berechnung überein (2026-11-02 · 11-05).</li>'),
    '<li>이 방식은 공식 설명이 아니라 게임 문구(메가레벨 안내)와 실기기 확인을 바탕으로 한 거예요. 다른 결과가 나오면 아래 메일로 알려 주세요.</li>': (
        f'<li>這個方式並非官方說明，而是根據遊戲內文字（{_MLV5[0]}說明）和實機確認得出的。如果得到不同的結果，請用下方的電子郵件告訴我們。</li>',
        f'<li>Este método no es una explicación oficial: se basa en el texto del juego (la guía de {_MLV5[1]}) y en comprobaciones en un dispositivo real. Si obtienes otro resultado, escribe al correo de abajo.</li>',
        f'<li>Este método não é uma explicação oficial: baseia-se no texto do jogo (o guia de {_MLV5[2]}) e em conferências em um aparelho real. Se você obtiver outro resultado, avise pelo e-mail abaixo.</li>',
        f'<li>Cette méthode n’est pas une explication officielle : elle s’appuie sur le texte du jeu (le guide du {_MLV5[3]}) et sur des vérifications sur un vrai appareil. Si tu obtiens un autre résultat, écris à l’adresse e-mail ci-dessous.</li>',
        f'<li>Diese Methode ist keine offizielle Erklärung, sondern beruht auf dem Spieltext (Anleitung zum {_MLV5[4]}) und Prüfungen auf einem echten Gerät. Wenn du ein anderes Ergebnis bekommst, schreib bitte an die E-Mail-Adresse unten.</li>'),
    '<li>개체값 순위는 같은 메가 모습의 개체값 4,096가지를 <b>리그 상한 안에서 가장 높은 레벨</b>로 맞췄을 때의 공격×방어×체력 곱으로 매겼어요(같은 점수는 공동 순위). 메가는 종족값이 달라서 <b>일반 모습의 1위 개체값과 다를 수 있어요</b>.</li>': (
        f'<li>個體值排名是把同一個超級進化樣子的4,096種個體值組合，各自調到<b>聯盟上限內的最高等級</b>時，以{_A5[0]}×{_D5[0]}×{_HP5[0]}的乘積來排序（分數相同則並列）。超級進化的種族值不同，所以<b>可能和一般樣子的第1名個體值不一樣</b>。</li>',
        f'<li>El puesto de los IV compara las 4096 combinaciones de IV de la misma forma mega, cada una en el <b>nivel más alto que cabe en el límite de la liga</b>, por el producto {_A5[1]} × {_D5[1]} × {_HP5[1]} (a igual puntuación, mismo puesto). Una mega tiene otras estadísticas base, así que <b>sus IV del puesto 1 pueden ser distintos de los de la forma normal</b>.</li>',
        f'<li>A posição dos IVs compara as 4.096 combinações de IVs da mesma forma Mega, cada uma no <b>nível mais alto que cabe no limite da liga</b>, pelo produto {_A5[2]} × {_D5[2]} × {_HP5[2]} (pontuações iguais dividem a posição). Uma Mega tem outros atributos base, então <b>os IVs da 1ª posição podem ser diferentes dos da forma normal</b>.</li>',
        f'<li>Le rang des IV compare les 4 096 combinaisons d’IV de la même forme Méga, chacune au <b>niveau le plus élevé qui respecte la limite de la ligue</b>, selon le produit {_A5[3]} × {_D5[3]} × {_HP5[3]} (à score égal, même rang). Une Méga a d’autres stats de base : <b>ses IV de rang 1 peuvent différer de ceux de la forme normale</b>.</li>',
        f'<li>Der IV-Rang vergleicht alle 4.096 IV-Kombinationen derselben Mega-Form, jeweils auf dem <b>höchsten Level innerhalb des Liga-Limits</b>, nach dem Produkt {_A5[4]} × {_D5[4]} × {_HP5[4]} (gleiche Werte teilen sich den Rang). Ein Mega hat andere Basiswerte, daher <b>können seine IV auf Rang 1 von denen der normalen Form abweichen</b>.</li>'),
    '<li>목록은 게임 데이터에 메가·원시 종족값이 들어 있는 포켓몬 전부예요. 포켓몬 GO에 아직 안 나온 메가도 들어 있어요.</li>': (
        f'<li>清單包含遊戲資料中有超級進化、{_PR5[0]}種族值的所有寶可夢，也包含尚未在Pokémon GO登場的超級進化。</li>',
        f'<li>La lista incluye todos los Pokémon cuyas estadísticas base de megaevolución o {_PR5[1]} están en los datos del juego, también las megas que aún no han salido en Pokémon GO.</li>',
        f'<li>A lista traz todos os Pokémon cujos atributos base de Megaevolução ou {_PR5[2]} estão nos dados do jogo, inclusive Megas que ainda não saíram no Pokémon GO.</li>',
        f'<li>La liste contient tous les Pokémon dont les stats de base de Méga-Évolution ou de {_PR5[3]} figurent dans les données du jeu, y compris les Méga pas encore sorties dans Pokémon GO.</li>',
        f'<li>Die Liste enthält alle Pokémon, deren Basiswerte für Mega-Entwicklung oder {_PR5[4]} in den Spieldaten stehen – auch Megas, die es in Pokémon GO noch nicht gibt.</li>'),
    '<li>리그마다 타입 제한(예: 메가 핼러윈컵은 벌레·독·악·페어리·고스트만)은 따로 확인해야 해요. 여기서는 CP만 계산해요.</li>': (
        f'<li>各聯盟的屬性限制（例：超級進化版{_CUP5[0]}只能使用{_BUG[0]}、{_POI[0]}、{_DRK[0]}、{_FAI[0]}、{_GHO[0]}屬性）需要另外確認。這裡只計算CP。</li>',
        f'<li>Las restricciones de tipo de cada liga (por ejemplo, la versión mega de la {_CUP5[1]} solo admite los tipos {_BUG[1]}, {_POI[1]}, {_DRK[1]}, {_FAI[1]} y {_GHO[1]}) hay que comprobarlas aparte. Aquí solo se calculan los PC.</li>',
        f'<li>As restrições de tipo de cada liga (por exemplo, a versão Mega da {_CUP5[2]} só aceita os tipos {_BUG[2]}, {_POI[2]}, {_DRK[2]}, {_FAI[2]} e {_GHO[2]}) precisam ser conferidas à parte. Aqui só os PC são calculados.</li>',
        f'<li>Les restrictions de type de chaque ligue (par exemple, la version Méga de la {_CUP5[3]} n’accepte que les types {_BUG[3]}, {_POI[3]}, {_DRK[3]}, {_FAI[3]} et {_GHO[3]}) sont à vérifier à part. Ici, seuls les PC sont calculés.</li>',
        f'<li>Typ-Beschränkungen einzelner Ligen (zum Beispiel sind in der Mega-Version des {_CUP5[4]}s nur die Typen {_BUG[4]}, {_POI[4]}, {_DRK[4]}, {_FAI[4]} und {_GHO[4]} erlaubt) musst du separat prüfen. Hier werden nur die WP berechnet.</li>'),
    # 자주 묻는 질문
    '<h2>자주 묻는 질문</h2>': ('<h2>常見問題</h2>', '<h2>Preguntas frecuentes</h2>', '<h2>Perguntas frequentes</h2>', '<h2>Questions fréquentes</h2>', '<h2>Häufige Fragen</h2>'),
    '<summary>메가진화한 포켓몬은 배틀리그에서 CP가 어떻게 정해지나요?</summary>': (
        f'<summary>超級進化後的寶可夢在{_GBL5[0]}的CP是怎麼決定的？</summary>', f'<summary>¿Cómo se deciden los PC de un Pokémon megaevolucionado en la {_GBL5[1]}?</summary>',
        f'<summary>Como são definidos os PC de um Pokémon Megaevoluído na {_GBL5[2]}?</summary>', f'<summary>Comment sont déterminés les PC d’un Pokémon méga-évolué en {_GBL5[3]} ?</summary>',
        f'<summary>Wie werden die WP eines Mega-Pokémon in der {_GBL5[4]} bestimmt?</summary>'),
    '<div>메가 종족값으로 CP를 다시 계산해요. 그 CP가 리그 상한(슈퍼 1,500 · 하이퍼 2,500)을 넘으면 상한 아래로 내려올 때까지 레벨을 반 레벨씩 낮추고, 개체값은 그대로예요. 마스터리그는 상한이 없어 조정하지 않아요. 공식 설명이 아니라 게임 문구(메가레벨 안내)와 실기기 확인을 바탕으로 한 방식이에요.</div>': (
        f'<div>會用超級進化的種族值重新計算CP。如果這個CP超過聯盟上限（{_GL5[0]} 1,500 · {_UL5[0]} 2,500），就會以每次半級的方式降低等級，直到CP降到上限以內，個體值不變。{_ML5[0]}沒有上限，所以不會調整。這並非官方說明，而是根據遊戲內文字（{_MLV5[0]}說明）和實機確認得出的方式。</div>',
        f'<div>Los PC se recalculan con las estadísticas base de mega. Si esos PC superan el límite de la liga ({_GL5[1]} 1500 · {_UL5[1]} 2500), se baja el nivel de medio en medio hasta que quedan dentro del límite, y los IV no cambian. La {_ML5[1]} no tiene límite, así que no se ajusta nada. No es una explicación oficial: se basa en el texto del juego (la guía de {_MLV5[1]}) y en comprobaciones en un dispositivo real.</div>',
        f'<div>Os PC são recalculados com os atributos base da Mega. Se esses PC passarem do limite da liga ({_GL5[2]} 1.500 · {_UL5[2]} 2.500), o nível é reduzido de meio em meio até ficarem dentro do limite, e os IVs continuam iguais. A {_ML5[2]} não tem limite, então nada é ajustado. Não é uma explicação oficial: baseia-se no texto do jogo (o guia de {_MLV5[2]}) e em conferências em um aparelho real.</div>',
        f'<div>Les PC sont recalculés avec les stats de base de Méga. Si ces PC dépassent la limite de la ligue ({_GL5[3]} 1 500 · {_UL5[3]} 2 500), le niveau baisse par demi-niveau jusqu’à ce qu’ils ne dépassent plus la limite, et les IV ne changent pas. La {_ML5[3]} n’a pas de limite : rien n’est ajusté. Ce n’est pas une explication officielle : la méthode s’appuie sur le texte du jeu (le guide du {_MLV5[3]}) et sur des vérifications sur un vrai appareil.</div>',
        f'<div>Die WP werden mit den Mega-Basiswerten neu berechnet. Liegen diese WP über dem Liga-Limit ({_GL5[4]} 1.500 · {_UL5[4]} 2.500), wird das Level in halben Schritten gesenkt, bis sie das Limit nicht mehr überschreiten; die IV bleiben gleich. Die {_ML5[4]} hat kein Limit, dort wird nichts angepasst. Das ist keine offizielle Erklärung, sondern beruht auf dem Spieltext (Anleitung zum {_MLV5[4]}) und Prüfungen auf einem echten Gerät.</div>'),
    '<summary>이 계산기에는 무엇을 넣으면 되나요?</summary>': (
        '<summary>這個計算機要輸入什麼？</summary>', '<summary>¿Qué hay que introducir en esta calculadora?</summary>', '<summary>O que eu coloco nesta calculadora?</summary>',
        '<summary>Que faut-il saisir dans ce calculateur ?</summary>', '<summary>Was muss ich in diesen Rechner eingeben?</summary>'),
    '<div>메가진화할 수 있는 포켓몬을 고르고, 개체값(공격 / 방어 / 체력, 0~15)과 지금 CP를 넣으면 돼요. CP는 일반 모습 CP나 메가진화한 모습 CP 중 하나를 넣고, 레벨을 알면 레벨로 넣어도 돼요. 슈퍼·하이퍼·마스터리그에서 보일 CP와 레벨이 나와요.</div>': (
        f'<div>選擇可以超級進化的寶可夢，再輸入個體值（{_A5[0]} / {_D5[0]} / {_HP5[0]}，0～15）和目前CP即可。CP可以輸入一般樣子的CP或超級進化後的CP其中之一，知道等級的話也可以改用等級輸入。結果會顯示在{_GL5[0]}、{_UL5[0]}、{_ML5[0]}中的CP和等級。</div>',
        f'<div>Elige un Pokémon que pueda megaevolucionar e introduce sus IV ({_A5[1]} / {_D5[1]} / {_HP5[1]}, 0–15) y sus PC actuales. Como PC puedes poner los de la forma normal o los que tiene megaevolucionado; si sabes el nivel, también puedes introducir el nivel. Verás los PC y el nivel que mostrará en la {_GL5[1]}, la {_UL5[1]} y la {_ML5[1]}.</div>',
        f'<div>Escolha um Pokémon que possa megaevoluir e digite os IVs ({_A5[2]} / {_D5[2]} / {_HP5[2]}, 0–15) e os PC atuais. Nos PC, coloque os da forma normal ou os do Pokémon Megaevoluído; se souber o nível, também pode informar o nível. Você verá os PC e o nível que ele vai mostrar na {_GL5[2]}, na {_UL5[2]} e na {_ML5[2]}.</div>',
        f'<div>Choisis un Pokémon pouvant méga-évoluer, puis saisis ses IV ({_A5[3]} / {_D5[3]} / {_HP5[3]}, 0–15) et ses PC actuels. Pour les PC, indique ceux de la forme normale ou ceux du Pokémon méga-évolué ; si tu connais le niveau, tu peux saisir le niveau à la place. Tu obtiens les PC et le niveau qu’il affichera en {_GL5[3]}, {_UL5[3]} et {_ML5[3]}.</div>',
        f'<div>Wähle ein Pokémon mit Mega-Entwicklung und gib seine IV ({_A5[4]} / {_D5[4]} / {_HP5[4]}, 0–15) und die aktuellen WP ein. Als WP kannst du die der normalen Form oder die als Mega eintragen; wenn du das Level kennst, geht auch das Level. Du siehst die WP und das Level in der {_GL5[4]}, {_UL5[4]} und {_ML5[4]}.</div>'),
    '<summary>슈퍼리그에 맞춰 둔 포켓몬을 메가진화하면 CP가 1,500에 딱 맞나요?</summary>': (
        f'<summary>為{_GL5[0]}調整好的寶可夢超級進化後，CP會剛好是1,500嗎？</summary>',
        f'<summary>Si megaevoluciono un Pokémon ajustado para la {_GL5[1]}, ¿tendrá exactamente 1500 PC?</summary>',
        f'<summary>Se eu megaevoluir um Pokémon ajustado para a {_GL5[2]}, ele fica com exatamente 1.500 PC?</summary>',
        f'<summary>Si je fais méga-évoluer un Pokémon ajusté pour la {_GL5[3]}, aura-t-il exactement 1 500 PC ?</summary>',
        f'<summary>Hat ein für die {_GL5[4]} abgestimmtes Pokémon nach der Mega-Entwicklung genau 1.500 WP?</summary>'),
    '<div>딱 맞지 않을 수 있어요. 레벨이 반 레벨 단위로 내려가서 상한 조금 아래에 멈춰요. 일반 모습일 때 1,496이던 칼라마네로 1/15/14는 메가로는 1,469(레벨 24 → 17.5)가 돼요. 슈퍼리그용으로 맞춰 둔 개체라도 메가진화하면 CP를 다시 봐야 해요.</div>': (
        f'<div>不一定剛好。等級是以半級為單位下降，所以會停在比上限稍低的位置。一般樣子時CP 1,496的{_MAL5[0]} 1/15/14，超級進化後會變成1,469（等級24 → 17.5）。就算是為{_GL5[0]}調整好的個體，超級進化後也要重新確認CP。</div>',
        f'<div>No necesariamente. El nivel baja de medio en medio, así que se queda un poco por debajo del límite. Un {_MAL5[1]} 1/15/14 con 1496 PC en su forma normal pasa a tener 1469 como mega (nivel 24 → 17,5). Aunque un Pokémon esté ajustado para la {_GL5[1]}, hay que volver a mirar sus PC al megaevolucionar.</div>',
        f'<div>Não necessariamente. O nível desce de meio em meio, então para um pouco abaixo do limite. Um {_MAL5[2]} 1/15/14 com 1.496 PC na forma normal fica com 1.469 como Mega (nível 24 → 17,5). Mesmo um Pokémon ajustado para a {_GL5[2]} precisa ter os PC conferidos de novo ao megaevoluir.</div>',
        f'<div>Pas forcément. Le niveau baisse par demi-niveau et s’arrête donc un peu sous la limite. Un {_MAL5[3]} 1/15/14 à 1 496 PC sous sa forme normale passe à 1 469 en Méga (niveau 24 → 17,5). Même un Pokémon ajusté pour la {_GL5[3]} doit voir ses PC revérifiés une fois méga-évolué.</div>',
        f'<div>Nicht unbedingt. Das Level sinkt in halben Schritten und bleibt deshalb knapp unter dem Limit stehen. Ein {_MAL5[4]} 1/15/14 mit 1.496 WP in normaler Form hat als Mega 1.469 (Level 24 → 17,5). Auch bei einem für die {_GL5[4]} abgestimmten Pokémon musst du die WP nach der Mega-Entwicklung noch einmal prüfen.</div>'),
    '<summary>메가 모습의 개체값 1위는 일반 모습의 1위와 같은가요?</summary>': (
        '<summary>超級進化樣子的個體值第1名，和一般樣子的第1名一樣嗎？</summary>', '<summary>¿Los IV del puesto 1 de una forma mega son los mismos que los de la forma normal?</summary>',
        '<summary>Os IVs da 1ª posição de uma forma Mega são os mesmos da forma normal?</summary>', '<summary>Les IV de rang 1 d’une forme Méga sont-ils les mêmes que ceux de la forme normale ?</summary>',
        '<summary>Sind die IV auf Rang 1 bei einer Mega-Form dieselben wie bei der normalen Form?</summary>'),
    '<div>다를 수 있어요. 순위는 같은 메가 모습의 개체값 4,096가지를 리그 상한 안에서 가장 높은 레벨로 맞췄을 때의 공격×방어×체력 곱으로 매겨요. 메가는 종족값이 달라서 일반 모습의 1위 개체값과 다를 수 있어요.</div>': (
        f'<div>可能不一樣。排名是把同一個超級進化樣子的4,096種個體值組合，各自調到聯盟上限內的最高等級時，以{_A5[0]}×{_D5[0]}×{_HP5[0]}的乘積來排序。超級進化的種族值不同，所以可能和一般樣子的第1名個體值不一樣。</div>',
        f'<div>Pueden ser distintos. El puesto compara las 4096 combinaciones de IV de la misma forma mega, cada una en el nivel más alto que cabe en el límite de la liga, por el producto {_A5[1]} × {_D5[1]} × {_HP5[1]}. Una mega tiene otras estadísticas base, así que sus IV del puesto 1 pueden ser distintos de los de la forma normal.</div>',
        f'<div>Podem ser diferentes. A posição compara as 4.096 combinações de IVs da mesma forma Mega, cada uma no nível mais alto que cabe no limite da liga, pelo produto {_A5[2]} × {_D5[2]} × {_HP5[2]}. Uma Mega tem outros atributos base, então os IVs da 1ª posição podem ser diferentes dos da forma normal.</div>',
        f'<div>Ils peuvent différer. Le rang compare les 4 096 combinaisons d’IV de la même forme Méga, chacune au niveau le plus élevé qui respecte la limite de la ligue, selon le produit {_A5[3]} × {_D5[3]} × {_HP5[3]}. Une Méga a d’autres stats de base : ses IV de rang 1 peuvent différer de ceux de la forme normale.</div>',
        f'<div>Sie können abweichen. Der Rang vergleicht alle 4.096 IV-Kombinationen derselben Mega-Form, jeweils auf dem höchsten Level innerhalb des Liga-Limits, nach dem Produkt {_A5[4]} × {_D5[4]} × {_HP5[4]}. Ein Mega hat andere Basiswerte, daher können seine IV auf Rang 1 von denen der normalen Form abweichen.</div>'),
    # 발밑
    '>유튜브 이로치 수집가</a>': ('>YouTube：Shiny Collector（韓文）</a>', '>YouTube: Shiny Collector (en coreano)</a>', '>YouTube: Shiny Collector (em coreano)</a>',
                          '>YouTube : Shiny Collector (en coréen)</a>', '>YouTube: Shiny Collector (Koreanisch)</a>'),
    '>네이버 블로그</a>': ('>NAVER部落格（韓文）</a>', '>Blog de Naver (en coreano)</a>', '>Blog no Naver (em coreano)</a>', '>Blog Naver (en coréen)</a>', '>Naver-Blog (Koreanisch)</a>'),
    '<a href="https://shinypokemongo.github.io/pick/">뭘 키울까 (개체값 비교)</a>': (
        f'<a href="https://shinypokemongo.github.io/zh/pick/">{_PICK5[0]}（個體值比較）</a>', f'<a href="https://shinypokemongo.github.io/es/pick/">{_PICK5[1]} (comparar IV)</a>',
        f'<a href="https://shinypokemongo.github.io/pt/pick/">{_PICK5[2]} (comparar IVs)</a>', f'<a href="https://shinypokemongo.github.io/fr/pick/">{_PICK5[3]} (comparer les IV)</a>',
        f'<a href="https://shinypokemongo.github.io/de/pick/">{_PICK5[4]} (IV-Vergleich)</a>'),
    '<a href="https://shinypokemongo.github.io/">도구함</a>': _e(lambda i: f'<a href="https://shinypokemongo.github.io/{_C[i]}/">' + ('工具箱', 'Herramientas', 'Ferramentas', 'Outils', 'Tools')[i] + '</a>'),
    '문의 · 질문 · 요청 사항은 <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>으로 연락 주세요.': (
        '洽詢、提問、需求請寄信至 <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>。',
        'Dudas, preguntas y peticiones: <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>',
        'Dúvidas, perguntas e pedidos: <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>',
        'Questions et demandes : <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>',
        'Fragen und Wünsche: <a href="mailto:back6845@gmail.com">back6845@gmail.com</a>'),
    '닌텐도·나이언틱과 무관한 팬 도구입니다. 종족값·CP 배율은 게임 데이터(2026-11-02) 기준.': (
        '本工具為粉絲自製，與任天堂、Niantic無關。種族值與CP倍率以遊戲資料（2026-11-02）為準。',
        'Herramienta hecha por fans, sin relación con Nintendo ni Niantic. Las estadísticas base y los multiplicadores de PC son de los datos del juego (2026-11-02).',
        'Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic. Atributos base e multiplicadores de PC conforme os dados do jogo (2026-11-02).',
        'Outil créé par des fans, sans lien avec Nintendo ni Niantic. Stats de base et multiplicateurs de PC d’après les données du jeu (2026-11-02).',
        'Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic. Basiswerte und WP-Multiplikatoren stammen aus den Spieldaten (2026-11-02).'),
    # 스크립트 안 문구 (작은따옴표 문자열 안에 들어가는 것이 많다 — 곧은 작은따옴표 ' 금지, ’ 로)
    "`고른 포켓몬: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — 결과는 아래 표에 나와요`": (
        "`已選擇：<b>${S.mon.ko}</b>（${S.mon.megas.map(x => x.ko).join(' · ')}）— 結果顯示在下方的表中`",
        "`Elegido: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — los resultados están en la tabla de abajo`",
        "`Escolhido: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — os resultados estão na tabela abaixo`",
        "`Choisi : <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) — les résultats sont dans le tableau ci-dessous`",
        "`Gewählt: <b>${S.mon.ko}</b> (${S.mon.megas.map(x => x.ko).join(' · ')}) – die Ergebnisse stehen in der Tabelle unten`"),
    '<div class="none">메가진화할 수 있는 포켓몬 중에 없어요. 진화 전 이름이면 최종 진화형 이름으로 찾아 보세요.</div>': (
        '<div class="none">可以超級進化的寶可夢中找不到。如果輸入的是進化前的名稱，請改用最終進化型的名稱搜尋。</div>',
        '<div class="none">No está entre los Pokémon que pueden megaevolucionar. Si es una preevolución, busca el nombre de la evolución final.</div>',
        '<div class="none">Não está entre os Pokémon que podem megaevoluir. Se for uma pré-evolução, busque pelo nome da evolução final.</div>',
        '<div class="none">Introuvable parmi les Pokémon pouvant méga-évoluer. S’il s’agit d’une pré-évolution, cherche le nom de l’évolution finale.</div>',
        '<div class="none">Unter den Pokémon mit Mega-Entwicklung nicht gefunden. Falls es eine Vorentwicklung ist, such nach dem Namen der letzten Entwicklung.</div>'),
    "'예: 2015 (메가진화한 상태의 CP)' : '예: 1496'": (
        "'例：2015（超級進化狀態的CP）' : '例：1496'", "'p. ej., 2015 (PC estando megaevolucionado)' : 'p. ej., 1496'", "'ex.: 2015 (PC enquanto Megaevoluído)' : 'ex.: 1496'",
        "'ex. : 2015 (PC une fois méga-évolué)' : 'ex. : 1496'", "'z. B. 2015 (WP als Mega)' : 'z. B. 1496'"),
    "o.textContent = '레벨 ' + fl(L);": _e(lambda i: f"o.textContent = '{_LV5[i]} ' + fl(L);"),
    '위에서 포켓몬을 고르면 결과가 여기 나와요.': (
        '在上方選擇寶可夢後，結果會顯示在這裡。', 'Elige un Pokémon arriba y el resultado aparecerá aquí.', 'Escolha um Pokémon acima e o resultado aparece aqui.',
        'Choisis un Pokémon ci-dessus et le résultat s’affichera ici.', 'Wähle oben ein Pokémon, dann erscheint das Ergebnis hier.'),
    '지금 CP를 넣어 주세요. 레벨을 알면 「레벨로」를 눌러도 돼요.': (
        '請輸入目前CP。知道等級的話，也可以按「用等級」。', 'Introduce los PC actuales. Si sabes el nivel, también puedes tocar «Por nivel».',
        'Digite os PC atuais. Se souber o nível, também pode tocar em “Por nível”.', 'Saisis les PC actuels. Si tu connais le niveau, tu peux aussi toucher « Par niveau ».',
        'Gib die aktuellen WP ein. Wenn du das Level kennst, kannst du auch „Nach Level“ antippen.'),
    "`${m.ko} ${iv.join('/')}로는 CP ${fmt(target)}이 나오지 않아요. 개체값이나 CP를 다시 확인해 주세요.`": (
        "`${m.ko} ${iv.join('/')} 不可能出現CP ${fmt(target)}。請再確認一次個體值或CP。`",
        "`${m.ko} ${iv.join('/')} no puede tener ${fmt(target)} PC. Revisa los IV o los PC.`",
        "`${m.ko} ${iv.join('/')} não pode ter ${fmt(target)} PC. Confira os IVs ou os PC.`",
        "`${m.ko} ${iv.join('/')} ne peut pas avoir ${fmt(target)} PC. Vérifie les IV ou les PC.`",
        "`${m.ko} ${iv.join('/')} kann nicht ${fmt(target)} WP haben. Prüf bitte IV oder WP noch einmal.`"),
    "'이 CP가 나오는 레벨이 여럿이에요: '": ("'有多個等級會出現這個CP：'", "'Varios niveles dan estos PC: '", "'Mais de um nível dá esses PC: '", "'Plusieurs niveaux donnent ces PC : '", "'Mehrere Level ergeben diese WP: '"),
    "· 레벨 <b>${fl(L0)}</b> · 일반 모습 CP <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · 메가 모습이 둘이라 각각 계산했어요' : ''}": (
        "· 等級 <b>${fl(L0)}</b> · 一般樣子的CP <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · 有兩種超級進化樣子，所以分別計算' : ''}",
        "· Nivel <b>${fl(L0)}</b> · PC en forma normal <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · Tiene dos formas mega, así que se calcula cada una' : ''}",
        "· Nível <b>${fl(L0)}</b> · PC na forma normal <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · Tem duas formas Mega, então cada uma foi calculada' : ''}",
        "· Niveau <b>${fl(L0)}</b> · PC en forme normale <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · Il a deux formes Méga, chacune est donc calculée' : ''}",
        "· Level <b>${fl(L0)}</b> · WP in normaler Form <b>${fmt(regCp)}</b>${m.megas.length > 1 ? ' · Es hat zwei Mega-Formen, beide wurden einzeln berechnet' : ''}"),
    "[['great', '슈퍼리그', 1500], ['ultra', '하이퍼리그', 2500], ['master', '마스터리그', null]]": _e(
        lambda i: f"[['great', '{_GL5[i]}', 1500], ['ultra', '{_UL5[i]}', 2500], ['master', '{_ML5[i]}', null]]"),
    '<span class="same">조정 없음</span><span>상한이 없어 메가진화한 CP 그대로</span>': (
        '<span class="same">不調整</span><span>沒有上限，維持超級進化後的CP</span>',
        '<span class="same">Sin ajuste</span><span>No hay límite: se mantienen los PC megaevolucionados</span>',
        '<span class="same">Sem ajuste</span><span>Não há limite: os PC da Megaevolução são mantidos</span>',
        '<span class="same">Aucun ajustement</span><span>Pas de limite : les PC de la Méga-Évolution sont conservés</span>',
        '<span class="same">Keine Anpassung</span><span>Kein Limit, die Mega-WP bleiben unverändert</span>'),
    '<small>레벨 ${fl(Lf)}</small>': _e(lambda i: '<small>' + _LV5[i] + ' ${fl(Lf)}</small>'),
    '<small>레벨 ${fl(L)}</small>': _e(lambda i: '<small>' + _LV5[i] + ' ${fl(L)}</small>'),
    '<span class="down">레벨 ${fl(Lf)} → ${fl(L)} 내려감</span><span>레벨 ${fl(L + 0.5)}이면 CP ${fmt(cp(f, iv, L + 0.5))} → 상한 초과</span>': (
        '<span class="down">等級 ${fl(Lf)} → ${fl(L)} 下降</span><span>等級 ${fl(L + 0.5)} 的話CP為 ${fmt(cp(f, iv, L + 0.5))} → 超過上限</span>',
        '<span class="down">Nivel ${fl(Lf)} → ${fl(L)} (baja)</span><span>En el nivel ${fl(L + 0.5)} tendría ${fmt(cp(f, iv, L + 0.5))} PC → supera el límite</span>',
        '<span class="down">Nível ${fl(Lf)} → ${fl(L)} (reduzido)</span><span>No nível ${fl(L + 0.5)} teria ${fmt(cp(f, iv, L + 0.5))} PC → acima do limite</span>',
        '<span class="down">Niveau ${fl(Lf)} → ${fl(L)} (abaissé)</span><span>Au niveau ${fl(L + 0.5)}, il aurait ${fmt(cp(f, iv, L + 0.5))} PC → limite dépassée</span>',
        '<span class="down">Level ${fl(Lf)} → ${fl(L)} gesenkt</span><span>Auf Level ${fl(L + 0.5)} wären es ${fmt(cp(f, iv, L + 0.5))} WP → über dem Limit</span>'),
    '<span class="same">조정 없음</span><span>메가진화한 CP가 이미 상한 아래</span>': (
        '<span class="same">不調整</span><span>超級進化後的CP已在上限以內</span>',
        '<span class="same">Sin ajuste</span><span>Los PC megaevolucionados ya están dentro del límite</span>',
        '<span class="same">Sem ajuste</span><span>Os PC da Megaevolução já estão dentro do limite</span>',
        '<span class="same">Aucun ajustement</span><span>Les PC de la Méga-Évolution sont déjà sous la limite</span>',
        '<span class="same">Keine Anpassung</span><span>Die Mega-WP liegen schon unter dem Limit</span>'),
    "이 개체값 메가 순위 <b>${r.tie ? '공동 ' : ''}${r.rank}위</b>/4,096": (
        "此個體值的超級進化排名 <b>${r.tie ? '並列' : ''}第${r.rank}名</b>/4,096",
        "Puesto mega de estos IV: <b>${r.rank}.º${r.tie ? ' (empate)' : ''}</b> de 4096",
        "Posição Mega destes IVs: <b>${r.rank}º${r.tie ? ' (empate)' : ''}</b> de 4.096",
        "Rang Méga de ces IV : <b>${r.rank}${r.tie ? ' (ex æquo)' : ''}</b>/4 096",
        "Mega-Rang dieser IV: <b>${r.rank}${r.tie ? ' (geteilt)' : ''}</b>/4.096"),
    "· 메가 1위 <b>${r.best.iv.join('/')}</b> · 일반 모습 1위 <b>${rr.best.iv.join('/')}</b>": (
        "· 超級進化第1名 <b>${r.best.iv.join('/')}</b> · 一般樣子第1名 <b>${rr.best.iv.join('/')}</b>",
        "· N.º 1 mega <b>${r.best.iv.join('/')}</b> · N.º 1 forma normal <b>${rr.best.iv.join('/')}</b>",
        "· 1º Mega <b>${r.best.iv.join('/')}</b> · 1º forma normal <b>${rr.best.iv.join('/')}</b>",
        "· Rang 1 Méga <b>${r.best.iv.join('/')}</b> · Rang 1 forme normale <b>${rr.best.iv.join('/')}</b>",
        "· Rang 1 Mega <b>${r.best.iv.join('/')}</b> · Rang 1 normale Form <b>${rr.best.iv.join('/')}</b>"),
    "'제한 없음'": _e(lambda i: f"'{_NOLIM5[i]}'"),
    "${f.types.join('·')} · 메가 종족값 공 ${f.atk} / 방 ${f.def} / 체 ${f.sta}": _e(
        lambda i: ("${f.types.join('・')} · 超級進化種族值 ", "${f.types.join(' · ')} · Estadísticas base de mega: ", "${f.types.join(' · ')} · Atributos base da Mega: ",
                   "${f.types.join(' · ')} · Stats de base de Méga : ", "${f.types.join(' · ')} · Mega-Basiswerte: ")[i]
        + _A5[i] + " ${f.atk} / " + _D5[i] + " ${f.def} / " + _HP5[i] + " ${f.sta}"),
    '<span>메가진화 직후 (레벨 ${fl(Lf)}, 리그 밖)</span>': (
        '<span>剛超級進化後（等級 ${fl(Lf)}，聯盟外）</span>', '<span>Recién megaevolucionado (nivel ${fl(Lf)}, fuera de las ligas)</span>',
        '<span>Logo após megaevoluir (nível ${fl(Lf)}, fora das ligas)</span>', '<span>Juste après la Méga-Évolution (niveau ${fl(Lf)}, hors ligues)</span>',
        '<span>Direkt nach der Mega-Entwicklung (Level ${fl(Lf)}, außerhalb der Ligen)</span>'),
    '<span class="rlab">최근</span>': ('<span class="rlab">最近</span>', '<span class="rlab">Recientes</span>', '<span class="rlab">Recentes</span>', '<span class="rlab">Récents</span>', '<span class="rlab">Zuletzt</span>'),
}

DESC = ('Pokémon GO Mega Evolution CP calculator for GO Battle League: enter IVs and current CP to see the adjusted CP and level in the Great, Ultra and Master League, with IV rank for the Mega form.',
        'ポケモンGOのメガシンカしたポケモンをGOバトルリーグに出すとCPがいくつに調整されるか。個体値と今のCPから、スーパーリーグ・ハイパーリーグ・マスターリーグのCPとレベル、メガ基準の個体値順位まで。',
        f'Pokémon GO 超級進化後的寶可夢參加{_GBL5[0]}時，CP會被調整成多少？輸入個體值和目前CP，即可得知{_GL5[0]}、{_UL5[0]}、{_ML5[0]}的CP與等級，以及以超級進化為準的個體值排名。',
        f'Calculadora de PC de megaevoluciones de Pokémon GO para la {_GBL5[1]}: introduce los IV y los PC actuales para ver los PC y el nivel ajustados en la {_GL5[1]}, la {_UL5[1]} y la {_ML5[1]}, con el puesto de IV de la forma mega.',
        f'Calculadora de PC de Megaevoluções do Pokémon GO para a {_GBL5[2]}: digite os IVs e os PC atuais para ver os PC e o nível ajustados na {_GL5[2]}, na {_UL5[2]} e na {_ML5[2]}, com a posição dos IVs da forma Mega.',
        f'Calculateur de PC des Méga-Évolutions de Pokémon GO pour la {_GBL5[3]} : saisis les IV et les PC actuels pour voir les PC et le niveau ajustés en {_GL5[3]}, {_UL5[3]} et {_ML5[3]}, avec le rang des IV de la forme Méga.',
        f'WP-Rechner für Mega-Entwicklungen in der {_GBL5[4]} von Pokémon GO: IV und aktuelle WP eingeben und die angepassten WP und das Level in {_GL5[4]}, {_UL5[4]} und {_ML5[4]} sehen – mit IV-Rang der Mega-Form.')
