# 데미지 배율 쌓기 /damage/ 번역표 — _언어판.py가 읽는다. TABLE 값은 (영어, 일본어), MORE 값은 (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)
# 타입·날씨·친구 단계·팀 파워·거수참은 게임 문구(i18n) 그대로. 자속은 게임 용어가 아니라 풀어 씀
# 확인 필요: 포에버 프렌드(i18n에 아직 없음), 박스 검색어 @날씨의 영어·일본어(못 찾아서 그 문장은 뺌)
import re
from _i18n._이름 import names, game

TYPES = names('pokemon_type_')
WEATHER = {  # weather_sunny · weather_partly_cloudy · weather_overcast · weather_rainy · weather_snow · weather_windy · weather_fog
    '맑음': ('Sunny', '晴天'), '약간구름': ('Partly Cloudy', 'ときどき曇り'), '흐림': ('Cloudy', '曇り'),
    '비': ('Rain', '雨'), '눈': ('Snow', '雪'), '강풍': ('Windy', '強風'), '안개': ('Fog', '霧'),
}

# 새 언어 5개(li 2~6)의 날씨 이름은 게임 문구 키로 읽는다
WKEY = {'맑음': 'weather_sunny', '약간구름': 'weather_partly_cloudy', '흐림': 'weather_overcast', '비': 'weather_rainy', '눈': 'weather_snow', '강풍': 'weather_windy', '안개': 'weather_fog'}

