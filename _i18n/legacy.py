# 레거시 기술 명단 /legacy/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 포켓몬은 도감번호(pokemon_name_XXXX), 기술은 기술 번호(move_name_XXXX)로 게임 문구에서 찾는다 — 한국어 이름 대조 안 함
import json, re
from _i18n._이름 import by_key, names, game, CODES

TYPES = names('pokemon_type_')
PM, MV = names('pokemon_name_'), names('move_name_')
# 게임 APK 문구가 move_name_0487 에서 끊김. 0488은 PokeMiners Latest Remote 문구(English.txt·Japanese.txt, 2026-10-21)
MOVE_EXTRA = {488: ('Chilling Water', 'ひやみず')}
# 영어·일본어 게임 문구가 아직 없는 기술 — 지어내지 않는다. 게임 데이터 기술 id를 그대로 보이고 「확인 전」 표시
MOVE_PENDING = {490: 'BEAK_BLAST', 491: 'MIND_BLOWN', 494: 'GIGATON_HAMMER', 590: '#590'}
# 새 언어 5개(li 2~6): Latest Remote 문구(ChineseTraditional·Spanish·BrazilianPortuguese·French·German.txt, 2026-11-28 확인)의 move_name_0488이
# 다섯 언어 모두 영어 'Chilling Water' 그대로다 → 그 글자를 그대로 쓰고 「확인 전」 표시를 붙인다
MOVE_EXTRA_MORE = {488: 'Chilling Water'}
FORMS = {  # 폼 이름 게임 문구: pokedex_info_form_alolan·galarian(대문자라 첫 글자만 크게), form_therian
    '알로라': ('Alolan', 'アローラ'), '가라르': ('Galarian', 'ガラル'), '영물': ('Therian Forme', 'れいじゅうフォルム')}

def _move_name(m, li):
    num = m[8]
    if num in MOVE_EXTRA:
        return MOVE_EXTRA[num][li] if li < 2 else MOVE_EXTRA_MORE[num]
    if num in MOVE_PENDING:
        return MOVE_PENDING[num]
    tr = by_key('move_name_%04d' % num)[1 + li]
    assert tr, f'기술 {num} {m[0]} 게임 문구 없음'
    return ' '.join(tr.split())

def _form(ko, li):
    # li 2~6: 게임 문구 pokedex_info_form_alolan·galarian(대문자 → 지역 이름만 첫 글자 크게), form_therian
    if li < 2:
        return FORMS[ko][li]
    g = game(li)
    if ko == '영물':
        return ' '.join(g['form_therian'].split())
    v = ' '.join(g['pokedex_info_form_' + {'알로라': 'alolan', '가라르': 'galarian'}[ko]].split()).lower()
    return re.sub(r'(alola|galar)', lambda m: m.group(1).capitalize(), v)

