# 포켓몬 배경 입혀보기 /bg/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 데이터(DATA)는 교환 리스트와 같은 것(교환리스트/_data.json)이라 이름 바꾸기는 _i18n/trade.py 것을 그대로 쓴다:
#   포켓몬 이름 = 게임 문구 pokemon_name_XXXX · 폼 이름 = form_* · 코스튬 = 그림 파일 이름 풀어 쓴 것 · 배경 = 포고에셋/배경/_배경.json(Bulbapedia 영어, 일본어 자료 없음)
# 다이맥스·거다이맥스 = 게임 문구 filter_label_dynamax / filter_label_gigantamax · 맥스배틀 = bread_station_tutorial_title_2
# 자흑의 하늘 = title_dark_skies · 가라르·알로라 = badge_pokedex_entries_gen8_title / gen7_title · 색이 다른(이로치) = filter_key_shiny
import re
from ._이름 import _load, pokemon, game, CODES
from .trade import extra, label, bg_names, JA_FALLBACK  # noqa: F401  (extra는 _언어판.py가 mod.extra로 부른다)
from . import trade as _T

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
    lang = CODES[li]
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
    if li >= 2:
        src = _T.fit_cells(src)
        # 새 언어는 코스튬·배경 이름이 길다(Festival de Pokémon GO 2025 Monocle Amarillo …) → 카드 아래 둘째 줄이 오른쪽 주소 글씨와 겹친다
        #   둘째 줄 너비는 오른쪽 주소 글씨 너비로 재고, 가장 작은 글씨(15px)에서도 넘치면 끝을 …로 줄인다. 영어·일본어판은 그대로 둔다
        a = 'do { ctx.font = F(weight, px, fam); px -= 2; } while (ctx.measureText(text).width > maxW && px > 18);'
        assert src.count(a) == 1
        src = src.replace(a, 'do { ctx.font = F(weight, px, fam); px -= 2; } while (ctx.measureText(text).width > maxW && px > 15);\n'
                             '    while (ctx.measureText(text).width > maxW && text.length > 4) text = text.slice(0, -2).trimEnd() + "\\u2026";')
        a = 'const maxW = CW - 40 - brandW - 40 - 40;'
        assert src.count(a) == 1
        src = src.replace(a, a + ' const maxW2 = CW - 40 - ctx.measureText(URLT).width - 40 - 24;')
        m = re.search(r'ctx\.fillText\(("[^"\n]*shinypokemongo\.github\.io/[a-z]+/bg"), CW - 40, BGH \+ 104\);', src)
        assert m
        src = src.replace(m.group(0), f'const URLT = {m.group(1)}; ctx.fillText(URLT, CW - 40, BGH + 104);')
        m = re.search(r'(fitText\(`\$\{r\[3\] && !isG\(r\) \? r\[3\] \+ " · " : ""\}\$\{b\[1\]\}[^`\n]*`, 40, BGH \+ 108, )maxW(, 500, 27, )', src)
        assert m
        src = src.replace(m.group(0), m.group(1) + 'maxW2' + m.group(2))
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
# ── 새 언어 5개 (2026-11-28): MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어(브라질), 프랑스어, 독일어)} ──
# 교환 리스트와 글자까지 같은 문구는 _i18n/trade.py MORE 것을 그대로 쓴다(두 도구가 같은 말을 쓰게)
# 다이맥스·거다이맥스 = 게임 문구 pokedex_mode_fullname_bread / pokedex_mode_fullname_bread_dough
#   (영어·일본어에서 쓰는 filter_label_dynamax 는 스페인어가 줄임말 Dmax.·Gmax. 이라 새 언어는 줄이지 않은 쪽을 쓴다. 영어·일본어 값은 두 키가 같다)
# 맥스배틀 bread_station_tutorial_title_2 · 자흑의 하늘 title_dark_skies · 가라르·알로라 badge_pokedex_entries_gen8/7_title · 포켓몬 박스 item_pokemon_storage_upgrade_name
_g5 = lambda key: tuple(' '.join(game(i)[key].split()) for i in range(2, 7))
_p5 = lambda no: tuple(pokemon(no, i) for i in range(2, 7))
DM5, GM5 = _g5('pokedex_mode_fullname_bread'), _g5('pokedex_mode_fullname_bread_dough')
MB5, DS5 = _g5('bread_station_tutorial_title_2'), _g5('title_dark_skies')
GAL5, ALO5 = _g5('badge_pokedex_entries_gen8_title'), _g5('badge_pokedex_entries_gen7_title')
ETER5, RHY5, PIKA5 = _p5(890), _p5(111), _p5(25)
_f = lambda *tpl: tuple(t.format(W=_T.WANT5[i], G=_T.GIVE5[i], SH=_T.SH5[i], DM=DM5[i], GM=GM5[i], MB=MB5[i], DS=DS5[i], GAL=GAL5[i], ALO=ALO5[i],
                                 ETER=ETER5[i], RHY=RHY5[i], PIKA=PIKA5[i], LEG=_T._LEG[i], MYT=_T._MYT[i], L=CODES[i + 2]) for i, t in enumerate(tpl))
# _f 안에서는 { } 가 자리 표시라, 스크립트의 ${...} 는 ${{...}} 로 적는다

