# 지금 필드리서치 /research/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 자료(ScrapedDuck research.json)는 영어다. 그래서
#   영어판: 과제 문구·보상 이름을 원문 그대로 보여 준다(한국어판의 RULES 표는 통째로 뺀다).
#   일본어판: 과제 문구는 게임 문구(공용/명칭/i18n_english.json ↔ i18n_japanese.json 의 quest_* 키)에
#             영어 원문이 글자 그대로 있는 것만 일본어로 바꾼다. 없으면 영어 원문 그대로 — 추측 번역 금지.
#             포켓몬 이름 = _이름.pokemon(게임 문구 pokemon_name_XXXX), 아이템 = item_*_name, 지역 폼 = *_pokedex_header,
#             호바귀 크기 = form_pumpkaboo_*, 메가에너지 = mega_energy. 코스튬 설명(wearing …)은 게임 문구에 없어 영어 그대로.
# 원본 스크립트의 /*L10N[*/ … /*]L10N*/ 사이(TYPE·GROUP·RULES·ko·rewardKo)를 extra에서 언어별 블록으로 바꾼다.
import json, re
from ._이름 import _load, pokemon

ASSET_NAMES = r'C:\Users\user\포고에셋\_names.json'
A, B = '/*L10N[*/', '/*]L10N*/'
sp = lambda s: ' '.join(s.split())
# 과제 문구로 볼 것만(대화 문구가 quest_ 키에 섞여 있다): 과제는 이런 동사로 시작한다
VERB = re.compile(r'^(catch|make|win|explore|hatch|spin|take|evolve|power|use|earn|send|trade|defeat|battle|transfer|feed|purify|walk|play|complete|open|give|land|mega|rescue|collect|visit|scan|throw|hold|get|reach|add|unlock|fight|participate|obtain|capture|snapshot|claim|join|raise|change|charge|level|follow|challenge|adventure|encounter|show|place|buy|exchange|pet|have|be |do |go |try|find|review|submit|sync|track)\b', re.I)
qkey = lambda s: sp(s).lower().rstrip('.').replace('’', "'")


def quest_table():
    en, ja = _load('english'), _load('japanese')
    t = {}
    for k, v in en.items():
        if not k.startswith('quest_') or k not in ja:
            continue
        e, j = sp(v), sp(ja[k])
        ph = set(re.findall(r'\{(\d)\}', e))
        if ph - {'0'} or set(re.findall(r'\{(\d)\}', j)) != ph or len(e) > 90 or '<' in e or '%' in e or e == j or not VERB.match(e):
            continue
        if not re.search(r'[぀-ヿ一-鿿]', j):
            continue
        t.setdefault(qkey(e), set()).add(j)
    return {k: next(iter(v)) for k, v in sorted(t.items()) if len(v) == 1}   # 일본어가 둘로 갈리는 문구는 뺀다


def item_table():
    en, ja = _load('english'), _load('japanese')
    out = {}
    for k, v in en.items():
        if k.startswith('item_') and k.endswith('_name') and k in ja and sp(v) and sp(v) not in out:
            out[sp(v)] = sp(ja[k])
    out['Stardust'] = sp(ja['pokemon_info_stardust_label'])
    return out


def form_table():
    en, ja = _load('english'), _load('japanese')
    out = {}
    for word in ('Alolan', 'Galarian', 'Hisuian', 'Paldean'):
        ks = [k for k, v in en.items() if sp(v) == f'{word} Form' and k.endswith('_pokedex_header') and k in ja]
        out[word] = sp(ja[ks[0]]) if ks else sp(ja[f'pokedex_info_form_{word.lower()}'])
    return out