def extra(src, li):
    a = src.index('const DATA = ') + len('const DATA = ')
    b = src.index(';\n', a)
    d = json.loads(src[a:b])
    pending = []
    for i, m in enumerate(d['moves']):
        m[0] = _move_name(m, li)
        m[1] = TYPES[m[1]][li]
        if m[8] in MOVE_PENDING or (li >= 2 and m[8] in MOVE_EXTRA_MORE):
            pending.append(i)
    for L in d['lines']:
        L['t'] = [TYPES[t][li] for t in L['t']]
        for s in L['s']:
            s[0] = ' '.join(by_key('pokemon_name_%04d' % s[2])[1 + li].split())
            s[1] = _form(s[1], li) if s[1] else ''
    src = src[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + src[b:]
    # 타입 색 표의 열쇠도 그 언어 타입 이름으로
    t0 = src.index('const TC = {'); t1 = src.index('};', t0)
    tc = src[t0:t1]
    for ko, tr in TYPES.items():
        tc = re.sub(rf'(?<![\w"]){ko}:', f'"{tr[li]}":', tc)
    src = src[:t0] + tc + src[t1:]
    # 「확인 전」은 한글 여부가 아니라 게임 문구가 없는 기술
    src = re.sub(r'const UNCHECKED = new Set\([^\n]*\);', f'const UNCHECKED = new Set({json.dumps(pending)});', src)
    # 영어는 대소문자, 일본어는 히라가나·가타카나 구분 없이 찾기. 새 언어(li 2~6)는 대소문자·악센트 구분 없이(é=e, ü=u)
    if li >= 2:
        src = src.replace('const S = { q:', 'const norm = (x) => x.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");\n  const S = { q:', 1)
    else:
        src = src.replace('const S = { q:', 'const norm = (x) => x.toLowerCase().replace(/[\\u3041-\\u3096]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 0x60));\n  const S = { q:', 1)
    src = src.replace('const q = S.q.trim();', 'const q = norm(S.q.trim());')
    src = src.replace('return namesOf(L).includes(q) || movesOf(L).some((i) => MOVES[i][0].includes(q));',
                      'return norm(namesOf(L)).includes(q) || movesOf(L).some((i) => norm(MOVES[i][0]).includes(q));')
    # 도구함 첫 화면도 같은 언어판으로
    lang = CODES[li]
    if li >= 2:   # 「뭘 키울까」로 넘기는 링크도 그 언어판으로(영어·일본어는 원본 스크립트가 고른다)
        src = src.replace('const PICK = ({ en: "/en/pick/", ja: "/ja/pick/" })[document.documentElement.lang] || "../pick/";', f'const PICK = "/{lang}/pick/";')
        assert f'const PICK = "/{lang}/pick/";' in src
    src = src.replace('class="home" href="../"', f'class="home" href="/{lang}/"').replace('<a href="../">도구함</a>', f'<a href="/{lang}/">도구함</a>')
    return src

def post(src, li):
    # 새 언어는 낱말이 길다 — 좁은 화면에서 정렬·수치 버튼 묶음이 칸을 넘으면 넘치지 말고 두 줄로 접히게(평소 모양은 그대로)
    if li >= 2:
        src = src.replace('</style>', '  .seg { max-width: 100%; } .seg button { white-space: normal; }\n</style>', 1)
    return src

def _ex(li):
    # 설명에 드는 예시: 뿔카노 → 거대코뿌리 암석포
    return PM['뿔카노'][li], PM['거대코뿌리'][li], MV['암석포'][li]
(RH_E, RP_E, RW_E), (RH_J, RP_J, RW_J) = _ex(0), _ex(1)

TABLE = {
    '<title>이로치수집가 레거시 기술 명단</title>': ('<title>Legacy Moves List · Shiny Collector Tools</title>', '<title>レガシーわざ一覧 · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">레거시</span>': ('<span class="here">Legacy</span>', '<span class="here">レガシー</span>'),
    '<h1>레거시 기술 명단</h1>': ('<h1>Legacy Moves List</h1>', '<h1>レガシーわざ一覧</h1>'),
    '>찾아보기<': ('>Search<', '>さがす<'),
    'placeholder="포켓몬 이름이나 기술 이름 (예: 뿔카노, 암석포)"': (f'placeholder="Pokémon or move name (e.g. {RH_E}, {RW_E})"', f'placeholder="ポケモン名かわざ名（例：{RH_J}、{RW_J}）"'),
    '"포켓몬 이름이나 기술 이름으로 찾기"': ('"Search by Pokémon or move name"', '"ポケモン名かわざ名でさがす"'),
    '"포켓몬 타입"': ('"Pokémon type"', '"ポケモンのタイプ"'),
    'aria-label="정렬"': ('aria-label="Sort"', 'aria-label="並べ替え"'),
    '>도감순<': ('>Pokédex order<', '>図鑑順<'),
    '>오래 안 나온 순<': ('>Longest wait first<', '>解禁から長い順<'),
    '"보여줄 수치"': ('"Stats to show"', '"表示する数値"'),
    '>레이드·체육관<': ('>Raids & Gyms<', '>レイド・ジム<'),
    '>트레이너 배틀<': ('>Trainer Battles<', '>トレーナーバトル<'),
    '>더 보기</button>': ('>Show more</button>', '>もっと見る</button>'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>레거시 기술, 영상으로 보기</b><span>진화 순서 하나로 성능이 갈립니다</span>': (
        '<b>Legacy moves on video (Korean)</b><span>One evolution at the right time changes everything</span>',
        '<b>レガシーわざを動画で（韓国語）</b><span>進化のタイミングひとつで性能が変わります</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>One-page summary (Korean)</b><span>Save it from the blog</span>',
        '<b>1枚でわかるまとめ（韓国語）</b><span>ブログで保存して見る</span>'),
    '>알아 두면 좋은 것<': ('>Good to know<', '>知っておくと便利なこと<'),
    '<b>진화하는 순간에 붙습니다</b><div>레거시 기술은 대부분 <b>진화시킬 때</b> 그 자리에서 붙어요. 뿔카노를 들고 있어도 암석포는 거대코뿌리가 돼야 생깁니다. 그래서 이벤트 기간이 지난 뒤에 진화시키면 못 받아요.</div>': (
        f'<b>Added when you evolve</b><div>Most legacy moves are added <b>the moment you evolve</b>. Even if you have a {RH_E}, {RW_E} only appears once it becomes {RP_E}. Evolve after the event ends and you won\'t get it.</div>',
        f'<b>進化した瞬間に覚えます</b><div>レガシーわざの多くは<b>進化させたとき</b>にその場で覚えます。{RH_J}を持っていても、{RW_J}は{RP_J}になってから。だからイベント期間が終わってから進化させてももらえません。</div>'),
    '<b>기술머신이 네 종류입니다</b><div>가방에 <b>기술머신노말 · 기술머신스페셜 · 대단한 기술머신노말 · 대단한 기술머신스페셜</b>이 따로 있어요. 레거시는 「대단한」 쪽으로만 배웁니다. 노말어택이면 노말, 스페셜 어택이면 스페셜이에요.</div>': (
        '<b>Four kinds of TMs</b><div>Your bag holds <b>Fast TM · Charged TM · Elite Fast TM · Elite Charged TM</b> separately. Legacy moves can only be learned with the “Elite” ones: Elite Fast TM for Fast Attacks, Elite Charged TM for Charged Attacks.</div>',
        '<b>わざマシンは4種類</b><div>バッグには<b>わざマシン ノーマル・わざマシン スペシャル・すごいわざマシン ノーマル・すごいわざマシン スペシャル</b>が別々にあります。レガシーわざは「すごい」ほうでしか覚えられません。ノーマルアタックならノーマル、スペシャルアタックならスペシャルです。</div>'),
    '<b>교환해도 기술은 그대로</b><div>교환하면 개체값만 다시 정해지고 <b>기술은 유지됩니다.</b> 그래서 개체값이 아쉬운 이로치는 이벤트 안에 진화시켜 레거시를 달아 두는 게 이득이에요.</div>': (
        '<b>Trading keeps the moves</b><div>When you trade, only the IVs are rerolled — <b>the moves stay.</b> So for a shiny with disappointing IVs, it pays to evolve it during the event and lock in the legacy move.</div>',
        '<b>交換してもわざはそのまま</b><div>交換すると個体値だけが決め直され、<b>わざはそのまま残ります。</b>だから個体値がいまひとつの色違いも、イベント中に進化させてレガシーわざを付けておくとお得です。</div>'),
    '<b>언제 풀렸는지도 적어 뒀어요</b><div>커뮤니티 데이·연말 총집편 같은 <b>이벤트로 나눠 준 날짜</b>는 마지막으로 풀린 날을 적었습니다. 오래됐을수록 다시 나오기까지 기다려야 한다는 뜻이에요. 2021년 6월보다 전부터 레거시인 것은 이벤트가 아니라 옛 기술 개편으로 남은 것이라 날짜가 없습니다.</div>': (
        '<b>When it was last available</b><div>For moves <b>handed out through events</b> like Community Day and the year-end recap Community Days, the last date is listed. The older it is, the longer the wait for a return. Moves that were already legacy before June 2021 are left over from old move rebalances, not events, so they have no date.</div>',
        '<b>いつ解禁されたかも書いています</b><div>コミュニティデイや年末のまとめイベントのように<b>イベントで配られた日付</b>は、最後に解禁された日を書きました。古いほど、次に出るまで待つことになります。2021年6月より前からレガシーのものは、イベントではなく昔のわざ調整で残ったものなので日付がありません。</div>'),
    '<b>도감에서 직접 확인돼요</b><div>도감 → 그 포켓몬 → <b>배틀 탭</b> 맨 아래에 「대단한 기술머신으로 배울 수 있는 기술」 칸이 있어요. 위력까지 적혀 있습니다.</div>': (
        '<b>Check it in the Pokédex</b><div>Pokédex → the Pokémon → at the bottom of the <b>BATTLE tab</b> there\'s an “ELITE TM ATTACKS” section, with power listed too.</div>',
        '<b>図鑑で直接確認できます</b><div>図鑑 → そのポケモン → <b>バトルタブ</b>のいちばん下に「すごいわざマシンで覚えるわざ」の欄があります。威力も書いてあります。</div>'),
    '이 포켓몬, <em>진화시키면</em> 뭘 배우지': ('What does it learn <em>when it evolves</em>?', 'このポケモン、<em>進化させると</em>何を覚える？'),
    '대단한 기술머신으로만 배울 수 있는 기술을 진화 한 줄씩 묶어 정리했습니다. 뿔카노를 찾아도 거대코뿌리가 암석포를 배운다는 게 같이 나와요. 위력과 에너지는 게임 데이터에 적힌 값 그대로입니다.': (
        f'Moves that can only be learned with Elite TMs, grouped by evolution line. Search for {RH_E} and you\'ll also see that {RP_E} learns {RW_E}. Power and energy are exactly as written in the game data.',
        f'すごいわざマシンでしか覚えられないわざを、進化の系列ごとにまとめました。{RH_J}で探しても、{RP_J}が{RW_J}を覚えることが一緒に出てきます。威力とエネルギーはゲームデータの値そのままです。'),
    '>도구함</a>': ('>Tools</a>', '>ツール</a>'),
    # 자주 묻는 질문(2차) — 위 「알아 두면 좋은 것」·about 문구에서만 가져옴. 기술 이름엔 타입을 같이 적는다
    '>자주 묻는 질문<': ('>Frequently asked questions<', '>よくある質問<'),
    '<summary>레거시 기술은 어떻게 배우나요?</summary><div>레거시 기술은 대부분 진화시킬 때 그 자리에서 붙어요. 뿔카노를 들고 있어도 암석포(바위 타입)는 거대코뿌리가 돼야 생깁니다. 이벤트 기간이 지난 뒤에 진화시키면 못 받고, 그 뒤에는 대단한 기술머신으로만 배웁니다. 노말어택이면 대단한 기술머신노말, 스페셜 어택이면 대단한 기술머신스페셜이에요.</div>': (
        f'<summary>How do you get a legacy move in Pokémon GO?</summary><div>Most legacy moves are added the moment you evolve. Even if you have a {RH_E}, {RW_E} ({TYPES["바위"][0]}-type) only appears once it becomes {RP_E}. Evolve after the event ends and you won\'t get it; after that it can only be learned with an Elite TM: Elite Fast TM for Fast Attacks, Elite Charged TM for Charged Attacks.</div>',
        f'<summary>レガシーわざはどうやって覚えますか？</summary><div>レガシーわざの多くは進化させたときにその場で覚えます。{RH_J}を持っていても、{RW_J}（{TYPES["바위"][1]}タイプ）は{RP_J}になってから。イベント期間が終わってから進化させてももらえず、そのあとはすごいわざマシンでしか覚えられません。ノーマルアタックならすごいわざマシン ノーマル、スペシャルアタックならすごいわざマシン スペシャルです。</div>'),
    '<summary>교환하면 레거시 기술이 사라지나요?</summary><div>교환하면 개체값만 다시 정해지고 기술은 유지됩니다. 그래서 개체값이 아쉬운 이로치는 이벤트 안에 진화시켜 레거시를 달아 두는 게 이득이에요.</div>': (
        '<summary>Does trading remove a legacy move?</summary><div>No. When you trade, only the IVs are rerolled — the moves stay. So for a shiny with disappointing IVs, it pays to evolve it during the event and lock in the legacy move.</div>',
        '<summary>交換するとレガシーわざは消えますか？</summary><div>交換すると個体値だけが決め直され、わざはそのまま残ります。だから個体値がいまひとつの色違いも、イベント中に進化させてレガシーわざを付けておくとお得です。</div>'),
    '<summary>기술마다 적힌 날짜는 무슨 뜻인가요?</summary><div>커뮤니티 데이·연말 총집편 같은 이벤트로 나눠 준 기술은 마지막으로 풀린 날을 적었습니다. 오래됐을수록 다시 나오기까지 기다려야 한다는 뜻이에요. 2021년 6월보다 전부터 레거시인 것은 이벤트가 아니라 옛 기술 개편으로 남은 것이라 날짜가 없습니다.</div>': (
        '<summary>What does the date on each move mean?</summary><div>For moves handed out through events like Community Day and the year-end recap Community Days, it is the last date the move was available. The older it is, the longer the wait for a return. Moves that were already legacy before June 2021 are left over from an old move rebalance, not an event, so they have no date.</div>',
        '<summary>わざごとの日付は何を表していますか？</summary><div>コミュニティデイや年末のまとめイベントのようにイベントで配られたわざは、最後に解禁された日を書きました。古いほど、次に出るまで待つことになります。2021年6月より前からレガシーのものは、イベントではなく昔のわざ調整で残ったものなので日付がありません。</div>'),
    '<summary>레거시 기술은 게임 안 어디에서 확인하나요?</summary><div>도감 → 그 포켓몬 → 배틀 탭 맨 아래에 「대단한 기술머신으로 배울 수 있는 기술」 칸이 있어요. 위력까지 적혀 있습니다.</div>': (
        '<summary>Where can you check legacy moves in the game?</summary><div>Pokédex → the Pokémon → at the bottom of the BATTLE tab there\'s an “ELITE TM ATTACKS” section, with power listed too.</div>',
        '<summary>レガシーわざはゲーム内のどこで確認できますか？</summary><div>図鑑 → そのポケモン → バトルタブのいちばん下に「すごいわざマシンで覚えるわざ」の欄があります。威力も書いてあります。</div>'),
    '${pk[0]} · 뭘 키울까에서 보기 ›': ('${pk[0]} · Open in “Which to Power Up?” ›', '${pk[0]} · 「どれを育てる？」で見る ›'),
    '풀린 날짜는 Serebii 커뮤니티 데이 전체 이력(재개최·연말 총집편 포함), "언제부터 레거시인지"는 PokeMiners 에 보관된 게임 데이터 240판(2021-06 ~ 현재)을 대조해 찾았습니다. 기술 한글명은 게임 안 한국어 문구를 그대로 썼어요. 게임에 새 기술이 추가되면 이 명단도 같이 갱신합니다. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        'Release dates come from Serebii\'s full Community Day history (including re-runs and year-end recaps); “legacy since when” was found by comparing 240 versions of the game data archived by PokeMiners (2021-06 to now). Pokémon and move names are the game\'s own English text. This list is updated when new moves are added. A fan-made tool, not affiliated with Nintendo or Niantic.',
        '解禁日はSerebiiのコミュニティデイ全履歴（再開催・年末のまとめイベントを含む）、「いつからレガシーか」はPokeMinersに保管されたゲームデータ240版（2021-06〜現在）を照らし合わせて調べました。ポケモン名・わざ名はゲーム内の日本語テキストのままです。ゲームに新しいわざが追加されたら、この一覧も更新します。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    'return "이번 달";': ('return "this month";', 'return "今月";'),
    'return `${mo}개월 전`;': ('return `${mo} mo ago`;', 'return `${mo}か月前`;'),
    'return m ? `${y}년 ${m}개월 전` : `${y}년 전`;': ('return m ? `${y} yr ${m} mo ago` : `${y} yr ago`;', 'return m ? `${y}年${m}か月前` : `${y}年前`;'),
    '`<span class="when">마지막으로 풀린 때 <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · 지금까지 ${w[2]}번` : ""}</span>`': (
        '`<span class="when">Last available <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · ${w[2]} times so far` : ""}</span>`',
        '`<span class="when">最後の解禁 <b>${w[1]}</b> <span class="ago">（${ago(w[1])}）</span>${w[2] > 1 ? ` · これまで${w[2]}回` : ""}</span>`'),
    '`<span class="when"><b>${w[1]}</b> ~ <b>${w[2]}</b> 사이에 레거시가 됐어요</span>`': (
        '`<span class="when">Became legacy between <b>${w[1]}</b> and <b>${w[2]}</b></span>`',
        '`<span class="when"><b>${w[1]}</b>〜<b>${w[2]}</b>のあいだにレガシーになりました</span>`'),
    '`<span class="when old">${OLDEST.slice(0, 4)}년 ${+OLDEST.slice(5, 7)}월 전부터 레거시예요 · 이벤트가 아니라 옛 기술 개편으로 남은 것</span>`': (
        '`<span class="when old">Legacy since before ${OLDEST.slice(0, 7)} · left over from an old move rebalance, not an event</span>`',
        '`<span class="when old">${OLDEST.slice(0, 4)}年${+OLDEST.slice(5, 7)}月より前からレガシー · イベントではなく昔のわざ調整で残ったもの</span>`'),
    '.join(" · ")} 이(가) 배워요</span>': ('.join(" · ")} can learn</span>', '.join(" · ")} が覚える</span>'),
    '대단한 기술머신${m[2] ? "스페셜" : "노말"}': ('${m[2] ? "Elite Charged TM" : "Elite Fast TM"}', '${m[2] ? "すごいわざマシン スペシャル" : "すごいわざマシン ノーマル"}'),
    "'<span class=\"chk\">한글명 확인 전</span>'": ("'<span class=\"chk\">name not in game text yet</span>'", "'<span class=\"chk\">名称未確認</span>'"),
    '`<span>위력 <b>${m[6]}</b></span><span>에너지 <b>${m[7]}</b></span>`': ('`<span>Power <b>${m[6]}</b></span><span>Energy <b>${m[7]}</b></span>`', '`<span>威力 <b>${m[6]}</b></span><span>エネルギー <b>${m[7]}</b></span>`'),
    '`<span>위력 <b>${m[3]}</b></span><span>${m[2] ? "에너지" : "에너지 회복"} <b>${m[4]}</b></span><span>시전 <b>${m[5]}</b>초</span>`': (
        '`<span>Power <b>${m[3]}</b></span><span>${m[2] ? "Energy" : "Energy gain"} <b>${m[4]}</b></span><span>Duration <b>${m[5]}</b>s</span>`',
        '`<span>威力 <b>${m[3]}</b></span><span>${m[2] ? "エネルギー" : "エネルギー回復"} <b>${m[4]}</b></span><span>発動 <b>${m[5]}</b>秒</span>`'),
    '[["", "전부"]': ('[["", "All"]', '[["", "すべて"]'),
    '`진화 <b>${r.length}</b>줄 · 레거시를 배우는 포켓몬 <b>${nmon}</b>마리 · 기술 <b>${npair}</b>개`': (
        '`<b>${r.length}</b> evolution lines · <b>${nmon}</b> Pokémon with legacy moves · <b>${npair}</b> moves`',
        '`進化の系列 <b>${r.length}</b> · レガシーわざを覚えるポケモン <b>${nmon}</b>匹 · わざ <b>${npair}</b>個`'),
    '찾는 이름이 없어요. 포켓몬 이름이나 기술 이름으로 찾아 보세요.': ('No match. Try a Pokémon or move name.', '見つかりませんでした。ポケモン名かわざ名でさがしてみてください。'),
    '`더 보기 (${r.length - S.limit}줄 남음)`': ('`Show more (${r.length - S.limit} lines left)`', '`もっと見る（残り${r.length - S.limit}系列）`'),
    '`Pokémon GO 게임 데이터(eliteQuickMove·eliteCinematicMove 전수) 기준 ${LINES.length}줄 · 기술 ${all}개. 위력·에너지·시전 시간은 데이터에 적힌 값 그대로입니다.`': (
        '`Based on every eliteQuickMove / eliteCinematicMove entry in the Pokémon GO game data: ${LINES.length} lines · ${all} moves. Power, energy and duration are exactly as written in the data.`',
        '`Pokémon GOのゲームデータ（eliteQuickMove・eliteCinematicMove全件）をもとに ${LINES.length}系列 · わざ${all}個。威力・エネルギー・発動時間はデータの値そのままです。`'),
}
DESC = ('Pokémon GO legacy moves list: every move learnable only with an Elite TM, grouped by evolution line, with when each was last available.',
        'ポケモンGOのレガシーわざ一覧。すごいわざマシンでしか覚えられないわざを進化の系列ごとにまとめ、最後に解禁された日も載せています。')

# ───────── 새 언어 5개 (2026-11-28): MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)} ─────────
# 게임 용어는 그 언어 게임 문구에서 읽는다: 포켓몬·기술·타입 이름, 기술머신 4종(item_move_reroll_*_name), 노말어택·스페셜 어택
# (pokedex_info_battle_*_header · tips_raid_tutorial_*_title), 커뮤니티 데이, 도감 배틀 탭·「대단한 기술머신으로 배울 수 있는 기술」 칸 제목.
# 게임 문구에 없는 말(레거시·개체값 IV·위력·에너지)은 직접 옮겼다 — 보고의 확인 필요 목록
from types import SimpleNamespace as _NS

def _terms(li):
    g = game(li); t = lambda k: ' '.join(g[k].split())
    rh, rp, rw = _ex(li)
    return _NS(rh=rh, rp=rp, rw=rw, rock=TYPES['바위'][li],
               ftm=t('item_move_reroll_fast_attack_name'), ctm=t('item_move_reroll_special_attack_name'),
               eftm=t('item_move_reroll_elite_fast_attack_name'), ectm=t('item_move_reroll_elite_special_attack_name'),
               fa=t('pokedex_info_battle_fast_header'), ca=t('pokedex_info_battle_charge_header'),
               fas=t('tips_raid_tutorial_fast_attack_title'), cas=t('tips_raid_tutorial_charged_attack_title'),
               cd=t('community_day_event_name'), dex=t('screen_title_pokedex'), bt=t('pokedex_info_battle_tab_title'), eh=t('pokedex_info_battle_elite_header'))
Z, E, P, F, D = (_terms(li) for li in range(2, 7))
_nb = lambda s: s.replace('<b>', '').replace('</b>', '')

def _k(frag):
    if frag in TABLE:
        return frag
    ks = [k for k in TABLE if frag in k]
    assert len(ks) == 1, (frag, ks)
    return ks[0]

# 「알아 두면 좋은 것」 본문 — 자주 묻는 질문 답(굵은 글씨만 뺀 같은 글)에도 쓴다
_R3 = ('交換只會重新決定個體值，<b>招式會保留。</b>所以個體值不理想的異色寶可夢，趁活動期間進化、先學會絕版招式比較划算。',
       'Al intercambiar solo se vuelven a determinar los IV: <b>los ataques se mantienen.</b> Por eso, a un variocolor con IV flojos te conviene evolucionarlo durante el evento y dejarle el ataque legacy.',
       'Na troca, só os IVs são redefinidos: <b>os ataques continuam.</b> Por isso, vale a pena evoluir durante o evento um Brilhante com IVs fracos e garantir o ataque legado.',
       'Lors d’un échange, seuls les IV sont redéfinis : <b>les attaques restent.</b> Pour un chromatique aux IV décevants, mieux vaut donc le faire évoluer pendant l’évènement pour lui donner l’attaque legacy.',
       'Beim Tauschen werden nur die IV neu festgelegt – <b>die Attacken bleiben.</b> Bei einem schillernden Pokémon mit schwachen IV lohnt es sich also, es während des Events zu entwickeln und die Legacy-Attacke zu sichern.')
_R4 = (f'像{Z.cd}、年末總集篇這類<b>透過活動發放的招式</b>，寫的是最後一次開放的日期。越久遠，代表要等越久才會再出現。2021年6月以前就是絕版的招式，是舊的招式調整留下來的，不是活動，所以沒有日期。',
       f'Para los ataques <b>repartidos en eventos</b> como el {E.cd} o el recopilatorio de fin de año, aparece la última fecha en que estuvieron disponibles. Cuanto más antigua, más toca esperar a que vuelvan. Los que ya eran legacy antes de junio de 2021 quedaron de antiguos reajustes de ataques, no de eventos, así que no tienen fecha.',
       f'Para os ataques <b>distribuídos em eventos</b>, como o {P.cd} e a recapitulação de fim de ano, aparece a última data em que estiveram disponíveis. Quanto mais antiga, mais é preciso esperar pela volta. Os que já eram legado antes de junho de 2021 sobraram de antigos rebalanceamentos de ataques, não de eventos, por isso não têm data.',
       f'Pour les attaques <b>distribuées lors d’évènements</b> comme la {F.cd} ou la récap de fin d’année, c’est la dernière date de disponibilité qui est indiquée. Plus elle est ancienne, plus il faudra attendre son retour. Celles qui étaient déjà legacy avant juin 2021 viennent d’anciens rééquilibrages d’attaques, pas d’évènements : elles n’ont donc pas de date.',
       f'Bei Attacken, die <b>über Events verteilt wurden</b> – etwa am {D.cd} oder beim Jahresrückblick –, steht das letzte Datum, an dem es sie gab. Je älter es ist, desto länger heißt es warten, bis sie wiederkommen. Was schon vor Juni 2021 Legacy war, stammt aus alten Attacken-Anpassungen und nicht aus Events und hat deshalb kein Datum.')
_R5 = (f'{Z.dex} → 那隻寶可夢 → <b>{Z.bt}分頁</b>最下面有「{Z.eh}」一欄，連威力都有寫。',
       f'Pokédex → ese Pokémon → al final de la <b>pestaña {E.bt}</b> está la sección «{E.eh}», con la potencia incluida.',
       f'Pokédex → o Pokémon → no fim da <b>aba {P.bt}</b> fica a seção “{P.eh}”, com o poder indicado.',
       f'Pokédex → le Pokémon → tout en bas de l’<b>onglet {F.bt}</b> se trouve la section « {F.eh} », puissance comprise.',
       f'Pokédex → das Pokémon → ganz unten im <b>Tab {D.bt}</b> steht der Abschnitt „{D.eh}“, inklusive Stärke.')

MORE = {_k(k): v for k, v in {
    '<title>이로치수집가 레거시 기술 명단</title>': (
        '<title>絕版招式一覽 · 異色收藏家工具箱</title>', '<title>Lista de ataques legacy · Shiny Collector Tools</title>', '<title>Lista de ataques legado · Shiny Collector Tools</title>',
        '<title>Liste des attaques legacy · Shiny Collector Tools</title>', '<title>Liste der Legacy-Attacken · Shiny Collector Tools</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('寶可夢GO <b>異色收藏家</b> 工具箱',) + ('Pokémon GO <b>Shiny Collector</b> Tools',) * 4,
    '포켓몬고 <b>이로치 수집가</b>': ('寶可夢GO <b>異色收藏家</b>',) + ('Pokémon GO <b>Shiny Collector</b>',) * 4,
    '<span class="here">레거시</span>': ('<span class="here">絕版招式</span>', '<span class="here">Legacy</span>', '<span class="here">Legado</span>', '<span class="here">Legacy</span>', '<span class="here">Legacy</span>'),
    '<h1>레거시 기술 명단</h1>': ('<h1>絕版招式一覽</h1>', '<h1>Lista de ataques legacy</h1>', '<h1>Lista de ataques legado</h1>', '<h1>Liste des attaques legacy</h1>', '<h1>Liste der Legacy-Attacken</h1>'),
    '>찾아보기<': ('>搜尋<', '>Buscar<', '>Buscar<', '>Chercher<', '>Suche<'),
    'placeholder="포켓몬 이름이나 기술 이름': (
        f'placeholder="寶可夢或招式名稱（例：{Z.rh}、{Z.rw}）"', f'placeholder="Pokémon o ataque (p. ej. {E.rh}, {E.rw})"', f'placeholder="Pokémon ou ataque (ex.: {P.rh}, {P.rw})"',
        f'placeholder="Pokémon ou attaque (ex. : {F.rh}, {F.rw})"', f'placeholder="Pokémon oder Attacke (z. B. {D.rh}, {D.rw})"'),
    '"포켓몬 이름이나 기술 이름으로 찾기"': ('"用寶可夢或招式名稱搜尋"', '"Buscar por nombre de Pokémon o de ataque"', '"Buscar por nome de Pokémon ou de ataque"', '"Chercher par nom de Pokémon ou d’attaque"', '"Nach Pokémon- oder Attackenname suchen"'),
    '"포켓몬 타입"': ('"寶可夢屬性"', '"Tipo de Pokémon"', '"Tipo de Pokémon"', '"Type de Pokémon"', '"Pokémon-Typ"'),
    'aria-label="정렬"': ('aria-label="排序"', 'aria-label="Ordenar"', 'aria-label="Ordenar"', 'aria-label="Trier"', 'aria-label="Sortieren"'),
    '>도감순<': ('>圖鑑順序<', '>Orden de Pokédex<', '>Ordem da Pokédex<', '>Ordre du Pokédex<', '>Pokédex-Reihenfolge<'),
    '>오래 안 나온 순<': ('>最久沒開放<', '>Más tiempo sin volver<', '>Mais tempo sem voltar<', '>Les plus anciennes<', '>Am längsten her<'),
    '"보여줄 수치"': ('"顯示的數值"', '"Valores que se muestran"', '"Valores exibidos"', '"Valeurs affichées"', '"Angezeigte Werte"'),
    '>레이드·체육관<': ('>團體戰・道館<', '>Incursión/Gimnasio<', '>Reides e Ginásios<', '>Raids et Arènes<', '>Raids & Arenen<'),
    '>트레이너 배틀<': ('>訓練家對戰<', '>Combates de Entrenador<', '>Batalhas de Treinador<', '>Combats de Dresseurs<', '>Trainerkämpfe<'),
    '>더 보기</button>': ('>顯示更多</button>', '>Ver más</button>', '>Ver mais</button>', '>Voir plus</button>', '>Mehr anzeigen</button>'),
    'aria-label="더 보기"': ('aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    '<b>레거시 기술, 영상으로 보기</b>': (
        '<b>用影片看絕版招式（韓語）</b><span>進化的時機決定強弱</span>',
        '<b>Ataques legacy en vídeo (en coreano)</b><span>Evolucionar en el momento justo lo cambia todo</span>',
        '<b>Ataques legado em vídeo (em coreano)</b><span>Evoluir na hora certa muda tudo</span>',
        '<b>Les attaques legacy en vidéo (en coréen)</b><span>Faire évoluer au bon moment change tout</span>',
        '<b>Legacy-Attacken im Video (Koreanisch)</b><span>Der richtige Zeitpunkt der Entwicklung entscheidet</span>'),
    '<b>한 장으로 보는 정리</b>': (
        '<b>一張圖整理（韓語）</b><span>到部落格存下來看</span>', '<b>Resumen en una página (en coreano)</b><span>Guárdalo desde el blog</span>',
        '<b>Resumo em uma página (em coreano)</b><span>Salve pelo blog</span>', '<b>Résumé en une page (en coréen)</b><span>À enregistrer depuis le blog</span>',
        '<b>Übersicht auf einer Seite (Koreanisch)</b><span>Im Blog speichern</span>'),
    '>알아 두면 좋은 것<': ('>值得知道的事<', '>Conviene saber<', '>Bom saber<', '>Bon à savoir<', '>Gut zu wissen<'),
    '<b>진화하는 순간에 붙습니다</b>': (
        f'<b>進化的瞬間學會</b><div>絕版招式大多是在<b>進化的時候</b>當場學會。就算有{Z.rh}，{Z.rw}也要進化成{Z.rp}才會出現。所以活動結束後才進化就拿不到了。</div>',
        f'<b>Se aprende al evolucionar</b><div>La mayoría de los ataques legacy se aprenden <b>en el momento de evolucionar</b>. Aunque tengas un {E.rh}, {E.rw} solo aparece cuando se convierte en {E.rp}. Por eso, si evolucionas cuando el evento ya terminó, no lo recibes.</div>',
        f'<b>Aprendido ao evoluir</b><div>A maioria dos ataques legado é aprendida <b>no momento da evolução</b>. Mesmo que você tenha um {P.rh}, {P.rw} só aparece quando ele vira {P.rp}. Por isso, se evoluir depois que o evento acabar, você não recebe.</div>',
        f'<b>Apprise au moment de l’évolution</b><div>La plupart des attaques legacy s’apprennent <b>au moment où tu fais évoluer</b> le Pokémon. Même si tu as un {F.rh}, {F.rw} n’apparaît qu’une fois devenu {F.rp}. Si tu le fais évoluer après la fin de l’évènement, tu ne l’obtiens donc pas.</div>',
        f'<b>Wird beim Entwickeln erlernt</b><div>Die meisten Legacy-Attacken werden <b>im Moment der Entwicklung</b> erlernt. Auch wenn du ein {D.rh} hast, gibt es {D.rw} erst, wenn es zu {D.rp} wird. Entwickelst du also erst nach dem Event, bekommst du sie nicht.</div>'),
    '<b>기술머신이 네 종류입니다</b>': (
        f'<b>招式學習器有四種</b><div>背包裡分別有<b>{Z.ftm} · {Z.ctm} · {Z.eftm} · {Z.ectm}</b>。絕版招式只能用「厲害」的那兩種學會：{Z.fa}用{Z.eftm}，{Z.ca}用{Z.ectm}。</div>',
        f'<b>Hay cuatro tipos de MT</b><div>En la mochila están por separado <b>{E.ftm} · {E.ctm} · {E.eftm} · {E.ectm}</b>. Los ataques legacy solo se aprenden con las «élite»: {E.eftm} para {E.fas}, {E.ectm} para {E.cas}.</div>',
        f'<b>São quatro tipos de MT</b><div>Na bolsa ficam separados <b>{P.ftm} · {P.ctm} · {P.eftm} · {P.ectm}</b>. Ataques legado só são aprendidos com os “elite”: {P.eftm} para {P.fas}, {P.ectm} para {P.cas}.</div>',
        f'<b>Il existe quatre sortes de CT</b><div>Dans le sac, on trouve séparément <b>{F.ftm} · {F.ctm} · {F.eftm} · {F.ectm}</b>. Les attaques legacy ne s’apprennent qu’avec celles « d’élite » : {F.eftm} pour les {F.fas}, {F.ectm} pour les {F.cas}.</div>',
        f'<b>Es gibt vier Arten von TMs</b><div>Im Beutel liegen getrennt <b>{D.ftm} · {D.ctm} · {D.eftm} · {D.ectm}</b>. Legacy-Attacken lassen sich nur mit den „Top“-TMs erlernen: {D.eftm} für {D.fas}, {D.ectm} für {D.cas}.</div>'),
    '<b>교환해도 기술은 그대로</b>': tuple(f'<b>{h}</b><div>{b}</div>' for h, b in zip(
        ('交換後招式不變', 'El intercambio conserva los ataques', 'A troca mantém os ataques', 'L’échange conserve les attaques', 'Beim Tausch bleiben die Attacken'), _R3)),
    '<b>언제 풀렸는지도 적어 뒀어요</b>': tuple(f'<b>{h}</b><div>{b}</div>' for h, b in zip(
        ('也寫了最後開放的時間', 'También indica cuándo estuvo disponible', 'Também mostra quando esteve disponível', 'La dernière disponibilité est indiquée', 'Auch das letzte Datum steht dabei'), _R4)),
    '<b>도감에서 직접 확인돼요</b>': tuple(f'<b>{h}</b><div>{b}</div>' for h, b in zip(
        ('可以在圖鑑直接確認', 'Se puede ver en la Pokédex', 'Dá para conferir na Pokédex', 'À vérifier dans le Pokédex', 'Im Pokédex nachsehen'), _R5)),
    '이 포켓몬, <em>진화시키면</em> 뭘 배우지': ('這隻寶可夢<em>進化後</em>會學會什麼', '¿Qué aprende <em>al evolucionar</em>?', 'O que ele aprende <em>ao evoluir</em>?', 'Qu’apprend-il <em>en évoluant</em> ?', 'Was lernt es <em>beim Entwickeln</em>?'),
    '대단한 기술머신으로만 배울 수 있는 기술을 진화 한 줄씩': (
        f'把只能用厲害招式學習器學會的招式，按進化系列整理在一起。搜尋{Z.rh}，也會一起顯示{Z.rp}能學會{Z.rw}。威力和能量都是遊戲資料裡的原始數值。',
        f'Los ataques que solo se aprenden con MT élite, agrupados por línea evolutiva. Busca {E.rh} y verás también que {E.rp} aprende {E.rw}. La potencia y la energía son tal cual figuran en los datos del juego.',
        f'Os ataques que só podem ser aprendidos com MT elite, agrupados por linha evolutiva. Busque {P.rh} e você também verá que {P.rp} aprende {P.rw}. Poder e energia são exatamente os valores dos dados do jogo.',
        f'Les attaques qui ne s’apprennent qu’avec une CT d’élite, regroupées par lignée d’évolution. Cherche {F.rh} et tu verras aussi que {F.rp} apprend {F.rw}. La puissance et l’énergie sont exactement celles des données du jeu.',
        f'Attacken, die sich nur mit Top-TMs erlernen lassen, nach Entwicklungsreihe gruppiert. Suche nach {D.rh}, und du siehst auch, dass {D.rp} {D.rw} lernt. Stärke und Energie stammen unverändert aus den Spieldaten.'),
    '>도구함</a>': ('>工具箱</a>', '>Herramientas</a>', '>Ferramentas</a>', '>Outils</a>', '>Tools</a>'),
    '>자주 묻는 질문<': ('>常見問題<', '>Preguntas frecuentes<', '>Perguntas frequentes<', '>Questions fréquentes<', '>Häufige Fragen<'),
    '<summary>레거시 기술은 어떻게 배우나요?</summary>': (
        f'<summary>絕版招式要怎麼學會？</summary><div>絕版招式大多是在進化的時候當場學會。就算有{Z.rh}，{Z.rw}（{Z.rock}屬性）也要進化成{Z.rp}才會出現。活動結束後才進化就拿不到，之後只能用厲害招式學習器學會：{Z.fa}用{Z.eftm}，{Z.ca}用{Z.ectm}。</div>',
        f'<summary>¿Cómo se consigue un ataque legacy en Pokémon GO?</summary><div>La mayoría de los ataques legacy se aprenden en el momento de evolucionar. Aunque tengas un {E.rh}, {E.rw} (tipo {E.rock}) solo aparece cuando se convierte en {E.rp}. Si evolucionas cuando el evento ya terminó, no lo recibes; después solo se aprende con una MT élite: {E.eftm} para {E.fas}, {E.ectm} para {E.cas}.</div>',
        f'<summary>Como conseguir um ataque legado no Pokémon GO?</summary><div>A maioria dos ataques legado é aprendida no momento da evolução. Mesmo que você tenha um {P.rh}, {P.rw} (tipo {P.rock}) só aparece quando ele vira {P.rp}. Se evoluir depois que o evento acabar, você não recebe; depois disso, só com MT elite: {P.eftm} para {P.fas}, {P.ectm} para {P.cas}.</div>',
        f'<summary>Comment obtenir une attaque legacy dans Pokémon GO ?</summary><div>La plupart des attaques legacy s’apprennent au moment où tu fais évoluer le Pokémon. Même si tu as un {F.rh}, {F.rw} (type {F.rock}) n’apparaît qu’une fois devenu {F.rp}. Si tu le fais évoluer après la fin de l’évènement, tu ne l’obtiens pas ; ensuite, elle ne s’apprend qu’avec une CT d’élite : {F.eftm} pour les {F.fas}, {F.ectm} pour les {F.cas}.</div>',
        f'<summary>Wie bekommt man eine Legacy-Attacke in Pokémon GO?</summary><div>Die meisten Legacy-Attacken werden im Moment der Entwicklung erlernt. Auch wenn du ein {D.rh} hast, gibt es {D.rw} (Typ {D.rock}) erst, wenn es zu {D.rp} wird. Entwickelst du erst nach dem Event, bekommst du sie nicht; danach geht es nur noch mit einer Top-TM: {D.eftm} für {D.fas}, {D.ectm} für {D.cas}.</div>'),
    '<summary>교환하면 레거시 기술이 사라지나요?</summary>': tuple(f'<summary>{h}</summary><div>{_nb(b)}</div>' for h, b in zip(
        ('交換後絕版招式會消失嗎？', '¿Se pierde el ataque legacy al intercambiar?', 'A troca remove o ataque legado?', 'L’échange fait-il perdre l’attaque legacy ?', 'Geht die Legacy-Attacke beim Tausch verloren?'), _R3)),
    '<summary>기술마다 적힌 날짜는 무슨 뜻인가요?</summary>': tuple(f'<summary>{h}</summary><div>{_nb(b)}</div>' for h, b in zip(
        ('每個招式上的日期是什麼意思？', '¿Qué significa la fecha de cada ataque?', 'O que significa a data em cada ataque?', 'Que signifie la date indiquée pour chaque attaque ?', 'Was bedeutet das Datum bei jeder Attacke?'), _R4)),
    '<summary>레거시 기술은 게임 안 어디에서 확인하나요?</summary>': tuple(f'<summary>{h}</summary><div>{_nb(b)}</div>' for h, b in zip(
        ('絕版招式在遊戲裡哪裡可以確認？', '¿Dónde se ven los ataques legacy dentro del juego?', 'Onde conferir os ataques legado dentro do jogo?', 'Où vérifier les attaques legacy dans le jeu ?', 'Wo sieht man Legacy-Attacken im Spiel?'), _R5)),
    '${pk[0]} · 뭘 키울까에서 보기 ›': ('${pk[0]} · 在「該培養哪隻？」查看 ›', '${pk[0]} · Ver en «¿A cuál dar más poder?» ›', '${pk[0]} · Ver em “Qual fortalecer?” ›', '${pk[0]} · Voir dans « Lequel recharger ? » ›', '${pk[0]} · In „Welches lohnt sich?“ ansehen ›'),
    '풀린 날짜는 Serebii 커뮤니티 데이 전체 이력': (
        f'開放日期取自Serebii的{Z.cd}完整紀錄（含復刻與年末總集篇），「從什麼時候開始是絕版」則是比對PokeMiners保存的240版遊戲資料（2021-06～現在）找出來的。寶可夢與招式名稱直接使用遊戲內的繁體中文文字。遊戲新增招式時，這份一覽也會一起更新。本工具為粉絲自製，與任天堂、Niantic無關。',
        f'Las fechas salen del historial completo del {E.cd} de Serebii (incluidas repeticiones y recopilatorios de fin de año); «legacy desde cuándo» se obtuvo comparando 240 versiones de los datos del juego archivadas por PokeMiners (2021-06 hasta hoy). Los nombres de Pokémon y ataques son los del propio juego en español. La lista se actualiza cuando el juego añade ataques nuevos. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
        f'As datas vêm do histórico completo do {P.cd} do Serebii (incluindo reedições e recapitulações de fim de ano); “legado desde quando” foi apurado comparando 240 versões dos dados do jogo arquivadas pelo PokeMiners (2021-06 até hoje). Os nomes de Pokémon e ataques são os do próprio jogo em português. A lista é atualizada quando o jogo ganha ataques novos. Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic.',
        f'Les dates viennent de l’historique complet des {F.cd} de Serebii (rééditions et récaps de fin d’année comprises) ; « legacy depuis quand » a été établi en comparant 240 versions des données du jeu archivées par PokeMiners (2021-06 à aujourd’hui). Les noms de Pokémon et d’attaques sont ceux du jeu en français. La liste est mise à jour quand le jeu ajoute de nouvelles attaques. Outil de fans, sans lien avec Nintendo ni Niantic.',
        f'Die Daten stammen aus Serebiis vollständiger {D.cd}-Historie (inklusive Wiederholungen und Jahresrückblicken); „Legacy seit wann“ wurde durch den Vergleich von 240 bei PokeMiners archivierten Versionen der Spieldaten ermittelt (2021-06 bis heute). Pokémon- und Attackennamen sind die deutschen Texte aus dem Spiel. Die Liste wird aktualisiert, wenn neue Attacken ins Spiel kommen. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    'return "이번 달";': ('return "本月";', 'return "este mes";', 'return "este mês";', 'return "ce mois-ci";', 'return "diesen Monat";'),
    'return `${mo}개월 전`;': ('return `${mo}個月前`;', 'return `hace ${mo} ${mo === 1 ? "mes" : "meses"}`;', 'return `há ${mo} ${mo === 1 ? "mês" : "meses"}`;', 'return `il y a ${mo} mois`;', 'return `vor ${mo} ${mo === 1 ? "Monat" : "Monaten"}`;'),
    'return m ? `${y}년 ${m}개월 전` : `${y}년 전`;': (
        'return m ? `${y}年${m}個月前` : `${y}年前`;',
        'return `hace ${y} ${y === 1 ? "año" : "años"}` + (m ? ` y ${m} ${m === 1 ? "mes" : "meses"}` : "");',
        'return `há ${y} ${y === 1 ? "ano" : "anos"}` + (m ? ` e ${m} ${m === 1 ? "mês" : "meses"}` : "");',
        'return `il y a ${y} ${y === 1 ? "an" : "ans"}` + (m ? ` et ${m} mois` : "");',
        'return `vor ${y} ${y === 1 ? "Jahr" : "Jahren"}` + (m ? ` und ${m} ${m === 1 ? "Monat" : "Monaten"}` : "");'),
    '<span class="when">마지막으로 풀린 때': (
        '`<span class="when">最後開放 <b>${w[1]}</b> <span class="ago">（${ago(w[1])}）</span>${w[2] > 1 ? ` · 至今${w[2]}次` : ""}</span>`',
        '`<span class="when">Última vez <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · ${w[2]} veces hasta ahora` : ""}</span>`',
        '`<span class="when">Última vez <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · ${w[2]} vezes até agora` : ""}</span>`',
        '`<span class="when">Dernière fois <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · ${w[2]} fois jusqu’ici` : ""}</span>`',
        '`<span class="when">Zuletzt <b>${w[1]}</b> <span class="ago">(${ago(w[1])})</span>${w[2] > 1 ? ` · bisher ${w[2]}-mal` : ""}</span>`'),
    '사이에 레거시가 됐어요</span>`': (
        '`<span class="when"><b>${w[1]}</b> ～ <b>${w[2]}</b> 之間成為絕版</span>`',
        '`<span class="when">Pasó a ser legacy entre <b>${w[1]}</b> y <b>${w[2]}</b></span>`',
        '`<span class="when">Virou legado entre <b>${w[1]}</b> e <b>${w[2]}</b></span>`',
        '`<span class="when">Devenue legacy entre <b>${w[1]}</b> et <b>${w[2]}</b></span>`',
        '`<span class="when">Wurde zwischen <b>${w[1]}</b> und <b>${w[2]}</b> zu Legacy</span>`'),
    '<span class="when old">': (
        '`<span class="when old">${OLDEST.slice(0, 4)}年${+OLDEST.slice(5, 7)}月以前就是絕版 · 不是活動，而是舊的招式調整留下來的</span>`',
        '`<span class="when old">Legacy desde antes de ${OLDEST.slice(0, 7)} · quedó de un antiguo reajuste de ataques, no de un evento</span>`',
        '`<span class="when old">Legado desde antes de ${OLDEST.slice(0, 7)} · sobrou de um antigo rebalanceamento de ataques, não de um evento</span>`',
        '`<span class="when old">Legacy depuis avant ${OLDEST.slice(0, 7)} · vient d’un ancien rééquilibrage d’attaques, pas d’un évènement</span>`',
        '`<span class="when old">Legacy seit vor ${OLDEST.slice(0, 7)} · stammt aus einer alten Attacken-Anpassung, nicht aus einem Event</span>`'),
    '.join(" · ")} 이(가) 배워요</span>': (
        '.join(" · ")} 可學會</span>', '.join(" · ")} ${who.length > 1 ? "pueden" : "puede"} aprender</span>', '.join(" · ")} ${who.length > 1 ? "podem" : "pode"} aprender</span>',
        '.join(" · ")} ${who.length > 1 ? "peuvent" : "peut"} apprendre</span>', '.join(" · ")} ${who.length > 1 ? "können" : "kann"} lernen</span>'),
    '대단한 기술머신${m[2] ? "스페셜" : "노말"}': tuple('${m[2] ? "%s" : "%s"}' % (t.ectm, t.eftm) for t in (Z, E, P, F, D)),
    "'<span class=\"chk\">한글명 확인 전</span>'": tuple("'<span class=\"chk\">%s</span>'" % x for x in ('名稱未確認', 'nombre sin confirmar', 'nome não confirmado', 'nom non confirmé', 'Name unbestätigt')),
    '`<span>위력 <b>${m[6]}</b></span><span>에너지 <b>${m[7]}</b></span>`': tuple(
        '`<span>%s <b>${m[6]}</b></span><span>%s <b>${m[7]}</b></span>`' % x for x in (('威力', '能量'), ('Potencia', 'Energía'), ('Poder', 'Energia'), ('Puissance', 'Énergie'), ('Stärke', 'Energie'))),
    '<span>시전 <b>${m[5]}</b>초</span>`': (
        '`<span>威力 <b>${m[3]}</b></span><span>${m[2] ? "能量" : "能量回復"} <b>${m[4]}</b></span><span>施放 <b>${m[5]}</b>秒</span>`',
        '`<span>Potencia <b>${m[3]}</b></span><span>${m[2] ? "Energía" : "Energía ganada"} <b>${m[4]}</b></span><span>Duración <b>${m[5]}</b> s</span>`',
        '`<span>Poder <b>${m[3]}</b></span><span>${m[2] ? "Energia" : "Energia ganha"} <b>${m[4]}</b></span><span>Duração <b>${m[5]}</b> s</span>`',
        '`<span>Puissance <b>${m[3]}</b></span><span>${m[2] ? "Énergie" : "Énergie gagnée"} <b>${m[4]}</b></span><span>Durée <b>${m[5]}</b> s</span>`',
        '`<span>Stärke <b>${m[3]}</b></span><span>${m[2] ? "Energie" : "Energiegewinn"} <b>${m[4]}</b></span><span>Dauer <b>${m[5]}</b> s</span>`'),
    '[["", "전부"]': ('[["", "全部"]', '[["", "Todos"]', '[["", "Todos"]', '[["", "Tous"]', '[["", "Alle"]'),
    '`진화 <b>${r.length}</b>줄': (
        '`進化系列 <b>${r.length}</b> · 可學絕版招式的寶可夢 <b>${nmon}</b>隻 · 招式 <b>${npair}</b>個`',
        '`<b>${r.length}</b> líneas evolutivas · <b>${nmon}</b> Pokémon con ataques legacy · <b>${npair}</b> ataques`',
        '`<b>${r.length}</b> linhas evolutivas · <b>${nmon}</b> Pokémon com ataques legado · <b>${npair}</b> ataques`',
        '`<b>${r.length}</b> lignées d’évolution · <b>${nmon}</b> Pokémon avec attaques legacy · <b>${npair}</b> attaques`',
        '`<b>${r.length}</b> Entwicklungsreihen · <b>${nmon}</b> Pokémon mit Legacy-Attacken · <b>${npair}</b> Attacken`'),
    '찾는 이름이 없어요.': ('找不到這個名稱。請用寶可夢或招式名稱搜尋。', 'Sin resultados. Prueba con el nombre de un Pokémon o de un ataque.', 'Nada encontrado. Tente o nome de um Pokémon ou de um ataque.',
                    'Aucun résultat. Essaie un nom de Pokémon ou d’attaque.', 'Nichts gefunden. Versuch es mit einem Pokémon- oder Attackennamen.'),
    '`더 보기 (${r.length - S.limit}줄 남음)`': ('`顯示更多（還有${r.length - S.limit}個系列）`', '`Ver más (quedan ${r.length - S.limit} líneas)`', '`Ver mais (faltam ${r.length - S.limit} linhas)`',
                                            '`Voir plus (${r.length - S.limit} lignées restantes)`', '`Mehr anzeigen (noch ${r.length - S.limit} Reihen)`'),
    '`Pokémon GO 게임 데이터(eliteQuickMove': (
        '`依據Pokémon GO遊戲資料（eliteQuickMove・eliteCinematicMove全部項目）：${LINES.length}個系列 · 招式${all}個。威力、能量、施放時間都是資料裡的原始數值。`',
        '`Según todas las entradas eliteQuickMove / eliteCinematicMove de los datos de Pokémon GO: ${LINES.length} líneas · ${all} ataques. Potencia, energía y duración son tal cual figuran en los datos.`',
        '`Com base em todas as entradas eliteQuickMove / eliteCinematicMove dos dados do Pokémon GO: ${LINES.length} linhas · ${all} ataques. Poder, energia e duração são exatamente os valores dos dados.`',
        '`D’après toutes les entrées eliteQuickMove / eliteCinematicMove des données de Pokémon GO : ${LINES.length} lignées · ${all} attaques. Puissance, énergie et durée sont exactement celles des données.`',
        '`Grundlage: alle eliteQuickMove-/eliteCinematicMove-Einträge der Pokémon-GO-Spieldaten – ${LINES.length} Reihen · ${all} Attacken. Stärke, Energie und Dauer stammen unverändert aus den Daten.`'),
}.items()}
DESC = DESC + (
    '寶可夢GO絕版招式一覽：把只能用厲害招式學習器學會的招式按進化系列整理，並列出每個招式最後開放的日期。',
    'Lista de ataques legacy de Pokémon GO: todos los ataques que solo se aprenden con una MT élite, agrupados por línea evolutiva y con la última fecha en que estuvieron disponibles.',
    'Lista de ataques legado do Pokémon GO: todos os ataques que só podem ser aprendidos com MT elite, agrupados por linha evolutiva e com a última data em que estiveram disponíveis.',
    'Liste des attaques legacy de Pokémon GO : toutes les attaques qui ne s’apprennent qu’avec une CT d’élite, regroupées par lignée d’évolution, avec leur dernière date de disponibilité.',
    'Liste der Legacy-Attacken in Pokémon GO: alle Attacken, die sich nur mit einer Top-TM erlernen lassen, nach Entwicklungsreihe gruppiert und mit dem Datum, an dem es sie zuletzt gab.')
