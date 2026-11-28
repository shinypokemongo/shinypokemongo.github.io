# 지금 필드리서치 /research/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 자료(ScrapedDuck research.json)는 영어다. 그래서
#   영어판: 과제 문구·보상 이름을 원문 그대로 보여 준다(한국어판의 RULES 표는 통째로 뺀다).
#   일본어판: 과제 문구는 게임 문구(공용/명칭/i18n_english.json ↔ i18n_japanese.json 의 quest_* 키)에
#             영어 원문이 글자 그대로 있는 것만 일본어로 바꾼다. 없으면 영어 원문 그대로 — 추측 번역 금지.
#             포켓몬 이름 = _이름.pokemon(게임 문구 pokemon_name_XXXX), 아이템 = item_*_name, 지역 폼 = *_pokedex_header,
#             호바귀 크기 = form_pumpkaboo_*, 메가에너지 = mega_energy. 코스튬 설명(wearing …)은 게임 문구에 없어 영어 그대로.
# 원본 스크립트의 /*L10N[*/ … /*]L10N*/ 사이(TYPE·GROUP·RULES·ko·rewardKo)를 extra에서 언어별 블록으로 바꾼다.
import json, re
from ._이름 import _load, pokemon, game, CODES

ASSET_NAMES = r'C:\Users\user\포고에셋\_names.json'
A, B = '/*L10N[*/', '/*]L10N*/'
sp = lambda s: ' '.join(s.split())
# 과제 문구로 볼 것만(대화 문구가 quest_ 키에 섞여 있다): 과제는 이런 동사로 시작한다
VERB = re.compile(r'^(catch|make|win|explore|hatch|spin|take|evolve|power|use|earn|send|trade|defeat|battle|transfer|feed|purify|walk|play|complete|open|give|land|mega|rescue|collect|visit|scan|throw|hold|get|reach|add|unlock|fight|participate|obtain|capture|snapshot|claim|join|raise|change|charge|level|follow|challenge|adventure|encounter|show|place|buy|exchange|pet|have|be |do |go |try|find|review|submit|sync|track)\b', re.I)
qkey = lambda s: sp(s).lower().rstrip('.').replace('’', "'")


def quest_table(li=1):
    # li 1 일본어(원래 그대로) · li 2~6 새 언어도 같은 방식: 영어 원문과 글자 그대로 맞는 게임 문구만
    en, ja = _load('english'), game(li)
    script = {1: r'[぀-ヿ一-鿿]', 2: r'[一-鿿]'}.get(li)
    t = {}
    for k, v in en.items():
        if not k.startswith('quest_') or k not in ja:
            continue
        e, j = sp(v), sp(ja[k])
        ph = set(re.findall(r'\{(\d)\}', e))
        if ph - {'0'} or set(re.findall(r'\{(\d)\}', j)) != ph or len(e) > 90 or '<' in e or '%' in e or e == j or not VERB.match(e):
            continue
        if script and not re.search(script, j):
            continue
        t.setdefault(qkey(e), set()).add(j)
    return {k: next(iter(v)) for k, v in sorted(t.items()) if len(v) == 1}   # 일본어가 둘로 갈리는 문구는 뺀다(새 언어도 같다)


def item_table(li=1):
    en, ja = _load('english'), game(li)
    out = {}
    for k, v in en.items():
        if k.startswith('item_') and k.endswith('_name') and k in ja and sp(v) and sp(v) not in out:
            out[sp(v)] = sp(ja[k])
    out['Stardust'] = sp(ja['pokemon_info_stardust_label'].replace('-\n', '') if li >= 2 else ja['pokemon_info_stardust_label'])   # 독일어 문구는 줄바꿈 하이픈(Sternen-↵staub)
    return out