J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
COMMON = r'''
  const ORDER = ["event", "catch", "throw", "battle", "explore", "training", "buddy", "rocket"];
  const SIZE = __SIZE__, FORM = __FORM__, ITEM = __ITEM__, MEGA = __MEGA__;
  function rewardKo(name) {
    const mega = name.match(/^(.+?) Mega Energy$/);
    if (mega) { const d = EN2DEX[mega[1].toLowerCase()]; return { kind: "item", ko: d && MEGA ? MEGA.replace("{0}", NAMES[d][0]) : name }; }
    if (ITEM[name]) return { kind: "item", ko: ITEM[name] };
    let base = name, form = "", tail = "";
    const w = name.match(/^(.+?) (wearing .+)$/); if (w) { base = w[1]; tail = ` (${w[2]})`; }
    const p = base.match(/^(\w+) (.+)$/); if (p && FORM[p[1]]) { form = FORM[p[1]]; base = p[2]; }
    const sz = base.match(/^(.+?) \((Small|Average|Large|Super)\)$/); if (sz) { base = sz[1]; tail = ` (${SIZE[sz[2]]})`; }
    const sn = base.match(/^Spinda (\d+)$/); if (sn) { base = "Spinda"; tail = ` ${sn[1]}`; }
    const d = EN2DEX[base.toLowerCase()];
    if (!d || !MEGA) return { kind: "mon", ko: name, dex: d };
    return { kind: "mon", ko: `${NAMES[d][0]}${form ? ` (${form})` : ""}${tail}`, dex: d };
  }
'''
EN_BLOCK = r'''
  const GROUP = { event: "Event tasks now", catch: "Catch", throw: "Throw", battle: "Battle", explore: "Explore", training: "Training", buddy: "Buddy & Friends", rocket: "Team GO Rocket" };
  const ko = (t) => null;
'''
JA_BLOCK = r'''
  const GROUP = { event: "いまのイベントタスク", catch: "捕まえる", throw: "投げる", battle: "バトル", explore: "探索", training: "育成", buddy: "相棒・フレンド", rocket: "GOロケット団" };
  const QUEST = __QUEST__;
  const ko = (t) => {
    const k = t.replace(/\s+/g, " ").trim().toLowerCase().replace(/\.$/, "").replace(/’/g, "'");
    if (QUEST[k]) return QUEST[k];
    for (const m of k.matchAll(/\d[\d,]*/g)) { const j = QUEST[k.slice(0, m.index) + "{0}" + k.slice(m.index + m[0].length)]; if (j) return j.replace("{0}", m[0]); }
    return null;
  };
'''


def extra(src, li):
    # 이름표: 도감번호 → [그 언어 이름, 영어]
    names = json.load(open(ASSET_NAMES, encoding='utf-8'))
    a = src.index('const NAMES = ') + len('const NAMES = '); b = src.index(';', a)
    table = {int(k): [sp(pokemon(int(k), li) or v['en']), v['en']] for k, v in names.items()}
    src = src[:a] + J(table) + src[b:]
    a, b = src.index(A), src.index(B) + len(B)
    en, ja = _load('english'), _load('japanese')
    if li == 0:
        items = {k: k for k in item_table()}
        block = EN_BLOCK + COMMON.replace('__SIZE__', '{}').replace('__FORM__', '{}').replace('__ITEM__', J(items)).replace('__MEGA__', '""')
    else:
        size = {w: sp(ja[f'form_pumpkaboo_{w.lower()}']) for w in ('Small', 'Average', 'Large', 'Super')}
        mega = '{0}の' + sp(ja['mega_energy'])   # 게임 문구 beedrill_mega_energy_field_research 「スピアーのメガエナジー」 꼴
        block = (JA_BLOCK.replace('__QUEST__', J(quest_table()))
                 + COMMON.replace('__SIZE__', J(size)).replace('__FORM__', J(form_table())).replace('__ITEM__', J(item_table())).replace('__MEGA__', J(mega)))
    return src[:a] + block + src[b:]


def post(src, li):
    lang = ('en', 'ja')[li]
    src = src.replace('class="home" href="/"', f'class="home" href="/{lang}/"')
    return src


