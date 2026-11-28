# 메가 배틀리그 CP 계산기 /mega/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 내장 데이터(data.json)의 포켓몬·메가 폼·타입 이름은 extra에서 JSON째 바꾼다 — 게임 문구(_이름.py) 그대로
#   포켓몬 이름 = pokemon_name_XXXX, 메가·원시 폼 이름 = pokemon_name_XXXX_0001(메가)·0002(메가X)·0003(메가Y)·0004(원시)
#   게임 문구에 아직 없는 메가 폼(포켓몬 GO 미출시)은 영어 'Mega <영어 이름>' 그대로 둔다(일본어판도) → NO_GAME_TEXT에 모인다
#   리그 이름 = combat_great_league · combat_ultra_league · combat_master_league, 능력치 = general_attack · general_defense · general_hp
# 주소 ?mon= 은 번역판에서도 한국어·영어·일본어 이름을 받는다 — 한국어 이름은 \uXXXX로 적어 둔다(화면에는 안 나옴)
import json, re
from pathlib import Path
from ._이름 import by_key, pokemon

SRC_DIR = Path('C:/Users/user/OneDrive/바탕 화면/클로드/2_블로그/예전원고/메가리그CP')
FORM = {'TEMP_EVOLUTION_MEGA': (1, 'Mega', 'メガ', '{}', '{}'), 'TEMP_EVOLUTION_MEGA_X': (2, 'Mega X', 'メガＸ', '{} X', '{} X'),
        'TEMP_EVOLUTION_MEGA_Y': (3, 'Mega Y', 'メガＹ', '{} Y', '{} Y'), 'TEMP_EVOLUTION_PRIMAL': (4, 'Primal', 'ゲンシ', '{}', '{}')}
TYPE_KEYS = ['normal', 'fire', 'water', 'grass', 'electric', 'ice', 'fighting', 'poison', 'ground', 'flying', 'psychic', 'bug', 'rock',
             'ghost', 'dragon', 'dark', 'steel', 'fairy']
TYPES = {by_key(f'pokemon_type_{t}')[0]: by_key(f'pokemon_type_{t}')[1:] for t in TYPE_KEYS}
NO_GAME_TEXT = []   # 게임 문구에 없어 영어로 둔 메가 폼 이름

def _uesc(s):
    return ''.join(f'\\u{ord(c):04x}' for c in s)

def extra(src, li):
    raw = (SRC_DIR / 'data.json').read_text(encoding='utf-8')
    assert src.count(raw) == 1, 'mega: 내장 데이터를 못 찾음(만들기.py 다시 돌릴 것)'
    d = json.loads(raw)
    marks = {}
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

DESC = ('Pokémon GO Mega Evolution CP calculator for GO Battle League: enter IVs and current CP to see the adjusted CP and level in the Great, Ultra and Master League, with IV rank for the Mega form.',
        'ポケモンGOのメガシンカしたポケモンをGOバトルリーグに出すとCPがいくつに調整されるか。個体値と今のCPから、スーパーリーグ・ハイパーリーグ・マスターリーグのCPとレベル、メガ基準の個体値順位まで。')