TABLE = {
    '<title>이로치수집가 데미지 배율 쌓기</title>': ('<title>Damage Multiplier Stacker · Shiny Collector Tools</title>', '<title>ダメージ倍率の積み上げ · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">레이드 데미지</span>': ('<span class="here">Raid damage</span>', '<span class="here">レイドダメージ</span>'),
    '<h1>데미지 배율 쌓기</h1>': ('<h1>Damage Multiplier Stacker</h1>', '<h1>ダメージ倍率の積み上げ</h1>'),
    '>배율 계산<': ('>Multiplier calculator<', '>倍率の計算<'),
    'aria-label="지금 배율"': ('aria-label="Current multiplier"', 'aria-label="今の倍率"'),
    '<span>맨몸</span>': ('<span>Base</span>', '<span>素</span>'),
    '<span>지금</span>': ('<span>Now</span>', '<span>今</span>'),
    'aria-label="바로 넣어 보기"': ('aria-label="Quick presets"', 'aria-label="すぐ試す"'),
    '>전부 끄기<': ('>All off<', '>全部オフ<'),
    '>혼자 약점만 찌를 때<': ('>Solo, weakness only<', '>ひとりで弱点を突くだけ<'),
    '>영상의 5.3배 조합<': ('>The 5.3× combo from the video<', '>動画の5.3倍の組み合わせ<'),
    '>그림자까지 얹으면<': ('>Add a Shadow Pokémon<', '>シャドウポケモンも足すと<'),
    'aria-label="더 보기"': ('aria-label="More"', 'aria-label="もっと見る"'),
    '<b>데미지 올리는 6가지, 영상으로</b><span>1위는 딱 한 방, 2위는 남이 받는다</span>': (
        '<b>6 ways to raise damage (video, Korean)</b><span>No. 1 lasts one hit, No. 2 goes to someone else</span>',
        '<b>ダメージを上げる6つの方法（動画・韓国語）</b><span>1位は一発だけ、2位はほかの人が受ける</span>'),
    '<b>한 장으로 보는 정리</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>One-page summary (blog, Korean)</b><span>Save it from the blog</span>',
        '<b>1枚でわかるまとめ（ブログ・韓国語）</b><span>ブログで保存して見る</span>'),
    '<summary>날씨별 부스트 타입 7종</summary>': ('<summary>Boosted types for the 7 weathers</summary>', '<summary>天候ごとにブーストされるタイプ（7種）</summary>'),
    '<th>날씨</th><th>위력 +20% 받는 기술 타입</th>': ('<th>Weather</th><th>Move types that get +20% power</th>', '<th>天候</th><th>威力+20%になる技のタイプ</th>'),
    # 검색어 @날씨는 영어·일본어 게임 표기를 확인하지 못해 그 문장을 뺀다
    '약간구름과 흐림이 가장 많이 헷갈려요. 박스 검색창에 <b>@날씨</b>를 치면 지금 날씨로 부스트받는 기술을 가진 포켓몬만 나옵니다.': (
        'Partly Cloudy and Cloudy are the two people mix up most.',
        'ときどき曇りと曇りが一番まちがえやすいです。'),
    '>알고 쌓아야 하는 것들<': ('>What to know before you stack<', '>積む前に知っておくこと<'),
    '크기만 보면 안 되는 이유가 하나씩 붙어 있어요.': ('Each one has a catch beyond its size.', 'どれも大きさだけでは判断できない理由があります。'),
    '<small>팀 파워</small>': ('<small>Party Power</small>', '<small>チームパワー</small>'),
    '가장 크지만 <b>다음 스페셜 어택 한 방</b>에만 붙어요. 저절로 걸리지도 않습니다. 노말어택으로 게이지를 채우고 왼쪽 아래 파란 원을 눌러야 해요.': (
        'The biggest, but it applies only to <b>your next Charged Attack</b>. It doesn\'t trigger by itself: fill the gauge with Fast Attacks, then tap the blue circle at the bottom left.',
        '一番大きいですが、<b>次のスペシャルアタック1発</b>だけに付きます。自動ではかかりません。ノーマルアタックでゲージをためて、左下の青い丸をタップする必要があります。'),
    '<small>메가</small>': ('<small>Mega</small>', '<small>メガ</small>'),
    '상시 보너스 중엔 가장 큰데 <b>내가 아니라 같이 싸우는 다른 트레이너</b>가 받아요. 메가와 타입이 달라도 +10%는 줍니다. 여러 명이 꺼내도 가장 높은 것 하나만 적용돼요.': (
        'The biggest always-on bonus, but it goes to <b>the other Trainers fighting with you, not you</b>. Even moves of a different type than the Mega get +10%. If several people bring one, only the highest applies.',
        '常にかかるボーナスでは一番大きいですが、受けるのは<b>自分ではなく一緒に戦うほかのトレーナー</b>です。メガとタイプが違っても+10%は付きます。何人が出しても一番高いもの1つだけが適用されます。'),
    '<small>날씨</small>': ('<small>Weather</small>', '<small>天候</small>'),
    '공짜지만 <b>보스 기술에도 똑같이 붙어요.</b> 보스 기술 타입이 부스트되는 날씨면 내가 더 빨리 쓰러집니다.': (
        'Free, but <b>it boosts the boss\'s moves too.</b> If the weather boosts the boss\'s move type, you faint faster.',
        'タダですが、<b>ボスの技にも同じく付きます。</b>ボスの技のタイプがブーストされる天候だと、こちらが早く倒れます。'),
    '<small>이중약점</small>': ('<small>Double weakness</small>', '<small>二重弱点</small>'),
    '포켓몬고의 약점은 2배가 아니라 1.6배, 이중약점은 4배가 아니라 2.56배예요. 0배도 없어서 가장 안 먹히는 경우가 0.244배입니다.': (
        'In Pokémon GO a weakness is 1.6×, not 2×, and a double weakness is 2.56×, not 4×. There is no 0× either: the least effective case is 0.244×.',
        'ポケモンGOの弱点は2倍ではなく1.6倍、二重弱点は4倍ではなく2.56倍です。0倍もなく、一番効かない場合で0.244倍です。'),
    '같은 기술인데 <em>1.6배와 5.3배</em>': ('Same move, <em>1.6× or 5.3×</em>', '同じ技なのに<em>1.6倍と5.3倍</em>'),
    '약점만 찌르면 1.6배, 자속·날씨·친구·메가까지 겹치면 같은 기술이 5.3배로 들어갑니다. 스위치를 하나씩 켜 보면서 무엇이 크고 무엇이 함정인지 확인해 보세요. 배율은 영상에서 출처를 맞춰 본 값만 넣었어요.': (
        'Hitting a weakness alone gives 1.6×; stack same-type bonus, weather, friends and Mega and the same move lands at 5.3×. Turn the switches on one by one to see what is big and what is a trap. Only multipliers checked against sources for the video are included.',
        '弱点を突くだけなら1.6倍、タイプ一致・天候・フレンド・メガまで重ねると同じ技が5.3倍になります。スイッチを1つずつオンにして、何が大きくて何が落とし穴かを確かめてください。倍率は動画で出典を照らし合わせた値だけを入れています。'),
    '<a href="../">도구함</a>': ('<a href="../">Tools (Korean)</a>', '<a href="../">ツール（韓国語）</a>'),
    '상성·자속·날씨·메가 배율: Pokétory 「레이드 조건별 대미지 배율」 · PoGoMate 한글판 · Pokémon GO Wiki 세 곳 일치. 그림자 1.2: 게임 데이터. 친구 보너스 %는 공식이 소·중·대로만 밝혀서 커뮤니티 추정치예요. 팀 파워 2배: 공식 한글 공지. 거수참: 공식 pokemongo.com. 닌텐도·나이언틱과 무관한 팬 도구입니다.': (
        'Type, same-type, weather and Mega multipliers: three sources agree (Pokétory raid damage table, PoGoMate Korean edition, Pokémon GO Wiki). Shadow 1.2: game data. Friendship bonus % is a community estimate, since the official numbers are only small/medium/large. Party Power 2×: official Korean announcement. Behemoth Blade: official pokemongo.com. A fan-made tool, not affiliated with Nintendo or Niantic.',
        '相性・タイプ一致・天候・メガの倍率：Pokétory「レイド条件別ダメージ倍率」・PoGoMate韓国語版・Pokémon GO Wikiの3か所で一致。シャドウ1.2：ゲームデータ。フレンドボーナスの%は公式が小・中・大としか公開していないためコミュニティの推定値です。チームパワー2倍：公式韓国語のお知らせ。きょじゅうざん：公式pokemongo.com。任天堂・Nianticとは関係のないファン製ツールです。'),
    # 스크립트 안 문구
    'name: "타입 상성", note: "포켓몬고엔 0배가 없어요. 가장 안 먹히는 경우가 0.244배."': (
        'name: "Type matchup", note: "Pokémon GO has no 0×. The least effective case is 0.244×."',
        'name: "タイプ相性", note: "ポケモンGOに0倍はありません。一番効かない場合で0.244倍。"'),
    '[["이중약점", 2.56], ["약점", 1.6], ["보통", 1], ["반감", 0.625], ["이중반감", 0.390625], ["가장 안 먹힘", 0.244140625]]': (
        '[["Double weak", 2.56], ["Weak", 1.6], ["Neutral", 1], ["Resisted", 0.625], ["Double resisted", 0.390625], ["Least effective", 0.244140625]]',
        '[["二重弱点", 2.56], ["弱点", 1.6], ["等倍", 1], ["半減", 0.625], ["二重半減", 0.390625], ["一番効かない", 0.244140625]]'),
    'name: "자속", note: "기술 타입이 내 포켓몬 타입과 같을 때.", opts: [["없음", 1], ["자속", 1.2]]': (
        'name: "Same-type bonus", note: "When the move\'s type matches your Pokémon\'s type.", opts: [["None", 1], ["Same type", 1.2]]',
        'name: "タイプ一致", note: "技のタイプが自分のポケモンのタイプと同じとき。", opts: [["なし", 1], ["タイプ一致", 1.2]]'),
    'name: "날씨 부스트", note: "<b>보스 기술에도 똑같이 붙어요.</b> GO배틀리그에는 없습니다.", opts: [["없음", 1], ["부스트", 1.2]]': (
        'name: "Weather Boost", note: "<b>It boosts the boss\'s moves too.</b> Not in GO Battle League.", opts: [["None", 1], ["Boosted", 1.2]]',
        'name: "天候ブースト", note: "<b>ボスの技にも同じく付きます。</b>GOバトルリーグにはありません。", opts: [["なし", 1], ["ブースト", 1.2]]'),
    'name: "그림자 포켓몬", note: "공격이 1.2배인 대신 <b>받는 데미지도 1.2배</b>예요.", opts: [["일반", 1], ["그림자", 1.2]]': (
        'name: "Shadow Pokémon", note: "Attack is 1.2×, but <b>damage taken is 1.2× too</b>.", opts: [["Normal", 1], ["Shadow", 1.2]]',
        'name: "シャドウポケモン", note: "攻撃が1.2倍になる代わりに<b>受けるダメージも1.2倍</b>です。", opts: [["通常", 1], ["シャドウ", 1.2]]'),
    'name: "메가진화 (같이 싸우는 사람 것)", note: "<b>내가 아니라 다른 트레이너가 받아요.</b> 여러 명이 꺼내도 가장 높은 것 하나만.",\n      opts: [["없음", 1], ["타입 다름", 1.1], ["같은 타입", 1.3]]': (
        'name: "Mega Evolution (a teammate\'s)", note: "<b>Other Trainers get it, not you.</b> If several bring one, only the highest counts.",\n      opts: [["None", 1], ["Different type", 1.1], ["Same type", 1.3]]',
        'name: "メガシンカ（一緒に戦う人の）", note: "<b>自分ではなくほかのトレーナーが受けます。</b>何人が出しても一番高いもの1つだけ。",\n      opts: [["なし", 1], ["タイプ違い", 1.1], ["同じタイプ", 1.3]]'),
    # friendship_level_1~4. 포에버는 i18n에 없어 확인 필요
    'name: "친구와 함께", tag: "추정치", note: "공식은 소·중·대로만 밝혀요. 포에버 프렌드는 최단 180일.",\n      opts: [["없음", 1], ["굿", 1.03], ["그레이트", 1.05], ["울트라", 1.07], ["베스트", 1.1], ["포에버", 1.12]]': (
        'name: "With a friend", tag: "estimate", note: "Officially only small/medium/large. Forever Friend takes at least 180 days.",\n      opts: [["None", 1], ["Good", 1.03], ["Great", 1.05], ["Ultra", 1.07], ["Best", 1.1], ["Forever", 1.12]]',
        'name: "フレンドと一緒", tag: "推定値", note: "公式は小・中・大としか公開していません。フォーエバーは最短180日。",\n      opts: [["なし", 1], ["友達", 1.03], ["仲良し", 1.05], ["親友", 1.07], ["大親友", 1.1], ["フォーエバー", 1.12]]'),
    'name: "자시안 거수참", note: "6분에 별의모래 5,000 + 자시안 사탕 5. 필드 효과는 <b>한 번에 하나만</b> 켜져요.", opts: [["없음", 1], ["켬", 1.1]]': (
        'name: "Zacian Behemoth Blade", note: "6 minutes for 5,000 Stardust + 5 Zacian Candy. Only <b>one adventure effect at a time</b>.", opts: [["None", 1], ["On", 1.1]]',
        'name: "ザシアン きょじゅうざん", note: "6分でほしのすな5,000 + ザシアンのアメ5。アドベンチャーエフェクトは<b>一度に1つだけ</b>。", opts: [["なし", 1], ["オン", 1.1]]'),
    'name: "팀 파워", note: "<b>다음 스페셜 어택 한 방만.</b> 게이지를 채우고 왼쪽 아래 파란 원을 눌러야 걸려요.", opts: [["없음", 1], ["발동", 2]]': (
        'name: "Party Power", note: "<b>Only your next Charged Attack.</b> Fill the gauge and tap the blue circle at the bottom left.", opts: [["None", 1], ["Active", 2]]',
        'name: "チームパワー", note: "<b>次のスペシャルアタック1発だけ。</b>ゲージをためて左下の青い丸をタップするとかかります。", opts: [["なし", 1], ["発動", 2]]'),
    '<b>따로 보는 것</b><span>아래 둘은 위의 배율들과 같은 식으로 곱해지는지 확인된 적이 없어요. 그래서 큰 숫자에는 넣지 않고 따로 보여 드립니다.</span>': (
        '<b>Shown separately</b><span>Nobody has confirmed that the two below multiply the same way as the ones above. So they are left out of the big number and shown on their own.</span>',
        '<b>別に表示するもの</b><span>下の2つは、上の倍率と同じように掛け算されるか確認されたことがありません。そのため大きな数字には入れず、別に表示します。</span>'),
    '`${fx(sure)}<small>배</small>`': ('`${fx(sure)}`', '`${fx(sure)}<small>倍</small>`'),
    '`맨몸으로 <b>100</b> 들어가던 기술이<br><b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b> 들어가요`': (
        '`A move that did <b>100</b><br>now does <b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`',
        '`素で<b>100</b>入っていた技が<br><b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>入ります`'),
    # 곱셈 줄의 짧은 이름: 한국어는 이름 첫 낱말을 쓰는데, 영어·일본어는 낱말 첫머리가 이름이 안 돼서 따로 둔다
    'it.name.split(" ")[0]': (
        '({ stab: "Same type", weather: "Weather", shadow: "Shadow", mega: "Mega", friend: "Friend" }[it.id])',
        '({ stab: "タイプ一致", weather: "天候", shadow: "シャドウ", mega: "メガ", friend: "フレンド" }[it.id])'),
    '"아래에서 하나씩 켜 보세요"': ('"Turn things on below, one by one"', '"下から1つずつオンにしてみてください"'),
    '`${names.join("·")}까지 같은 식으로 곱해진다면 <b>약 ${fx(all)}</b>. ${S.party ? "팀 파워는 그 한 방에만요." : "확인된 적은 없는 계산이에요."}`': (
        '`If ${names.join(" and ")} multiplied the same way: <b>about ${fx(all)}</b>. ${S.party ? "Party Power only for that one hit." : "This calculation has never been confirmed."}`',
        '`${names.join("・")}まで同じように掛け算されるなら<b>約${fx(all)}</b>。${S.party ? "チームパワーはその1発だけです。" : "確認されたことのない計算です。"}`'),
    # 2026-11-27 반응 다듬기(결과 링크)
    '>이 결과 링크 복사<': ('>Copy link to this result<', '>この結果のリンクをコピー<'),
    # 2026-11-28 활용성(자주 묻는 질문)
    '>자주 묻는 질문<': ('>FAQ<', '>よくある質問<'),
    '<summary>포켓몬고에서 약점을 찌르면 데미지가 몇 배인가요?</summary>': ('<summary>How much more damage does a super effective move do in Pokémon GO?</summary>', '<summary>ポケモンGOで弱点を突くとダメージは何倍ですか？</summary>'),
    '<div>포켓몬고의 약점은 2배가 아니라 1.6배, 이중약점은 4배가 아니라 2.56배예요. 0배도 없어서 가장 안 먹히는 경우가 0.244배입니다.</div>': ('<div>In Pokémon GO a weakness is 1.6×, not 2×, and a double weakness is 2.56×, not 4×. There is no 0× either: the least effective case is 0.244×.</div>', '<div>ポケモンGOの弱点は2倍ではなく1.6倍、二重弱点は4倍ではなく2.56倍です。0倍もなく、一番効かない場合で0.244倍です。</div>'),
    '<summary>레이드에서 데미지 배율은 어디까지 겹칠 수 있나요?</summary>': ('<summary>How far can damage multipliers stack in a raid?</summary>', '<summary>レイドでダメージ倍率はどこまで重ねられますか？</summary>'),
    '<div>약점만 찌르면 1.6배, 자속·날씨·친구·메가까지 겹치면 같은 기술이 5.3배로 들어갑니다. 스위치를 하나씩 켜 보면 무엇이 크고 무엇이 함정인지 확인할 수 있어요.</div>': ('<div>Hitting a weakness alone is 1.6×; stack same-type bonus, weather, a friend and a Mega and the same move lands at 5.3×. Turn the switches on one by one to see what is big and what is a trap.</div>', '<div>弱点を突くだけなら1.6倍、タイプ一致・天候・フレンド・メガまで重ねると同じ技が5.3倍で入ります。スイッチを1つずつオンにすると、何が大きくて何が落とし穴かを確認できます。</div>'),
    '<summary>날씨 부스트는 무조건 이득인가요?</summary>': ('<summary>Is Weather Boost always a plus?</summary>', '<summary>天候ブーストはいつでも得ですか？</summary>'),
    '<div>공짜지만 보스 기술에도 똑같이 붙어요. 보스 기술 타입이 부스트되는 날씨면 내가 더 빨리 쓰러집니다. GO배틀리그에는 없습니다.</div>': ("<div>It's free, but it boosts the boss's moves too. If the weather boosts the boss's move type, you faint faster. It does not exist in GO Battle League.</div>", '<div>タダですが、ボスの技にも同じく付きます。ボスの技のタイプがブーストされる天候だと、こちらが早く倒れます。GOバトルリーグにはありません。</div>'),
    '<summary>메가진화 보너스와 팀 파워는 누구에게 얼마나 붙나요?</summary>': ('<summary>Who gets the Mega Evolution bonus and Party Power, and how much?</summary>', '<summary>メガシンカのボーナスとチームパワーは誰にどれだけ付きますか？</summary>'),
    '<div>메가 +30%는 내가 아니라 같이 싸우는 다른 트레이너가 받아요. 메가와 타입이 달라도 +10%는 주고, 여러 명이 꺼내도 가장 높은 것 하나만 적용돼요. 팀 파워 2배는 다음 스페셜 어택 한 방에만 붙고, 노말어택으로 게이지를 채우고 왼쪽 아래 파란 원을 눌러야 걸려요.</div>': ("<div>The Mega +30% goes to the other Trainers fighting with you, not to you. A different type still gives +10%, and if several Trainers bring a Mega only the highest counts. Party Power's 2× applies only to your next Charged Attack: fill the gauge with Fast Attacks and tap the blue circle at the bottom left.</div>", '<div>メガの+30%は自分ではなく一緒に戦うほかのトレーナーが受けます。メガとタイプが違っても+10%は付き、何人が出しても一番高いもの1つだけが適用されます。チームパワーの2倍は次のスペシャルアタック1発だけで、ノーマルアタックでゲージをためて左下の青い丸をタップするとかかります。</div>'),
}
DESC = ('Pokémon GO raid damage multiplier stacker: type, same-type bonus, weather, Shadow, Mega and friendship — see what really multiplies and what is a trap.',
        'ポケモンGOのレイドダメージ倍率を積み上げる計算機。タイプ相性・タイプ一致・天候・シャドウ・メガ・フレンドで何倍になるかがわかります。',
        '寶可夢GO團體戰傷害倍率疊加計算機：屬性相剋、屬性一致、天氣優勢、暗影、超級進化、朋友，一次看懂哪些真的會相乘、哪些是陷阱。',
        'Calculadora de multiplicadores de daño para incursiones de Pokémon GO: tipo, mismo tipo, tiempo atmosférico, Pokémon oscuros, Mega y amistad. Mira qué se multiplica de verdad y qué es una trampa.',
        'Calculadora de multiplicadores de dano para Reides de Pokémon GO: tipo, mesmo tipo, clima, Pokémon Sombrosos, Mega e amizade. Veja o que realmente multiplica e o que é armadilha.',
        'Calculateur de multiplicateurs de dégâts pour les Raids de Pokémon GO : type, même type, météo, Pokémon Obscurs, Méga et amitié. Vois ce qui se multiplie vraiment et ce qui est un piège.',
        'Rechner für Schadensmultiplikatoren in Pokémon-GO-Raids: Typ, Typen-Bonus, Wetter, Crypto-Pokémon, Mega und Freundschaft. Sieh, was sich wirklich multipliziert und was eine Falle ist.')

