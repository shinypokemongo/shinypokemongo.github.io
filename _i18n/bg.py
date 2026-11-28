# 포켓몬 배경 입혀보기 /bg/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 데이터(DATA)는 교환 리스트와 같은 것(교환리스트/_data.json)이라 이름 바꾸기는 _i18n/trade.py 것을 그대로 쓴다:
#   포켓몬 이름 = 게임 문구 pokemon_name_XXXX · 폼 이름 = form_* · 코스튬 = 그림 파일 이름 풀어 쓴 것 · 배경 = 포고에셋/배경/_배경.json(Bulbapedia 영어, 일본어 자료 없음)
# 다이맥스·거다이맥스 = 게임 문구 filter_label_dynamax / filter_label_gigantamax · 맥스배틀 = bread_station_tutorial_title_2
# 자흑의 하늘 = title_dark_skies · 가라르·알로라 = badge_pokedex_entries_gen8_title / gen7_title · 색이 다른(이로치) = filter_key_shiny
from ._이름 import _load, pokemon
from .trade import extra, label, bg_names, JA_FALLBACK  # noqa: F401  (extra는 _언어판.py가 mod.extra로 부른다)

_g = lambda key: (' '.join(_load('english')[key].split()), ' '.join(_load('japanese')[key].split()))
DM, GM = _g('filter_label_dynamax'), _g('filter_label_gigantamax')        # Dynamax / ダイマックス · Gigantamax / キョダイマックス
MB = _g('bread_station_tutorial_title_2')                                  # Max Battle / マックスバトル
DS = _g('title_dark_skies')                                                # Dark Skies / 紫黒の空
GAL, ALO = _g('badge_pokedex_entries_gen8_title'), _g('badge_pokedex_entries_gen7_title')
ETER = (pokemon(890, 0), pokemon(890, 1))                                  # 무한다이노
RHY = (pokemon(111, 0), pokemon(111, 1))                                   # 뿔카노
PIKA = (pokemon(25, 0), pokemon(25, 1))
SH = ('Shiny', '色違い')
E = lambda en, ja: (en, ja)


def post(src, li):
    lang = ('en', 'ja')[li]
    # 영어 이름은 대소문자 없이 찾게
    a = 'const q = S.q.trim();\n    if (q) return MONS.filter((r) => r[2].includes(q) || r[3].includes(q));'
    assert a in src
    src = src.replace(a, 'const q = S.q.trim().toLowerCase();\n    if (q) return MONS.filter((r) => r[2].toLowerCase().includes(q) || r[3].toLowerCase().includes(q));')
    # 교환 리스트 링크는 그 언어판으로(상대 주소는 <base> 때문에 한국어판으로 간다). 그림 주소 ../trade/mon/ 은 그대로
    assert src.count('class="next" href="../trade/"') == 1
    src = src.replace('class="next" href="../trade/"', f'class="next" href="/{lang}/trade/"')
    src = src.replace('shinypokemongo.github.io/bg"', f'shinypokemongo.github.io/{lang}/bg"')
    # 규칙 칸: 제목이 길어 왼쪽 72px 칸에 안 들어간다 → 제목을 위로
    src = src.replace('.rule { display: grid; grid-template-columns: 72px 1fr; gap: 12px;', '.rule { display: grid; grid-template-columns: 1fr; gap: 4px;')
    src = src.replace('.rule { grid-template-columns: 60px 1fr; }', '')
    return src