DESC = ('Current Pokémon GO Field Research tasks and their reward encounters on one page. Find the task that gives a Pokémon, filter by category, and save the list as an image. Data from Leek Duck via ScrapedDuck, refreshed every time the page opens.',
        'いまのポケモンGOフィールドリサーチのタスクとリワードのポケモンを1ページで。ポケモン名でタスクを探し、種類ごとに絞り込み、画像で保存できます。データはLeek Duck（ScrapedDuck）から、開くたびに取得します。')

TABLE = {
    '<title>이로치수집가 지금 필드리서치</title>': ('<title>Pokémon GO Field Research Tasks & Rewards Now · Shiny Collector Tools</title>', '<title>いまのフィールドリサーチ タスクとリワード · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">리서치</span>': ('<span class="here">Research</span>', '<span class="here">リサーチ</span>'),
    '<h1>지금 필드리서치</h1>': ('<h1>Field Research Now</h1>', '<h1>いまのフィールドリサーチ</h1>'),
    'class="vh">상태</h2>': ('class="vh">Status</h2>', 'class="vh">状態</h2>'),
    '자료: Leek Duck (ScrapedDuck) · 열 때마다 새로 받음': ('Data: Leek Duck (ScrapedDuck) · fetched every time you open', 'データ: Leek Duck (ScrapedDuck) · 開くたびに取得'),
    '<span id="when">불러오는 중…</span>': ('<span id="when">Loading…</span>', '<span id="when">読み込み中…</span>'),
    '보상 포켓몬 이름으로 찾기': ('Find by reward Pokémon name', 'リワードのポケモン名で探す'),
    'class="vh">과제 목록</h2>': ('class="vh">Task list</h2>', 'class="vh">タスク一覧</h2>'),
    '<h2 id="sv-h">그림으로 저장</h2>': ('<h2 id="sv-h">Save as image</h2>', '<h2 id="sv-h">画像で保存</h2>'),
    '이벤트 과제와 보상을 한 장으로 만들어요. 레이드 모임이나 친구에게 그대로 보내세요.': ('Turns the event tasks and rewards into one image. Send it straight to your raid group or friends.', 'イベントタスクとリワードを1枚の画像にします。レイド仲間やフレンドにそのまま送れます。'),
    'disabled>이벤트 과제 그림 만들기</button>': ('disabled>Make event task image</button>', 'disabled>イベントタスクの画像を作る</button>'),
    'disabled>지금 보이는 묶음 전부</button>': ('disabled>All groups shown now</button>', 'disabled>いま表示中のグループ全部</button>'),
    '"지금 보이는 묶음 전부" : "이벤트 과제 그림 만들기"': ('"All groups shown now" : "Make event task image"', '"いま表示中のグループ全部" : "イベントタスクの画像を作る"'),
    '과제 문구는 보기 쉽게 풀어 쓴 것이라 게임 안 문구와 조금 다를 수 있어요. 이로치 여부·보상 수량은 공식 공지에서 확인하세요. 포켓스톱을 돌리면 그 스톱의 과제 하나를 받고, 같은 날엔 모든 트레이너가 같은 과제를 받아요.':
        ('Task text is shown as listed by Leek Duck. Check official announcements for shiny availability and reward amounts. Spinning a PokéStop gives you that stop’s one task, and on the same day every Trainer gets the same task from it.',
         'タスクの文は、ゲーム内の文言と一致するものだけ日本語にし、それ以外は英語の原文のまま表示します。色違いの有無やリワードの数は公式のお知らせで確認してください。ポケストップを回すとそのストップのタスクを1つ受け取り、同じ日はすべてのトレーナーが同じタスクを受け取ります。'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>유튜브</b><span>이번 주 일정 영상</span>': ('<b>YouTube</b><span>This week’s schedule videos (Korean)</span>', '<b>YouTube</b><span>今週のスケジュール動画（韓国語）</span>'),
    '<b>블로그</b><span>이달의 일정 한장정리</span>': ('<b>Blog</b><span>This month’s schedule on one page (Korean)</span>', '<b>ブログ</b><span>今月のスケジュールまとめ（韓国語）</span>'),
    '레이드 3번 이기면 <em>누굴 만나나</em> — 지금 과제가 한눈에': ('Win 3 raids — <em>who do you meet?</em> Current tasks at a glance', 'レイドに3回勝つと<em>誰に会える？</em> いまのタスクがひと目で'),
    '포켓스톱을 돌리면 받는 필드리서치 과제와 그 보상을 한국어로 정리했어요. 이벤트 과제는 맨 위에, 나머지는 잡기·던지기·배틀처럼 종류별로요. 자료는 Leek Duck이 모은 것을 페이지가 열릴 때 바로 받아오기 때문에 이벤트가 바뀌면 자동으로 바뀝니다.':
        ('The Field Research tasks you get from spinning PokéStops, with their rewards. Event tasks come first, and the rest are grouped by kind, such as catching, throwing and battling. The data collected by Leek Duck is fetched the moment the page opens, so it changes automatically when the event changes.',
         'ポケストップを回すと受け取れるフィールドリサーチのタスクとそのリワードをまとめました。イベントタスクはいちばん上に、ほかは捕まえる・投げる・バトルなど種類ごとに並びます。データはLeek Duckが集めたものをページを開いた時に取得するので、イベントが変わると自動で変わります。'),
    '필드리서치 과제와 보상 자료는 어디에서 가져오나요?': ('Where does the Field Research task and reward data come from?', 'フィールドリサーチのタスクとリワードのデータはどこから取得していますか？'),
    '이 정리한 것을 <a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>(Leek Duck 허락 아래 공개된 데이터)을 통해 받습니다.':
        (' compiles it, and it is received through <a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a> (data published with Leek Duck’s permission).',
         'がまとめたものを<a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>（Leek Duckの許可のもと公開されているデータ）を通して取得しています。'),
    '과제 목록은 언제 갱신되나요?': ('When is the task list updated?', 'タスク一覧はいつ更新されますか？'),
    '페이지가 열릴 때마다 자료를 새로 받아오기 때문에 이벤트가 바뀌면 자동으로 바뀝니다.': ('The data is fetched again every time the page opens, so it changes automatically when the event changes.', 'ページを開くたびにデータを取得し直すので、イベントが変わると自動で変わります。'),
    '보상 포켓몬 옆 CP는 무슨 뜻인가요?': ('What does the CP next to a reward Pokémon mean?', 'リワードのポケモンの横のCPは何を表していますか？'),
    '100% 개체 기준 최대값입니다.': ('It is the maximum CP, for a 100% IV Pokémon.', '個体値100%の場合の最大値です。'),
    '필드리서치 과제는 어떻게 받나요?': ('How do you get a Field Research task?', 'フィールドリサーチのタスクはどうやって受け取りますか？'),
    '포켓스톱을 돌리면 그 스톱의 과제 하나를 받고, 같은 날엔 모든 트레이너가 같은 과제를 받아요.': ('Spinning a PokéStop gives you that stop’s one task, and on the same day every Trainer gets the same task from it.', 'ポケストップを回すとそのストップのタスクを1つ受け取り、同じ日はすべてのトレーナーが同じタスクを受け取ります。'),
    '<div>과제·보상 자료: ': ('<div>Task and reward data: compiled by ', '<div>タスク・リワードのデータ: '),
    '이 정리한 것을 <a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>(Leek Duck 허락 아래 공개된 데이터)을 통해 받습니다. 이 페이지는 광고·유료 없이 운영합니다. CP는 100% 개체 기준 최대값. 포켓몬 이름은 게임 한국어 표기, 코스튬 설명은 공식 공지 표기(모르는 것은 "코스튬"으로만). 닌텐도·나이언틱과 무관한 팬 도구입니다.':
        (' and received through <a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a> (data published with Leek Duck’s permission). This page runs with no ads and no paid features. CP is the maximum, for a 100% IV Pokémon. Task text, Pokémon names and costume descriptions are shown as listed by Leek Duck. A fan tool not affiliated with Nintendo or Niantic.',
         'がまとめたものを<a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>（Leek Duckの許可のもと公開されているデータ）を通して取得しています。このページは広告・有料なしで運営しています。CPは個体値100%の場合の最大値。ポケモンの名前はゲーム内の日本語表記、コスチュームの説明は英語の原文のままです。任天堂・Nianticとは無関係のファンツールです。'),
    # 스크립트 안 문구
    '[["all", "전부", DATA.length]': ('[["all", "All", DATA.length]', '[["all", "すべて", DATA.length]'),
    '<small>${list.length}개</small>': ('<small>${list.length}</small>', '<small>${list.length}件</small>'),
    '보여 줄 과제가 없어요.': ('No tasks to show.', '表示するタスクがありません。'),
    '${isEvent ? "이벤트 과제" : "과제"}': ('${isEvent ? "EVENT TASK" : "TASK"}', '${isEvent ? "イベントタスク" : "タスク"}'),
    '보상 자료 없음': ('No reward data', 'リワードのデータなし'),
    '`${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()} 기준 · 포켓스톱을 돌려 받는 과제`':
        ('`As of ${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()} · Tasks from spinning PokéStops`', '`${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()} 時点 · ポケストップを回して受け取るタスク`'),
    '"포켓몬고 이로치 수집가 · shinypokemongo.github.io · 자료 Leek Duck (ScrapedDuck)"':
        ('"Pokémon GO Shiny Collector · shinypokemongo.github.io · Data: Leek Duck (ScrapedDuck)"', '"ポケモンGO 色違いコレクター · shinypokemongo.github.io · データ Leek Duck (ScrapedDuck)"'),
    '[["지금 이벤트 필드리서치", ': ('[["Event Field Research Now", ', '[["いまのイベントフィールドリサーチ", '),
    '`만드는 중… ${i + 1}/${jobs.length}`': ('`Making… ${i + 1}/${jobs.length}`', '`作成中… ${i + 1}/${jobs.length}`'),
    '<img src="${url}" alt="${title} 그림"><a download="필드리서치_${title}.png" href="${url}">${title} 그림 내려받기</a>':
        ('<img src="${url}" alt="${title} image"><a download="field-research_${title}.png" href="${url}">Download image: ${title}</a>',
         '<img src="${url}" alt="${title} の画像"><a download="field-research_${title}.png" href="${url}">${title} の画像をダウンロード</a>'),
    '`불러온 시각 <b>${now.getMonth() + 1}/${now.getDate()} ${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}</b> · 과제 <b>${d.length}</b>개`':
        ('`Loaded <b>${now.getMonth() + 1}/${now.getDate()} ${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}</b> · <b>${d.length}</b> tasks`',
         '`取得時刻 <b>${now.getMonth() + 1}/${now.getDate()} ${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}</b> · タスク <b>${d.length}</b>件`'),
    '`과제 ${d.length}개를 받았어요`': ('`Got ${d.length} tasks`', '`タスクを${d.length}件受け取りました`'),
    '"자료를 못 받았어요."': ('"Could not get the data."', '"データを取得できませんでした。"'),
    '지금은 자료를 불러오지 못했어요(${e.message}). 잠시 뒤 다시 열거나 <a href="https://leekduck.com/research/">Leek Duck 원본</a>을 보세요.':
        ('The data could not be loaded right now (${e.message}). Open the page again in a moment, or see <a href="https://leekduck.com/research/">the original on Leek Duck</a>.',
         'いまはデータを読み込めませんでした（${e.message}）。少し待って開き直すか、<a href="https://leekduck.com/research/">Leek Duckの元ページ</a>をご覧ください。'),
}