MORE = {k: _T.MORE[k] for k in TABLE if k in _T.MORE}
MORE.update({
    '<title>이로치수집가 포켓몬 배경 입혀보기</title>': (
        '<title>寶可夢背卡預覽 · Shiny Collector Tools</title>', '<title>Vista previa de fondos Pokémon · Shiny Collector Tools</title>', '<title>Prévia de fundos Pokémon · Shiny Collector Tools</title>',
        '<title>Aperçu des fonds Pokémon · Shiny Collector Tools</title>', '<title>Pokémon-Hintergrund-Vorschau · Shiny Collector Tools</title>'),
    '<span class="here">배경</span>': tuple('<span class="here">%s</span>' % w for w in ('背卡', 'Fondos', 'Fundos', 'Fonds', 'Hintergründe')),
    '<h1>포켓몬 배경 입혀보기</h1>': ('<h1>寶可夢背卡預覽</h1>', '<h1>Vista previa de fondos Pokémon</h1>', '<h1>Prévia de fundos Pokémon</h1>', '<h1>Aperçu des fonds Pokémon</h1>', '<h1>Pokémon-Hintergrund-Vorschau</h1>'),
    '>입혀보기</h2>': ('>預覽</h2>', '>Vista previa</h2>', '>Prévia</h2>', '>Aperçu</h2>', '>Vorschau</h2>'),
    'aria-label="고른 포켓몬과 배경을 합친 카드"': ('aria-label="把所選寶可夢和背卡合在一起的卡片"', 'aria-label="Tarjeta que combina el Pokémon y el fondo elegidos"', 'aria-label="Cartão que combina o Pokémon e o fundo escolhidos"',
                                     'aria-label="Carte qui combine le Pokémon et le fond choisis"', 'aria-label="Karte mit dem gewählten Pokémon und Hintergrund"'),
    'data-fx-shiny-on>이로치</button><button type="button" data-v="0">일반</button>': _f(
        'data-fx-shiny-on>{SH}</button><button type="button" data-v="0">一般</button>', *['data-fx-shiny-on>{SH}</button><button type="button" data-v="0">Normal</button>'] * 4),
    '<span>다이맥스 표시</span>': _f('<span>{DM}標誌</span>', '<span>Icono {DM}</span>', '<span>Ícone {DM}</span>', '<span>Icône {DM}</span>', '<span>{DM}-Symbol</span>'),
    'aria-label="다이맥스 표시"': _f('aria-label="{DM}標誌"', 'aria-label="Icono {DM}"', 'aria-label="Ícone {DM}"', 'aria-label="Icône {DM}"', 'aria-label="{DM}-Symbol"'),
    '<button type="button" data-v="">없음</button><button type="button" data-v="d">다이맥스</button><button type="button" data-v="g">거다이맥스</button>': _f(
        *['<button type="button" data-v="">%s</button><button type="button" data-v="d">{DM}</button><button type="button" data-v="g">{GM}</button>' % w for w in ('無', 'No', 'Sem', 'Aucune', 'Kein')]),
    '<span>카드에 넣을 말</span>': tuple('<span>%s</span>' % w for w in ('卡片上的文字', 'Texto en la tarjeta', 'Texto no cartão', 'Texte sur la carte', 'Text auf der Karte')),
    'aria-label="카드에 넣을 말"': tuple('aria-label="%s"' % w for w in ('卡片上的文字', 'Texto en la tarjeta', 'Texto no cartão', 'Texte sur la carte', 'Text auf der Karte')),
    '<button type="button" data-v="">없음</button><button type="button" data-v="구해요">구해요</button><button type="button" data-v="드려요">드려요</button>': _f(
        *['<button type="button" data-v="">%s</button><button type="button" data-v="{W}">{W}</button><button type="button" data-v="{G}">{G}</button>' % w for w in ('無', 'No', 'Sem', 'Aucun', 'Kein')]),
    'S.trade === "구해요"': _f(*['S.trade === "{W}"'] * 5),
    '>교환 리스트 만들기</a>': ('>製作交換清單</a>', '>Crear lista de intercambio</a>', '>Criar lista de trocas</a>', '>Créer une liste d’échange</a>', '>Tauschliste erstellen</a>'),
    '>포켓몬 고르기</button>': ('>選擇寶可夢</button>', '>Elegir Pokémon</button>', '>Escolher Pokémon</button>', '>Choisir un Pokémon</button>', '>Pokémon wählen</button>'),
    '>배경 고르기</button>': ('>選擇背卡</button>', '>Elegir fondo</button>', '>Escolher fundo</button>', '>Choisir un fond</button>', '>Hintergrund wählen</button>'),
    'placeholder="이름으로 찾기 (예: 뿔카노, 피카츄, 한복)" aria-label="포켓몬 이름으로 찾기"': _f(
        'placeholder="用名稱搜尋（例如：{RHY}、{PIKA}、Hanbok）" aria-label="用名稱搜尋寶可夢"', 'placeholder="Buscar por nombre (p. ej.: {RHY}, {PIKA}, Hanbok)" aria-label="Buscar Pokémon por nombre"',
        'placeholder="Buscar por nome (ex.: {RHY}, {PIKA}, Hanbok)" aria-label="Buscar Pokémon por nome"', 'placeholder="Rechercher par nom (ex. : {RHY}, {PIKA}, Hanbok)" aria-label="Rechercher un Pokémon par son nom"',
        'placeholder="Nach Namen suchen (z. B. {RHY}, {PIKA}, Hanbok)" aria-label="Pokémon nach Namen suchen"'),
    '<b>이로치 영상 보러 가기</b><span>무한다이노 귀환 · 맥스배틀 배경 정리 영상</span>': _f(
        '<b>異色影片（韓文）</b><span>{ETER}回歸 · {MB}背卡整理影片</span>', '<b>Vídeos de variocolores (en coreano)</b><span>Vuelve {ETER} · resumen de fondos de {MB}</span>',
        '<b>Vídeos de Brilhantes (em coreano)</b><span>A volta de {ETER} · resumo dos fundos de {MB}</span>', '<b>Vidéos de chromatiques (en coréen)</b><span>Le retour d’{ETER} · récap des fonds de {MB}</span>',
        '<b>Videos zu Schillernden (Koreanisch)</b><span>{ETER} kehrt zurück · Übersicht der {MB}-Hintergründe</span>'),
    '>보기 전에 알아 둘 것</h2>': ('>使用前須知</h2>', '>Antes de empezar</h2>', '>Antes de começar</h2>', '>Avant de commencer</h2>', '>Bevor du loslegst</h2>'),
    '<b>그림이 있다고 나온 건 아니에요</b><div>여기 있는 이로치는 <b>게임 파일에 그림이 들어 있는 것</b> 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다. "잡을 수 있다"는 뜻이 아니에요.</div>': (
        '<b>有圖片不代表已經登場</b><div>這裡的異色是<b>遊戲檔案裡有圖片的</b>全部。圖片有時會在活動前幾週先加入，也有只在檔案裡、還沒開放的。這不代表「抓得到」。</div>',
        '<b>Que haya imagen no significa que haya salido</b><div>Los variocolores de aquí son <b>todos los que tienen imagen en los archivos del juego</b>. A veces las imágenes llegan semanas antes de un evento, y algunas están en los archivos pero aún no se han lanzado. No quiere decir que «se pueda atrapar».</div>',
        '<b>Ter imagem não significa que já foi lançado</b><div>Os Brilhantes daqui são <b>todos os que têm imagem nos arquivos do jogo</b>. Às vezes as imagens chegam semanas antes de um evento, e algumas estão nos arquivos mas ainda não foram lançadas. Não quer dizer que «dá para capturar».</div>',
        '<b>Une image ne veut pas dire qu’il est sorti</b><div>Les chromatiques présentés ici sont <b>tous ceux qui ont une image dans les fichiers du jeu</b>. Les images arrivent parfois des semaines avant un évènement, et certaines sont dans les fichiers sans être encore sorties. Cela ne veut pas dire qu’« on peut l’attraper ».</div>',
        '<b>Ein Bild heißt nicht, dass es erschienen ist</b><div>Die Schillernden hier sind <b>alle, zu denen es in den Spieldateien ein Bild gibt</b>. Bilder kommen manchmal Wochen vor einem Event dazu, und manche sind nur in den Dateien und noch nicht veröffentlicht. Es heißt nicht, dass man sie „fangen kann“.</div>'),
    '<b>나온 적 있어요</b><div>초록 표시는 <b>그 포켓몬이 그 배경으로 나온 기록</b>이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습이나 아머드·APEX 같은 폼에는 표시하지 않아요. 표시가 없는 조합은 상상으로 입혀 보는 거예요.</div>': _f(
        '<b>曾經登場</b><div>綠色標示代表<b>有那隻寶可夢以那張背卡登場的紀錄</b>。紀錄只留下圖鑑編號，所以造型寶可夢也會一起標示，但{GAL}、{ALO}等其他樣子，或Armored、至尊等型態不會標示。沒有標示的組合，只是憑想像搭配看看。</div>',
        '<b>Ha aparecido</b><div>La marca verde significa que <b>hay constancia de que ese Pokémon ha aparecido con ese fondo</b>. Los registros solo guardan el número de especie, así que también se marca en los disfraces, pero no en otras formas como las de {GAL} o {ALO}, ni en Armored o Ápex. Las combinaciones sin marca son solo para imaginar cómo quedarían.</div>',
        '<b>Já apareceu</b><div>A marca verde significa que <b>há registro de que aquele Pokémon apareceu com aquele fundo</b>. Os registros só guardam o número da espécie, então os fantasiados também recebem a marca, mas outras formas, como as de {GAL} ou {ALO}, e Armored ou Apex não recebem. As combinações sem marca são só para imaginar como ficariam.</div>',
        '<b>Déjà apparu</b><div>La marque verte signifie qu’<b>il existe une trace de ce Pokémon apparu avec ce fond</b>. Les relevés ne donnent que le numéro d’espèce : les costumes ont donc aussi la marque, mais pas les autres formes comme celles de {GAL} ou d’{ALO}, ni Armored ou Apex. Les combinaisons sans marque servent seulement à imaginer le résultat.</div>',
        '<b>Schon erschienen</b><div>Die grüne Markierung bedeutet, dass <b>es einen Beleg gibt, dass dieses Pokémon mit diesem Hintergrund erschienen ist</b>. Die Belege nennen nur die Artnummer, deshalb gilt die Markierung auch für Kostüme, nicht aber für andere Formen wie {GAL}- oder {ALO}-Formen oder für Armored und Apex. Kombinationen ohne Markierung sind nur zum Ausprobieren in Gedanken.</div>'),
    '<b>다이맥스 목록</b><div>다이맥스·거다이맥스 묶음은 <b>2026년 10월 기준</b>으로 Serebii·PoGoMate 정리본과 우리가 날짜를 확인한 출시분을 합친 거예요. 게임 파일에는 다이맥스가 되는지 표시가 없어서 빠진 포켓몬이 있을 수 있어요. 다이맥스 표시는 게임 보관함처럼 오른쪽 위에 붙여 주는 그림이에요.</div>': _f(
        '<b>{DM}清單</b><div>{DM}、{GM}分類是<b>以2026年10月為準</b>，把Serebii、PoGoMate的整理和我們確認過日期的登場內容合在一起。遊戲檔案沒有標示能不能{DM}，所以可能有漏掉的寶可夢。{DM}標誌是像遊戲的寶可夢盒那樣放在右上角的圖。</div>',
        '<b>Lista de {DM}</b><div>Los grupos {DM} y {GM} están <b>actualizados a octubre de 2026</b> y combinan las listas de Serebii y PoGoMate con los lanzamientos cuya fecha hemos comprobado. Los archivos del juego no indican qué Pokémon pueden usar {DM}, así que puede faltar alguno. El icono {DM} es una imagen que se coloca arriba a la derecha, como en el almacenamiento de Pokémon del juego.</div>',
        '<b>Lista de {DM}</b><div>Os grupos {DM} e {GM} estão <b>atualizados até outubro de 2026</b> e juntam as listas do Serebii e do PoGoMate com os lançamentos cuja data nós conferimos. Os arquivos do jogo não indicam quais Pokémon podem usar {DM}, então pode faltar algum. O ícone {DM} é uma imagem colocada no canto superior direito, como no Estoque de Pokémon do jogo.</div>',
        '<b>Liste {DM}</b><div>Les groupes {DM} et {GM} sont <b>à jour en octobre 2026</b> : ils réunissent les listes de Serebii et de PoGoMate et les sorties dont nous avons vérifié la date. Les fichiers du jeu n’indiquent pas quels Pokémon peuvent utiliser {DM}, il peut donc en manquer. L’icône {DM} est une image placée en haut à droite, comme dans le stockage de Pokémon du jeu.</div>',
        '<b>{DM}-Liste</b><div>Die Gruppen {DM} und {GM} haben den <b>Stand Oktober 2026</b> und fassen die Listen von Serebii und PoGoMate mit den Veröffentlichungen zusammen, deren Datum wir geprüft haben. Die Spieldateien kennzeichnen nicht, welche Pokémon {DM} nutzen können, daher können einige fehlen. Das {DM}-Symbol ist ein Bild oben rechts, wie in der Pokémon-Aufbewahrung im Spiel.</div>'),
    '<b>입혀 본 그림</b><div>여기서 만든 카드는 <b>실제 게임 화면이 아니에요</b>. 예를 들어 작년 자흑의 하늘 배경은 뿔카노에게 붙어 나온 적이 없어요. 어떤 모습일지 상상으로 입혀 보는 용도예요.</div>': _f(
        '<b>預覽圖</b><div>在這裡製作的卡片<b>不是實際的遊戲畫面</b>。例如去年的{DS}背卡從來沒有搭配{RHY}登場過。這是用來想像搭配起來會是什麼樣子的。</div>',
        '<b>Imágenes de prueba</b><div>Las tarjetas hechas aquí <b>no son pantallas reales del juego</b>. Por ejemplo, el fondo de {DS} del año pasado nunca salió con {RHY}. Sirven para imaginar cómo quedaría una combinación.</div>',
        '<b>Imagens de prévia</b><div>Os cartões feitos aqui <b>não são telas reais do jogo</b>. Por exemplo, o fundo de {DS} do ano passado nunca saiu com {RHY}. Servem para imaginar como uma combinação ficaria.</div>',
        '<b>Images d’aperçu</b><div>Les cartes créées ici <b>ne sont pas de vrais écrans du jeu</b>. Par exemple, le fond {DS} de l’an dernier n’est jamais sorti avec {RHY}. Elles servent à imaginer le rendu d’une combinaison.</div>',
        '<b>Vorschaubilder</b><div>Die hier erstellten Karten sind <b>keine echten Spielbildschirme</b>. Der Hintergrund „{DS}“ vom letzten Jahr ist zum Beispiel nie mit {RHY} erschienen. Sie sind dazu da, sich eine Kombination vorzustellen.</div>'),
    '<b>바탕만</b><div>일부 배경은 달이나 무늬 같은 효과가 게임 안에서 따로 얹혀요. 그 효과는 파일로 구할 수 없어서 실제 화면보다 단순하게 보입니다.</div>': (
        '<b>僅底圖</b><div>部分背卡的月亮、花紋等效果是在遊戲內另外疊加的。那些效果無法以檔案取得，所以看起來比實際畫面簡單。</div>',
        '<b>Solo base</b><div>En algunos fondos el juego añade aparte efectos como lunas o motivos. Esos efectos no están disponibles como archivos, así que aquí se ven más sencillos que en pantalla.</div>',
        '<b>Só base</b><div>Em alguns fundos o jogo aplica à parte efeitos como luas ou padrões. Esses efeitos não existem como arquivos, por isso aqui parecem mais simples do que na tela.</div>',
        '<b>Base seule</b><div>Sur certains fonds, le jeu ajoute à part des effets comme des lunes ou des motifs. Ces effets ne sont pas disponibles sous forme de fichiers ; les fonds paraissent donc plus simples ici qu’à l’écran.</div>',
        '<b>Nur Basis</b><div>Bei manchen Hintergründen legt das Spiel Effekte wie Monde oder Muster separat darüber. Diese Effekte gibt es nicht als Dateien, deshalb sehen sie hier schlichter aus als im Spiel.</div>'),
    '내 포켓몬, <em>어떤 배경</em>이 제일 어울릴까': ('我的寶可夢最適合<em>哪張背卡</em>？', '¿Qué <em>fondo</em> le queda mejor a tu Pokémon?', 'Qual <em>fundo</em> combina mais com o seu Pokémon?',
                                      'Quel <em>fond</em> va le mieux à ton Pokémon ?', 'Welcher <em>Hintergrund</em> passt am besten zu deinem Pokémon?'),
    '포켓몬과 코스튬을 고르고 배경 카드를 하나씩 입혀 보세요. 다이맥스·거다이맥스만 모아 볼 수도 있고, 다이맥스 표시도 붙일 수 있어요. 마음에 드는 조합은 이미지로 저장해서 교환 구할 때나 자랑할 때 쓰면 됩니다. 서울·인천·제주 같은 한국 배경도 있어요.': _f(
        '選好寶可夢和造型，把背卡一張一張套上去看看。可以只看{DM}、{GM}，也可以加上{DM}標誌。喜歡的組合可以存成圖片，在找人交換或炫耀時使用。也有首爾、仁川、濟州等韓國的背卡。',
        'Elige un Pokémon o un disfraz y pruébale los fondos uno a uno. Puedes ver solo los {DM} o {GM} y añadir también el icono {DM}. Guarda como imagen la combinación que te guste para usarla al buscar intercambios o para presumir. También hay fondos de Corea, como Seúl, Incheon y Jeju.',
        'Escolha um Pokémon ou um fantasiado e teste os fundos um a um. Dá para ver só os {DM} ou {GM} e também adicionar o ícone {DM}. Salve como imagem a combinação de que gostar para usar ao procurar trocas ou para exibir. Também há fundos da Coreia, como Seul, Incheon e Jeju.',
        'Choisis un Pokémon ou un costume et essaie les fonds un par un. Tu peux n’afficher que les {DM} ou {GM} et ajouter aussi l’icône {DM}. Enregistre en image la combinaison qui te plaît pour chercher des échanges ou la montrer. Il y a aussi des fonds de Corée comme Séoul, Incheon et Jeju.',
        'Wähle ein Pokémon oder Kostüm und probiere die Hintergründe nacheinander aus. Du kannst dir nur {DM}- oder {GM}-Pokémon anzeigen lassen und auch das {DM}-Symbol hinzufügen. Speichere eine Kombination, die dir gefällt, als Bild – für die Tauschsuche oder zum Zeigen. Auch koreanische Hintergründe wie Seoul, Incheon und Jeju sind dabei.'),
    '<summary>포켓몬 배경 입혀보기는 어떤 도구인가요?</summary><div>포켓몬과 코스튬을 고르고 배경 카드를 하나씩 입혀 보는 도구예요. 다이맥스·거다이맥스만 모아 볼 수 있고 다이맥스 표시도 붙일 수 있어요. 마음에 드는 조합은 이미지로 저장할 수 있습니다.</div>': _f(
        '<summary>寶可夢背卡預覽是什麼樣的工具？</summary><div>這是選好寶可夢和造型，把Pokémon GO的背卡一張一張套上去看的工具。可以只看{DM}、{GM}，也可以加上{DM}標誌。喜歡的組合可以存成圖片。</div>',
        '<summary>¿Qué es la Vista previa de fondos Pokémon?</summary><div>Es una herramienta para elegir un Pokémon o un disfraz y probarle los fondos de Pokémon GO uno a uno. Puedes ver solo los {DM} o {GM} y añadir el icono {DM}. La combinación que te guste se puede guardar como imagen.</div>',
        '<summary>O que é a Prévia de fundos Pokémon?</summary><div>É uma ferramenta para escolher um Pokémon ou um fantasiado e testar os fundos do Pokémon GO um a um. Dá para ver só os {DM} ou {GM} e adicionar o ícone {DM}. A combinação de que você gostar pode ser salva como imagem.</div>',
        '<summary>Qu’est-ce que l’Aperçu des fonds Pokémon ?</summary><div>C’est un outil pour choisir un Pokémon ou un costume et essayer les fonds de Pokémon GO un par un. Tu peux n’afficher que les {DM} ou {GM} et ajouter l’icône {DM}. La combinaison qui te plaît peut être enregistrée en image.</div>',
        '<summary>Was ist die Pokémon-Hintergrund-Vorschau?</summary><div>Ein Tool, mit dem du ein Pokémon oder Kostüm wählst und die Hintergründe aus Pokémon GO nacheinander ausprobierst. Du kannst dir nur {DM}- oder {GM}-Pokémon anzeigen lassen und das {DM}-Symbol hinzufügen. Eine Kombination, die dir gefällt, lässt sich als Bild speichern.</div>'),
    '<summary>여기서 만든 카드는 실제 게임 화면인가요?</summary><div>아니에요. 여기서 만든 카드는 실제 게임 화면이 아니고, 어떤 모습일지 상상으로 입혀 보는 그림이에요. 일부 배경은 달이나 무늬 같은 효과가 게임 안에서 따로 얹혀서 실제 화면보다 단순하게 보입니다.</div>': (
        '<summary>在這裡製作的卡片是實際的遊戲畫面嗎？</summary><div>不是。在這裡製作的卡片不是實際的遊戲畫面，而是用來想像搭配起來會是什麼樣子的圖。部分背卡的月亮、花紋等效果是在遊戲內另外疊加的，所以看起來比實際畫面簡單。</div>',
        '<summary>¿Las tarjetas hechas aquí son pantallas reales del juego?</summary><div>No. Las tarjetas hechas aquí no son pantallas reales del juego, sino imágenes para imaginar cómo quedaría una combinación. En algunos fondos el juego añade aparte efectos como lunas o motivos, así que aquí se ven más sencillos que en pantalla.</div>',
        '<summary>Os cartões feitos aqui são telas reais do jogo?</summary><div>Não. Os cartões feitos aqui não são telas reais do jogo, e sim imagens para imaginar como uma combinação ficaria. Em alguns fundos o jogo aplica à parte efeitos como luas ou padrões, por isso aqui parecem mais simples do que na tela.</div>',
        '<summary>Les cartes créées ici sont-elles de vrais écrans du jeu ?</summary><div>Non. Les cartes créées ici ne sont pas de vrais écrans du jeu : ce sont des images pour imaginer le rendu d’une combinaison. Sur certains fonds, le jeu ajoute à part des effets comme des lunes ou des motifs ; ils paraissent donc plus simples ici qu’à l’écran.</div>',
        '<summary>Sind die hier erstellten Karten echte Spielbildschirme?</summary><div>Nein. Die hier erstellten Karten sind keine echten Spielbildschirme, sondern Bilder, mit denen man sich eine Kombination vorstellen kann. Bei manchen Hintergründen legt das Spiel Effekte wie Monde oder Muster separat darüber, deshalb sehen sie hier schlichter aus als im Spiel.</div>'),
    '<summary>초록색 "나온 적 있음" 표시는 무슨 뜻인가요?</summary><div>그 포켓몬이 그 배경으로 나온 기록이 있다는 뜻이에요. 기록이 종 번호로만 남아 있어서 코스튬까지 같이 표시하고, 가라르·알로라 같은 다른 모습에는 표시하지 않아요. 표시가 없는 조합은 상상으로 입혀 보는 거예요.</div>': _f(
        '<summary>綠色的「曾經登場」標示是什麼意思？</summary><div>代表有那隻寶可夢以那張背卡登場的紀錄。紀錄只留下圖鑑編號，所以造型寶可夢也會一起標示，但{GAL}、{ALO}等其他樣子不會標示。沒有標示的組合，只是憑想像搭配看看。</div>',
        '<summary>¿Qué significa la marca verde «Ha aparecido»?</summary><div>Significa que hay constancia de que ese Pokémon ha aparecido con ese fondo. Los registros solo guardan el número de especie, así que también se marca en los disfraces, pero no en otras formas como las de {GAL} o {ALO}. Las combinaciones sin marca son solo para imaginar cómo quedarían.</div>',
        '<summary>O que significa a marca verde «Já apareceu»?</summary><div>Significa que há registro de que aquele Pokémon apareceu com aquele fundo. Os registros só guardam o número da espécie, então os fantasiados também recebem a marca, mas outras formas, como as de {GAL} ou {ALO}, não recebem. As combinações sem marca são só para imaginar como ficariam.</div>',
        '<summary>Que signifie la marque verte « Déjà apparu » ?</summary><div>Elle signifie qu’il existe une trace de ce Pokémon apparu avec ce fond. Les relevés ne donnent que le numéro d’espèce : les costumes ont donc aussi la marque, mais pas les autres formes comme celles de {GAL} ou d’{ALO}. Les combinaisons sans marque servent seulement à imaginer le résultat.</div>',
        '<summary>Was bedeutet die grüne Markierung „Schon erschienen“?</summary><div>Sie bedeutet, dass es einen Beleg gibt, dass dieses Pokémon mit diesem Hintergrund erschienen ist. Die Belege nennen nur die Artnummer, deshalb gilt die Markierung auch für Kostüme, nicht aber für andere Formen wie {GAL}- oder {ALO}-Formen. Kombinationen ohne Markierung sind nur zum Ausprobieren in Gedanken.</div>'),
    '<summary>여기 나오는 이로치는 전부 게임에서 잡을 수 있나요?</summary><div>아니에요. 여기 있는 이로치는 게임 파일에 그림이 들어 있는 것 전부예요. 그림은 이벤트 몇 주 전에 먼저 들어오기도 하고, 들어만 있고 아직 안 풀린 것도 있습니다.</div>': (
        '<summary>這裡出現的異色在遊戲裡都抓得到嗎？</summary><div>不是。這裡的異色是遊戲檔案裡有圖片的全部。圖片有時會在活動前幾週先加入，也有只在檔案裡、還沒開放的。</div>',
        '<summary>¿Se pueden atrapar en el juego todos los variocolores que salen aquí?</summary><div>No. Los variocolores de aquí son todos los que tienen imagen en los archivos del juego. A veces las imágenes llegan semanas antes de un evento, y algunas están en los archivos pero aún no se han lanzado.</div>',
        '<summary>Dá para capturar no jogo todos os Brilhantes que aparecem aqui?</summary><div>Não. Os Brilhantes daqui são todos os que têm imagem nos arquivos do jogo. Às vezes as imagens chegam semanas antes de um evento, e algumas estão nos arquivos mas ainda não foram lançadas.</div>',
        '<summary>Peut-on attraper dans le jeu tous les chromatiques présentés ici ?</summary><div>Non. Les chromatiques présentés ici sont tous ceux qui ont une image dans les fichiers du jeu. Les images arrivent parfois des semaines avant un évènement, et certaines sont dans les fichiers sans être encore sorties.</div>',
        '<summary>Kann man alle Schillernden hier im Spiel fangen?</summary><div>Nein. Die Schillernden hier sind alle, zu denen es in den Spieldateien ein Bild gibt. Bilder kommen manchmal Wochen vor einem Event dazu, und manche sind nur in den Dateien und noch nicht veröffentlicht.</div>'),
    '포켓몬 그림: Pokémon GO 게임 파일(PokeMiners 정리본). 배경 그림과 "나온 적 있음" 기록: Bulbapedia · pogokit.com 정리본. 다이맥스 목록: Serebii · PoGoMate 정리본(2026년 10월). 폼·코스튬 이름은 게임 파일의 이름을 풀어 쓴 것이라 공식 명칭과 다를 수 있어요. 닌텐도·나이언틱과 무관한 팬 도구입니다.': _f(
        '寶可夢圖片：Pokémon GO遊戲檔案（PokeMiners整理版）。背卡圖片與「曾經登場」紀錄：Bulbapedia、pogokit.com。{DM}清單：Serebii、PoGoMate（2026年10月）。造型名稱是依遊戲檔案名稱寫成，可能與官方名稱不同。背卡名稱為英文。這是與任天堂、Niantic無關的粉絲工具。',
        'Imágenes de Pokémon: archivos del juego Pokémon GO (recopilados por PokeMiners). Imágenes de fondos y registros de «ha aparecido»: Bulbapedia · pogokit.com. Lista de {DM}: Serebii · PoGoMate (octubre de 2026). Los nombres de disfraces salen de los nombres de archivo del juego y pueden no coincidir con los oficiales. Los nombres de los fondos están en inglés. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
        'Imagens de Pokémon: arquivos do jogo Pokémon GO (compilados por PokeMiners). Imagens de fundos e registros de «já apareceu»: Bulbapedia · pogokit.com. Lista de {DM}: Serebii · PoGoMate (outubro de 2026). Os nomes dos trajes vêm dos nomes de arquivo do jogo e podem diferir dos oficiais. Os nomes dos fundos estão em inglês. Ferramenta feita por fãs, sem ligação com a Nintendo ou a Niantic.',
        'Images de Pokémon : fichiers du jeu Pokémon GO (compilés par PokeMiners). Images des fonds et relevés « déjà apparu » : Bulbapedia · pogokit.com. Liste {DM} : Serebii · PoGoMate (octobre 2026). Les noms de costumes viennent des noms de fichiers du jeu et peuvent différer des noms officiels. Les noms des fonds sont en anglais. Outil de fans, sans lien avec Nintendo ni Niantic.',
        'Pokémon-Bilder: Spieldateien von Pokémon GO (zusammengestellt von PokeMiners). Hintergrundbilder und Belege für „schon erschienen“: Bulbapedia · pogokit.com. {DM}-Liste: Serebii · PoGoMate (Oktober 2026). Kostümnamen sind aus den Dateinamen des Spiels abgeleitet und können von den offiziellen Namen abweichen. Hintergrundnamen sind englisch. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    'NAME.get(n) || "", "거다이맥스", 0, 0, 1]': _f(*['NAME.get(n) || "", "{GM}", 0, 0, 1]'] * 5),
    'pill(32, 30, "이로치", "#FFD86B"': _f(*['pill(32, 30, "{SH}", "#FFD86B"'] * 5),
    '"이 배경으로 나온 적 있어요"': ('"曾以這張背卡登場"', '"Ha aparecido con este fondo"', '"Já apareceu com este fundo"', '"Déjà apparu avec ce fond"', '"Mit diesem Hintergrund erschienen"'),
    '"포켓몬고 이로치 수집가"': ('"Pokémon GO 異色收藏家"',) + ('"Pokémon GO Shiny Collector"',) * 4,
    '"입혀 본 그림 · shinypokemongo.github.io/bg"': tuple('"%s · shinypokemongo.github.io/bg"' % w for w in ('預覽圖', 'Vista previa', 'Prévia', 'Aperçu', 'Vorschau')),
    # 카드 아래 이름: 언어마다 낱말 순서가 달라 통째로 다시 쓴다 (게임 문구 pokemon_name_0025_0598_2: 超極巨化皮卡丘 · Pikachu Gigamax · Gigadynamax-Pikachu)
    '`${useShiny(r) ? "이로치 " : ""}${S.badge === "g" || isG(r) ? "거다이맥스 " : S.badge === "d" ? "다이맥스 " : ""}${r[2]}`': _f(
        '`${{useShiny(r) ? "{SH}" : ""}}${{S.badge === "g" || isG(r) ? "{GM}" : S.badge === "d" ? "{DM}" : ""}}${{r[2]}}`',
        '`${{r[2]}}${{S.badge === "g" || isG(r) ? " {GM}" : S.badge === "d" ? " {DM}" : ""}}${{useShiny(r) ? " variocolor" : ""}}`',
        '`${{r[2]}}${{S.badge === "g" || isG(r) ? " {GM}" : S.badge === "d" ? " {DM}" : ""}}${{useShiny(r) ? " {SH}" : ""}}`',
        '`${{r[2]}}${{S.badge === "g" || isG(r) ? " {GM}" : S.badge === "d" ? " {DM}" : ""}}${{useShiny(r) ? " chromatique" : ""}}`',
        '`${{S.badge === "g" || isG(r) ? "{GM}-" : S.badge === "d" ? "{DM}-" : ""}}${{r[2]}}${{useShiny(r) ? " ({SH})" : ""}}`'),
    '${b[1]} 배경`': ('${b[1]} 背卡`', '${b[1]} (fondo)`', '${b[1]} (fundo)`', '${b[1]} (fond)`', '${b[1]} (Hintergrund)`'),
    '[["d", `다이맥스 (${DROWS.length})`], ["g", `거다이맥스 (${GROWS.length})`], ["c", "코스튬"], ["l", "전설·환상"], ...GENS.map((_, i) => [String(i), `${i + 1}세대`])]': _f(
        '[["d", `{DM} (${{DROWS.length}})`], ["g", `{GM} (${{GROWS.length}})`], ["c", "造型"], ["l", "{LEG}·{MYT}"], ...GENS.map((_, i) => [String(i), `第${{i + 1}}世代`])]',
        '[["d", `{DM} (${{DROWS.length}})`], ["g", `{GM} (${{GROWS.length}})`], ["c", "Disfraces"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]',
        '[["d", `{DM} (${{DROWS.length}})`], ["g", `{GM} (${{GROWS.length}})`], ["c", "Fantasiados"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]',
        '[["d", `{DM} (${{DROWS.length}})`], ["g", `{GM} (${{GROWS.length}})`], ["c", "Costumes"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gén. ${{i + 1}}`])]',
        '[["d", `{DM} (${{DROWS.length}})`], ["g", `{GM} (${{GROWS.length}})`], ["c", "Kostüme"], ["l", "{LEG} · {MYT}"], ...GENS.map((_, i) => [String(i), `Gen. ${{i + 1}}`])]'),
    '`"${S.q}" ${rows.length}개`': ('`「${S.q}」 ${rows.length}個`',) + ('`"${S.q}" ${rows.length}`',) * 4,
    '`${rows.length}종 · 다이맥스가 되는 포켓몬 (2026년 10월 기준, 진화형 포함)`': _f(
        '`${{rows.length}}種 · 可以{DM}的寶可夢（以2026年10月為準，包含進化型）`', '`${{rows.length}} especies · Pokémon que pueden usar {DM} (a octubre de 2026, evoluciones incluidas)`',
        '`${{rows.length}} espécies · Pokémon que podem usar {DM} (até outubro de 2026, evoluções incluídas)`', '`${{rows.length}} espèces · Pokémon pouvant utiliser {DM} (octobre 2026, évolutions comprises)`',
        '`${{rows.length}} Arten · Pokémon, die {DM} nutzen können (Stand Oktober 2026, inkl. Entwicklungen)`'),
    '`${rows.length}종 · 거다이맥스 모습이 있는 포켓몬`': _f(
        '`${{rows.length}}種 · 有{GM}樣子的寶可夢`', '`${{rows.length}} especies · Pokémon con forma {GM}`', '`${{rows.length}} espécies · Pokémon com forma {GM}`',
        '`${{rows.length}} espèces · Pokémon ayant une forme {GM}`', '`${{rows.length}} Arten · Pokémon mit {GM}-Form`'),
    '`${rows.length}개 · 게임에 그림이 들어 있는 것`': ('`${rows.length}個 · 遊戲裡有圖片的`', '`${rows.length} · con imagen en el juego`', '`${rows.length} · com imagem no jogo`', '`${rows.length} · avec une image dans le jeu`', '`${rows.length} · mit Bild im Spiel`'),
    '`${S.mon[2]}이(가) 나온 적 있는 배경 ${nReal}`': ('`${S.mon[2]}登場過的背卡 ${nReal}`', '`${S.mon[2]} ha aparecido con ${nReal}`', '`${S.mon[2]} já apareceu com ${nReal}`',
                                               '`${S.mon[2]} est apparu avec ${nReal}`', '`${S.mon[2]}: erschienen mit ${nReal}`'),
    '`이로치수집가_${S.mon[2]}_${S.bg[1]}.png`': ('`ShinyCollector_${S.mon[2]}_${S.bg[1]}.png`',) * 5,
    '"이로치"), document.fonts.load(\'500 27px "IBM Plex Sans KR"\', "배경")': tuple(
        '"%s"), document.fonts.load(\'500 27px "IBM Plex Sans KR"\', "%s")' % w for w in zip(_T.SH5, ('背卡', 'fondo', 'fundo', 'fond', 'Hintergrund'))),
})
DESC = (f'Preview Pokémon GO backgrounds: put Special and Location Backgrounds on {DM[0]} and {GM[0]} Pokémon, shinies and costumes, add the {DM[0]} mark and save the card as an image.',
        f'ポケモンGOの背景きせかえツール。{DM[1]}・{GM[1]}のポケモンや色違い・コスチュームにスペシャル背景・ロケーション背景を合わせ、{DM[1]}マークも付けて画像で保存できます。',
        f'Pokémon GO背卡預覽工具。把特別背卡、紀念背卡套在{DM5[0]}、{GM5[0]}寶可夢或異色、造型寶可夢上，加上{DM5[0]}標誌，就能存成圖片。',
        f'Vista previa de fondos de Pokémon GO: prueba fondos especiales y fondos de lugar en Pokémon {DM5[1]} y {GM5[1]}, variocolores y disfraces, añade el icono {DM5[1]} y guarda la tarjeta como imagen.',
        f'Prévia de fundos do Pokémon GO: teste Fundos Especiais e Fundos de Localidade em Pokémon {DM5[2]} e {GM5[2]}, Brilhantes e fantasiados, adicione o ícone {DM5[2]} e salve o cartão como imagem.',
        f'Aperçu des fonds de Pokémon GO : essaie les Fonds spéciaux et les Fonds de lieu sur des Pokémon {DM5[3]} et {GM5[3]}, des chromatiques et des costumes, ajoute l’icône {DM5[3]} et enregistre la carte en image.',
        f'Hintergrund-Vorschau für Pokémon GO: Probiere Spezialhintergründe und Ortshintergründe an {DM5[4]}- und {GM5[4]}-Pokémon, Schillernden und Kostümen aus, füge das {DM5[4]}-Symbol hinzu und speichere die Karte als Bild.')
