# 강화 비용 계산기 /powerup/ 번역표 — _언어판.py가 읽는다. 표의 값은 (영어, 일본어)
# 게임 용어는 i18n 그대로: 별의모래 Stardust/ほしのすな · 사탕 Candy/アメ · 사탕XL Candy XL/アメXL · 강화 Power Up/強化
# 그림자 Shadow/シャドウ · 정화 Purified/ライト · 반짝반짝 Lucky/キラ · 날씨 부스트 Weather Boost/天候ブースト · GO로켓단 Team GO Rocket/GOロケット団
TABLE = {
    '<title>이로치수집가 강화 비용 계산기</title>': ('<title>Power Up Cost Calculator · Shiny Collector Tools</title>', '<title>強化コスト計算機 · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">강화</span>': ('<span class="here">Power Up</span>', '<span class="here">強化</span>'),
    '<h1>강화 비용 계산기</h1>': ('<h1>Power Up Cost Calculator</h1>', '<h1>強化コスト計算機</h1>'),
    '>비용 계산<': ('>Cost calculator<', '>コストの計算<'),
    '<i>1</i>어떤 포켓몬인가요': ('<i>1</i>What kind of Pokémon?', '<i>1</i>どんなポケモン？'),
    'aria-label="포켓몬 상태"': ('aria-label="Pokémon type"', 'aria-label="ポケモンの状態"'),
    'aria-pressed="true">일반</button>': ('aria-pressed="true">Normal</button>', 'aria-pressed="true">通常</button>'),
    'aria-pressed="false">그림자</button>': ('aria-pressed="false">Shadow</button>', 'aria-pressed="false">シャドウ</button>'),
    'aria-pressed="false">정화</button>': ('aria-pressed="false">Purified</button>', 'aria-pressed="false">ライト</button>'),
    ' 반짝반짝 포켓몬이에요 <small id="luckyhint">(별의모래 절반)</small>': (' It\'s a Lucky Pokémon <small id="luckyhint">(half Stardust)</small>', ' キラポケモンです <small id="luckyhint">（ほしのすな半分）</small>'),
    '<i>2</i>지금 어디쯤인가요': ('<i>2</i>Where is it now?', '<i>2</i>今どのあたり？'),
    'aria-label="지금 레벨을 고르는 방법"': ('aria-label="How to pick the current level"', 'aria-label="今のレベルの選び方"'),
    '>강화 버튼 숫자로<': ('>By the Power Up button<', '>強化ボタンの数字で<'),
    '>레벨로<': ('>By level<', '>レベルで<'),
    '>강화 버튼에 적힌 별의모래<': ('>Stardust shown on the Power Up button<', '>強化ボタンに書かれたほしのすな<'),
    '>정확한 레벨 (몰라도 돼요)<': ('>Exact level (optional)<', '>正確なレベル（わからなくてもOK）<'),
    '>지금 레벨<': ('>Current level<', '>今のレベル<'),
    '얻고 나서 한 번도 강화 안 했다면 아래에서 고르세요.': ('Never powered up since you got it? Pick below.', '手に入れてから一度も強化していないなら下から選んでください。'),
    '>CP 10짜리<b>1</b>': ('>CP 10<b>1</b>', '>CP 10<b>1</b>'),
    '>리서치 보상<b>15</b>': ('>Research reward<b>15</b>', '>リサーチ報酬<b>15</b>'),
    '>알·레이드<b>20</b>': ('>Egg / Raid<b>20</b>', '>タマゴ・レイド<b>20</b>'),
    '>레이드(날씨 부스트)<b>25</b>': ('>Raid (Weather Boost)<b>25</b>', '>レイド（天候ブースト）<b>25</b>'),
    '>로켓단 그림자<b>8</b>': ('>Team GO Rocket Shadow<b>8</b>', '>GOロケット団のシャドウ<b>8</b>'),
    '>로켓단 그림자(날씨)<b>13</b>': ('>Team GO Rocket Shadow (weather)<b>13</b>', '>GOロケット団のシャドウ（天候）<b>13</b>'),
    '<i>3</i>어디까지 올릴 건가요': ('<i>3</i>How far will you go?', '<i>3</i>どこまで上げる？'),
    'aria-label="목표를 정하는 방법"': ('aria-label="How to set the goal"', 'aria-label="目標の決め方"'),
    '>목표 레벨<': ('>Target level<', '>目標レベル<'),
    '>강화 횟수<': ('>Number of power-ups<', '>強化回数<'),
    '40 <b>사탕만으로 끝</b>': ('40 <b>Candy only</b>', '40 <b>アメだけで済む</b>'),
    '50 <b>최대</b>': ('50 <b>Max</b>', '50 <b>最大</b>'),
    '>3회<': ('>3×<', '>3回<'), '>5회<': ('>5×<', '>5回<'), '>10회<': ('>10×<', '>10回<'), '>15회<': ('>15×<', '>15回<'), '>25회<': ('>25×<', '>25回<'),
    '"포켓몬을 ○회 강화하기" 리서치용. 1회 = 레벨 0.5. 가장 싸게 깨려면 CP 10짜리(레벨 1)로: 15회에 <b>7,000</b>.': (
        'For "Power up Pokémon ○ times" research. 1 power-up = 0.5 levels. Cheapest with a CP 10 Pokémon (level 1): 15 power-ups for <b>7,000</b>.',
        '「ポケモンを○回強化する」リサーチ用。1回 = レベル0.5。一番安く済ませるならCP 10（レベル1）で：15回で<b>7,000</b>。'),
    'aria-label="계산 결과"': ('aria-label="Result"', 'aria-label="計算結果"'),
    '>필요한 별의모래<': ('>Stardust needed<', '>必要なほしのすな<'),
    '<span>사탕</span>': ('<span>Candy</span>', '<span>アメ</span>'),
    '<span>사탕XL</span>': ('<span>Candy XL</span>', '<span>アメXL</span>'),
    '<span>강화 횟수</span>': ('<span>Power-ups</span>', '<span>強化回数</span>'),
    '<span>레벨 1~20 구간</span>': ('<span>Levels 1–20</span>', '<span>レベル1〜20</span>'),
    '<span>레벨 20~30 구간</span>': ('<span>Levels 20–30</span>', '<span>レベル20〜30</span>'),
    '<span>레벨 30~40 구간</span>': ('<span>Levels 30–40</span>', '<span>レベル30〜40</span>'),
    '<span>레벨 40~50 구간 (사탕XL)</span>': ('<span>Levels 40–50 (Candy XL)</span>', '<span>レベル40〜50（アメXL）</span>'),
    '>지금 가진 별의모래<': ('>Stardust you have<', '>今持っているほしのすな<'),
    '>하루에 버는 별의모래<': ('>Stardust earned per day<', '>1日にかせぐほしのすな<'),
    '>가볍게 1만<': ('>Casual 10K<', '>ゆるく1万<'),
    '>매일 3만<': ('>Daily 30K<', '>毎日3万<'),
    '>열심히 5만<': ('>Hard 50K<', '>がんばって5万<'),
    '>이벤트 10만<': ('>Event 100K<', '>イベント10万<'),
    '야생 1마리 <b>100</b> · 날씨 부스트면 <b>125</b> · 진화형(2단계) <b>300</b> · 최종 진화형(3단계) <b>500</b> · 별의조각을 쓰면 1.5배.': (
        'Wild catch <b>100</b> · with Weather Boost <b>125</b> · evolved (stage 2) <b>300</b> · final evolution (stage 3) <b>500</b> · ×1.5 with a Star Piece.',
        '野生1匹 <b>100</b> · 天候ブーストなら <b>125</b> · 進化形（2段階目） <b>300</b> · 最終進化形（3段階目） <b>500</b> · ほしのかけらで1.5倍。'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>별의모래, 영상으로 보기</b><span>어디에 쓰고 어디서 아끼는지</span>': (
        '<b>Stardust on video (Korean)</b><span>Where to spend it and where to save</span>',
        '<b>ほしのすなを動画で（韓国語）</b><span>どこで使い、どこで節約するか</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>One-page summary (blog, Korean)</b><span>Save it from the blog</span>',
        '<b>1枚でわかるまとめ（ブログ・韓国語）</b><span>ブログで保存して見る</span>'),
    '>강화 비용은 이렇게 정해져요<': ('>How power-up cost is decided<', '>強化コストの決まり方<'),
    'CP가 아니라 레벨로 정해집니다. 같은 CP 1500이어도 종에 따라 비용이 달라요.': (
        'It depends on level, not CP. Two Pokémon at CP 1500 can cost differently depending on the species.',
        'CPではなくレベルで決まります。同じCP 1500でも種類によってコストが違います。'),
    '<small>1회당 레벨</small>': ('<small>levels per power-up</small>', '<small>1回あたりのレベル</small>'),
    '강화 한 번에 레벨이 0.5씩 올라요. 같은 비용이 네 번(두 레벨) 이어지다가 다음 칸으로 넘어갑니다. 그래서 버튼 숫자만 봐도 레벨을 두 레벨 안쪽으로 좁힐 수 있어요.': (
        'Each power-up adds 0.5 levels. The same cost repeats four times (two levels) before moving to the next step, so the number on the button alone narrows the level to within two levels.',
        '1回の強化でレベルが0.5上がります。同じコストが4回（2レベル分）続いてから次の段階に移ります。だからボタンの数字だけでレベルを2レベル以内にしぼれます。'),
    '25만<small>40→50</small>': ('250K<small>40→50</small>', '25万<small>40→50</small>'),
    '레벨 1에서 40까지가 별의모래 약 27만, 40에서 50까지가 25만. 마지막 열 레벨이 그 앞 전체와 맞먹어요. 40부터는 사탕 대신 사탕XL 296개가 들어갑니다.': (
        'Level 1 to 40 takes about 270,000 Stardust; 40 to 50 takes 250,000. The last ten levels cost about as much as everything before them. From 40, it takes 296 Candy XL instead of Candy.',
        'レベル1から40までがほしのすな約27万、40から50までが25万。最後の10レベルがそれまで全部とほぼ同じです。40からはアメの代わりにアメXLが296個必要です。'),
    '<small>반짝반짝</small>': ('<small>Lucky</small>', '<small>キラ</small>'),
    '반짝반짝 포켓몬은 별의모래가 절반이에요. 사탕은 그대로입니다. 50까지 키울 포켓몬이라면 26만을 아끼는 셈이에요.': (
        'Lucky Pokémon cost half the Stardust. Candy stays the same. Taking one to 50 saves about 260,000.',
        'キラポケモンはほしのすなが半分です。アメはそのまま。50まで育てるなら約26万の節約になります。'),
    '<small>그림자</small>': ('<small>Shadow</small>', '<small>シャドウ</small>'),
    '그림자는 별의모래·사탕 모두 1.2배, 정화하면 0.9배. 정화 포켓몬이 반짝반짝까지 되면 0.45배로 가장 쌉니다.': (
        'Shadow Pokémon cost 1.2× Stardust and Candy; Purified cost 0.9×. A Purified Pokémon that is also Lucky is the cheapest at 0.45×.',
        'シャドウはほしのすな・アメとも1.2倍、ライトにすると0.9倍。ライトポケモンがキラにもなると0.45倍で一番安くなります。'),
    '레벨별 비용표 펼치기': ('Show the cost table by level', 'レベル別コスト表を開く'),
    '끝까지 키우려면 별의모래 <em>얼마나</em> 들까': ('<em>How much</em> Stardust to max it out?', '最後まで育てるとほしのすなは<em>どれだけ</em>？'),
    '게임은 포켓몬 레벨을 안 보여 주죠. 그래서 강화 버튼에 적힌 숫자만 골라도 계산되게 만들었어요. 비용표는 게임 데이터에서 직접 꺼냈습니다.': (
        'The game doesn\'t show a Pokémon\'s level, so this works from just the number on the Power Up button. The cost table comes straight from the game data.',
        'ゲームはポケモンのレベルを見せてくれません。だから強化ボタンに書かれた数字を選ぶだけで計算できるようにしました。コスト表はゲームデータから直接取り出しています。'),
    '비용표·배율: Pokémon GO 게임 데이터 POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (2026.9.1판). 레벨 1에서 25회까지는 게임에서 직접 눌러 본 합계 9개와 맞췄어요. 레벨 1부터 키우면 표보다 세 군데서 조금씩 싸서 15회 합계가 7,000입니다. 그 밖의 시작 레벨은 게임 데이터 표 그대로 계산합니다. 그림자·정화의 사탕 수는 배율을 곱해 올림한 값이에요. 무한다이노처럼 전용 사탕을 쓰는 포켓몬은 사탕 수가 다릅니다. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        'Cost table and multipliers: Pokémon GO game data POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (Sept 1, 2026). From level 1 up to 25 power-ups, the results match 9 totals checked by actually powering up in the game. Starting from level 1 is a little cheaper than the table in three places, so 15 power-ups total 7,000. Other starting levels use the game data table as is. Candy for Shadow and Purified is the multiplied value rounded up. Pokémon with their own candy cost, like Eternatus, need different Candy amounts. A fan-made tool, not affiliated with Nintendo or Niantic.',
        'コスト表・倍率：Pokémon GOゲームデータ POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS（2026.9.1版）。レベル1から25回までは、ゲームで実際に強化した合計9件と一致させました。レベル1から育てると表より3か所で少し安く、15回の合計は7,000です。そのほかの開始レベルはゲームデータの表どおりに計算します。シャドウ・ライトのアメの数は倍率を掛けて切り上げた値です。ムゲンダイナのように専用のアメのコストを使うポケモンはアメの数が違います。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    '`<option value="0">모르겠어요</option>`': ('`<option value="0">Not sure</option>`', '`<option value="0">わからない</option>`'),
    '`<option value="${h}">레벨 ${lv(h)}</option>`': ('`<option value="${h}">Level ${lv(h)}</option>`', '`<option value="${h}">レベル ${lv(h)}</option>`'),
    '`버튼에 <b>${fmt(shown(b.base))}</b>이 적혀 있으면 레벨 <b>${lv(b.lo)}~${lv(b.hi)}</b> 사이예요. 정확한 레벨을 모르면 결과를 범위로 보여 드려요.`': (
        '`If the button says <b>${fmt(shown(b.base))}</b>, it is between level <b>${lv(b.lo)} and ${lv(b.hi)}</b>. Without the exact level, results are shown as a range.`',
        '`ボタンに<b>${fmt(shown(b.base))}</b>と書かれていればレベル<b>${lv(b.lo)}〜${lv(b.hi)}</b>の間です。正確なレベルがわからなければ結果を範囲で表示します。`'),
    '"(그림자는 교환이 안 돼서 해당 없음)" : "(별의모래 절반)"': ('"(Shadow Pokémon can\'t be traded, so not possible)" : "(half Stardust)"', '"（シャドウは交換できないので対象外）" : "（ほしのすな半分）"'),
    '`레벨 ${lv(S.to)}까지 필요한 별의모래` : `${S.cnt}회 강화에 필요한 별의모래`': (
        '`Stardust needed to reach level ${lv(S.to)}` : `Stardust needed for ${S.cnt} power-ups`',
        '`レベル${lv(S.to)}まで必要なほしのすな` : `${S.cnt}回の強化に必要なほしのすな`'),
    '`${big.n}회` : `${small.n}~${big.n}회`': ('`${big.n}` : `${small.n}–${big.n}`', '`${big.n}回` : `${small.n}〜${big.n}回`'),
    '"목표가 지금 레벨보다 높아야 계산돼요."': ('"The target must be higher than the current level."', '"目標が今のレベルより高くないと計算できません。"'),
    '`정확한 레벨을 모를 땐 큰 쪽(${fmt(big.dust)})으로 준비하면 안전해요. 위에서 정확한 레벨을 고르면 하나로 좁혀집니다.`': (
        '`Without the exact level, plan for the larger number (${fmt(big.dust)}) to be safe. Pick the exact level above to narrow it to one.`',
        '`正確なレベルがわからないときは大きいほう（${fmt(big.dust)}）で準備すると安心です。上で正確なレベルを選ぶと1つにしぼられます。`'),
    '`가장 많이 드는 곳은 레벨 ${name} 구간: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)}%).` : `전부 레벨 ${name} 구간에서 나가요.`': (
        '`Most of it goes to levels ${name}: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)}%).` : `All of it is spent in levels ${name}.`',
        '`一番かかるのはレベル${name}：${fmt(big.seg[top])}（${Math.round(big.seg[top] / big.dust * 100)}%）。` : `全部レベル${name}の区間で使います。`'),
    '` 같은 포켓몬이 반짝반짝이었다면 ${fmt(big.dust / 2)}으로 끝났어요.`': ('` If it were Lucky, it would be just ${fmt(big.dust / 2)}.`', '`同じポケモンがキラなら${fmt(big.dust / 2)}で済みました。`'),
    '"지금 가진 별의모래로 <b>바로</b> 끝낼 수 있어요."': ('"You can finish it <b>right now</b> with the Stardust you have."', '"今持っているほしのすなで<b>すぐ</b>終わらせられます。"'),
    '`모자란 별의모래 <b>${fmt(need)}</b> → 하루 ${fmt(per)}씩이면 <b>${fmt(Math.ceil(need / per))}일</b>${isRange ? " (큰 쪽 기준)" : ""}`': (
        '`Stardust short: <b>${fmt(need)}</b> → at ${fmt(per)} a day, <b>${fmt(Math.ceil(need / per))} days</b>${isRange ? " (larger number)" : ""}`',
        '`足りないほしのすな <b>${fmt(need)}</b> → 1日${fmt(per)}ずつなら<b>${fmt(Math.ceil(need / per))}日</b>${isRange ? "（大きいほう基準）" : ""}`'),
    '`모자란 별의모래 <b>${fmt(need)}</b>`': ('`Stardust short: <b>${fmt(need)}</b>`', '`足りないほしのすな <b>${fmt(need)}</b>`'),
    '`(${{ normal: "일반", shadow: "그림자", purified: "정화" }[S.state]}${S.lucky ? " · 반짝반짝" : ""} 기준)`': (
        '`(${{ normal: "Normal", shadow: "Shadow", purified: "Purified" }[S.state]}${S.lucky ? " · Lucky" : ""})`',
        '`（${{ normal: "通常", shadow: "シャドウ", purified: "ライト" }[S.state]}${S.lucky ? " · キラ" : ""}基準）`'),
    '"<tr><th>레벨</th><th>별의모래</th><th>사탕</th><th>사탕XL</th><th>여기서 50까지</th></tr>"': (
        '"<tr><th>Level</th><th>Stardust</th><th>Candy</th><th>Candy XL</th><th>From here to 50</th></tr>"',
        '"<tr><th>レベル</th><th>ほしのすな</th><th>アメ</th><th>アメXL</th><th>ここから50まで</th></tr>"'),
    # 2026-11-27 반응 다듬기(단계 줄·결과 링크·발밑 도구함)
    'data-fx-step="포켓몬"': ('data-fx-step="Pokémon"', 'data-fx-step="ポケモン"'),
    'data-fx-step="지금 레벨"': ('data-fx-step="Now"', 'data-fx-step="今のレベル"'),
    'data-fx-step="목표"': ('data-fx-step="Goal"', 'data-fx-step="目標"'),
    '>이 결과 링크 복사<': ('>Copy link to this result<', '>この結果のリンクをコピー<'),
    '<a href="../">도구함</a>': ('<a href="/en/">Tools</a>', '<a href="/ja/">ツール</a>'),
    # 2026-11-28 활용성(자주 묻는 질문)
    '>자주 묻는 질문<': ('>FAQ<', '>よくある質問<'),
    '<summary>포켓몬고 강화 비용은 무엇으로 정해지나요?</summary>': ('<summary>What decides the Power Up cost in Pokémon GO?</summary>', '<summary>ポケモンGOの強化コストは何で決まりますか？</summary>'),
    '<div>CP가 아니라 레벨로 정해집니다. 같은 CP 1500이어도 종에 따라 비용이 달라요. 강화 한 번에 레벨이 0.5씩 오르고, 같은 비용이 네 번(두 레벨) 이어지다가 다음 칸으로 넘어갑니다.</div>': ('<div>It depends on level, not CP. Two Pokémon at CP 1500 can cost differently depending on the species. Each power-up adds 0.5 levels, and the same cost repeats four times (two levels) before moving to the next step.</div>', '<div>CPではなくレベルで決まります。同じCP 1500でも種類によってコストが違います。1回の強化でレベルが0.5上がり、同じコストが4回（2レベル分）続いてから次の段階に移ります。</div>'),
    '<summary>레벨을 모르는데 이 계산기에 무엇을 넣으면 되나요?</summary>': ("<summary>I don't know my Pokémon's level. What do I enter in this calculator?</summary>", '<summary>レベルがわからないとき、この計算機には何を入れればいいですか？</summary>'),
    '<div>강화 버튼에 적힌 별의모래 숫자를 고르면 됩니다. 버튼 숫자만 봐도 레벨을 두 레벨 안쪽으로 좁힐 수 있고, 정확한 레벨을 모르면 결과를 범위로 보여 줍니다. 목표 레벨이나 강화 횟수를 정하면 필요한 별의모래·사탕·사탕XL이 나옵니다.</div>': ('<div>Pick the Stardust number shown on the Power Up button. That number alone narrows the level to within two levels, and without the exact level the result is shown as a range. Set a target level or a number of power-ups to see the Stardust, Candy and Candy XL needed.</div>', '<div>強化ボタンに書かれたほしのすなの数字を選ぶだけです。ボタンの数字だけでレベルを2レベル以内にしぼれ、正確なレベルがわからなければ結果を範囲で表示します。目標レベルか強化回数を決めると、必要なほしのすな・アメ・アメXLが出ます。</div>'),
    '<summary>레벨 40에서 50까지 강화하려면 별의모래가 얼마나 드나요?</summary>': ('<summary>How much Stardust does it take to power up from level 40 to 50?</summary>', '<summary>レベル40から50まで強化するにはほしのすながどれだけ必要ですか？</summary>'),
    '<div>레벨 1에서 40까지가 별의모래 약 27만, 40에서 50까지가 25만입니다. 마지막 열 레벨이 그 앞 전체와 맞먹어요. 40부터는 사탕 대신 사탕XL 296개가 들어갑니다.</div>': ('<div>Level 1 to 40 takes about 270,000 Stardust; 40 to 50 takes 250,000. The last ten levels cost about as much as everything before them. From 40, it takes 296 Candy XL instead of Candy.</div>', '<div>レベル1から40までがほしのすな約27万、40から50までが25万です。最後の10レベルがそれまで全部とほぼ同じです。40からはアメの代わりにアメXLが296個必要です。</div>'),
    '<summary>반짝반짝·그림자·정화 포켓몬은 강화 비용이 얼마나 다른가요?</summary>': ('<summary>How do Lucky, Shadow and Purified Pokémon change the Power Up cost?</summary>', '<summary>キラ・シャドウ・ライトポケモンは強化コストがどれだけ違いますか？</summary>'),
    '<div>반짝반짝 포켓몬은 별의모래가 절반이고 사탕은 그대로입니다. 그림자는 별의모래·사탕 모두 1.2배, 정화하면 0.9배예요. 정화 포켓몬이 반짝반짝까지 되면 0.45배로 가장 쌉니다.</div>': ('<div>Lucky Pokémon cost half the Stardust, and Candy stays the same. Shadow Pokémon cost 1.2× Stardust and Candy; Purified cost 0.9×. A Purified Pokémon that is also Lucky is the cheapest at 0.45×.</div>', '<div>キラポケモンはほしのすなが半分で、アメはそのままです。シャドウはほしのすな・アメとも1.2倍、ライトにすると0.9倍。ライトポケモンがキラにもなると0.45倍で一番安くなります。</div>'),
}
# 2026-11-28 새 언어 5개: 값은 (중국어 번체, 스페인어, 포르투갈어 브라질, 프랑스어, 독일어) — TABLE과 같은 키
# 게임 문구(i18n_*.json) 그대로 쓴 용어:
#   별의모래 星星沙子 / Polvos Estelares / Poeira Estelar / Poussières Étoiles / Sternenstaub (pokemon_info_stardust_label)
#   사탕 糖果 / Caramelos / Doces / Bonbons / Bonbons (candy_label) · 사탕XL 糖果XL / Caramelos ++ / Doces GG / Bonbons L / Bonbons XL (xl_candy_label)
#   강화 強化 / Más poder(dar más poder) / Fortalecer / Recharger(recharge) / Power-up (pokemon_info_powerup_button · quest_power_up_plural)
#   그림자 暗影 / oscuro / Sombroso / Obscur / Crypto · 정화 淨化 / purificado / Purificado / Purifié / Erlöst · 반짝반짝 亮晶晶 / con suerte / sortudo / Chanceux / Glücks-
#   날씨 부스트 天氣優勢 / potenciado por el tiempo atmosférico / fortalecimento de clima / boosté par la météo / Wetterverstärkung (quest_catch_weather_boost_plural)
#   GO로켓단 GO火箭隊 / Team GO Rocket / Equipe GO Rocket / Team GO Rocket / Team GO Rocket · 별의조각 星星碎片 / Trozo Estrella / Pedaço de Estrela / Morceau d’Étoile / Sternenstück
#   CP CP / PC / PC / PC / WP · 레벨 等級 / Nivel / Nível / Niveau / Level · 무한다이노 pokemon_name_0890
# 숫자 모양은 화면의 toLocaleString과 맞춘다: es 7000·270.000, pt·de 7.000, fr 7 000(좁은 띄어쓰기 U+202F)
_F_WHAT = ('CP 不決定費用，等級才決定。即使同樣是 CP 1500，不同種類的寶可夢費用也不同。',
           'Depende del nivel, no de los PC. Dos Pokémon con 1500 PC pueden costar distinto según la especie.',
           'Depende do nível, não dos PC. Dois Pokémon com 1500 PC podem custar diferente conforme a espécie.',
           'Il dépend du niveau, pas des PC. Deux Pokémon à 1500 PC peuvent coûter différemment selon l’espèce.',
           'Sie hängen vom Level ab, nicht von den WP. Zwei Pokémon mit 1500 WP können je nach Art unterschiedlich viel kosten.')
_F_4050 = ('從等級1到40大約需要 27萬星星沙子，從40到50需要 25萬',
           'Del nivel 1 al 40 hacen falta unos 270.000 Polvos Estelares; del 40 al 50, 250.000',
           'Do nível 1 ao 40 são cerca de 270.000 de Poeira Estelar; do 40 ao 50, 250.000',
           'Du niveau 1 à 40, il faut environ 270 000 Poussières Étoiles ; de 40 à 50, 250 000',
           'Von Level 1 bis 40 braucht es rund 270.000 Sternenstaub, von 40 bis 50 noch einmal 250.000')
_F_4050B = ('最後十個等級幾乎等於之前全部的總和。從40起不再用糖果，而是需要 296 顆糖果XL。',
            'Los diez últimos niveles cuestan casi lo mismo que todo lo anterior. Desde el 40, en vez de Caramelos se necesitan 296 Caramelos ++.',
            'Os dez últimos níveis custam quase o mesmo que tudo o que veio antes. A partir do 40, em vez de Doces são necessários 296 Doces GG.',
            'Les dix derniers niveaux coûtent presque autant que tout ce qui précède. À partir de 40, il faut 296 Bonbons L au lieu des Bonbons.',
            'Die letzten zehn Level kosten fast so viel wie alles davor. Ab 40 braucht man statt Bonbons 296 Bonbons XL.')
_F_SHADOW = ('暗影寶可夢的星星沙子和糖果都是 1.2 倍，淨化後是 0.9 倍。淨化寶可夢如果又是亮晶晶，就是 0.45 倍，最便宜。',
             'Los Pokémon oscuros cuestan 1,2× en Polvos Estelares y Caramelos; purificados, 0,9×. Un Pokémon purificado que además tiene suerte es el más barato: 0,45×.',
             'Pokémon Sombrosos custam 1,2× em Poeira Estelar e Doces; purificados, 0,9×. Um Pokémon purificado que também é sortudo é o mais barato: 0,45×.',
             'Les Pokémon Obscurs coûtent 1,2× en Poussières Étoiles et en Bonbons ; purifiés, 0,9×. Un Pokémon Purifié qui est aussi Chanceux est le moins cher : 0,45×.',
             'Crypto-Pokémon kosten 1,2× Sternenstaub und Bonbons, erlöste 0,9×. Ein erlöstes Pokémon, das auch ein Glücks-Pokémon ist, ist mit 0,45× am günstigsten.')
MORE = {
    '<title>이로치수집가 강화 비용 계산기</title>': (
        '<title>強化費用計算機 · 異色收藏家 工具箱</title>', '<title>Calculadora del coste de dar más poder · Shiny Collector</title>',
        '<title>Calculadora de custo para fortalecer · Shiny Collector</title>', '<title>Calculateur du coût de recharge · Shiny Collector</title>',
        '<title>Power-up-Kostenrechner · Shiny Collector Tools</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': (
        'Pokémon GO <b>異色收藏家</b> 工具箱', 'Herramientas <b>Shiny Collector</b>', 'Ferramentas <b>Shiny Collector</b>',
        'Outils <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b> Tools'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>異色收藏家</b>',) + ('Pokémon GO <b>Shiny Collector</b>',) * 4,
    '<span class="here">강화</span>': ('<span class="here">強化</span>', '<span class="here">Más poder</span>', '<span class="here">Fortalecer</span>',
                                     '<span class="here">Recharge</span>', '<span class="here">Power-up</span>'),
    '<h1>강화 비용 계산기</h1>': ('<h1>強化費用計算機</h1>', '<h1>Calculadora del coste de dar más poder</h1>', '<h1>Calculadora de custo para fortalecer</h1>',
                              '<h1>Calculateur du coût de recharge</h1>', '<h1>Power-up-Kostenrechner</h1>'),
    '>비용 계산<': ('>費用計算<', '>Cálculo del coste<', '>Cálculo do custo<', '>Calcul du coût<', '>Kosten berechnen<'),
    '<i>1</i>어떤 포켓몬인가요': ('<i>1</i>是哪種寶可夢？', '<i>1</i>¿Qué clase de Pokémon es?', '<i>1</i>Que tipo de Pokémon é?', '<i>1</i>Quel genre de Pokémon ?', '<i>1</i>Was für ein Pokémon?'),
    'aria-label="포켓몬 상태"': ('aria-label="寶可夢狀態"', 'aria-label="Estado del Pokémon"', 'aria-label="Estado do Pokémon"', 'aria-label="État du Pokémon"', 'aria-label="Zustand des Pokémon"'),
    'aria-pressed="true">일반</button>': ('aria-pressed="true">一般</button>', 'aria-pressed="true">Normal</button>', 'aria-pressed="true">Normal</button>',
                                         'aria-pressed="true">Normal</button>', 'aria-pressed="true">Normal</button>'),
    'aria-pressed="false">그림자</button>': ('aria-pressed="false">暗影</button>', 'aria-pressed="false">Oscuro</button>', 'aria-pressed="false">Sombroso</button>',
                                           'aria-pressed="false">Obscur</button>', 'aria-pressed="false">Crypto</button>'),
    'aria-pressed="false">정화</button>': ('aria-pressed="false">淨化</button>', 'aria-pressed="false">Purificado</button>', 'aria-pressed="false">Purificado</button>',
                                         'aria-pressed="false">Purifié</button>', 'aria-pressed="false">Erlöst</button>'),
    ' 반짝반짝 포켓몬이에요 <small id="luckyhint">(별의모래 절반)</small>': (
        ' 這是亮晶晶寶可夢 <small id="luckyhint">（星星沙子減半）</small>', ' Con suerte <small id="luckyhint">(mitad de Polvos Estelares)</small>',
        ' Sortudo <small id="luckyhint">(metade da Poeira Estelar)</small>', ' Chanceux <small id="luckyhint">(moitié des Poussières Étoiles)</small>',
        ' Glücks-Pokémon <small id="luckyhint">(halber Sternenstaub)</small>'),
    '<i>2</i>지금 어디쯤인가요': ('<i>2</i>現在到哪裡了？', '<i>2</i>¿Por dónde va ahora?', '<i>2</i>Em que ponto está agora?', '<i>2</i>Où en est-il ?', '<i>2</i>Wo steht es gerade?'),
    'aria-label="지금 레벨을 고르는 방법"': ('aria-label="選擇目前等級的方式"', 'aria-label="Cómo indicar el nivel actual"', 'aria-label="Como indicar o nível atual"',
                                     'aria-label="Comment indiquer le niveau actuel"', 'aria-label="So gibst du das aktuelle Level an"'),
    '>강화 버튼 숫자로<': ('>用強化按鈕的數字<', '>Por el botón Más poder<', '>Pelo botão Fortalecer<', '>Par le bouton Recharger<', '>Über den Power-up-Button<'),
    '>레벨로<': ('>用等級<', '>Por nivel<', '>Por nível<', '>Par niveau<', '>Über das Level<'),
    '>강화 버튼에 적힌 별의모래<': ('>強化按鈕上的星星沙子<', '>Polvos Estelares del botón Más poder<', '>Poeira Estelar no botão Fortalecer<',
                             '>Poussières Étoiles du bouton Recharger<', '>Sternenstaub auf dem Power-up-Button<'),
    '>정확한 레벨 (몰라도 돼요)<': ('>確切等級（不知道也沒關係）<', '>Nivel exacto (opcional)<', '>Nível exato (opcional)<', '>Niveau exact (facultatif)<', '>Genaues Level (optional)<'),
    '>지금 레벨<': ('>目前等級<', '>Nivel actual<', '>Nível atual<', '>Niveau actuel<', '>Aktuelles Level<'),
    '얻고 나서 한 번도 강화 안 했다면 아래에서 고르세요.': (
        '如果得到後一次都沒強化過，請從下面選。', 'Si no le has dado más poder desde que lo conseguiste, elige abajo.', 'Se você nunca o fortaleceu desde que o conseguiu, escolha abaixo.',
        'Si tu ne l’as jamais rechargé depuis que tu l’as obtenu, choisis ci-dessous.', 'Noch nie ein Power-up benutzt, seit du es hast? Dann wähle unten.'),
    '>CP 10짜리<b>1</b>': ('>CP 10<b>1</b>', '>10 PC<b>1</b>', '>10 PC<b>1</b>', '>10 PC<b>1</b>', '>WP 10<b>1</b>'),
    '>리서치 보상<b>15</b>': ('>調查獎勵<b>15</b>', '>Investigación<b>15</b>', '>Pesquisa<b>15</b>', '>Étude<b>15</b>', '>Forschung<b>15</b>'),
    '>알·레이드<b>20</b>': ('>蛋・團體戰<b>20</b>', '>Huevo / Incursión<b>20</b>', '>Ovo / Reide<b>20</b>', '>Œuf / Raid<b>20</b>', '>Ei / Raid<b>20</b>'),
    '>레이드(날씨 부스트)<b>25</b>': ('>團體戰（天氣優勢）<b>25</b>', '>Incursión (tiempo atmosférico)<b>25</b>', '>Reide (fortalecimento de clima)<b>25</b>',
                                '>Raid (boosté par la météo)<b>25</b>', '>Raid (Wetterverstärkung)<b>25</b>'),
    '>로켓단 그림자<b>8</b>': ('>GO火箭隊暗影<b>8</b>', '>Oscuro del Team GO Rocket<b>8</b>', '>Sombroso da Equipe GO Rocket<b>8</b>',
                          '>Obscur de la Team GO Rocket<b>8</b>', '>Crypto von Team GO Rocket<b>8</b>'),
    '>로켓단 그림자(날씨)<b>13</b>': ('>GO火箭隊暗影（天氣）<b>13</b>', '>Oscuro del Team GO Rocket (tiempo)<b>13</b>', '>Sombroso da Equipe GO Rocket (clima)<b>13</b>',
                               '>Obscur de la Team GO Rocket (météo)<b>13</b>', '>Crypto von Team GO Rocket (Wetter)<b>13</b>'),
    '<i>3</i>어디까지 올릴 건가요': ('<i>3</i>要升到哪裡？', '<i>3</i>¿Hasta dónde lo vas a subir?', '<i>3</i>Até onde você vai subir?', '<i>3</i>Jusqu’où veux-tu monter ?', '<i>3</i>Wie weit soll es gehen?'),
    'aria-label="목표를 정하는 방법"': ('aria-label="設定目標的方式"', 'aria-label="Cómo fijar el objetivo"', 'aria-label="Como definir a meta"',
                                  'aria-label="Comment fixer l’objectif"', 'aria-label="So legst du das Ziel fest"'),
    '>목표 레벨<': ('>目標等級<', '>Nivel objetivo<', '>Nível alvo<', '>Niveau visé<', '>Ziel-Level<'),
    '>강화 횟수<': ('>強化次數<', '>N.º de veces<', '>N.º de vezes<', '>Nombre de recharges<', '>Anzahl Power-ups<'),
    '40 <b>사탕만으로 끝</b>': ('40 <b>只用糖果</b>', '40 <b>solo Caramelos</b>', '40 <b>só Doces</b>', '40 <b>Bonbons seuls</b>', '40 <b>nur Bonbons</b>'),
    '50 <b>최대</b>': ('50 <b>最高</b>', '50 <b>máx.</b>', '50 <b>máx.</b>', '50 <b>max.</b>', '50 <b>Max.</b>'),
    '>3회<': ('>3次<', '>3×<', '>3×<', '>3×<', '>3×<'), '>5회<': ('>5次<', '>5×<', '>5×<', '>5×<', '>5×<'), '>10회<': ('>10次<', '>10×<', '>10×<', '>10×<', '>10×<'),
    '>15회<': ('>15次<', '>15×<', '>15×<', '>15×<', '>15×<'), '>25회<': ('>25次<', '>25×<', '>25×<', '>25×<', '>25×<'),
    '"포켓몬을 ○회 강화하기" 리서치용. 1회 = 레벨 0.5. 가장 싸게 깨려면 CP 10짜리(레벨 1)로: 15회에 <b>7,000</b>.': (
        '適用於「強化寶可夢 ○ 次」的調查課題。1次 = 等級 0.5。想花最少，就用 CP 10（等級1）的寶可夢：15次只要 <b>7,000</b>。',
        'Para tareas de investigación del tipo «Da más poder a un Pokémon ○ veces». 1 vez = 0,5 niveles. Lo más barato es usar un Pokémon de 10 PC (nivel 1): 15 veces por <b>7000</b>.',
        'Para tarefas de pesquisa do tipo “Fortalecer seus Pokémon ○ vezes”. 1 vez = 0,5 nível. O mais barato é usar um Pokémon de 10 PC (nível 1): 15 vezes por <b>7.000</b>.',
        'Pour les études du type « Recharge un Pokémon ○ fois ». 1 recharge = 0,5 niveau. Le moins cher : un Pokémon à 10 PC (niveau 1), 15 recharges pour <b>7 000</b>.',
        'Für Forschungsaufgaben wie „Verwende ○ Power-ups bei Pokémon“. 1 Power-up = 0,5 Level. Am günstigsten mit einem Pokémon mit WP 10 (Level 1): 15 Power-ups für <b>7.000</b>.'),
    'aria-label="계산 결과"': ('aria-label="計算結果"', 'aria-label="Resultado"', 'aria-label="Resultado"', 'aria-label="Résultat"', 'aria-label="Ergebnis"'),
    '>필요한 별의모래<': ('>需要的星星沙子<', '>Polvos Estelares necesarios<', '>Poeira Estelar necessária<', '>Poussières Étoiles nécessaires<', '>Benötigter Sternenstaub<'),
    '<span>사탕</span>': ('<span>糖果</span>', '<span>Caramelos</span>', '<span>Doces</span>', '<span>Bonbons</span>', '<span>Bonbons</span>'),
    '<span>사탕XL</span>': ('<span>糖果XL</span>', '<span>Caramelos ++</span>', '<span>Doces GG</span>', '<span>Bonbons L</span>', '<span>Bonbons XL</span>'),
    '<span>강화 횟수</span>': ('<span>強化次數</span>', '<span>Veces</span>', '<span>Vezes</span>', '<span>Recharges</span>', '<span>Power-ups</span>'),
    '<span>레벨 1~20 구간</span>': ('<span>等級 1～20</span>', '<span>Niveles 1–20</span>', '<span>Níveis 1–20</span>', '<span>Niveaux 1–20</span>', '<span>Level 1–20</span>'),
    '<span>레벨 20~30 구간</span>': ('<span>等級 20～30</span>', '<span>Niveles 20–30</span>', '<span>Níveis 20–30</span>', '<span>Niveaux 20–30</span>', '<span>Level 20–30</span>'),
    '<span>레벨 30~40 구간</span>': ('<span>等級 30～40</span>', '<span>Niveles 30–40</span>', '<span>Níveis 30–40</span>', '<span>Niveaux 30–40</span>', '<span>Level 30–40</span>'),
    '<span>레벨 40~50 구간 (사탕XL)</span>': ('<span>等級 40～50（糖果XL）</span>', '<span>Niveles 40–50 (Caramelos ++)</span>', '<span>Níveis 40–50 (Doces GG)</span>',
                                        '<span>Niveaux 40–50 (Bonbons L)</span>', '<span>Level 40–50 (Bonbons XL)</span>'),
    '>지금 가진 별의모래<': ('>目前擁有的星星沙子<', '>Polvos Estelares que tienes<', '>Poeira Estelar que você tem<', '>Tes Poussières Étoiles<', '>Dein Sternenstaub<'),
    '>하루에 버는 별의모래<': ('>每天賺到的星星沙子<', '>Polvos Estelares al día<', '>Poeira Estelar por dia<', '>Poussières Étoiles par jour<', '>Sternenstaub pro Tag<'),
    '>가볍게 1만<': ('>輕鬆玩 1萬<', '>Tranquilo 10K<', '>Leve 10 mil<', '>Tranquille 10k<', '>Locker 10K<'),
    '>매일 3만<': ('>每天玩 3萬<', '>A diario 30K<', '>Todo dia 30 mil<', '>Quotidien 30k<', '>Täglich 30K<'),
    '>열심히 5만<': ('>認真玩 5萬<', '>A tope 50K<', '>Firme 50 mil<', '>Assidu 50k<', '>Fleißig 50K<'),
    '>이벤트 10만<': ('>活動 10萬<', '>Evento 100K<', '>Evento 100 mil<', '>Événement 100k<', '>Event 100K<'),
    '야생 1마리 <b>100</b> · 날씨 부스트면 <b>125</b> · 진화형(2단계) <b>300</b> · 최종 진화형(3단계) <b>500</b> · 별의조각을 쓰면 1.5배.': (
        '野生1隻 <b>100</b> · 有天氣優勢 <b>125</b> · 進化型（第2階段） <b>300</b> · 最終進化型（第3階段） <b>500</b> · 使用星星碎片為 1.5 倍。',
        '1 Pokémon salvaje <b>100</b> · potenciado por el tiempo atmosférico <b>125</b> · evolucionado (fase 2) <b>300</b> · evolución final (fase 3) <b>500</b> · ×1,5 con un Trozo Estrella.',
        '1 Pokémon selvagem <b>100</b> · com fortalecimento de clima <b>125</b> · evoluído (estágio 2) <b>300</b> · evolução final (estágio 3) <b>500</b> · ×1,5 com um Pedaço de Estrela.',
        '1 Pokémon sauvage <b>100</b> · boosté par la météo <b>125</b> · évolué (stade 2) <b>300</b> · évolution finale (stade 3) <b>500</b> · ×1,5 avec un Morceau d’Étoile.',
        '1 wildes Pokémon <b>100</b> · mit Wetterverstärkung <b>125</b> · entwickelt (Stufe 2) <b>300</b> · letzte Entwicklung (Stufe 3) <b>500</b> · ×1,5 mit einem Sternenstück.'),
    'aria-label="더 보기"': ('aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    '<b>별의모래, 영상으로 보기</b><span>어디에 쓰고 어디서 아끼는지</span>': (
        '<b>星星沙子影片解說（韓文）</b><span>該用在哪、該省在哪</span>',
        '<b>Polvos Estelares en vídeo (coreano)</b><span>Dónde gastarlos y dónde ahorrar</span>',
        '<b>Poeira Estelar em vídeo (coreano)</b><span>Onde gastar e onde economizar</span>',
        '<b>Les Poussières Étoiles en vidéo (coréen)</b><span>Où les dépenser, où économiser</span>',
        '<b>Sternenstaub im Video (Koreanisch)</b><span>Wofür ausgeben, wo sparen</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>一張圖看懂（部落格・韓文）</b><span>到部落格存下來看</span>',
        '<b>Resumen en una página (blog, coreano)</b><span>Guárdalo desde el blog</span>',
        '<b>Resumo em uma página (blog, coreano)</b><span>Salve pelo blog</span>',
        '<b>Résumé en une page (blog, coréen)</b><span>À enregistrer depuis le blog</span>',
        '<b>Übersicht auf einer Seite (Blog, Koreanisch)</b><span>Im Blog speichern</span>'),
    '>강화 비용은 이렇게 정해져요<': ('>強化費用是這樣決定的<', '>Así se decide el coste de dar más poder<', '>Como o custo para fortalecer é definido<',
                              '>Comment le coût de recharge est fixé<', '>So ergeben sich die Power-up-Kosten<'),
    'CP가 아니라 레벨로 정해집니다. 같은 CP 1500이어도 종에 따라 비용이 달라요.': _F_WHAT,
    '<small>1회당 레벨</small>': ('<small>每次的等級</small>', '<small>niveles por vez</small>', '<small>nível por vez</small>', '<small>niveau par recharge</small>', '<small>Level pro Power-up</small>'),
    '강화 한 번에 레벨이 0.5씩 올라요. 같은 비용이 네 번(두 레벨) 이어지다가 다음 칸으로 넘어갑니다. 그래서 버튼 숫자만 봐도 레벨을 두 레벨 안쪽으로 좁힐 수 있어요.': (
        '每強化一次，等級上升 0.5。同樣的費用會連續四次（兩個等級），然後進到下一階。所以只看按鈕上的數字，就能把等級縮小到兩個等級以內。',
        'Cada vez que das más poder sube 0,5 niveles. El mismo coste se repite cuatro veces (dos niveles) antes de pasar al siguiente tramo, así que el número del botón basta para acotar el nivel a dos niveles.',
        'Cada vez que você fortalece sobe 0,5 nível. O mesmo custo se repete quatro vezes (dois níveis) antes de passar à faixa seguinte; por isso o número do botão já limita o nível a dois níveis.',
        'Chaque recharge ajoute 0,5 niveau. Le même coût se répète quatre fois (deux niveaux) avant de passer au palier suivant : le nombre du bouton suffit donc à situer le niveau à deux niveaux près.',
        'Jedes Power-up bringt 0,5 Level. Dieselben Kosten gelten viermal (zwei Level), dann kommt die nächste Stufe. Deshalb grenzt schon die Zahl auf dem Button das Level auf zwei Level ein.'),
    '25만<small>40→50</small>': ('25萬<small>40→50</small>', '250K<small>40→50</small>', '250 mil<small>40→50</small>', '250k<small>40→50</small>', '250K<small>40→50</small>'),
    '레벨 1에서 40까지가 별의모래 약 27만, 40에서 50까지가 25만. 마지막 열 레벨이 그 앞 전체와 맞먹어요. 40부터는 사탕 대신 사탕XL 296개가 들어갑니다.':
        tuple(a + ('。' if i == 0 else '. ') + b for i, (a, b) in enumerate(zip(_F_4050, _F_4050B))),
    '<small>반짝반짝</small>': ('<small>亮晶晶</small>', '<small>Con suerte</small>', '<small>Sortudo</small>', '<small>Chanceux</small>', '<small>Glücks-Pokémon</small>'),
    '반짝반짝 포켓몬은 별의모래가 절반이에요. 사탕은 그대로입니다. 50까지 키울 포켓몬이라면 26만을 아끼는 셈이에요.': (
        '亮晶晶寶可夢的星星沙子只要一半，糖果不變。如果要培養到50，等於省下 26萬。',
        'Los Pokémon con suerte cuestan la mitad de Polvos Estelares. Los Caramelos no cambian. Si lo vas a subir a 50, te ahorras unos 260.000.',
        'Pokémon sortudos custam metade da Poeira Estelar. Os Doces não mudam. Se for levar até o 50, a economia é de cerca de 260.000.',
        'Les Pokémon Chanceux coûtent moitié moins de Poussières Étoiles. Les Bonbons ne changent pas. Jusqu’au niveau 50, cela économise environ 260 000.',
        'Glücks-Pokémon kosten nur den halben Sternenstaub. Die Bonbons bleiben gleich. Bis Level 50 spart das rund 260.000.'),
    '<small>그림자</small>': ('<small>暗影</small>', '<small>Oscuro</small>', '<small>Sombroso</small>', '<small>Obscur</small>', '<small>Crypto</small>'),
    '그림자는 별의모래·사탕 모두 1.2배, 정화하면 0.9배. 정화 포켓몬이 반짝반짝까지 되면 0.45배로 가장 쌉니다.': _F_SHADOW,
    '레벨별 비용표 펼치기': ('展開各等級費用表', 'Ver la tabla de costes por nivel', 'Ver a tabela de custos por nível', 'Afficher le tableau des coûts par niveau', 'Kostentabelle nach Level anzeigen'),
    '끝까지 키우려면 별의모래 <em>얼마나</em> 들까': (
        '培養到滿要<em>多少</em>星星沙子？', '¿<em>Cuántos</em> Polvos Estelares cuesta subirlo al máximo?', '<em>Quanta</em> Poeira Estelar para levar ao máximo?',
        '<em>Combien</em> de Poussières Étoiles pour le monter au max ?', '<em>Wie viel</em> Sternenstaub bis zum Maximum?'),
    '게임은 포켓몬 레벨을 안 보여 주죠. 그래서 강화 버튼에 적힌 숫자만 골라도 계산되게 만들었어요. 비용표는 게임 데이터에서 직접 꺼냈습니다.': (
        '遊戲不會顯示寶可夢的等級，所以做成只要選強化按鈕上的數字就能計算。費用表直接取自遊戲資料。',
        'El juego no muestra el nivel de un Pokémon, así que esto calcula solo con el número del botón Más poder. La tabla de costes sale directamente de los datos del juego.',
        'O jogo não mostra o nível do Pokémon; por isso basta escolher o número do botão Fortalecer para calcular. A tabela de custos vem direto dos dados do jogo.',
        'Le jeu n’affiche pas le niveau d’un Pokémon : il suffit donc de choisir le nombre du bouton Recharger pour calculer. Le tableau des coûts vient directement des données du jeu.',
        'Das Spiel zeigt das Level eines Pokémon nicht an. Darum reicht hier die Zahl auf dem Power-up-Button. Die Kostentabelle stammt direkt aus den Spieldaten.'),
    '비용표·배율: Pokémon GO 게임 데이터 POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (2026.9.1판). 레벨 1에서 25회까지는 게임에서 직접 눌러 본 합계 9개와 맞췄어요. 레벨 1부터 키우면 표보다 세 군데서 조금씩 싸서 15회 합계가 7,000입니다. 그 밖의 시작 레벨은 게임 데이터 표 그대로 계산합니다. 그림자·정화의 사탕 수는 배율을 곱해 올림한 값이에요. 무한다이노처럼 전용 사탕을 쓰는 포켓몬은 사탕 수가 다릅니다. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        '費用表與倍率：Pokémon GO 遊戲資料 POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS（2026.9.1 版）。從等級1到強化25次為止，已和在遊戲中實際強化得到的 9 個合計對過。從等級1開始培養時，有三處比表略便宜，所以15次合計是 7,000。其他起始等級則照遊戲資料表計算。暗影、淨化的糖果數是乘上倍率後無條件進位的值。像無極汰那這樣使用專屬糖果的寶可夢，糖果數不同。本工具為粉絲自製，與任天堂、Niantic 無關。',
        'Tabla de costes y multiplicadores: datos del juego Pokémon GO, POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (versión del 1/9/2026). Desde el nivel 1 hasta 25 veces, los resultados coinciden con 9 totales comprobados dando más poder en el juego. Empezando en el nivel 1 sale un poco más barato que la tabla en tres puntos, por eso 15 veces suman 7000. Los demás niveles de partida se calculan con la tabla de los datos del juego tal cual. Los Caramelos de oscuros y purificados son el valor multiplicado y redondeado hacia arriba. Los Pokémon que usan sus propios Caramelos, como Eternatus, necesitan otra cantidad. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
        'Tabela de custos e multiplicadores: dados do jogo Pokémon GO, POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (versão de 1/9/2026). Do nível 1 até 25 vezes, os resultados batem com 9 totais conferidos fortalecendo no próprio jogo. Começando no nível 1 fica um pouco mais barato que a tabela em três pontos; por isso 15 vezes somam 7.000. Os outros níveis iniciais são calculados com a tabela dos dados do jogo como está. Os Doces de Sombrosos e purificados são o valor multiplicado e arredondado para cima. Pokémon que usam Doces próprios, como Eternatus, precisam de outra quantidade. Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic.',
        'Tableau des coûts et multiplicateurs : données du jeu Pokémon GO, POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (version du 1/9/2026). Du niveau 1 jusqu’à 25 recharges, les résultats correspondent à 9 totaux vérifiés en rechargeant dans le jeu. En partant du niveau 1, c’est un peu moins cher que le tableau à trois endroits : 15 recharges font donc 7 000. Les autres niveaux de départ suivent tel quel le tableau des données du jeu. Les Bonbons des Pokémon Obscurs et Purifiés sont la valeur multipliée puis arrondie au supérieur. Les Pokémon qui utilisent leurs propres Bonbons, comme Éthernatos, en demandent un nombre différent. Outil créé par des fans, sans lien avec Nintendo ni Niantic.',
        'Kostentabelle und Multiplikatoren: Pokémon-GO-Spieldaten POKEMON_UPGRADE_SETTINGS · LUCKY_POKEMON_SETTINGS (Stand 1.9.2026). Von Level 1 bis zu 25 Power-ups stimmen die Ergebnisse mit 9 Summen überein, die im Spiel durch echte Power-ups geprüft wurden. Ab Level 1 ist es an drei Stellen etwas günstiger als die Tabelle, deshalb kosten 15 Power-ups zusammen 7.000. Andere Start-Level werden genau nach der Tabelle der Spieldaten berechnet. Die Bonbons für Crypto- und erlöste Pokémon sind der multiplizierte, aufgerundete Wert. Pokémon mit eigenen Bonbons wie Endynalos brauchen andere Mengen. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    '`<option value="0">모르겠어요</option>`': ('`<option value="0">不知道</option>`', '`<option value="0">No lo sé</option>`', '`<option value="0">Não sei</option>`',
                                              '`<option value="0">Je ne sais pas</option>`', '`<option value="0">Weiß ich nicht</option>`'),
    '`<option value="${h}">레벨 ${lv(h)}</option>`': (
        '`<option value="${h}">等級 ${lv(h)}</option>`', '`<option value="${h}">Nivel ${lv(h)}</option>`', '`<option value="${h}">Nível ${lv(h)}</option>`',
        '`<option value="${h}">Niveau ${lv(h)}</option>`', '`<option value="${h}">Level ${lv(h)}</option>`'),
    '`버튼에 <b>${fmt(shown(b.base))}</b>이 적혀 있으면 레벨 <b>${lv(b.lo)}~${lv(b.hi)}</b> 사이예요. 정확한 레벨을 모르면 결과를 범위로 보여 드려요.`': (
        '`按鈕上寫著 <b>${fmt(shown(b.base))}</b> 的話，等級在 <b>${lv(b.lo)}～${lv(b.hi)}</b> 之間。不知道確切等級時，結果會以範圍顯示。`',
        '`Si el botón marca <b>${fmt(shown(b.base))}</b>, está entre el nivel <b>${lv(b.lo)} y ${lv(b.hi)}</b>. Sin el nivel exacto, el resultado se muestra como intervalo.`',
        '`Se o botão mostra <b>${fmt(shown(b.base))}</b>, está entre o nível <b>${lv(b.lo)} e ${lv(b.hi)}</b>. Sem o nível exato, o resultado aparece como intervalo.`',
        '`Si le bouton affiche <b>${fmt(shown(b.base))}</b>, il est entre le niveau <b>${lv(b.lo)} et ${lv(b.hi)}</b>. Sans le niveau exact, le résultat est donné en fourchette.`',
        '`Steht auf dem Button <b>${fmt(shown(b.base))}</b>, liegt es zwischen Level <b>${lv(b.lo)} und ${lv(b.hi)}</b>. Ohne das genaue Level wird das Ergebnis als Spanne angezeigt.`'),
    '"(그림자는 교환이 안 돼서 해당 없음)" : "(별의모래 절반)"': (
        '"（暗影寶可夢無法交換，不適用）" : "（星星沙子減半）"',
        '"(oscuros: no se pueden intercambiar)" : "(mitad de Polvos Estelares)"',
        '"(Sombrosos: não podem ser trocados)" : "(metade da Poeira Estelar)"',
        '"(Obscurs : pas d’échange possible)" : "(moitié des Poussières Étoiles)"',
        '"(Crypto: kein Tausch möglich)" : "(halber Sternenstaub)"'),
    '`레벨 ${lv(S.to)}까지 필요한 별의모래` : `${S.cnt}회 강화에 필요한 별의모래`': (
        '`到等級 ${lv(S.to)} 需要的星星沙子` : `強化 ${S.cnt} 次需要的星星沙子`',
        '`Polvos Estelares hasta el nivel ${lv(S.to)}` : `Polvos Estelares para dar más poder ${S.cnt} veces`',
        '`Poeira Estelar até o nível ${lv(S.to)}` : `Poeira Estelar para fortalecer ${S.cnt} vezes`',
        '`Poussières Étoiles jusqu’au niveau ${lv(S.to)}` : `Poussières Étoiles pour ${S.cnt} recharges`',
        '`Sternenstaub bis Level ${lv(S.to)}` : `Sternenstaub für ${S.cnt} Power-ups`'),
    '`${big.n}회` : `${small.n}~${big.n}회`': ('`${big.n}次` : `${small.n}～${big.n}次`',) + ('`${big.n}` : `${small.n}–${big.n}`',) * 4,
    '"목표가 지금 레벨보다 높아야 계산돼요."': (
        '"目標必須高於目前等級才能計算。"', '"El objetivo debe ser más alto que el nivel actual."', '"A meta precisa ser maior que o nível atual."',
        '"L’objectif doit être plus élevé que le niveau actuel."', '"Das Ziel muss über dem aktuellen Level liegen."'),
    '`정확한 레벨을 모를 땐 큰 쪽(${fmt(big.dust)})으로 준비하면 안전해요. 위에서 정확한 레벨을 고르면 하나로 좁혀집니다.`': (
        '`不知道確切等級時，照較大的數字（${fmt(big.dust)}）準備比較保險。在上面選確切等級，就會縮小成一個數字。`',
        '`Sin el nivel exacto, prepara la cifra mayor (${fmt(big.dust)}) para ir sobre seguro. Elige arriba el nivel exacto y quedará una sola.`',
        '`Sem o nível exato, prepare o valor maior (${fmt(big.dust)}) para garantir. Escolha o nível exato acima e sobra um só.`',
        '`Sans le niveau exact, prévois le plus grand nombre (${fmt(big.dust)}) par sécurité. Choisis le niveau exact plus haut pour n’en garder qu’un.`',
        '`Ohne das genaue Level plane sicherheitshalber mit der größeren Zahl (${fmt(big.dust)}). Wähle oben das genaue Level, dann bleibt nur eine Zahl.`'),
    '`가장 많이 드는 곳은 레벨 ${name} 구간: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)}%).` : `전부 레벨 ${name} 구간에서 나가요.`': (
        '`花最多的是等級 ${name} 這段：${fmt(big.seg[top])}（${Math.round(big.seg[top] / big.dust * 100)}%）。` : `全部都花在等級 ${name} 這段。`',
        '`Donde más se gasta es en los niveles ${name}: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)}%).` : `Todo se gasta en los niveles ${name}.`',
        '`Onde mais se gasta é nos níveis ${name}: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)}%).` : `Tudo é gasto nos níveis ${name}.`',
        '`Le plus gros poste, ce sont les niveaux ${name} : ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)} %).` : `Tout part dans les niveaux ${name}.`',
        '`Am meisten kosten die Level ${name}: ${fmt(big.seg[top])} (${Math.round(big.seg[top] / big.dust * 100)} %).` : `Alles fällt in den Leveln ${name} an.`'),
    '` 같은 포켓몬이 반짝반짝이었다면 ${fmt(big.dust / 2)}으로 끝났어요.`': (
        '`同一隻如果是亮晶晶，只要 ${fmt(big.dust / 2)} 就夠了。`', '` Si tuviera suerte, bastaría con ${fmt(big.dust / 2)}.`', '` Se fosse sortudo, bastariam ${fmt(big.dust / 2)}.`',
        '` S’il était Chanceux, ${fmt(big.dust / 2)} auraient suffi.`', '` Als Glücks-Pokémon hätten ${fmt(big.dust / 2)} gereicht.`'),
    '"지금 가진 별의모래로 <b>바로</b> 끝낼 수 있어요."': (
        '"用目前擁有的星星沙子<b>馬上</b>就能完成。"', '"Con los Polvos Estelares que tienes puedes terminarlo <b>ya</b>."', '"Com a Poeira Estelar que você tem dá para terminar <b>agora</b>."',
        '"Avec tes Poussières Étoiles, tu peux finir <b>tout de suite</b>."', '"Mit deinem Sternenstaub schaffst du es <b>sofort</b>."'),
    '`모자란 별의모래 <b>${fmt(need)}</b> → 하루 ${fmt(per)}씩이면 <b>${fmt(Math.ceil(need / per))}일</b>${isRange ? " (큰 쪽 기준)" : ""}`': (
        '`不足的星星沙子 <b>${fmt(need)}</b> → 每天 ${fmt(per)} 的話要 <b>${fmt(Math.ceil(need / per))} 天</b>${isRange ? "（以較大的數字計）" : ""}`',
        '`Polvos Estelares que faltan: <b>${fmt(need)}</b> → a ${fmt(per)} al día, <b>${fmt(Math.ceil(need / per))} días</b>${isRange ? " (cifra mayor)" : ""}`',
        '`Poeira Estelar que falta: <b>${fmt(need)}</b> → a ${fmt(per)} por dia, <b>${fmt(Math.ceil(need / per))} dias</b>${isRange ? " (valor maior)" : ""}`',
        '`Poussières Étoiles manquantes : <b>${fmt(need)}</b> → à ${fmt(per)} par jour, <b>${fmt(Math.ceil(need / per))} jours</b>${isRange ? " (plus grand nombre)" : ""}`',
        '`Fehlender Sternenstaub: <b>${fmt(need)}</b> → bei ${fmt(per)} pro Tag <b>${fmt(Math.ceil(need / per))} Tage</b>${isRange ? " (größere Zahl)" : ""}`'),
    '`모자란 별의모래 <b>${fmt(need)}</b>`': (
        '`不足的星星沙子 <b>${fmt(need)}</b>`', '`Polvos Estelares que faltan: <b>${fmt(need)}</b>`', '`Poeira Estelar que falta: <b>${fmt(need)}</b>`',
        '`Poussières Étoiles manquantes : <b>${fmt(need)}</b>`', '`Fehlender Sternenstaub: <b>${fmt(need)}</b>`'),
    '`(${{ normal: "일반", shadow: "그림자", purified: "정화" }[S.state]}${S.lucky ? " · 반짝반짝" : ""} 기준)`': (
        '`（以${{ normal: "一般", shadow: "暗影", purified: "淨化" }[S.state]}${S.lucky ? " · 亮晶晶" : ""}計）`',
        '`(${{ normal: "Normal", shadow: "Oscuro", purified: "Purificado" }[S.state]}${S.lucky ? " · con suerte" : ""})`',
        '`(${{ normal: "Normal", shadow: "Sombroso", purified: "Purificado" }[S.state]}${S.lucky ? " · sortudo" : ""})`',
        '`(${{ normal: "Normal", shadow: "Obscur", purified: "Purifié" }[S.state]}${S.lucky ? " · Chanceux" : ""})`',
        '`(${{ normal: "Normal", shadow: "Crypto", purified: "Erlöst" }[S.state]}${S.lucky ? " · Glücks-Pokémon" : ""})`'),
    '"<tr><th>레벨</th><th>별의모래</th><th>사탕</th><th>사탕XL</th><th>여기서 50까지</th></tr>"': (
        '"<tr><th>等級</th><th>星星沙子</th><th>糖果</th><th>糖果XL</th><th>從這裡到50</th></tr>"',
        '"<tr><th>Nivel</th><th>Polvos Estelares</th><th>Caramelos</th><th>Caramelos ++</th><th>De aquí a 50</th></tr>"',
        '"<tr><th>Nível</th><th>Poeira Estelar</th><th>Doces</th><th>Doces GG</th><th>Daqui até 50</th></tr>"',
        '"<tr><th>Niveau</th><th>Poussières Étoiles</th><th>Bonbons</th><th>Bonbons L</th><th>D’ici à 50</th></tr>"',
        '"<tr><th>Level</th><th>Sternenstaub</th><th>Bonbons</th><th>Bonbons XL</th><th>Von hier bis 50</th></tr>"'),
    # 2026-11-27 반응 다듬기(단계 줄·결과 링크·발밑 도구함)
    'data-fx-step="포켓몬"': ('data-fx-step="寶可夢"',) + ('data-fx-step="Pokémon"',) * 4,
    'data-fx-step="지금 레벨"': ('data-fx-step="目前等級"', 'data-fx-step="Ahora"', 'data-fx-step="Agora"', 'data-fx-step="Actuel"', 'data-fx-step="Jetzt"'),
    'data-fx-step="목표"': ('data-fx-step="目標"', 'data-fx-step="Objetivo"', 'data-fx-step="Meta"', 'data-fx-step="Objectif"', 'data-fx-step="Ziel"'),
    '>이 결과 링크 복사<': ('>複製這個結果的連結<', '>Copiar enlace a este resultado<', '>Copiar link deste resultado<', '>Copier le lien de ce résultat<', '>Link zu diesem Ergebnis kopieren<'),
    '<a href="../">도구함</a>': ('<a href="/zh/">工具箱</a>', '<a href="/es/">Herramientas</a>', '<a href="/pt/">Ferramentas</a>', '<a href="/fr/">Outils</a>', '<a href="/de/">Tools</a>'),
    # 2026-11-28 활용성(자주 묻는 질문)
    '>자주 묻는 질문<': ('>常見問題<', '>Preguntas frecuentes<', '>Perguntas frequentes<', '>Questions fréquentes<', '>Häufige Fragen<'),
    '<summary>포켓몬고 강화 비용은 무엇으로 정해지나요?</summary>': (
        '<summary>Pokémon GO 的強化費用是由什麼決定的？</summary>', '<summary>¿De qué depende el coste de dar más poder en Pokémon GO?</summary>',
        '<summary>O que define o custo para fortalecer no Pokémon GO?</summary>', '<summary>De quoi dépend le coût de recharge dans Pokémon GO ?</summary>',
        '<summary>Wovon hängen die Power-up-Kosten in Pokémon GO ab?</summary>'),
    '<div>CP가 아니라 레벨로 정해집니다. 같은 CP 1500이어도 종에 따라 비용이 달라요. 강화 한 번에 레벨이 0.5씩 오르고, 같은 비용이 네 번(두 레벨) 이어지다가 다음 칸으로 넘어갑니다.</div>': tuple(
        f'<div>{a}{b}</div>' for a, b in zip(_F_WHAT, (
            '每強化一次，等級上升 0.5，同樣的費用會連續四次（兩個等級），然後進到下一階。',
            ' Cada vez que das más poder sube 0,5 niveles, y el mismo coste se repite cuatro veces (dos niveles) antes de pasar al siguiente tramo.',
            ' Cada vez que você fortalece sobe 0,5 nível, e o mesmo custo se repete quatro vezes (dois níveis) antes de passar à faixa seguinte.',
            ' Chaque recharge ajoute 0,5 niveau, et le même coût se répète quatre fois (deux niveaux) avant de passer au palier suivant.',
            ' Jedes Power-up bringt 0,5 Level, und dieselben Kosten gelten viermal (zwei Level), bevor die nächste Stufe kommt.'))),
    '<summary>레벨을 모르는데 이 계산기에 무엇을 넣으면 되나요?</summary>': (
        '<summary>不知道等級的話，這個計算機要輸入什麼？</summary>', '<summary>No sé el nivel de mi Pokémon. ¿Qué pongo en esta calculadora?</summary>',
        '<summary>Não sei o nível do meu Pokémon. O que coloco nesta calculadora?</summary>', '<summary>Je ne connais pas le niveau de mon Pokémon. Que dois-je indiquer ?</summary>',
        '<summary>Ich kenne das Level meines Pokémon nicht. Was gebe ich ein?</summary>'),
    '<div>강화 버튼에 적힌 별의모래 숫자를 고르면 됩니다. 버튼 숫자만 봐도 레벨을 두 레벨 안쪽으로 좁힐 수 있고, 정확한 레벨을 모르면 결과를 범위로 보여 줍니다. 목표 레벨이나 강화 횟수를 정하면 필요한 별의모래·사탕·사탕XL이 나옵니다.</div>': (
        '<div>只要選強化按鈕上寫的星星沙子數字就可以了。光看按鈕的數字就能把等級縮小到兩個等級以內，不知道確切等級時，結果會以範圍顯示。設定目標等級或強化次數後，就會顯示需要的星星沙子、糖果和糖果XL。</div>',
        '<div>Elige el número de Polvos Estelares que aparece en el botón Más poder. Ese número basta para acotar el nivel a dos niveles y, sin el nivel exacto, el resultado se muestra como intervalo. Fija un nivel objetivo o un número de veces y verás los Polvos Estelares, Caramelos y Caramelos ++ necesarios.</div>',
        '<div>Escolha o número de Poeira Estelar que aparece no botão Fortalecer. Esse número já limita o nível a dois níveis e, sem o nível exato, o resultado aparece como intervalo. Defina um nível alvo ou um número de vezes para ver a Poeira Estelar, os Doces e os Doces GG necessários.</div>',
        '<div>Choisis le nombre de Poussières Étoiles affiché sur le bouton Recharger. Ce nombre suffit à situer le niveau à deux niveaux près et, sans le niveau exact, le résultat est donné en fourchette. Fixe un niveau visé ou un nombre de recharges pour voir les Poussières Étoiles, Bonbons et Bonbons L nécessaires.</div>',
        '<div>Wähle die Sternenstaub-Zahl, die auf dem Power-up-Button steht. Schon diese Zahl grenzt das Level auf zwei Level ein; ohne das genaue Level wird das Ergebnis als Spanne angezeigt. Lege ein Ziel-Level oder eine Anzahl Power-ups fest, dann siehst du den nötigen Sternenstaub sowie Bonbons und Bonbons XL.</div>'),
    '<summary>레벨 40에서 50까지 강화하려면 별의모래가 얼마나 드나요?</summary>': (
        '<summary>從等級40強化到50需要多少星星沙子？</summary>', '<summary>¿Cuántos Polvos Estelares cuesta subir del nivel 40 al 50?</summary>',
        '<summary>Quanta Poeira Estelar custa ir do nível 40 ao 50?</summary>', '<summary>Combien de Poussières Étoiles faut-il du niveau 40 au niveau 50 ?</summary>',
        '<summary>Wie viel Sternenstaub kostet es von Level 40 bis 50?</summary>'),
    '<div>레벨 1에서 40까지가 별의모래 약 27만, 40에서 50까지가 25만입니다. 마지막 열 레벨이 그 앞 전체와 맞먹어요. 40부터는 사탕 대신 사탕XL 296개가 들어갑니다.</div>':
        tuple('<div>' + a + ('。' if i == 0 else '. ') + b + '</div>' for i, (a, b) in enumerate(zip(_F_4050, _F_4050B))),
    '<summary>반짝반짝·그림자·정화 포켓몬은 강화 비용이 얼마나 다른가요?</summary>': (
        '<summary>亮晶晶、暗影、淨化寶可夢的強化費用差多少？</summary>', '<summary>¿Cuánto cambia el coste con Pokémon con suerte, oscuros y purificados?</summary>',
        '<summary>Quanto muda o custo com Pokémon sortudos, Sombrosos e purificados?</summary>', '<summary>Combien le coût change-t-il pour les Pokémon Chanceux, Obscurs et Purifiés ?</summary>',
        '<summary>Wie stark ändern Glücks-, Crypto- und erlöste Pokémon die Kosten?</summary>'),
    '<div>반짝반짝 포켓몬은 별의모래가 절반이고 사탕은 그대로입니다. 그림자는 별의모래·사탕 모두 1.2배, 정화하면 0.9배예요. 정화 포켓몬이 반짝반짝까지 되면 0.45배로 가장 쌉니다.</div>': tuple(
        f'<div>{a}{b}</div>' for a, b in zip((
            '亮晶晶寶可夢的星星沙子只要一半，糖果不變。',
            'Los Pokémon con suerte cuestan la mitad de Polvos Estelares y los Caramelos no cambian. ',
            'Pokémon sortudos custam metade da Poeira Estelar e os Doces não mudam. ',
            'Les Pokémon Chanceux coûtent moitié moins de Poussières Étoiles et les Bonbons ne changent pas. ',
            'Glücks-Pokémon kosten nur den halben Sternenstaub, die Bonbons bleiben gleich. '), _F_SHADOW)),
}
import re
# 프랑스어 천 단위 띄어쓰기는 화면 숫자(toLocaleString fr-FR)와 같은 좁은 띄어쓰기(U+202F)로
MORE = {k: v[:3] + (re.sub(r'(?<=\d) (?=\d{3}(?!\d))', ' ', v[3]),) + v[4:] for k, v in MORE.items()}
DESC = ('Pokémon GO power-up cost calculator: Stardust, Candy and Candy XL to reach any level, from just the number on the Power Up button. Shadow, Purified and Lucky included.',
        'ポケモンGOの強化コスト計算機。強化ボタンの数字だけで、目標レベルまでのほしのすな・アメ・アメXLがわかります。シャドウ・ライト・キラにも対応。',
        'Pokémon GO 強化費用計算機：只靠強化按鈕上的數字，就能算出到目標等級需要的星星沙子、糖果與糖果XL。支援暗影、淨化、亮晶晶寶可夢。',
        'Calculadora del coste de dar más poder en Pokémon GO: Polvos Estelares, Caramelos y Caramelos ++ hasta cualquier nivel, solo con el número del botón Más poder. Incluye oscuros, purificados y con suerte.',
        'Calculadora de custo para fortalecer no Pokémon GO: Poeira Estelar, Doces e Doces GG até qualquer nível, só com o número do botão Fortalecer. Inclui Sombrosos, purificados e sortudos.',
        'Calculateur du coût de recharge dans Pokémon GO : Poussières Étoiles, Bonbons et Bonbons L jusqu’au niveau voulu, à partir du seul nombre du bouton Recharger. Obscurs, Purifiés et Chanceux inclus.',
        'Power-up-Kostenrechner für Pokémon GO: Sternenstaub, Bonbons und Bonbons XL bis zum gewünschten Level – nur mit der Zahl auf dem Power-up-Button. Auch für Crypto-, erlöste und Glücks-Pokémon.')

def post(src, li):
    # 새 언어(li 2~6)만: 비용표를 펼쳤을 때 표 너비만큼 화면이 넓어지지 않게(.wrap이 grid라 details가 표 너비로 늘어난다 → 표는 .tablewrap 안에서 옆으로 민다)
    # 영어·일본어판은 지금과 한 글자도 달라지면 안 돼서 건드리지 않는다
    if li < 2:
        return src
    return src.replace('</style>', '  .wrap > * { min-width: 0; }\n</style>', 1)