def form_table(li=1):
    en, ja = _load('english'), game(li)
    out = {}
    for word in ('Alolan', 'Galarian', 'Hisuian', 'Paldean'):
        if li >= 2:
            # 새 언어: 게임 문구 *_pokedex_header(「Forma de Alola」 꼴). 대문자로만 적힌 것(HISUI·PALDEA)은 같은 언어의 알로라 문구처럼 낱말 첫 글자만 크게
            ks = [k for k, v in en.items() if sp(v).lower() == f'{word} Form'.lower() and k.endswith('_pokedex_header') and k in ja]
            v = sp(ja[ks[0]])
            if v == v.upper() and v != v.lower():
                v = re.sub(r"\b(De|Do|Da|Du|D)\b", lambda m: m.group(1).lower(), v.title())
            out[word] = v
            continue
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

# 새 언어 5개(li 2~6)도 일본어판과 같은 블록. 묶음 이름만 그 언어로(GO로켓단·파트너·프렌드는 게임 문구 combat_grunt_title·general_buddy·friend_plural)
GROUPS = {
    2: '{ event: "目前的活動課題", catch: "捕捉", throw: "投球", battle: "對戰", explore: "探索", training: "培育", buddy: "夥伴・朋友", rocket: "GO火箭隊" }',
    3: '{ event: "Tareas del evento actual", catch: "Capturar", throw: "Lanzar", battle: "Combates", explore: "Explorar", training: "Entrenamiento", buddy: "Compañero y amigos", rocket: "Team GO Rocket" }',
    4: '{ event: "Tarefas do evento atual", catch: "Pegar", throw: "Arremessar", battle: "Batalhas", explore: "Explorar", training: "Treinamento", buddy: "Companheiro e amigos", rocket: "Equipe GO Rocket" }',
    5: '{ event: "Tâches de l’évènement en cours", catch: "Attraper", throw: "Lancer", battle: "Combat", explore: "Explorer", training: "Entraînement", buddy: "Copain et amis", rocket: "Team GO Rocket" }',
    6: '{ event: "Aktuelle Event-Aufgaben", catch: "Fangen", throw: "Werfen", battle: "Kampf", explore: "Erkunden", training: "Training", buddy: "Kumpel & Freunde", rocket: "Team GO Rocket" }',
}
# 메가에너지 이름 꼴: 게임 문구 beedrill_mega_energy_field_research 의 어순(大針蜂超級能量 · Megaenergía Beedrill · Megaenergia de Beedrill · Méga-Énergie Dardargnan · Bibor-Mega-Energie)
MEGA_FMT = {2: '{0}%s', 3: '%s {0}', 4: '%s de {0}', 5: '%s {0}', 6: '{0}-%s'}
# CP의 그 언어 게임 표기(general_cp): 스페인어·포르투갈어·프랑스어 PC, 독일어 WP, 중국어 CP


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
    elif li >= 2:
        g = game(li)
        size = {w: sp(g[f'form_pumpkaboo_{w.lower()}']) for w in ('Small', 'Average', 'Large', 'Super')}
        mega = MEGA_FMT[li] % sp(g['mega_energy'])
        head = JA_BLOCK.replace(JA_BLOCK[JA_BLOCK.index('{ event:'):JA_BLOCK.index('};') + 1], GROUPS[li])
        assert GROUPS[li] in head
        block = (head.replace('__QUEST__', J(quest_table(li)))
                 + COMMON.replace('__SIZE__', J(size)).replace('__FORM__', J(form_table(li))).replace('__ITEM__', J(item_table(li))).replace('__MEGA__', J(mega)))
    else:
        size = {w: sp(ja[f'form_pumpkaboo_{w.lower()}']) for w in ('Small', 'Average', 'Large', 'Super')}
        mega = '{0}の' + sp(ja['mega_energy'])   # 게임 문구 beedrill_mega_energy_field_research 「スピアーのメガエナジー」 꼴
        block = (JA_BLOCK.replace('__QUEST__', J(quest_table()))
                 + COMMON.replace('__SIZE__', J(size)).replace('__FORM__', J(form_table())).replace('__ITEM__', J(item_table())).replace('__MEGA__', J(mega)))
    return src[:a] + block + src[b:]


def post(src, li):
    lang = CODES[li]
    src = src.replace('class="home" href="/"', f'class="home" href="/{lang}/"')
    if li >= 2:
        cp = sp(game(li)['general_cp'])
        if cp != 'CP':   # 카드와 저장 그림의 「100% CP」
            assert src.count('100% CP ') == 2, src.count('100% CP ')
            src = src.replace('100% CP ', f'100% {cp} ')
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