def extra(src, li):
    # 날씨표: 날씨 이름과 타입 이름
    def row(m):
        w = WEATHER[m[2]][li] if li < 2 else game(li)[WKEY[m[2]]]
        ts = ('・' if li == 1 else ' · ').join(TYPES[t.strip()][li] for t in m[3].split('·'))
        return f'<tr><td>{m[1]} {w}</td><td>{ts}</td></tr>'
    return re.sub(r'<tr><td>(\S+) ([가-힣]+)</td><td>([가-힣 ·]+)</td></tr>', row, src)


def _more(rows):
    # (한국어 키, 중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어). 키가 …로 끝나면 TABLE에서 그 앞머리로 시작하는 문구 하나를 찾는다(긴 문구를 두 번 적지 않으려고)
    out = {}
    for r in rows:
        k = r[0]
        if k.endswith('…'):
            c = [t for t in TABLE if t.startswith(k[:-1])]
            assert len(c) == 1, (k, len(c))
            k = c[0]
        assert k in TABLE and k not in out and len(r) == 6, k
        out[k] = tuple(r[1:])
    return out

# 새 언어 5개 — 게임 용어는 게임 문구(i18n_*.json) 표기: 팀 파워 party_play_popup_tutorial_3 · 스페셜 어택 pokedex_info_battle_charge_header · 노말어택 pokedex_info_battle_fast_header
# · GO배틀리그 battle_hub_category_league · 메가진화 mega_evolution · 그림자 filter_label_shadow · 친구 단계 friendship_level_1~4 · 날씨 부스트 quest_catch_weather_boost_plural
# · 보스 raid_time_out_try_again · 필드 효과 filter_label_field_effect · 거수참 move_name_0469 · 별의모래 pokemon_info_stardust_label · 사탕 candy_label
# 확인 필요: 포에버 프렌드(게임 문구에 없어 Forever 그대로), 자속·약점 단계 이름(게임 용어가 아니라 풀어 씀). 배율 숫자는 화면 계산값과 같게 소수점(1.6)으로 둠
MORE = _more([
    ('<title>이로치수집가 데미지 배율 쌓기</title>', '<title>傷害倍率疊加 · 異色收藏家</title>', '<title>Multiplicadores de daño · Shiny Collector Tools</title>', '<title>Multiplicadores de dano · Shiny Collector Tools</title>', '<title>Multiplicateurs de dégâts · Shiny Collector Tools</title>', '<title>Schadensmultiplikatoren · Shiny Collector Tools</title>'),
    ('포켓몬고 <b>이로치 수집가</b> 도구함', '寶可夢GO <b>異色收藏家</b> 工具箱', '<b>Shiny Collector</b> · Herramientas', '<b>Shiny Collector</b> · Ferramentas', '<b>Shiny Collector</b> · Outils', 'Pokémon GO <b>Shiny Collector</b> Tools'),
    ('포켓몬고 <b>이로치 수집가</b>', '寶可夢GO <b>異色收藏家</b>', 'Pokémon GO <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b>'),
    ('<span class="here">레이드 데미지</span>', '<span class="here">團體戰傷害</span>', '<span class="here">Daño en incursiones</span>', '<span class="here">Dano em Reides</span>', '<span class="here">Dégâts en Raid</span>', '<span class="here">Raid-Schaden</span>'),
    ('<h1>데미지 배율 쌓기</h1>', '<h1>傷害倍率疊加</h1>', '<h1>Multiplicadores de daño</h1>', '<h1>Multiplicadores de dano</h1>', '<h1>Multiplicateurs de dégâts</h1>', '<h1>Schadens&shy;multiplikatoren</h1>'),
    ('>배율 계산<', '>倍率計算<', '>Calculadora de multiplicadores<', '>Calculadora de multiplicadores<', '>Calcul des multiplicateurs<', '>Multiplikator-Rechner<'),
    ('aria-label="지금 배율"', 'aria-label="目前倍率"', 'aria-label="Multiplicador actual"', 'aria-label="Multiplicador atual"', 'aria-label="Multiplicateur actuel"', 'aria-label="Aktueller Multiplikator"'),
    ('<span>맨몸</span>', '<span>基本</span>', '<span>Base</span>', '<span>Base</span>', '<span>Base</span>', '<span>Basis</span>'),
    ('<span>지금</span>', '<span>目前</span>', '<span>Ahora</span>', '<span>Agora</span>', '<span>Ici</span>', '<span>Jetzt</span>'),
    ('aria-label="바로 넣어 보기"', 'aria-label="快速套用"', 'aria-label="Ejemplos rápidos"', 'aria-label="Exemplos rápidos"', 'aria-label="Exemples rapides"', 'aria-label="Schnellauswahl"'),
    ('>전부 끄기<', '>全部關閉<', '>Quitar todo<', '>Desligar tudo<', '>Tout désactiver<', '>Alles aus<'),
    ('>혼자 약점만 찌를 때<', '>單人只打弱點<', '>En solitario, solo debilidad<', '>Sozinho, só fraqueza<', '>En solo, faiblesse seule<', '>Solo, nur Schwäche<'),
    ('>영상의 5.3배 조합<', '>影片裡的5.3倍組合<', '>El combo ×5.3 del vídeo<', '>O combo ×5.3 do vídeo<', '>Le combo ×5.3 de la vidéo<', '>Die ×5.3-Kombi aus dem Video<'),
    ('>그림자까지 얹으면<', '>再加上暗影寶可夢<', '>Con un Pokémon oscuro<', '>Com um Pokémon Sombroso<', '>Avec un Pokémon Obscur<', '>Dazu ein Crypto-Pokémon<'),
    ('aria-label="더 보기"', 'aria-label="更多"', 'aria-label="Más"', 'aria-label="Mais"', 'aria-label="Plus"', 'aria-label="Mehr"'),
    ('<b>데미지 올리는 6가지, 영상으로</b>…',
     '<b>提高傷害的6種方法（影片・韓文）</b><span>第1名只有一擊，第2名是別人拿到</span>',
     '<b>6 formas de subir el daño (vídeo en coreano)</b><span>La n.º 1 dura un solo golpe; la n.º 2 se la lleva otro</span>',
     '<b>6 formas de aumentar o dano (vídeo em coreano)</b><span>A n.º 1 vale só um golpe; a n.º 2 vai para outra pessoa</span>',
     '<b>6 façons d’augmenter les dégâts (vidéo en coréen)</b><span>La n° 1 ne dure qu’un coup, la n° 2 profite à quelqu’un d’autre</span>',
     '<b>6 Wege zu mehr Schaden (Video, Koreanisch)</b><span>Platz 1 gilt nur für einen Treffer, Platz 2 bekommt jemand anderes</span>'),
    ('<b>한 장으로 보는 정리</b>…',
     '<b>一張圖看懂（部落格・韓文）</b><span>在部落格存下來看</span>',
     '<b>Resumen en una página (blog en coreano)</b><span>Guárdalo desde el blog</span>',
     '<b>Resumo em uma página (blog em coreano)</b><span>Salve pelo blog</span>',
     '<b>Résumé en une page (blog en coréen)</b><span>À enregistrer depuis le blog</span>',
     '<b>Übersicht auf einer Seite (Blog, Koreanisch)</b><span>Im Blog speichern und nachschlagen</span>'),
    ('<summary>날씨별 부스트 타입 7종</summary>', '<summary>7種天氣的優勢屬性</summary>', '<summary>Tipos potenciados en los 7 tiempos atmosféricos</summary>', '<summary>Tipos potenciados nos 7 climas</summary>', '<summary>Types renforcés selon les 7 météos</summary>', '<summary>Gestärkte Typen bei den 7 Wetterlagen</summary>'),
    ('<th>날씨</th><th>위력 +20% 받는 기술 타입</th>', '<th>天氣</th><th>威力+20%的招式屬性</th>', '<th>Tiempo</th><th>Tipos de ataque con +20 % de potencia</th>', '<th>Clima</th><th>Tipos de ataque com +20% de poder</th>', '<th>Météo</th><th>Types d’attaque à +20 % de puissance</th>', '<th>Wetter</th><th>Attacken-Typen mit +20 % Stärke</th>'),
    ('약간구름과 흐림이 가장 많이 헷갈려요.…', '多雲和陰天最容易搞混。', 'Parcialmente nublado y Cielo cubierto son los que más se confunden.', 'Parcialmente nublado e Nublado são os que mais se confundem.', 'Quelques nuages et Couvert sont les deux qu’on confond le plus.', 'Teilweise bewölkt und Bedeckt werden am häufigsten verwechselt.'),
    ('>알고 쌓아야 하는 것들<', '>疊加前要知道的事<', '>Lo que hay que saber antes de acumular<', '>O que saber antes de acumular<', '>À savoir avant de cumuler<', '>Was du vor dem Stapeln wissen solltest<'),
    ('크기만 보면 안 되는 이유가 하나씩 붙어 있어요.', '每一項都有不能只看數字大小的理由。', 'Cada uno tiene su letra pequeña, más allá del tamaño.', 'Cada um tem uma pegadinha além do tamanho.', 'Chacun a son revers, au-delà de sa taille.', 'Jeder hat einen Haken, der über die bloße Größe hinausgeht.'),
    ('<small>팀 파워</small>', '<small>小隊之力</small>', '<small>Mejora de equipo</small>', '<small>Poder de Grupo</small>', '<small>Puissance d’équipe</small>', '<small>Team-Power</small>'),
    ('가장 크지만 <b>다음 스페셜 어택 한 방</b>에만 붙어요.…',
     '倍率最大，但只加在<b>下一次特殊招式的一擊</b>上，而且不會自動發動。要用一般招式集滿量表，再點左下角的藍色圓圈。',
     'Es el mayor, pero solo se aplica a <b>tu siguiente ataque cargado</b>. No se activa solo: llena el indicador con ataques rápidos y toca el círculo azul de abajo a la izquierda.',
     'É o maior, mas vale só para <b>o seu próximo Ataque Carregado</b>. Não ativa sozinho: encha o medidor com Ataques Ágeis e toque no círculo azul embaixo, à esquerda.',
     'C’est le plus gros, mais il ne s’applique qu’à <b>ta prochaine Attaque Chargée</b>. Il ne se déclenche pas tout seul : remplis la jauge avec des Attaques Immédiates, puis touche le cercle bleu en bas à gauche.',
     'Der größte, aber er gilt nur für <b>deine nächste Lade-Attacke</b>. Er löst nicht von selbst aus: Fülle die Anzeige mit Sofort-Attacken und tippe dann unten links auf den blauen Kreis.'),
    ('<small>메가</small>', '<small>超級</small>', '<small>Mega</small>', '<small>Mega</small>', '<small>Méga</small>', '<small>Mega</small>'),
    ('상시 보너스 중엔 가장 큰데…',
     '常駐加成中最大，但拿到的<b>不是自己，而是一起戰鬥的其他訓練家</b>。就算招式和超級進化的屬性不同也有+10%。多人派出時只套用最高的一個。',
     'Es el mayor bonus permanente, pero se lo llevan <b>los otros Entrenadores que combaten contigo, no tú</b>. Aunque el tipo no coincida con el del Mega, da +10 %. Si varios sacan uno, solo cuenta el más alto.',
     'É o maior bônus permanente, mas quem recebe são <b>os outros Treinadores que batalham com você, não você</b>. Mesmo com tipo diferente do Mega, dá +10%. Se várias pessoas usarem um, só o mais alto vale.',
     'C’est le plus gros bonus permanent, mais il profite <b>aux autres Dresseurs qui combattent avec toi, pas à toi</b>. Même avec un type différent de celui du Méga, il donne +10 %. Si plusieurs en sortent un, seul le plus élevé compte.',
     'Der größte dauerhafte Bonus, aber er geht an <b>die anderen Trainer, die mit dir kämpfen, nicht an dich</b>. Auch bei anderem Typ als dem des Mega gibt es +10 %. Bringen mehrere eins mit, zählt nur der höchste.'),
    ('<small>날씨</small>', '<small>天氣</small>', '<small>Tiempo</small>', '<small>Clima</small>', '<small>Météo</small>', '<small>Wetter</small>'),
    ('공짜지만 <b>보스 기술에도 똑같이 붙어요.</b>…',
     '免費，但<b>頭目的招式也一樣有加成。</b>如果天氣讓頭目的招式屬性獲得優勢，自己會更快倒下。',
     'Es gratis, pero <b>también potencia los ataques del jefe.</b> Si el tiempo potencia el tipo de ataque del jefe, te debilitas antes.',
     'É de graça, mas <b>também fortalece os ataques do chefe.</b> Se o clima fortalecer o tipo do ataque do chefe, você desmaia mais rápido.',
     'C’est gratuit, mais <b>ça renforce aussi les attaques du Boss.</b> Si la météo renforce le type d’attaque du Boss, tu es mis K.O. plus vite.',
     'Gratis, aber <b>er verstärkt auch die Attacken des Bosses.</b> Verstärkt das Wetter den Attacken-Typ des Bosses, gehst du schneller K.O.'),
    ('<small>이중약점</small>', '<small>雙重弱點</small>', '<small>Doble debilidad</small>', '<small>Fraqueza dupla</small>', '<small>Double faiblesse</small>', '<small>Doppel&shy;schwäche</small>'),
    ('포켓몬고의 약점은 2배가 아니라 1.6배,…',
     '寶可夢GO的弱點不是2倍而是1.6倍，雙重弱點不是4倍而是2.56倍。也沒有0倍，效果最差的情況是0.244倍。',
     'En Pokémon GO una debilidad es ×1.6, no ×2, y una doble debilidad es ×2.56, no ×4. Tampoco existe el ×0: el caso menos eficaz es ×0.244.',
     'Em Pokémon GO a fraqueza é ×1.6, não ×2, e a fraqueza dupla é ×2.56, não ×4. Também não existe ×0: o caso menos eficaz é ×0.244.',
     'Dans Pokémon GO, une faiblesse vaut ×1.6 et non ×2, et une double faiblesse ×2.56 et non ×4. Il n’y a pas de ×0 non plus : le cas le moins efficace est ×0.244.',
     'In Pokémon GO ist eine Schwäche ×1.6 statt ×2 und eine Doppelschwäche ×2.56 statt ×4. Ein ×0 gibt es auch nicht: Der schwächste Fall ist ×0.244.'),
    ('같은 기술인데 <em>1.6배와 5.3배</em>', '同一招式，<em>1.6倍和5.3倍</em>', 'El mismo ataque, <em>×1.6 o ×5.3</em>', 'O mesmo ataque, <em>×1.6 ou ×5.3</em>', 'La même attaque, <em>×1.6 ou ×5.3</em>', 'Dieselbe Attacke, <em>×1.6 oder ×5.3</em>'),
    ('약점만 찌르면 1.6배, 자속·날씨·친구·메가까지 겹치면 같은 기술이 5.3배로 들어갑니다. 스위치를 하나씩 켜 보면서…',
     '只打弱點是1.6倍，再疊上屬性一致、天氣、朋友、超級進化，同一招式就變成5.3倍。把開關一個一個打開，看看哪些影響大、哪些是陷阱。倍率只放了影片中對照過出處的數值。',
     'Solo con la debilidad es ×1.6; si sumas mismo tipo, tiempo atmosférico, amistad y Mega, el mismo ataque entra a ×5.3. Activa los interruptores uno a uno para ver qué pesa de verdad y qué es una trampa. Solo se incluyen multiplicadores contrastados con fuentes para el vídeo.',
     'Só com a fraqueza é ×1.6; somando mesmo tipo, clima, amizade e Mega, o mesmo ataque entra a ×5.3. Ligue os botões um por um para ver o que pesa de verdade e o que é armadilha. Só entram multiplicadores conferidos com fontes para o vídeo.',
     'Avec la faiblesse seule, c’est ×1.6 ; en ajoutant même type, météo, amitié et Méga, la même attaque passe à ×5.3. Active les interrupteurs un par un pour voir ce qui pèse vraiment et ce qui est un piège. Seuls les multiplicateurs recoupés avec des sources pour la vidéo sont inclus.',
     'Nur mit Schwäche sind es ×1.6; kommen Typen-Bonus, Wetter, Freundschaft und Mega dazu, trifft dieselbe Attacke mit ×5.3. Schalte die Schalter einzeln ein und sieh, was viel bringt und was eine Falle ist. Enthalten sind nur Multiplikatoren, die für das Video mit Quellen abgeglichen wurden.'),
    ('<a href="../">도구함</a>', '<a href="/zh/">工具箱</a>', '<a href="/es/">Herramientas</a>', '<a href="/pt/">Ferramentas</a>', '<a href="/fr/">Outils</a>', '<a href="/de/">Tools</a>'),
    ('상성·자속·날씨·메가 배율: Pokétory…',
     '屬性相剋・屬性一致・天氣・超級進化倍率：Pokétory「團體戰條件別傷害倍率」、PoGoMate韓文版、Pokémon GO Wiki三處一致。暗影1.2：遊戲資料。朋友加成的%官方只公布小・中・大，因此是社群推估值。小隊之力2倍：官方韓文公告。巨獸斬：官方pokemongo.com。本工具為粉絲製作，與任天堂、Niantic無關。',
     'Multiplicadores de tipo, mismo tipo, tiempo atmosférico y Mega: coinciden tres fuentes (tabla de daño en incursiones de Pokétory, PoGoMate en coreano y Pokémon GO Wiki). Oscuro 1.2: datos del juego. El % del bonus de amistad es una estimación de la comunidad, porque oficialmente solo se indica pequeño/medio/grande. Mejora de equipo ×2: anuncio oficial en coreano. Tajo Supremo: pokemongo.com oficial. Herramienta hecha por fans, sin relación con Nintendo ni Niantic.',
     'Multiplicadores de tipo, mesmo tipo, clima e Mega: três fontes coincidem (tabela de dano em Reides do Pokétory, PoGoMate em coreano e Pokémon GO Wiki). Sombroso 1.2: dados do jogo. O % do bônus de amizade é uma estimativa da comunidade, pois oficialmente só se informa pequeno/médio/grande. Poder de Grupo ×2: anúncio oficial em coreano. Espada Colossal: pokemongo.com oficial. Ferramenta feita por fãs, sem relação com a Nintendo ou a Niantic.',
     'Multiplicateurs de type, même type, météo et Méga : trois sources concordent (tableau des dégâts en Raid de Pokétory, PoGoMate en coréen et Pokémon GO Wiki). Obscur 1.2 : données du jeu. Le % du bonus d’amitié est une estimation de la communauté, car l’officiel n’indique que petit/moyen/grand. Puissance d’équipe ×2 : annonce officielle en coréen. Gladius Maximus : pokemongo.com officiel. Outil de fans, sans lien avec Nintendo ni Niantic.',
     'Multiplikatoren für Typ, Typen-Bonus, Wetter und Mega: drei Quellen stimmen überein (Raid-Schadenstabelle von Pokétory, PoGoMate auf Koreanisch, Pokémon GO Wiki). Crypto 1.2: Spieldaten. Der Freundschaftsbonus in % ist eine Schätzung der Community, da offiziell nur klein/mittel/groß genannt wird. Team-Power ×2: offizielle koreanische Ankündigung. Gigantenhieb: offizielle pokemongo.com. Ein Fan-Tool ohne Verbindung zu Nintendo oder Niantic.'),
    # 스크립트 안 문구
    ('name: "타입 상성", note:…',
     'name: "屬性相剋", note: "寶可夢GO沒有0倍。效果最差的情況是0.244倍。"',
     'name: "Eficacia de tipo", note: "En Pokémon GO no existe el ×0. El caso menos eficaz es ×0.244."',
     'name: "Eficácia de tipo", note: "Em Pokémon GO não existe ×0. O caso menos eficaz é ×0.244."',
     'name: "Efficacité de type", note: "Dans Pokémon GO, il n’y a pas de ×0. Le cas le moins efficace est ×0.244."',
     'name: "Typ-Effektivität", note: "In Pokémon GO gibt es kein ×0. Der schwächste Fall ist ×0.244."'),
    ('[["이중약점", 2.56], ["약점", 1.6],…',
     '[["雙重弱點", 2.56], ["弱點", 1.6], ["普通", 1], ["抵抗", 0.625], ["雙重抵抗", 0.390625], ["效果最差", 0.244140625]]',
     '[["Doble debilidad", 2.56], ["Debilidad", 1.6], ["Neutro", 1], ["Resistido", 0.625], ["Doble resistencia", 0.390625], ["Mínimo", 0.244140625]]',
     '[["Fraqueza dupla", 2.56], ["Fraqueza", 1.6], ["Neutro", 1], ["Resistido", 0.625], ["Resistência dupla", 0.390625], ["Mínimo", 0.244140625]]',
     '[["Double faiblesse", 2.56], ["Faiblesse", 1.6], ["Neutre", 1], ["Résisté", 0.625], ["Double résistance", 0.390625], ["Minimum", 0.244140625]]',
     '[["Doppelschwäche", 2.56], ["Schwäche", 1.6], ["Neutral", 1], ["Resistenz", 0.625], ["Doppelresistenz", 0.390625], ["Minimum", 0.244140625]]'),
    ('name: "자속", note:…',
     'name: "屬性一致加成", note: "招式屬性和自己寶可夢的屬性相同時。", opts: [["無", 1], ["屬性一致", 1.2]]',
     'name: "Bonus por mismo tipo", note: "Cuando el tipo del ataque coincide con el de tu Pokémon.", opts: [["No", 1], ["Mismo tipo", 1.2]]',
     'name: "Bônus de mesmo tipo", note: "Quando o tipo do ataque é igual ao do seu Pokémon.", opts: [["Não", 1], ["Mesmo tipo", 1.2]]',
     'name: "Bonus de même type", note: "Quand le type de l’attaque correspond à celui de ton Pokémon.", opts: [["Non", 1], ["Même type", 1.2]]',
     'name: "Typen-Bonus", note: "Wenn der Typ der Attacke zum Typ deines Pokémon passt.", opts: [["Ohne", 1], ["Gleicher Typ", 1.2]]'),
    ('name: "날씨 부스트", note:…',
     'name: "天氣優勢", note: "<b>頭目的招式也一樣有加成。</b>GO對戰聯盟沒有這項加成。", opts: [["無", 1], ["有優勢", 1.2]]',
     'name: "Potenciado por el tiempo", note: "<b>También potencia los ataques del jefe.</b> No existe en la Liga Combates GO.", opts: [["No", 1], ["Potenciado", 1.2]]',
     'name: "Fortalecimento de clima", note: "<b>Também fortalece os ataques do chefe.</b> Não existe na Liga de Batalha GO.", opts: [["Não", 1], ["Fortalecido", 1.2]]',
     'name: "Boost de météo", note: "<b>Il renforce aussi les attaques du Boss.</b> Absent de la Ligue Combat GO.", opts: [["Non", 1], ["Boosté", 1.2]]',
     'name: "Wetterverstärkung", note: "<b>Sie verstärkt auch die Attacken des Bosses.</b> In der GO-Kampfliga gibt es sie nicht.", opts: [["Ohne", 1], ["Verstärkt", 1.2]]'),
    ('name: "그림자 포켓몬", note:…',
     'name: "暗影寶可夢", note: "攻擊變成1.2倍，但<b>受到的傷害也是1.2倍</b>。", opts: [["一般", 1], ["暗影", 1.2]]',
     'name: "Pokémon oscuro", note: "Ataca con ×1.2, pero <b>también recibe ×1.2 de daño</b>.", opts: [["Normal", 1], ["Oscuro", 1.2]]',
     'name: "Pokémon Sombroso", note: "Ataca com ×1.2, mas <b>também recebe ×1.2 de dano</b>.", opts: [["Normal", 1], ["Sombroso", 1.2]]',
     'name: "Pokémon Obscur", note: "Son attaque est à ×1.2, mais <b>il subit aussi ×1.2 de dégâts</b>.", opts: [["Normal", 1], ["Obscur", 1.2]]',
     'name: "Crypto-Pokémon", note: "Angriff ×1.2, aber <b>auch der erlittene Schaden ist ×1.2</b>.", opts: [["Normal", 1], ["Crypto", 1.2]]'),
    ('name: "메가진화 (같이 싸우는 사람 것)", note:…',
     'name: "超級進化（隊友的）", note: "<b>拿到的不是自己，而是其他訓練家。</b>多人派出時只算最高的一個。",\n      opts: [["無", 1], ["屬性不同", 1.1], ["屬性相同", 1.3]]',
     'name: "Megaevolución (de un compañero)", note: "<b>Se lo llevan los otros Entrenadores, no tú.</b> Si varios sacan uno, solo cuenta el más alto.",\n      opts: [["No", 1], ["Otro tipo", 1.1], ["Mismo tipo", 1.3]]',
     'name: "Megaevolução (de um colega)", note: "<b>Quem recebe são os outros Treinadores, não você.</b> Se vários usarem, só o mais alto vale.",\n      opts: [["Não", 1], ["Outro tipo", 1.1], ["Mesmo tipo", 1.3]]',
     'name: "Méga-Évolution (d’un allié)", note: "<b>Il profite aux autres Dresseurs, pas à toi.</b> Si plusieurs en sortent un, seul le plus élevé compte.",\n      opts: [["Non", 1], ["Autre type", 1.1], ["Même type", 1.3]]',
     'name: "Mega-Entwicklung (eines Mitspielers)", note: "<b>Den Bonus bekommen die anderen Trainer, nicht du.</b> Bringen mehrere eins mit, zählt nur der höchste.",\n      opts: [["Ohne", 1], ["Anderer Typ", 1.1], ["Gleicher Typ", 1.3]]'),
    ('name: "친구와 함께", tag:…',
     'name: "和朋友一起", tag: "推估值", note: "官方只公布小・中・大。Forever Friend最快要180天。",\n      opts: [["無", 1], ["好朋友", 1.03], ["給力好朋友", 1.05], ["麻吉好朋友", 1.07], ["正港好朋友", 1.1], ["Forever", 1.12]]',
     'name: "Con un amigo", tag: "estimación", note: "Oficialmente solo se indica pequeño/medio/grande. Forever Friend requiere al menos 180 días.",\n      opts: [["No", 1], ["Buena Amistad", 1.03], ["Gran Amistad", 1.05], ["Ultraamistad", 1.07], ["Amistad sin Igual", 1.1], ["Forever", 1.12]]',
     'name: "Com um amigo", tag: "estimativa", note: "Oficialmente só se informa pequeno/médio/grande. Forever Friend leva no mínimo 180 dias.",\n      opts: [["Não", 1], ["Bela amizade", 1.03], ["Grande amizade", 1.05], ["Ultra-amizade", 1.07], ["Amizade sem igual", 1.1], ["Forever", 1.12]]',
     'name: "Avec un ami", tag: "estimation", note: "L’officiel n’indique que petit/moyen/grand. Forever Friend demande au moins 180 jours.",\n      opts: [["Non", 1], ["Bon ami", 1.03], ["Grand ami", 1.05], ["Excellent ami", 1.07], ["Meilleur ami", 1.1], ["Forever", 1.12]]',
     'name: "Mit einem Freund", tag: "Schätzung", note: "Offiziell wird nur klein/mittel/groß genannt. Forever Friend dauert mindestens 180 Tage.",\n      opts: [["Ohne", 1], ["Guter Freund", 1.03], ["Superfreund", 1.05], ["Hyperfreund", 1.07], ["Bester Freund", 1.1], ["Forever", 1.12]]'),
    ('name: "자시안 거수참", note:…',
     'name: "蒼響 巨獸斬", note: "6分鐘要星星沙子5,000 + 蒼響的糖果5顆。冒險效果<b>一次只能開一個</b>。", opts: [["無", 1], ["開啟", 1.1]]',
     'name: "Tajo Supremo de Zacian", note: "6 minutos por 5000 Polvos Estelares + 5 Caramelos de Zacian. Solo <b>un Efecto aventura a la vez</b>.", opts: [["No", 1], ["Activo", 1.1]]',
     'name: "Espada Colossal de Zacian", note: "6 minutos por 5.000 de Poeira Estelar + 5 Doces de Zacian. Só <b>um Efeito de Aventura por vez</b>.", opts: [["Não", 1], ["Ativo", 1.1]]',
     'name: "Gladius Maximus de Zacian", note: "6 minutes pour 5 000 Poussières Étoiles + 5 Bonbons Zacian. <b>Un seul Effet Aventure à la fois</b>.", opts: [["Non", 1], ["Actif", 1.1]]',
     'name: "Zacians Gigantenhieb", note: "6 Minuten für 5.000 Sternenstaub + 5 Zacian-Bonbons. Nur <b>ein Abenteuer-Effekt gleichzeitig</b>.", opts: [["Ohne", 1], ["An", 1.1]]'),
    ('name: "팀 파워", note:…',
     'name: "小隊之力", note: "<b>只加在下一次特殊招式的一擊。</b>集滿量表後點左下角的藍色圓圈才會發動。", opts: [["無", 1], ["發動", 2]]',
     'name: "Mejora de equipo", note: "<b>Solo tu siguiente ataque cargado.</b> Llena el indicador y toca el círculo azul de abajo a la izquierda.", opts: [["No", 1], ["Activa", 2]]',
     'name: "Poder de Grupo", note: "<b>Só o seu próximo Ataque Carregado.</b> Encha o medidor e toque no círculo azul embaixo, à esquerda.", opts: [["Não", 1], ["Ativo", 2]]',
     'name: "Puissance d’équipe", note: "<b>Seulement ta prochaine Attaque Chargée.</b> Remplis la jauge et touche le cercle bleu en bas à gauche.", opts: [["Non", 1], ["Active", 2]]',
     'name: "Team-Power", note: "<b>Nur deine nächste Lade-Attacke.</b> Fülle die Anzeige und tippe unten links auf den blauen Kreis.", opts: [["Ohne", 1], ["Aktiv", 2]]'),
    ('<b>따로 보는 것</b>…',
     '<b>另外顯示的項目</b><span>下面兩項是否和上面的倍率用同樣方式相乘，還沒有人確認過。所以不算進大數字，另外顯示。</span>',
     '<b>Se muestran aparte</b><span>Nadie ha confirmado que los dos de abajo se multipliquen igual que los de arriba. Por eso no entran en el número grande y se muestran aparte.</span>',
     '<b>Mostrados à parte</b><span>Ninguém confirmou que os dois abaixo se multiplicam do mesmo jeito que os de cima. Por isso ficam fora do número grande e aparecem à parte.</span>',
     '<b>Affichés à part</b><span>Personne n’a confirmé que les deux ci-dessous se multiplient comme ceux du dessus. Ils ne sont donc pas comptés dans le grand nombre et sont affichés à part.</span>',
     '<b>Getrennt angezeigt</b><span>Niemand hat bestätigt, dass die beiden unten genauso multipliziert werden wie die oberen. Deshalb fließen sie nicht in die große Zahl ein und werden getrennt gezeigt.</span>'),
    ('`${fx(sure)}<small>배</small>`', '`${fx(sure)}<small>倍</small>`', '`${fx(sure)}`', '`${fx(sure)}`', '`${fx(sure)}`', '`${fx(sure)}`'),
    ('`맨몸으로 <b>100</b> 들어가던 기술이…',
     '`原本打<b>100</b>的招式<br>現在打<b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`',
     '`Un ataque que hacía <b>100</b><br>ahora hace <b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`',
     '`Um ataque que causava <b>100</b><br>agora causa <b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`',
     '`Une attaque qui infligeait <b>100</b><br>inflige maintenant <b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`',
     '`Eine Attacke mit <b>100</b> Schaden<br>macht jetzt <b>${Math.round(sure * 100).toLocaleString("ko-KR")}</b>`'),
    ('it.name.split(" ")[0]',
     '({ stab: "屬性一致", weather: "天氣", shadow: "暗影", mega: "超級", friend: "朋友" }[it.id])',
     '({ stab: "Mismo tipo", weather: "Tiempo", shadow: "Oscuro", mega: "Mega", friend: "Amigo" }[it.id])',
     '({ stab: "Mesmo tipo", weather: "Clima", shadow: "Sombroso", mega: "Mega", friend: "Amigo" }[it.id])',
     '({ stab: "Même type", weather: "Météo", shadow: "Obscur", mega: "Méga", friend: "Ami" }[it.id])',
     '({ stab: "Typ-Bonus", weather: "Wetter", shadow: "Crypto", mega: "Mega", friend: "Freund" }[it.id])'),
    ('"아래에서 하나씩 켜 보세요"', '"從下面一個一個打開看看"', '"Activa los de abajo, uno a uno"', '"Ligue os de baixo, um por um"', '"Active ceux du dessous, un par un"', '"Schalte unten eins nach dem anderen ein"'),
    ('`${names.join("·")}까지 같은 식으로 곱해진다면…',
     '`如果連${names.join("、")}也用同樣方式相乘，<b>約${fx(all)}</b>。${S.party ? "小隊之力只算那一擊。" : "這是沒有人確認過的計算。"}`',
     '`Si ${names.join(" y ")} se multiplicaran igual: <b>aprox. ${fx(all)}</b>. ${S.party ? "Mejora de equipo, solo para ese golpe." : "Es un cálculo que nadie ha confirmado."}`',
     '`Se ${names.join(" e ")} multiplicassem do mesmo jeito: <b>cerca de ${fx(all)}</b>. ${S.party ? "Poder de Grupo, só naquele golpe." : "É um cálculo que ninguém confirmou."}`',
     '`Si ${names.join(" et ")} se multipliaient de la même façon : <b>environ ${fx(all)}</b>. ${S.party ? "Puissance d’équipe, pour ce seul coup." : "Ce calcul n’a jamais été confirmé."}`',
     '`Falls ${names.join(" und ")} genauso multipliziert würden: <b>etwa ${fx(all)}</b>. ${S.party ? "Team-Power nur für diesen einen Treffer." : "Diese Rechnung wurde nie bestätigt."}`'),
    ('>이 결과 링크 복사<', '>複製這個結果的連結<', '>Copiar enlace del resultado<', '>Copiar link do resultado<', '>Copier le lien du résultat<', '>Ergebnis-Link kopieren<'),
    ('>자주 묻는 질문<', '>常見問題<', '>Preguntas frecuentes<', '>Perguntas frequentes<', '>Questions fréquentes<', '>Häufige Fragen<'),
    ('<summary>포켓몬고에서 약점을 찌르면 데미지가 몇 배인가요?</summary>', '<summary>寶可夢GO打中弱點時傷害是幾倍？</summary>', '<summary>¿Cuánto daño extra hace un ataque supereficaz en Pokémon GO?</summary>', '<summary>Quanto dano a mais um ataque supereficaz causa em Pokémon GO?</summary>', '<summary>Quel est le multiplicateur d’une attaque super efficace dans Pokémon GO ?</summary>', '<summary>Wie viel mehr Schaden macht eine sehr effektive Attacke in Pokémon GO?</summary>'),
    ('<div>포켓몬고의 약점은 2배가 아니라 1.6배,…',
     '<div>寶可夢GO的弱點不是2倍而是1.6倍，雙重弱點不是4倍而是2.56倍。也沒有0倍，效果最差的情況是0.244倍。</div>',
     '<div>En Pokémon GO una debilidad es ×1.6, no ×2, y una doble debilidad es ×2.56, no ×4. Tampoco existe el ×0: el caso menos eficaz es ×0.244.</div>',
     '<div>Em Pokémon GO a fraqueza é ×1.6, não ×2, e a fraqueza dupla é ×2.56, não ×4. Também não existe ×0: o caso menos eficaz é ×0.244.</div>',
     '<div>Dans Pokémon GO, une faiblesse vaut ×1.6 et non ×2, et une double faiblesse ×2.56 et non ×4. Il n’y a pas de ×0 non plus : le cas le moins efficace est ×0.244.</div>',
     '<div>In Pokémon GO ist eine Schwäche ×1.6 statt ×2 und eine Doppelschwäche ×2.56 statt ×4. Ein ×0 gibt es auch nicht: Der schwächste Fall ist ×0.244.</div>'),
    ('<summary>레이드에서 데미지 배율은 어디까지 겹칠 수 있나요?</summary>', '<summary>團體戰的傷害倍率最多能疊到多少？</summary>', '<summary>¿Hasta dónde se pueden acumular los multiplicadores de daño en una incursión?</summary>', '<summary>Até onde os multiplicadores de dano podem se acumular em uma Reide?</summary>', '<summary>Jusqu’où peut-on cumuler les multiplicateurs de dégâts en Raid ?</summary>', '<summary>Wie weit lassen sich Schadensmultiplikatoren in einem Raid stapeln?</summary>'),
    ('<div>약점만 찌르면 1.6배,…',
     '<div>只打弱點是1.6倍，再疊上屬性一致、天氣、朋友、超級進化，同一招式就變成5.3倍。把開關一個一個打開，就能確認哪些影響大、哪些是陷阱。</div>',
     '<div>Solo con la debilidad es ×1.6; si sumas mismo tipo, tiempo atmosférico, amistad y Mega, el mismo ataque entra a ×5.3. Activa los interruptores uno a uno para comprobar qué pesa de verdad y qué es una trampa.</div>',
     '<div>Só com a fraqueza é ×1.6; somando mesmo tipo, clima, amizade e Mega, o mesmo ataque entra a ×5.3. Ligue os botões um por um para conferir o que pesa de verdade e o que é armadilha.</div>',
     '<div>Avec la faiblesse seule, c’est ×1.6 ; en ajoutant même type, météo, amitié et Méga, la même attaque passe à ×5.3. Active les interrupteurs un par un pour vérifier ce qui pèse vraiment et ce qui est un piège.</div>',
     '<div>Nur mit Schwäche sind es ×1.6; kommen Typen-Bonus, Wetter, Freundschaft und Mega dazu, trifft dieselbe Attacke mit ×5.3. Schalte die Schalter einzeln ein, um zu prüfen, was viel bringt und was eine Falle ist.</div>'),
    ('<summary>날씨 부스트는 무조건 이득인가요?</summary>', '<summary>天氣優勢一定有利嗎？</summary>', '<summary>¿Que el tiempo potencie un tipo siempre es una ventaja?</summary>', '<summary>O fortalecimento de clima é sempre vantagem?</summary>', '<summary>Le boost de météo est-il toujours un avantage ?</summary>', '<summary>Ist Wetterverstärkung immer ein Vorteil?</summary>'),
    ('<div>공짜지만 보스 기술에도 똑같이 붙어요.…',
     '<div>免費，但頭目的招式也一樣有加成。如果天氣讓頭目的招式屬性獲得優勢，自己會更快倒下。GO對戰聯盟沒有這項加成。</div>',
     '<div>Es gratis, pero también potencia los ataques del jefe. Si el tiempo potencia el tipo de ataque del jefe, te debilitas antes. No existe en la Liga Combates GO.</div>',
     '<div>É de graça, mas também fortalece os ataques do chefe. Se o clima fortalecer o tipo do ataque do chefe, você desmaia mais rápido. Não existe na Liga de Batalha GO.</div>',
     '<div>C’est gratuit, mais ça renforce aussi les attaques du Boss. Si la météo renforce le type d’attaque du Boss, tu es mis K.O. plus vite. Il n’existe pas dans la Ligue Combat GO.</div>',
     '<div>Sie ist gratis, verstärkt aber auch die Attacken des Bosses. Verstärkt das Wetter den Attacken-Typ des Bosses, gehst du schneller K.O. In der GO-Kampfliga gibt es sie nicht.</div>'),
    ('<summary>메가진화 보너스와 팀 파워는 누구에게 얼마나 붙나요?</summary>', '<summary>超級進化加成和小隊之力是誰拿到、加多少？</summary>', '<summary>¿Quién recibe el bonus de Megaevolución y la Mejora de equipo, y cuánto?</summary>', '<summary>Quem recebe o bônus de Megaevolução e o Poder de Grupo, e quanto?</summary>', '<summary>Qui profite du bonus de Méga-Évolution et de la Puissance d’équipe, et de combien ?</summary>', '<summary>Wer bekommt den Mega-Entwicklungs-Bonus und die Team-Power, und wie viel?</summary>'),
    ('<div>메가 +30%는 내가 아니라…',
     '<div>超級的+30%不是自己拿到，而是一起戰鬥的其他訓練家。就算屬性和超級進化不同也有+10%，多人派出時只套用最高的一個。小隊之力的2倍只加在下一次特殊招式的一擊，要用一般招式集滿量表，再點左下角的藍色圓圈才會發動。</div>',
     '<div>El +30 % del Mega se lo llevan los otros Entrenadores que combaten contigo, no tú. Con un tipo distinto sigue dando +10 %, y si varios sacan un Mega solo cuenta el más alto. El ×2 de la Mejora de equipo solo se aplica a tu siguiente ataque cargado: llena el indicador con ataques rápidos y toca el círculo azul de abajo a la izquierda.</div>',
     '<div>O +30% do Mega vai para os outros Treinadores que batalham com você, não para você. Com tipo diferente ainda dá +10%, e se vários usarem um Mega só o mais alto vale. O ×2 do Poder de Grupo vale só para o seu próximo Ataque Carregado: encha o medidor com Ataques Ágeis e toque no círculo azul embaixo, à esquerda.</div>',
     '<div>Le +30 % du Méga profite aux autres Dresseurs qui combattent avec toi, pas à toi. Avec un type différent, il donne quand même +10 %, et si plusieurs sortent un Méga, seul le plus élevé compte. Le ×2 de la Puissance d’équipe ne s’applique qu’à ta prochaine Attaque Chargée : remplis la jauge avec des Attaques Immédiates et touche le cercle bleu en bas à gauche.</div>',
     '<div>Die +30 % des Mega gehen an die anderen Trainer, die mit dir kämpfen, nicht an dich. Bei anderem Typ gibt es trotzdem +10 %, und bringen mehrere ein Mega mit, zählt nur der höchste. Das ×2 der Team-Power gilt nur für deine nächste Lade-Attacke: Fülle die Anzeige mit Sofort-Attacken und tippe unten links auf den blauen Kreis.</div>'),
])