TABLE = {
    '<title>이로치수집가 포켓몬 배경 입혀보기</title>': ('<title>Pokémon Background Preview · Shiny Collector Tools</title>', '<title>ポケモン背景きせかえ · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">배경</span>': ('<span class="here">Backgrounds</span>', '<span class="here">背景</span>'),
    '<h1>포켓몬 배경 입혀보기</h1>': ('<h1>Pokémon Background Preview</h1>', '<h1>ポケモン背景きせかえ</h1>'),
    '>입혀보기</h2>': ('>Preview</h2>', '>きせかえ</h2>'),
    'aria-label="고른 포켓몬과 배경을 합친 카드"': ('aria-label="Card combining the chosen Pokémon and background"', 'aria-label="選んだポケモンと背景を合わせたカード"'),
    '>이미지로 저장<': ('>Save as image<', '>画像で保存<'),
    'aria-label="이로치 또는 일반"': ('aria-label="Shiny or normal"', 'aria-label="色違いか通常か"'),
    'data-fx-shiny-on>이로치</button><button type="button" data-v="0">일반</button>': ('data-fx-shiny-on>Shiny</button><button type="button" data-v="0">Normal</button>', 'data-fx-shiny-on>色違い</button><button type="button" data-v="0">通常</button>'),
    '<span>다이맥스 표시</span>': (f'<span>{DM[0]} mark</span>', f'<span>{DM[1]}マーク</span>'),
    'aria-label="다이맥스 표시"': (f'aria-label="{DM[0]} mark"', f'aria-label="{DM[1]}マーク"'),
    '<button type="button" data-v="">없음</button><button type="button" data-v="d">다이맥스</button><button type="button" data-v="g">거다이맥스</button>': (
        f'<button type="button" data-v="">None</button><button type="button" data-v="d">{DM[0]}</button><button type="button" data-v="g">{GM[0]}</button>',
        f'<button type="button" data-v="">なし</button><button type="button" data-v="d">{DM[1]}</button><button type="button" data-v="g">{GM[1]}</button>'),
    '<span>카드에 넣을 말</span>': ('<span>Text on the card</span>', '<span>カードに入れる文字</span>'),
    'aria-label="카드에 넣을 말"': ('aria-label="Text on the card"', 'aria-label="カードに入れる文字"'),
    '<button type="button" data-v="">없음</button><button type="button" data-v="구해요">구해요</button><button type="button" data-v="드려요">드려요</button>': (
        '<button type="button" data-v="">None</button><button type="button" data-v="Looking for">Looking for</button><button type="button" data-v="Can give">Can give</button>',
        '<button type="button" data-v="">なし</button><button type="button" data-v="ほしい">ほしい</button><button type="button" data-v="あげられる">あげられる</button>'),
    'S.trade === "구해요"': ('S.trade === "Looking for"', 'S.trade === "ほしい"'),
    '>교환 리스트 만들기</a>': ('>Make a trade list</a>', '>交換リストを作る</a>'),
    '>포켓몬 고르기</button>': ('>Pick a Pokémon</button>', '>ポケモンを選ぶ</button>'),
    '>배경 고르기</button>': ('>Pick a background</button>', '>背景を選ぶ</button>'),
    'placeholder="이름으로 찾기 (예: 뿔카노, 피카츄, 한복)" aria-label="포켓몬 이름으로 찾기"': (
        f'placeholder="Search by name (e.g. {RHY[0]}, {PIKA[0]}, Hanbok)" aria-label="Search Pokémon by name"',
        f'placeholder="名前で探す（例: {RHY[1]}、{PIKA[1]}、韓服）" aria-label="ポケモンの名前で探す"'),
    '>더 보기</button>': ('>Show more</button>', '>もっと見る</button>'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>이로치 영상 보러 가기</b><span>무한다이노 귀환 · 맥스배틀 배경 정리 영상</span>': (
        f'<b>Shiny videos (Korean)</b><span>{ETER[0]} returns · {MB[0]} backgrounds roundup</span>',
        f'<b>色違い動画（韓国語）</b><span>{ETER[1]}再登場 · {MB[1]}の背景まとめ</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': ('<b>One-page guides (Korean)</b><span>Save them from the blog</span>', '<b>1枚まとめ（韓国語）</b><span>ブログで保存して見る</span>'),
    '>보기 전에 알아 둘 것</h2>': ('>Before you start</h2>', '>見る前に知っておくこと</h2>'),
    '<b>그림이 있다고 나온 건 아니에요</b><div>여기 있는 이로치는 <b>게임 파일에 그림이 들어 있는 것</b> 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다. "잡을 수 있다"는 뜻이 아니에요.</div>': (
        '<b>A picture doesn\'t mean it\'s released</b><div>The shinies here are <b>every shiny that has a picture in the game files</b>. Pictures sometimes arrive weeks before an event, and some are in the files but not released yet. It does not mean "you can catch it".</div>',
        '<b>絵があっても実装済みとは限りません</b><div>ここにある色違いは<b>ゲームファイルに絵が入っているもの</b>すべてです。絵はイベントの数週間前に先に入ることもあり、入っているだけでまだ出ていないものもあります。「捕まえられる」という意味ではありません。</div>'),
    '<b>나온 적 있어요</b><div>초록 표시는 <b>그 포켓몬이 그 배경으로 나온 기록</b>이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요. 표시가 없는 조합은 상상으로 입혀 보는 거예요.</div>': (
        f'<b>Has appeared</b><div>A green tag means <b>there is a record of that Pokémon appearing with that background</b>. Records only list the species number, so costumes share the tag, but other forms like {GAL[0]}, {ALO[0]}, Armored or Apex don\'t get it. Combinations without a tag are just for imagining how they would look.</div>',
        f'<b>出たことあり</b><div>緑の表示は<b>そのポケモンがその背景で出た記録</b>があるという意味です。記録は図鑑番号だけなので、コスチュームには同じく表示し、{GAL[1]}・{ALO[1]}などの別の姿やアーマード・APEXなどのフォルムには表示しません。表示のない組み合わせは想像で合わせてみるものです。</div>'),
    '<b>다이맥스 목록</b><div>다이맥스·거다이맥스 묶음은 <b>2026년 10월 기준</b>으로 Serebii·PoGoMate 정리본과 우리가 날짜를 확인한 출시분을 합친 거예요. 게임 파일에는 다이맥스가 되는지 표시가 없어서 빠진 포켓몬이 있을 수 있어요. 다이맥스 표시는 게임 보관함처럼 오른쪽 위에 붙여 주는 그림이에요.</div>': (
        f'<b>{DM[0]} list</b><div>The {DM[0]} and {GM[0]} groups are <b>as of October 2026</b>, combining the Serebii and PoGoMate lists with releases whose dates were checked for this tool. The game files don\'t mark which Pokémon can {DM[0]}, so some may be missing. The {DM[0]} mark is a picture placed at the top right, like in the game\'s Pokémon storage.</div>',
        f'<b>{DM[1]}のリスト</b><div>{DM[1]}・{GM[1]}のグループは<b>2026年10月時点</b>で、Serebii・PoGoMateのまとめと、日付を確認した実装分を合わせたものです。ゲームファイルには{DM[1]}できるかどうかの印がないため、抜けているポケモンがいるかもしれません。{DM[1]}マークは、ゲームのポケモンボックスのように右上に付ける絵です。</div>'),
    '<b>입혀 본 그림</b><div>여기서 만든 카드는 <b>실제 게임 화면이 아니에요</b>. 예를 들어 작년 자흑의 하늘 배경은 뿔카노에게 붙어 나온 적이 없어요. 어떤 모습일지 상상으로 입혀 보는 용도예요.</div>': (
        f'<b>Preview pictures</b><div>Cards made here are <b>not real game screens</b>. For instance, last year\'s {DS[0]} background never came on {RHY[0]}. They are for imagining how a combination would look.</div>',
        f'<b>合わせてみた絵</b><div>ここで作ったカードは<b>実際のゲーム画面ではありません</b>。たとえば去年の{DS[1]}の背景が{RHY[1]}に付いて出たことはありません。どんな見た目になるか想像で合わせてみるためのものです。</div>'),
    '<b>바탕만</b><div>일부 배경은 달이나 무늬 같은 효과가 게임 안에서 따로 얹혀요. 그 효과는 파일로 구할 수 없어서 실제 화면보다 단순하게 보입니다.</div>': (
        '<b>Base only</b><div>Some backgrounds get extra effects like moons or patterns added inside the game. Those effects aren\'t available as files, so they look simpler here than on screen.</div>',
        '<b>下地のみ</b><div>一部の背景は月や模様などの効果がゲーム内で別に重なります。その効果はファイルとして手に入らないため、実際の画面より簡単に見えます。</div>'),
    '내 포켓몬, <em>어떤 배경</em>이 제일 어울릴까': ('Which <em>background</em> suits your Pokémon best?', 'あのポケモンに<em>どの背景</em>が似合う？'),
    '포켓몬과 코스튬을 고르고 배경 카드를 하나씩 입혀 보세요. 다이맥스·거다이맥스만 모아 볼 수도 있고, 다이맥스 표시도 붙일 수 있어요. 마음에 드는 조합은 이미지로 저장해서 교환 구할 때나 자랑할 때 쓰면 됩니다. 서울·인천·제주 같은 한국 배경도 있어요.': (
        f'Pick a Pokémon or costume and try backgrounds on it one by one. You can list only {DM[0]} or {GM[0]} Pokémon and add the {DM[0]} mark too. Save a combination you like as an image to use when looking for trades or showing it off. Korean backgrounds like Seoul, Incheon and Jeju are included.',
        f'ポケモンやコスチュームを選んで、背景を1枚ずつ合わせてみましょう。{DM[1]}・{GM[1]}だけを集めて見ることも、{DM[1]}マークを付けることもできます。気に入った組み合わせは画像で保存して、交換相手を探すときや自慢するときに使えます。ソウル・仁川・済州など韓国の背景もあります。'),
    # 자주 묻는 질문 (2026-11-28)
    '<summary>포켓몬 배경 입혀보기는 어떤 도구인가요?</summary><div>포켓몬과 코스튬을 고르고 배경 카드를 하나씩 입혀 보는 도구예요. 다이맥스·거다이맥스만 모아 볼 수 있고 다이맥스 표시도 붙일 수 있어요. 마음에 드는 조합은 이미지로 저장할 수 있습니다.</div>': (
        f'<summary>What is the Pokémon Background Preview tool?</summary><div>It lets you pick a Pokémon or costume and try Pokémon GO backgrounds on it one by one. You can list only {DM[0]} or {GM[0]} Pokémon and add the {DM[0]} mark. A combination you like can be saved as an image.</div>',
        f'<summary>ポケモン背景きせかえはどんなツールですか？</summary><div>ポケモンやコスチュームを選んで、背景を1枚ずつ合わせてみるツールです。{DM[1]}・{GM[1]}だけを集めて見ることも、{DM[1]}マークを付けることもできます。気に入った組み合わせは画像で保存できます。</div>'),
    '<summary>여기서 만든 카드는 실제 게임 화면인가요?</summary><div>아니에요. 여기서 만든 카드는 실제 게임 화면이 아니고, 어떤 모습일지 상상으로 입혀 보는 그림이에요. 일부 배경은 달이나 무늬 같은 효과가 게임 안에서 따로 얹혀서 실제 화면보다 단순하게 보입니다.</div>': (
        '<summary>Are the cards made here real game screens?</summary><div>No. Cards made here are not real game screens; they are pictures for imagining how a combination would look. Some backgrounds get extra effects like moons or patterns inside the game, so they look simpler here than on screen.</div>',
        '<summary>ここで作ったカードは実際のゲーム画面ですか？</summary><div>いいえ。ここで作ったカードは実際のゲーム画面ではなく、どんな見た目になるか想像で合わせてみる絵です。一部の背景は月や模様などの効果がゲーム内で別に重なるため、実際の画面より簡単に見えます。</div>'),
    '<summary>초록색 "나온 적 있음" 표시는 무슨 뜻인가요?</summary><div>그 포켓몬이 그 배경으로 나온 기록이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습에는 표시하지 않아요. 표시가 없는 조합은 상상으로 입혀 보는 거예요.</div>': (
        f'<summary>What does the green "Has appeared" tag mean?</summary><div>It means there is a record of that Pokémon appearing with that background. Records only list the species number, so costumes share the tag, but other forms like {GAL[0]} or {ALO[0]} don\'t get it. Combinations without a tag are just for imagining how they would look.</div>',
        f'<summary>緑の「出たことあり」の表示はどういう意味ですか？</summary><div>そのポケモンがその背景で出た記録があるという意味です。記録は図鑑番号だけなので、コスチュームには同じく表示し、{GAL[1]}・{ALO[1]}などの別の姿には表示しません。表示のない組み合わせは想像で合わせてみるものです。</div>'),
    '<summary>여기 나오는 이로치는 전부 게임에서 잡을 수 있나요?</summary><div>아니에요. 여기 있는 이로치는 게임 파일에 그림이 들어 있는 것 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<summary>Can every shiny shown here be caught in the game?</summary><div>No. The shinies here are every shiny that has a picture in the game files. Pictures sometimes arrive weeks before an event, and some are in the files but not released yet.</div>',
        '<summary>ここに出てくる色違いは全部ゲームで捕まえられますか？</summary><div>いいえ。ここにある色違いはゲームファイルに絵が入っているものすべてです。絵はイベントの数週間前に先に入ることもあり、入っているだけでまだ出ていないものもあります。</div>'),
    '<a href="../">도구함</a>': ('<a href="/en/">Tools</a>', '<a href="/ja/">ツール</a>'),
    '포켓몬 그림: Pokémon GO 게임 파일(PokeMiners 정리본). 배경 그림과 "나온 적 있음" 기록: Bulbapedia · pogokit.com 정리본. 다이맥스 목록: Serebii · PoGoMate 정리본(2026년 10월). 폼·코스튬 이름은 게임 파일의 이름을 풀어 쓴 것이라 공식 명칭과 다를 수 있어요. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        f'Pokémon pictures: Pokémon GO game files (compiled by PokeMiners). Background pictures and "has appeared" records: Bulbapedia · pogokit.com. {DM[0]} list: Serebii · PoGoMate (October 2026). Costume names are spelled out from the game file names and may differ from official names. A fan-made tool, not affiliated with Nintendo or Niantic.',
        f'ポケモンの絵：Pokémon GOゲームファイル（PokeMiners整理版）。背景の絵と「出たことあり」の記録：Bulbapedia・pogokit.com。{DM[1]}のリスト：Serebii・PoGoMate（2026年10月）。コスチューム名はゲームファイルの名前をもとに書いたもので、公式名と異なる場合があります。背景名は英語表記です。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    'NAME.get(n) || "", "거다이맥스", 0, 0, 1]': (f'NAME.get(n) || "", "{GM[0]}", 0, 0, 1]', f'NAME.get(n) || "", "{GM[1]}", 0, 0, 1]'),
    'pill(32, 30, "이로치", "#FFD86B"': ('pill(32, 30, "Shiny", "#FFD86B"', 'pill(32, 30, "色違い", "#FFD86B"'),
    '"이 배경으로 나온 적 있어요"': ('"Has appeared with this background"', '"この背景で出たことあり"'),
    '"포켓몬고 이로치 수집가"': ('"Pokémon GO Shiny Collector"', '"ポケモンGO 色違いコレクター"'),
    '"입혀 본 그림 · shinypokemongo.github.io/bg"': ('"Preview picture · shinypokemongo.github.io/bg"', '"合わせてみた絵 · shinypokemongo.github.io/bg"'),
    '`${useShiny(r) ? "이로치 " : ""}${S.badge === "g" || isG(r) ? "거다이맥스 " : S.badge === "d" ? "다이맥스 " : ""}${r[2]}`': (
        f'`${{useShiny(r) ? "Shiny " : ""}}${{S.badge === "g" || isG(r) ? "{GM[0]} " : S.badge === "d" ? "{DM[0]} " : ""}}${{r[2]}}`',
        f'`${{useShiny(r) ? "色違い " : ""}}${{S.badge === "g" || isG(r) ? "{GM[1]} " : S.badge === "d" ? "{DM[1]} " : ""}}${{r[2]}}`'),
    '${b[1]} 배경`': ('${b[1]} background`', '${b[1]} 背景`'),
    '[["d", `다이맥스 (${DROWS.length})`], ["g", `거다이맥스 (${GROWS.length})`], ["c", "코스튬"], ["l", "전설·환상"], ...GENS.map((_, i) => [String(i), `${i + 1}세대`])]': (
        f'[["d", `{DM[0]} (${{DROWS.length}})`], ["g", `{GM[0]} (${{GROWS.length}})`], ["c", "Costumes"], ["l", "Legendary · Mythical"], ...GENS.map((_, i) => [String(i), `Gen ${{i + 1}}`])]',
        f'[["d", `{DM[1]} (${{DROWS.length}})`], ["g", `{GM[1]} (${{GROWS.length}})`], ["c", "コスチューム"], ["l", "伝説・幻"], ...GENS.map((_, i) => [String(i), `第${{i + 1}}世代`])]'),
    '`"${S.q}" ${rows.length}개`': ('`"${S.q}" ${rows.length}`', '`「${S.q}」 ${rows.length}件`'),
    '`${rows.length}종 · 다이맥스가 되는 포켓몬 (2026년 10월 기준, 진화형 포함)`': (
        f'`${{rows.length}} species · Pokémon that can {DM[0]} (as of October 2026, evolutions included)`',
        f'`${{rows.length}}種 · {DM[1]}できるポケモン（2026年10月時点、進化形を含む）`'),
    '`${rows.length}종 · 거다이맥스 모습이 있는 포켓몬`': (f'`${{rows.length}} species · Pokémon with a {GM[0]} form`', f'`${{rows.length}}種 · {GM[1]}のすがたがあるポケモン`'),
    '`${rows.length}개 · 게임에 그림이 들어 있는 것`': ('`${rows.length} · those with a picture in the game`', '`${rows.length}件 · ゲームに絵が入っているもの`'),
    '`더 보기 (${rows.length - S.limit}개 남음)`': ('`Show more (${rows.length - S.limit} left)`', '`もっと見る（残り${rows.length - S.limit}件）`'),
    '<span class="rlab">최근</span>': ('<span class="rlab">Recent</span>', '<span class="rlab">最近</span>'),
    '`${S.mon[2]}이(가) 나온 적 있는 배경 ${nReal}`': ('`${S.mon[2]} has appeared with ${nReal}`', '`${S.mon[2]}が出た背景 ${nReal}`'),
    '`한국 ${BGS.filter((b) => b[3]).length}`': ('`Korea ${BGS.filter((b) => b[3]).length}`', '`韓国 ${BGS.filter((b) => b[3]).length}`'),
    '`특별 ${BGS.filter((b) => b[2] === "특별").length}`': ('`Special ${BGS.filter((b) => b[2] === "특별").length}`', '`スペシャル ${BGS.filter((b) => b[2] === "특별").length}`'),
    '`지역 ${BGS.filter((b) => b[2] === "지역").length}`': ('`Location ${BGS.filter((b) => b[2] === "지역").length}`', '`ロケーション ${BGS.filter((b) => b[2] === "지역").length}`'),
    '"종 단위 기록이에요. 코스튬은 알 수 없고, 다른 모습(가라르 등)은 빼고 보여 줘요." : `${rows.length}장`': (
        f'"Records are per species. Costumes are unknown, and other forms ({GAL[0]} etc.) are left out." : `${{rows.length}}`',
        f'"種類ごとの記録です。コスチュームはわからず、別の姿（{GAL[1]}など）は除いています。" : `${{rows.length}}枚`'),
    '"이로치로 나옴" : "나온 적 있음"': ('"Appeared shiny" : "Has appeared"', '"色違いで出た" : "出たことあり"'),
    '<span class="tag plain">바탕만</span>': ('<span class="tag plain">Base only</span>', '<span class="tag plain">下地のみ</span>'),
    '`이로치수집가_${S.mon[2]}_${S.bg[1]}.png`': ('`ShinyCollector_${S.mon[2]}_${S.bg[1]}.png`', '`色違いコレクター_${S.mon[2]}_${S.bg[1]}.png`'),
    'toast("이미지를 저장했어요")': ('toast("Image saved")', 'toast("画像を保存しました")'),
    '"이로치"), document.fonts.load(\'500 27px "IBM Plex Sans KR"\', "배경")': ('"Shiny"), document.fonts.load(\'500 27px "IBM Plex Sans KR"\', "background")', '"色違い"), document.fonts.load(\'500 27px "IBM Plex Sans KR"\', "背景")'),
    # 배경 종류: 데이터와 스크립트에서 같은 낱말로 바꾼다 (게임 문구 스페셜 배경 / 로케이션 배경)
    '"특별"': ('"Special"', '"スペシャル"'),
    '"지역"': ('"Location"', '"ロケーション"'),
}
DESC = (f'Preview Pokémon GO backgrounds: put Special and Location Backgrounds on {DM[0]} and {GM[0]} Pokémon, shinies and costumes, add the {DM[0]} mark and save the card as an image.',
        f'ポケモンGOの背景きせかえツール。{DM[1]}・{GM[1]}のポケモンや色違い・コスチュームにスペシャル背景・ロケーション背景を合わせ、{DM[1]}マークも付けて画像で保存できます。')