# ───────── 새 언어 5개 (2026-11-28): MORE = {한국어: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)} ─────────
# 게임 문구에서 가져온 말: 필드리서치(quests_field_research_task·field_research) 田野調查 / investigación de campo / pesquisa de campo / Étude de terrain / Feldforschung,
# 과제(quests_quest) 課題 / Tareas / Tarefas / Tâches / Aufgaben, 포켓스톱(pokestop_general) 寶可補給站 / Poképarada / Poképarada / PokéStop / PokéStop,
# 리워드(rewards_banner), 레이드(raid), 색이 다른(filter_label_shiny), CP(general_cp: PC·PC·PC·WP), 트레이너(combat_move_panel_header_trainer_battle 등).
# 개체값(IV)은 게임 문구에 없어 직접 옮김 — 보고의 확인 필요 목록
def _k(frag):
    if frag in TABLE:
        return frag
    ks = [k for k in TABLE if frag in k]
    assert len(ks) == 1, (frag, ks)
    return ks[0]

_SD = '<a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>'
_LD = '<a href="https://leekduck.com/research/">'
# 「포켓스톱을 돌리면 … 같은 과제를 받아요」 — 안내 글 끝과 자주 묻는 질문 답에 같이 쓴다
_SPIN = ('旋轉寶可補給站會拿到該補給站的一個課題，同一天所有訓練家拿到的課題都相同。',
         'Al girar una Poképarada recibes la única tarea de esa parada, y el mismo día todos los Entrenadores reciben la misma tarea.',
         'Ao girar uma Poképarada, você recebe a única tarefa daquela parada, e no mesmo dia todos os Treinadores recebem a mesma tarefa.',
         'En faisant tourner un PokéStop, tu reçois l’unique tâche de ce PokéStop, et le même jour tous les Dresseurs reçoivent la même tâche.',
         'Drehst du einen PokéStop, bekommst du die eine Aufgabe dieses PokéStops, und am selben Tag bekommen alle Trainer dieselbe Aufgabe.')
_VIA = (f'整理的內容，透過{_SD}（經Leek Duck同意公開的資料）取得。',
        f' los recopila y se reciben a través de {_SD} (datos publicados con permiso de Leek Duck).',
        f' compila os dados, que são recebidos pelo {_SD} (dados publicados com permissão do Leek Duck).',
        f' les compile, et elles sont récupérées via {_SD} (données publiées avec l’accord de Leek Duck).',
        f' stellt sie zusammen; abgerufen werden sie über {_SD} (mit Erlaubnis von Leek Duck veröffentlichte Daten).')
_AUTO = ('每次開啟頁面都會重新取得資料，所以活動更換時會自動更新。',
         'Los datos se descargan de nuevo cada vez que se abre la página, así que cambian solos cuando cambia el evento.',
         'Os dados são baixados de novo toda vez que a página é aberta, então mudam sozinhos quando o evento muda.',
         'Les données sont récupérées à chaque ouverture de la page ; elles changent donc automatiquement quand l’évènement change.',
         'Die Daten werden bei jedem Öffnen der Seite neu geladen und ändern sich daher automatisch, wenn das Event wechselt.')
_TIME = '<b>${now.getMonth() + 1}/${now.getDate()} ${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}</b>'
_DAY = '${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()}'
_BTN1 = ('製作活動課題圖片', 'Crear imagen de tareas del evento', 'Criar imagem das tarefas do evento', 'Créer l’image des tâches de l’évènement', 'Bild der Event-Aufgaben erstellen')
_BTN2 = ('目前顯示的分類全部', 'Todos los grupos visibles', 'Todos os grupos visíveis', 'Tous les groupes affichés', 'Alle angezeigten Gruppen')

MORE = {_k(k): v for k, v in {
    '<title>이로치수집가 지금 필드리서치</title>': (
        '<title>寶可夢GO 目前的田野調查課題與獎勵 · 異色收藏家工具箱</title>',
        '<title>Tareas de investigación de campo de Pokémon GO ahora y sus recompensas · Shiny Collector Tools</title>',
        '<title>Tarefas de pesquisa de campo do Pokémon GO agora e suas recompensas · Shiny Collector Tools</title>',
        '<title>Études de terrain Pokémon GO du moment : tâches et récompenses · Shiny Collector Tools</title>',
        '<title>Aktuelle Feldforschungsaufgaben in Pokémon GO und ihre Belohnungen · Shiny Collector Tools</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('寶可夢GO <b>異色收藏家</b> 工具箱',) + ('Pokémon GO <b>Shiny Collector</b> Tools',) * 4,
    '포켓몬고 <b>이로치 수집가</b>': ('寶可夢GO <b>異色收藏家</b>',) + ('Pokémon GO <b>Shiny Collector</b>',) * 4,
    '<span class="here">리서치</span>': ('<span class="here">調查</span>', '<span class="here">Tareas</span>', '<span class="here">Tarefas</span>', '<span class="here">Tâches</span>', '<span class="here">Aufgaben</span>'),
    '<h1>지금 필드리서치</h1>': ('<h1>目前的田野調查</h1>', '<h1>Investigación de campo ahora</h1>', '<h1>Pesquisa de campo agora</h1>', '<h1>Études de terrain du moment</h1>', '<h1>Feldforschung aktuell</h1>'),
    'class="vh">상태</h2>': ('class="vh">狀態</h2>', 'class="vh">Estado</h2>', 'class="vh">Status</h2>', 'class="vh">État</h2>', 'class="vh">Status</h2>'),
    '자료: Leek Duck (ScrapedDuck) · 열 때마다 새로 받음': (
        '資料：Leek Duck (ScrapedDuck) · 每次開啟時重新取得', 'Datos: Leek Duck (ScrapedDuck) · se descargan cada vez que abres', 'Dados: Leek Duck (ScrapedDuck) · baixados toda vez que você abre',
        'Données : Leek Duck (ScrapedDuck) · récupérées à chaque ouverture', 'Daten: Leek Duck (ScrapedDuck) · bei jedem Öffnen neu geladen'),
    '<span id="when">불러오는 중…</span>': tuple(f'<span id="when">{x}</span>' for x in ('讀取中…', 'Cargando…', 'Carregando…', 'Chargement…', 'Lädt …')),
    '보상 포켓몬 이름으로 찾기': ('用獎勵寶可夢的名稱搜尋', 'Buscar por Pokémon de recompensa', 'Buscar por Pokémon de recompensa', 'Chercher par Pokémon en récompense', 'Nach Belohnungs-Pokémon suchen'),
    'class="vh">과제 목록</h2>': ('class="vh">課題一覽</h2>', 'class="vh">Lista de tareas</h2>', 'class="vh">Lista de tarefas</h2>', 'class="vh">Liste des tâches</h2>', 'class="vh">Aufgabenliste</h2>'),
    '<h2 id="sv-h">그림으로 저장</h2>': tuple(f'<h2 id="sv-h">{x}</h2>' for x in ('儲存成圖片', 'Guardar como imagen', 'Salvar como imagem', 'Enregistrer en image', 'Als Bild speichern')),
    '이벤트 과제와 보상을 한 장으로 만들어요.': (
        '把活動課題和獎勵做成一張圖，直接傳給團體戰群組或朋友吧。',
        'Convierte las tareas del evento y sus recompensas en una sola imagen. Envíala tal cual a tu grupo de incursiones o a tus amigos.',
        'Transforma as tarefas do evento e as recompensas em uma única imagem. Envie direto para o seu grupo de reides ou para os amigos.',
        'Réunit les tâches de l’évènement et leurs récompenses en une seule image. Envoie-la telle quelle à ton groupe de Raids ou à tes amis.',
        'Macht aus den Event-Aufgaben und ihren Belohnungen ein einziges Bild. Schick es direkt an deine Raid-Gruppe oder deine Freunde.'),
    'disabled>이벤트 과제 그림 만들기</button>': tuple(f'disabled>{x}</button>' for x in _BTN1),
    'disabled>지금 보이는 묶음 전부</button>': tuple(f'disabled>{x}</button>' for x in _BTN2),
    '"지금 보이는 묶음 전부" : "이벤트 과제 그림 만들기"': tuple(f'"{b}" : "{a}"' for a, b in zip(_BTN1, _BTN2)),
    '과제 문구는 보기 쉽게 풀어 쓴 것이라': (
        '課題文字只有和遊戲內文字完全一致的才顯示為繁體中文，其餘保留英文原文。是否有異色、獎勵數量請以官方公告為準。' + _SPIN[0],
        'El texto de las tareas se muestra en español solo cuando coincide con el texto del juego; el resto queda en el inglés original. Consulta los anuncios oficiales para saber si hay variocolor y la cantidad de las recompensas. ' + _SPIN[1],
        'O texto das tarefas aparece em português só quando coincide com o texto do jogo; o restante fica no inglês original. Confira nos anúncios oficiais se há Brilhante e a quantidade das recompensas. ' + _SPIN[2],
        'Le texte des tâches n’est affiché en français que lorsqu’il correspond au texte du jeu ; le reste demeure dans l’anglais d’origine. Vérifie dans les annonces officielles la présence de chromatiques et les quantités de récompenses. ' + _SPIN[3],
        'Aufgabentexte erscheinen nur dann auf Deutsch, wenn sie mit dem Spieltext übereinstimmen; alles andere bleibt im englischen Original. Ob es schillernde Pokémon gibt und wie hoch die Belohnungen sind, steht in den offiziellen Ankündigungen. ' + _SPIN[4]),
    'aria-label="더 보기"': ('aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    '<b>유튜브</b><span>이번 주 일정 영상</span>': (
        '<b>YouTube</b><span>本週行程影片（韓語）</span>', '<b>YouTube</b><span>Vídeos de la agenda de la semana (en coreano)</span>', '<b>YouTube</b><span>Vídeos da agenda da semana (em coreano)</span>',
        '<b>YouTube</b><span>Vidéos du programme de la semaine (en coréen)</span>', '<b>YouTube</b><span>Videos zum Wochenplan (Koreanisch)</span>'),
    '<b>블로그</b><span>이달의 일정 한장정리</span>': (
        '<b>部落格</b><span>本月行程一張圖整理（韓語）</span>', '<b>Blog</b><span>La agenda del mes en una página (en coreano)</span>', '<b>Blog</b><span>A agenda do mês em uma página (em coreano)</span>',
        '<b>Blog</b><span>Le programme du mois en une page (en coréen)</span>', '<b>Blog</b><span>Der Monatsplan auf einer Seite (Koreanisch)</span>'),
    '레이드 3번 이기면 <em>누굴 만나나</em>': (
        '贏3場團體戰<em>會遇到誰</em>——目前的課題一目了然',
        'Gana 3 incursiones: <em>¿a quién encuentras?</em> Las tareas de ahora de un vistazo',
        'Vença 3 reides: <em>quem você encontra?</em> As tarefas de agora em um relance',
        'Gagne 3 Raids : <em>qui rencontres-tu ?</em> Les tâches du moment en un coup d’œil',
        '3 Raids gewinnen – <em>wen triffst du?</em> Die aktuellen Aufgaben auf einen Blick'),
    '포켓스톱을 돌리면 받는 필드리서치 과제와 그 보상을 한국어로 정리했어요.': (
        '整理了旋轉寶可補給站可拿到的田野調查課題和獎勵。活動課題放在最上面，其餘依捕捉、投球、對戰等種類排列。資料是Leek Duck整理的內容，在頁面開啟時即時取得，所以活動更換時會自動更新。',
        'Las tareas de investigación de campo que recibes al girar Poképaradas, con sus recompensas. Las tareas del evento van primero y el resto se agrupa por tipo: capturar, lanzar, combates… Los datos que recopila Leek Duck se descargan en el momento de abrir la página, así que cambian solos cuando cambia el evento.',
        'As tarefas de pesquisa de campo que você recebe ao girar Poképaradas, com as recompensas. As tarefas do evento vêm primeiro e o restante é agrupado por tipo: pegar, arremessar, batalhas… Os dados reunidos pelo Leek Duck são baixados no momento em que a página abre, então mudam sozinhos quando o evento muda.',
        'Les tâches d’Étude de terrain que tu reçois en faisant tourner des PokéStops, avec leurs récompenses. Les tâches de l’évènement viennent en premier, les autres sont regroupées par type : attraper, lancer, combat… Les données rassemblées par Leek Duck sont récupérées à l’ouverture de la page ; elles changent donc automatiquement quand l’évènement change.',
        'Die Feldforschungsaufgaben, die du beim Drehen von PokéStops bekommst, samt Belohnungen. Event-Aufgaben stehen ganz oben, der Rest ist nach Art gruppiert: Fangen, Werfen, Kampf … Die von Leek Duck gesammelten Daten werden beim Öffnen der Seite geladen und ändern sich daher automatisch, wenn das Event wechselt.'),
    '필드리서치 과제와 보상 자료는 어디에서 가져오나요?': (
        '田野調查課題和獎勵的資料是從哪裡來的？', '¿De dónde salen los datos de tareas y recompensas de investigación de campo?', 'De onde vêm os dados de tarefas e recompensas de pesquisa de campo?',
        'D’où viennent les données des tâches et récompenses d’Étude de terrain ?', 'Woher stammen die Daten zu Feldforschungsaufgaben und Belohnungen?'),
    '이 정리한 것을 <a href="https://github.com/bigfoott/ScrapedDuck">ScrapedDuck</a>(Leek Duck 허락 아래 공개된 데이터)을 통해 받습니다.': _VIA,
    '과제 목록은 언제 갱신되나요?': ('課題一覽什麼時候更新？', '¿Cuándo se actualiza la lista de tareas?', 'Quando a lista de tarefas é atualizada?', 'Quand la liste des tâches est-elle mise à jour ?', 'Wann wird die Aufgabenliste aktualisiert?'),
    '페이지가 열릴 때마다 자료를 새로 받아오기 때문에 이벤트가 바뀌면 자동으로 바뀝니다.': _AUTO,
    '보상 포켓몬 옆 CP는 무슨 뜻인가요?': (
        '獎勵寶可夢旁邊的CP是什麼意思？', '¿Qué significan los PC junto al Pokémon de recompensa?', 'O que significa o PC ao lado do Pokémon de recompensa?',
        'Que signifient les PC à côté du Pokémon en récompense ?', 'Was bedeuten die WP neben dem Belohnungs-Pokémon?'),
    '100% 개체 기준 최대값입니다.': ('是個體值100%時的最大值。', 'Es el valor máximo, con IV del 100 %.', 'É o valor máximo, com IV de 100%.', 'C’est la valeur maximale, pour des IV de 100 %.', 'Das ist der Höchstwert bei 100 % IV.'),
    '필드리서치 과제는 어떻게 받나요?': (
        '田野調查課題要怎麼拿到？', '¿Cómo se consigue una tarea de investigación de campo?', 'Como receber uma tarefa de pesquisa de campo?', 'Comment obtenir une tâche d’Étude de terrain ?', 'Wie bekommt man eine Feldforschungsaufgabe?'),
    '포켓스톱을 돌리면 그 스톱의 과제 하나를 받고, 같은 날엔 모든 트레이너가 같은 과제를 받아요.': _SPIN,
    '<div>과제·보상 자료: ': ('<div>課題・獎勵資料：', '<div>Datos de tareas y recompensas: ', '<div>Dados de tarefas e recompensas: ', '<div>Données des tâches et récompenses : ', '<div>Daten zu Aufgaben und Belohnungen: '),
    '이 페이지는 광고·유료 없이 운영합니다.': (
        _VIA[0] + '本頁面無廣告、無付費功能。CP為個體值100%時的最大值。寶可夢名稱為遊戲內的繁體中文名稱，造型說明保留英文原文。本工具為粉絲自製，與任天堂、Niantic無關。',
        _VIA[1] + ' Esta página funciona sin anuncios ni funciones de pago. Los PC son el máximo, con IV del 100 %. Los nombres de Pokémon son los del juego en español; las descripciones de disfraces quedan en el inglés original. Herramienta de fans sin relación con Nintendo ni Niantic.',
        _VIA[2] + ' Esta página funciona sem anúncios e sem recursos pagos. O PC é o máximo, com IV de 100%. Os nomes dos Pokémon são os do jogo em português; as descrições de fantasias ficam no inglês original. Ferramenta de fãs sem relação com a Nintendo ou a Niantic.',
        _VIA[3] + ' Cette page fonctionne sans publicité ni fonction payante. Les PC sont le maximum, pour des IV de 100 %. Les noms des Pokémon sont ceux du jeu en français ; les descriptions de costumes restent dans l’anglais d’origine. Outil de fans sans lien avec Nintendo ni Niantic.',
        _VIA[4] + ' Diese Seite kommt ohne Werbung und ohne Bezahlfunktionen aus. Die WP sind der Höchstwert bei 100 % IV. Pokémon-Namen sind die deutschen Namen aus dem Spiel; Kostümbeschreibungen bleiben im englischen Original. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    '[["all", "전부", DATA.length]': tuple('[["all", "%s", DATA.length]' % x for x in ('全部', 'Todas', 'Todas', 'Toutes', 'Alle')),
    '<small>${list.length}개</small>': ('<small>${list.length}個</small>',) + ('<small>${list.length}</small>',) * 4,
    '보여 줄 과제가 없어요.': ('沒有可顯示的課題。', 'No hay tareas que mostrar.', 'Nenhuma tarefa para mostrar.', 'Aucune tâche à afficher.', 'Keine Aufgaben zum Anzeigen.'),
    '${isEvent ? "이벤트 과제" : "과제"}': tuple('${isEvent ? "%s" : "%s"}' % x for x in (
        ('活動課題', '課題'), ('TAREA DEL EVENTO', 'TAREA'), ('TAREFA DO EVENTO', 'TAREFA'), ('TÂCHE DE L’ÉVÈNEMENT', 'TÂCHE'), ('EVENT-AUFGABE', 'AUFGABE'))),
    '보상 자료 없음': ('沒有獎勵資料', 'Sin datos de recompensa', 'Sem dados de recompensa', 'Pas de données de récompense', 'Keine Belohnungsdaten'),
    '기준 · 포켓스톱을 돌려 받는 과제`': (
        f'`截至 {_DAY} · 旋轉寶可補給站取得的課題`', f'`A fecha de {_DAY} · Tareas al girar Poképaradas`', f'`Em {_DAY} · Tarefas ao girar Poképaradas`',
        f'`Au {_DAY} · Tâches obtenues aux PokéStops`', f'`Stand {_DAY} · Aufgaben von PokéStops`'),
    '"포켓몬고 이로치 수집가 · shinypokemongo.github.io · 자료 Leek Duck (ScrapedDuck)"': (
        '"寶可夢GO 異色收藏家 · shinypokemongo.github.io · 資料 Leek Duck (ScrapedDuck)"',
        '"Pokémon GO Shiny Collector · shinypokemongo.github.io · Datos: Leek Duck (ScrapedDuck)"',
        '"Pokémon GO Shiny Collector · shinypokemongo.github.io · Dados: Leek Duck (ScrapedDuck)"',
        '"Pokémon GO Shiny Collector · shinypokemongo.github.io · Données : Leek Duck (ScrapedDuck)"',
        '"Pokémon GO Shiny Collector · shinypokemongo.github.io · Daten: Leek Duck (ScrapedDuck)"'),
    '[["지금 이벤트 필드리서치", ': tuple('[["%s", ' % x for x in ('目前的活動田野調查', 'Investigación de campo del evento', 'Pesquisa de campo do evento', 'Études de terrain de l’évènement', 'Event-Feldforschung aktuell')),
    '`만드는 중… ${i + 1}/${jobs.length}`': tuple('`%s ${i + 1}/${jobs.length}`' % x for x in ('製作中…', 'Creando…', 'Criando…', 'Création…', 'Wird erstellt …')),
    '<img src="${url}" alt="${title} 그림">': (
        '<img src="${url}" alt="${title} 圖片"><a download="field-research_${title}.png" href="${url}">下載圖片：${title}</a>',
        '<img src="${url}" alt="Imagen: ${title}"><a download="field-research_${title}.png" href="${url}">Descargar imagen: ${title}</a>',
        '<img src="${url}" alt="Imagem: ${title}"><a download="field-research_${title}.png" href="${url}">Baixar imagem: ${title}</a>',
        '<img src="${url}" alt="Image : ${title}"><a download="field-research_${title}.png" href="${url}">Télécharger l’image : ${title}</a>',
        '<img src="${url}" alt="Bild: ${title}"><a download="field-research_${title}.png" href="${url}">Bild herunterladen: ${title}</a>'),
    '`불러온 시각 <b>': (
        f'`取得時間 {_TIME} · 課題 <b>${{d.length}}</b>個`', f'`Cargado {_TIME} · <b>${{d.length}}</b> tareas`', f'`Carregado {_TIME} · <b>${{d.length}}</b> tarefas`',
        f'`Chargé {_TIME} · <b>${{d.length}}</b> tâches`', f'`Geladen {_TIME} · <b>${{d.length}}</b> Aufgaben`'),
    '`과제 ${d.length}개를 받았어요`': ('`已取得${d.length}個課題`', '`${d.length} tareas recibidas`', '`${d.length} tarefas recebidas`', '`${d.length} tâches reçues`', '`${d.length} Aufgaben geladen`'),
    '"자료를 못 받았어요."': ('"無法取得資料。"', '"No se pudieron obtener los datos."', '"Não foi possível obter os dados."', '"Impossible de récupérer les données."', '"Daten konnten nicht geladen werden."'),
    '지금은 자료를 불러오지 못했어요(${e.message}).': (
        f'目前無法讀取資料（${{e.message}}）。請稍後再開啟，或查看{_LD}Leek Duck原始頁面</a>。',
        f'Ahora mismo no se pudieron cargar los datos (${{e.message}}). Vuelve a abrir la página en un momento o consulta {_LD}el original en Leek Duck</a>.',
        f'Não foi possível carregar os dados agora (${{e.message}}). Abra a página de novo daqui a pouco ou veja {_LD}o original no Leek Duck</a>.',
        f'Impossible de charger les données pour le moment (${{e.message}}). Rouvre la page dans un instant ou consulte {_LD}l’original sur Leek Duck</a>.',
        f'Die Daten konnten gerade nicht geladen werden (${{e.message}}). Öffne die Seite gleich noch einmal oder sieh dir {_LD}das Original bei Leek Duck</a> an.'),
}.items()}
DESC = DESC + (
    '一頁看完寶可夢GO目前的田野調查課題和獎勵寶可夢。可用寶可夢名稱找課題、依種類篩選，還能存成圖片。資料來自Leek Duck（ScrapedDuck），每次開啟頁面時重新取得。',
    'Las tareas de investigación de campo de Pokémon GO de ahora y sus encuentros de recompensa en una sola página. Busca la tarea que da un Pokémon, filtra por tipo y guarda la lista como imagen. Datos de Leek Duck a través de ScrapedDuck, descargados cada vez que se abre la página.',
    'As tarefas de pesquisa de campo do Pokémon GO de agora e seus encontros de recompensa em uma só página. Ache a tarefa que dá um Pokémon, filtre por tipo e salve a lista como imagem. Dados do Leek Duck via ScrapedDuck, baixados toda vez que a página abre.',
    'Les tâches d’Étude de terrain du moment dans Pokémon GO et leurs rencontres en récompense sur une seule page. Trouve la tâche qui donne un Pokémon, filtre par type et enregistre la liste en image. Données de Leek Duck via ScrapedDuck, récupérées à chaque ouverture de la page.',
    'Die aktuellen Feldforschungsaufgaben in Pokémon GO und ihre Belohnungs-Begegnungen auf einer Seite. Finde die Aufgabe zu einem Pokémon, filtere nach Art und speichere die Liste als Bild. Daten von Leek Duck über ScrapedDuck, bei jedem Öffnen der Seite neu geladen.')
