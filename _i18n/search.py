# 검색어 검사기 /search/ 번역표 — _언어판.py가 읽는다. TABLE 값은 (영어, 일본어), MORE 값은 (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)
# 언어 순서 li: 0 영어 1 일본어 2 중국어 번체 3 스페인어 4 포르투갈어(브라질) 5 프랑스어 6 독일어 (_i18n/_이름.py CODES와 같다)
# 검색 키워드는 언어마다 다르다: 게임 문구 filter_key_* (공용/명칭/i18n_*.json)에서 가져온다
# 한국어판의 "확인됨"은 한국어 폰 실측이라 번역판엔 옮기지 않는다 → 화면에 "게임 문구 기준, 폰 미확인" 노란 상자
# 게임 문구에 검색 키워드로 없는 것(진화 가능·즐겨찾기·파트너·@날씨)은 번역판에서 뺐다 — 추측 금지
# cp·hp는 게임 문구에 검색 키워드가 없어 모든 언어에서 영어 그대로 둔다(화면 이름만 그 언어 게임 표기 PC·WP·PS·PV·KP)
# 스크립트는 한국어판 로직을 옮긴 SCRIPT(문구는 T, 키워드는 K)로 통째로 바꾼다. 한국어판 로직을 고치면 여기도 고칠 것
# 보관함 미리보기는 언어와 무관한 두 번째 <script>(analyze 결과만 읽음)라 그대로 남고, extra()가 키워드(PK)·예시 칸 이름만 바꾼다
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _i18n._이름 import by_key, names, pokemon, CODES

def kw(key):  # filter_key_* → 7개 언어 (영어, 일본어, 중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)
    v = by_key('filter_key_' + key)[1:]
    assert all(v), key
    return v

# 키워드 7칸. 게임 검색창이 대소문자를 안 가리므로 로마자 언어(영·서·포·프·독)는 소문자로. 일본어·중국어는 게임 문구 그대로
LOWER = (0, 3, 4, 5, 6)
W = {
    'shiny': kw('shiny'), 'legend': kw('legendary'), 'myth': kw('mythical'), 'ub': kw('ultra_beasts'),
    'lucky': kw('lucky'), 'shadow': kw('shadow'), 'costume': kw('costume'), 'bg': kw('any_background'),
    'legacy': tuple('@' + x for x in kw('special_move')), 'evolvenew': kw('evolve_to_new'), 'item': kw('evolve_with_item'),
    'quest': kw('evolve_with_quest'), 'tradeevo': kw('can_evolve_with_trading'), 'mega': kw('evolve_mega'),
    'dmax': kw('bread'), 'gmax': kw('dough'), 'defender': kw('defender'), 'traded': kw('traded'),
    'hatched': kw('hatched'), 'purified': kw('purified'), 'raid': kw('raid'), 'research': kw('research'),
    'rocket': kw('rocket'), 'candyxl': kw('candyxl'), 'eggsonly': kw('baby'), 'locbg': kw('location_card'),
    'distance': kw('distance'), 'age': kw('age'), 'year': kw('year'), 'attack': kw('attack'), 'defense': kw('defense'),
}
W = {k: tuple(x.lower() if i in LOWER else x for i, x in enumerate(v)) for k, v in W.items()}
TYPE_ORDER = ['노말', '불꽃', '물', '풀', '전기', '얼음', '격투', '독', '땅', '비행', '에스퍼', '벌레', '바위', '고스트', '드래곤', '악', '강철', '페어리']
TYPE_NAMES = names('pokemon_type_')

# 언어별 화면 문구(키워드 뜻 D · 레시피 rc · 조립 칩). 순서는 CODES와 같다. 레시피 한 단계 = (제목, 설명, 즐겨찾기 이름 추천)
DKEYS = ['shiny', 'legend', 'myth', 'ub', 'lucky', 'shadow', 'costume', 'bg', 'legacy', 'evolvenew', 'item', 'quest', 'tradeevo', 'mega',
         'dmax', 'gmax', 'defender', 'traded', 'hatched', 'purified', 'raid', 'research', 'rocket', 'candyxl', 'eggsonly', 'locbg']
KX = [
    {  # 0 영어
        'D': ['shiny', 'legendary', 'mythical', 'Ultra Beast', 'lucky', 'shadow', 'costume (event)', 'has a background',
              'knows a legacy move', 'evolving adds a new Pokédex entry', 'evolves with an item', 'evolves with a condition',
              'evolves for fewer or no Candy if traded', 'can Mega Evolve now', 'can Dynamax', 'can Gigantamax',
              'defending a Gym', 'received in a trade', 'hatched from an Egg', 'purified', 'caught in a raid', 'caught from research',
              'obtained from Team GO Rocket', 'powered up with XL Candy', 'only hatches from Eggs', 'has a location background'],
        'xxl': 'XXL', 'xxs': 'XXS',
        'rc': [('After Community Day', [
                   ('Evolve first', 'Ones that would add a new Pokédex entry if evolved. Do this before cleaning up.', 'NewDex'),
                   ('Check exclusive moves', 'Ones with a legacy move — keep them for trades even with low IVs.', 'Legacy'),
                   ('Clean up today\'s catches', 'Today\'s 0–2 star catches, without shiny, lucky, costume or background ones.', 'TodayClean')]),
               ('Storage full', [
                   ('Evolve first', 'Fill the Pokédex before transferring.', 'NewDex'),
                   ('Transfer candidates', 'Only 0–2 stars, with the valuable ones taken out. Still give it a quick look before transferring.', 'Transfer'),
                   ('Check what to keep', 'Everything you should keep, at a glance.', 'Keep')]),
               ('Before trading', [
                   ('Guaranteed lucky', 'Pokémon caught in 2020 or earlier become guaranteed lucky when traded (45 per person). IVs at least 12, half the Stardust to power up.', 'LuckyTrade'),
                   ('3 Candy from a trade', 'Caught more than 100 km apart. Remote-raid legendaries are taken out.', 'Candy3'),
                   ('Evolve without Candy', 'Evolve for fewer or no Candy if traded.', 'TradeEvo'),
                   ('Legacy moves', 'Moves stay the same in a trade; only the IVs are rerolled. Saves an Elite TM.', 'Legacy')]),
               ('GO Battle League season', [
                   ('Strict', 'Lowest Attack range, Defense and HP at 15.', 'PvPStrict'),
                   ('Wider', 'Defense and HP from 11 to 15.', 'PvPWide')]),
               ('Before a raid', [
                   ('Both moves the same type', 'Attackers whose Fast and Charged moves are both that type.', 'Attackers')])],
        'excl': ['Shiny', 'Legendary', 'Mythical', 'Ultra Beast', 'Lucky', 'Shadow', 'Costume', 'Background', 'Legacy move', 'Tagged', 'Dynamax'],
        'cond': ['New Pokédex entry if evolved', 'Evolves with an item', 'Evolves with a condition', 'Trade evolution', 'Can Mega Evolve'],
        'stars': ['0 stars', '1 star', '2 stars', '3 stars', '4 stars (100)'],
        'year': ['Any', '2020 or earlier (guaranteed lucky when traded)', '2016 (the first year)'],
        'dist': ['Any', '100 km or more (3 Candy from a trade)', '1,000 km or more'],
        'samples': ['Exclamation trap', 'No dash', 'Missing star', 'Transfer candidates in one line'],
        'stat': ['Attack', 'Defense', 'HP'],
    },
    {  # 1 일본어
        'D': ['色違い', '伝説のポケモン', 'まぼろし', 'ウルトラビースト', 'キラ', 'シャドウ', 'とくべつ（イベント）', '背景あり',
              'レガシー技を覚えている', '進化すると図鑑に新しく登録される', 'どうぐで進化する', '条件で進化する',
              '交換すると進化のアメが減る・いらない', '今メガシンカできる', 'ダイマックスできる', 'キョダイマックスできる',
              'ジムを守っている', '交換でもらった', 'タマゴからかえった', 'ライト（リトレーンした）', 'レイドで捕まえた', 'リサーチで捕まえた',
              'GOロケット団から手に入れた', 'アメXLで強化した', 'タマゴからだけ出る', 'ロケーション背景あり'],
        'xxl': 'XXL（とても大きい）', 'xxs': 'XXS（とても小さい）',
        'rc': [('コミュニティ・デイのあと', [
                   ('まず進化', '進化させると図鑑に新しく登録されるポケモン。整理する前に先に。', '新図鑑'),
                   ('限定技の確認', 'レガシー技を覚えているもの — 個体値が低くても送らず交換用に。', 'レガシー'),
                   ('今日捕まえた分の整理', '今日捕まえた星0〜2のうち、色違い・キラ・とくべつ・背景つきを除いたもの。', '今日整理')]),
               ('ボックスがいっぱい', [
                   ('まず進化', '送る前に図鑑を埋められるものから進化。', '新図鑑'),
                   ('送る候補', '星0〜2だけが出て、大事なものはすべて除いたリスト。それでも送る前に一度見直してください。', '送る候補'),
                   ('残すものの確認', '送る前に残すべきものだけをひと目で。', '残す')]),
               ('交換に行く前', [
                   ('キラ確定', '2020年までに捕まえたポケモンは交換するとキラ確定（1人45回）。個体値は最低12、強化のほしのすなは半分。', 'キラ確定'),
                   ('交換でアメ3個', '100km以上離れて捕まえたもの。リモートレイドの伝説は除いておきます。', 'アメ3個'),
                   ('アメなしで進化', '交換すると進化のアメが減る・いらないもの。', '交換進化'),
                   ('レガシー技', '交換しても技はそのまま、個体値だけ引き直し。すごいわざマシン1個分の節約。', 'レガシー')]),
               ('GOバトルリーグのシーズン', [
                   ('厳しめ', 'こうげきはいちばん低い区間、ぼうぎょ・HPは15。', 'リーグ厳しめ'),
                   ('広め', 'ぼうぎょ・HPを11〜15まで。', 'リーグ広め')]),
               ('レイドに行く前', [
                   ('技が2つとも同じタイプ', 'ノーマル技とスペシャル技がどちらもそのタイプのアタッカー。', 'アタッカー')])],
        'excl': ['色違い', '伝説', 'まぼろし', 'ウルトラビースト', 'キラ', 'シャドウ', 'とくべつ', '背景', 'レガシー技', 'タグつき', 'ダイマックス'],
        'cond': ['進化で図鑑に新登録', 'どうぐで進化', '条件で進化', '交換進化', 'メガシンカできる'],
        'stars': ['星0', '星1', '星2', '星3', '星4（100）'],
        'year': ['指定なし', '2020年まで（交換でキラ確定）', '2016年（最初の年）'],
        'dist': ['指定なし', '100km以上（交換でアメ3個）', '1,000km以上'],
        'samples': ['びっくりマークの罠', 'ダッシュなし', '星マークなし', '送る候補を1行で'],
        'stat': ['こうげき', 'ぼうぎょ', 'HP'],
    },
    {  # 2 중국어 번체(대만)
        'D': ['異色', '傳說', '幻', '究極異獸', '亮晶晶', '暗影', '特殊造型（活動）', '有背卡',
              '學會絕版招式', '進化後圖鑑會新增登錄', '用道具進化', '有進化條件',
              '交換後進化所需糖果減少或免糖果', '現在可以超級進化', '可以極巨化', '可以超極巨化',
              '正在防守道館', '交換得到的', '從蛋孵化的', '已淨化', '在團體戰捕捉的', '在調查中捕捉的',
              '從GO火箭隊得到的', '用糖果XL強化過', '只能從蛋孵化', '有紀念背卡'],
        'xxl': 'XXL（特大）', 'xxs': 'XXS（特小）',
        'rc': [('社群日結束後', [
                   ('先進化', '進化後圖鑑會新增登錄的寶可夢。整理之前先做。', '新圖鑑'),
                   ('確認限定招式', '學會絕版招式的寶可夢——個體值低也別傳送，留著交換用。', '絕版'),
                   ('整理今天捕捉的', '今天捕捉的0～2星，排除異色、亮晶晶、特殊造型和有背卡的。', '今日整理')]),
               ('寶可夢盒滿了', [
                   ('先進化', '傳送之前，先把能填圖鑑的進化。', '新圖鑑'),
                   ('傳送候選', '只顯示0～2星，珍貴的全部排除。傳送前還是再看一眼。', '傳送候選'),
                   ('確認要留的', '傳送前，一眼看完該留下的。', '保留')]),
               ('去交換之前', [
                   ('亮晶晶確定', '2020年（含）以前捕捉的寶可夢，交換後確定變成亮晶晶（每人45次）。個體值最低12，強化所需的星星沙子減半。', '亮晶晶確定'),
                   ('交換拿3顆糖果', '在相距100km以上的地方捕捉的。遠距團體戰的傳說先排除。', '糖果3顆'),
                   ('免糖果進化', '交換後進化所需糖果減少或免糖果的寶可夢。', '交換進化'),
                   ('絕版招式', '交換後招式不變，只有個體值重抽。等於省下1個厲害招式學習器。', '絕版')]),
               ('GO對戰聯盟賽季', [
                   ('嚴格', '攻擊取最低區間，防禦和HP為15。', '聯盟嚴格'),
                   ('放寬', '防禦和HP放寬到11～15。', '聯盟放寬')]),
               ('去團體戰之前', [
                   ('兩個招式同屬性', '一般招式和特殊招式都是該屬性的攻擊手。', '攻擊手')])],
        'excl': ['異色', '傳說', '幻', '究極異獸', '亮晶晶', '暗影', '特殊造型', '背卡', '絕版招式', '有標籤', '極巨化'],
        'cond': ['進化後圖鑑新增登錄', '用道具進化', '有進化條件', '交換進化', '可以超級進化'],
        'stars': ['0星', '1星', '2星', '3星', '4星（100）'],
        'year': ['不限', '2020年（含）以前（交換確定亮晶晶）', '2016年（第一年）'],
        'dist': ['不限', '100km以上（交換拿3顆糖果）', '1,000km以上'],
        'samples': ['驚嘆號陷阱', '沒有連字號', '少了星號', '一行列出傳送候選'],
        'stat': ['攻擊', '防禦', 'HP'],
    },
    {  # 3 스페인어
        'D': ['variocolor', 'legendario', 'singular', 'Ultraente', 'con suerte', 'oscuro', 'disfrazado (evento)', 'con fondo',
              'conoce un ataque legado', 'al evolucionar añade un registro nuevo a la Pokédex', 'evoluciona con un objeto', 'evoluciona con una condición',
              'evoluciona con menos caramelos o sin ellos si se intercambia', 'puede megaevolucionar ahora', 'puede usar Dinamax', 'puede usar Gigamax',
              'defiende un gimnasio', 'recibido en un intercambio', 'eclosionado de un huevo', 'purificado', 'capturado en una incursión', 'capturado en una investigación',
              'obtenido del Team GO Rocket', 'con más poder gracias a caramelos ++', 'solo sale de huevos', 'con fondo de lugar'],
        'xxl': 'XXL', 'xxs': 'XXS',
        'rc': [('Tras el Día de la Comunidad', [
                   ('Primero evoluciona', 'Los que añadirían un registro nuevo a la Pokédex al evolucionar. Hazlo antes de ordenar.', 'PokédexNueva'),
                   ('Revisa los ataques exclusivos', 'Los que tienen un ataque legado: guárdalos para intercambiar aunque tengan IV bajos.', 'Legado'),
                   ('Ordena las capturas de hoy', 'Capturas de hoy de 0 a 2 estrellas, sin variocolor, con suerte, disfrazados ni con fondo.', 'LimpiezaHoy')]),
               ('Almacenamiento lleno', [
                   ('Primero evoluciona', 'Completa la Pokédex antes de transferir.', 'PokédexNueva'),
                   ('Candidatos a transferir', 'Solo 0–2 estrellas, con los valiosos ya fuera. Aun así, échales un vistazo antes de transferir.', 'Transferir'),
                   ('Revisa qué conservar', 'Todo lo que deberías conservar, de un vistazo.', 'Conservar')]),
               ('Antes de intercambiar', [
                   ('Con suerte garantizado', 'Los Pokémon capturados en 2020 o antes pasan a ser Pokémon con suerte garantizados al intercambiarlos (45 por persona). IV mínimos de 12 y la mitad de Polvos Estelares para darles más poder.', 'SuerteSegura'),
                   ('3 caramelos por intercambio', 'Capturados a más de 100 km de distancia. Se quitan los legendarios de incursiones remotas.', '3Caramelos'),
                   ('Evolucionar sin caramelos', 'Evolucionan con menos caramelos o sin ellos si se intercambian.', 'EvoIntercambio'),
                   ('Ataques legado', 'En un intercambio los ataques se quedan igual; solo cambian los IV. Te ahorras una MT élite.', 'Legado')]),
               ('Temporada de la Liga Combates GO', [
                   ('Estricto', 'Ataque en el tramo más bajo, Defensa y PS en 15.', 'PvPEstricto'),
                   ('Más amplio', 'Defensa y PS de 11 a 15.', 'PvPAmplio')]),
               ('Antes de una incursión', [
                   ('Los dos ataques del mismo tipo', 'Atacantes cuyo ataque rápido y ataque cargado son ambos de ese tipo.', 'Atacantes')])],
        'excl': ['Variocolor', 'Legendario', 'Singular', 'Ultraente', 'Con suerte', 'Oscuro', 'Disfrazado', 'Fondo', 'Ataque legado', 'Con etiqueta', 'Dinamax'],
        'cond': ['Registro nuevo en la Pokédex al evolucionar', 'Evoluciona con un objeto', 'Evoluciona con una condición', 'Evolución por intercambio', 'Puede megaevolucionar'],
        'stars': ['0 estrellas', '1 estrella', '2 estrellas', '3 estrellas', '4 estrellas (100)'],
        'year': ['Cualquiera', '2020 o antes (con suerte garantizado al intercambiar)', '2016 (el primer año)'],
        'dist': ['Cualquiera', '100 km o más (3 caramelos por intercambio)', '1000 km o más'],
        'samples': ['Trampa de la exclamación', 'Sin guion', 'Falta el asterisco', 'Candidatos a transferir en una línea'],
        'stat': ['Ataque', 'Defensa', 'PS'],
    },
    {  # 4 포르투갈어(브라질)
        'D': ['brilhante', 'lendário', 'mítico', 'Ultracriatura', 'sortudo', 'sombroso', 'fantasiado (evento)', 'com fundo',
              'conhece um ataque de legado', 'ao evoluir, adiciona um registro novo à Pokédex', 'evolui com um item', 'evolui com uma condição',
              'evolui com menos doces ou sem doces se for trocado', 'pode megaevoluir agora', 'pode usar Dinamax', 'pode usar Gigamax',
              'defendendo um ginásio', 'recebido em uma troca', 'chocado de um ovo', 'purificado', 'capturado em uma reide', 'capturado em uma pesquisa',
              'obtido da Equipe GO Rocket', 'fortalecido com doce GG', 'só sai de ovos', 'com fundo de localidade'],
        'xxl': 'XXL', 'xxs': 'XXS',
        'rc': [('Depois do Dia Comunitário', [
                   ('Evolua primeiro', 'Os que adicionariam um registro novo à Pokédex ao evoluir. Faça isso antes de organizar.', 'PokédexNova'),
                   ('Confira os ataques exclusivos', 'Os que têm um ataque de legado: guarde para trocas mesmo com IVs baixos.', 'Legado'),
                   ('Organize as capturas de hoje', 'Capturas de hoje de 0 a 2 estrelas, sem brilhantes, sortudos, fantasiados ou com fundo.', 'LimpezaHoje')]),
               ('Estoque cheio', [
                   ('Evolua primeiro', 'Complete a Pokédex antes de transferir.', 'PokédexNova'),
                   ('Candidatos a transferir', 'Só 0–2 estrelas, com os valiosos já fora. Mesmo assim, dê uma olhada antes de transferir.', 'Transferir'),
                   ('Confira o que manter', 'Tudo o que você deve manter, de uma vez.', 'Manter')]),
               ('Antes de trocar', [
                   ('Sortudo garantido', 'Pokémon capturados em 2020 ou antes viram Pokémon sortudos garantidos ao serem trocados (45 por pessoa). IVs de no mínimo 12 e metade da Poeira Estelar para fortalecer.', 'SortudoCerto'),
                   ('3 doces por troca', 'Capturados a mais de 100 km de distância. Os lendários de reides a distância ficam de fora.', '3Doces'),
                   ('Evoluir sem doces', 'Evoluem com menos doces ou sem doces se forem trocados.', 'EvoTroca'),
                   ('Ataques de legado', 'Na troca os ataques continuam iguais; só os IVs são sorteados de novo. Economiza um MT elite.', 'Legado')]),
               ('Temporada da Liga de Batalha GO', [
                   ('Rigoroso', 'Ataque na faixa mais baixa, Defesa e PS em 15.', 'PvPRigoroso'),
                   ('Mais amplo', 'Defesa e PS de 11 a 15.', 'PvPAmplo')]),
               ('Antes de uma reide', [
                   ('Os dois ataques do mesmo tipo', 'Atacantes com ataque ágil e ataque carregado do mesmo tipo.', 'Atacantes')])],
        'excl': ['Brilhante', 'Lendário', 'Mítico', 'Ultracriatura', 'Sortudo', 'Sombroso', 'Fantasiado', 'Fundo', 'Ataque de legado', 'Com tag', 'Dinamax'],
        'cond': ['Registro novo na Pokédex ao evoluir', 'Evolui com um item', 'Evolui com uma condição', 'Evolução por troca', 'Pode megaevoluir'],
        'stars': ['0 estrelas', '1 estrela', '2 estrelas', '3 estrelas', '4 estrelas (100)'],
        'year': ['Qualquer', '2020 ou antes (sortudo garantido na troca)', '2016 (o primeiro ano)'],
        'dist': ['Qualquer', '100 km ou mais (3 doces por troca)', '1.000 km ou mais'],
        'samples': ['Armadilha da exclamação', 'Sem hífen', 'Faltou o asterisco', 'Candidatos a transferir em uma linha'],
        'stat': ['Ataque', 'Defesa', 'PS'],
    },
    {  # 5 프랑스어
        'D': ['chromatique', 'légendaire', 'fabuleux', 'Ultra-Chimère', 'chanceux', 'obscur', 'costumé (évènement)', 'avec un fond',
              'connaît une attaque legacy', 'son évolution ajoute une entrée au Pokédex', 'évolue avec un objet', 'évolue sous condition',
              'évolue avec moins de Bonbons, ou sans, s’il est échangé', 'peut méga-évoluer maintenant', 'peut utiliser Dynamax', 'peut utiliser Gigamax',
              'défend une Arène', 'reçu lors d’un échange', 'éclos d’un Œuf', 'purifié', 'capturé en Raid', 'capturé grâce à une étude',
              'obtenu auprès de la Team GO Rocket', 'rechargé avec des Bonbons L', 'ne sort que des Œufs', 'avec un fond de lieu'],
        'xxl': 'XXL', 'xxs': 'XXS',
        'rc': [('Après la Journée Communauté', [
                   ('D’abord, faire évoluer', 'Ceux dont l’évolution ajouterait une entrée au Pokédex. À faire avant de trier.', 'NouveauDex'),
                   ('Vérifier les attaques exclusives', 'Ceux qui ont une attaque legacy : gardez-les pour les échanges, même avec de faibles IV.', 'Legacy'),
                   ('Trier les captures du jour', 'Captures du jour de 0 à 2 étoiles, sans les chromatiques, chanceux, costumés ou avec un fond.', 'TriDuJour')]),
               ('Stockage plein', [
                   ('D’abord, faire évoluer', 'Complétez le Pokédex avant de transférer.', 'NouveauDex'),
                   ('Candidats au transfert', 'Seulement 0 à 2 étoiles, les Pokémon précieux étant retirés. Jetez quand même un œil avant de transférer.', 'Transfert'),
                   ('Vérifier ce qu’il faut garder', 'Tout ce qu’il faut garder, d’un coup d’œil.', 'Garder')]),
               ('Avant un échange', [
                   ('Chanceux garanti', 'Les Pokémon capturés en 2020 ou avant deviennent des Pokémon Chanceux garantis lors d’un échange (45 par personne). IV d’au moins 12, moitié moins de Poussières Étoiles pour les recharger.', 'ChanceuxGaranti'),
                   ('3 Bonbons par échange', 'Capturés à plus de 100 km de distance. Les légendaires de Raids à distance sont retirés.', '3Bonbons'),
                   ('Évoluer sans Bonbons', 'Évoluent avec moins de Bonbons, ou sans, s’ils sont échangés.', 'ÉvoÉchange'),
                   ('Attaques legacy', 'Lors d’un échange, les attaques restent les mêmes ; seuls les IV sont tirés à nouveau. Une CT d’élite économisée.', 'Legacy')]),
               ('Saison de la Ligue Combat GO', [
                   ('Strict', 'Attaque dans la tranche la plus basse, Défense et PV à 15.', 'PvPStrict'),
                   ('Plus large', 'Défense et PV de 11 à 15.', 'PvPLarge')]),
               ('Avant un Raid', [
                   ('Deux attaques du même type', 'Attaquants dont l’Attaque Immédiate et l’Attaque Chargée sont toutes deux de ce type.', 'Attaquants')])],
        'excl': ['Chromatique', 'Légendaire', 'Fabuleux', 'Ultra-Chimère', 'Chanceux', 'Obscur', 'Costumé', 'Fond', 'Attaque legacy', 'Avec mot-clé', 'Dynamax'],
        'cond': ['Nouvelle entrée au Pokédex en évoluant', 'Évolue avec un objet', 'Évolue sous condition', 'Évolution par échange', 'Peut méga-évoluer'],
        'stars': ['0 étoile', '1 étoile', '2 étoiles', '3 étoiles', '4 étoiles (100)'],
        'year': ['Indifférent', '2020 ou avant (Chanceux garanti à l’échange)', '2016 (la première année)'],
        'dist': ['Indifférent', '100 km ou plus (3 Bonbons par échange)', '1 000 km ou plus'],
        'samples': ['Piège du point d’exclamation', 'Sans tiret', 'Astérisque oublié', 'Candidats au transfert en une ligne'],
        'stat': ['Attaque', 'Défense', 'PV'],
    },
    {  # 6 독일어
        'D': ['schillernd', 'legendär', 'mysteriös', 'Ultrabestie', 'Glücks-Pokémon', 'Crypto', 'kostümiert (Event)', 'mit Hintergrund',
              'beherrscht eine Legacy-Attacke', 'Entwicklung bringt einen neuen Pokédex-Eintrag', 'entwickelt sich mit einem Item', 'entwickelt sich mit einer Bedingung',
              'entwickelt sich nach einem Tausch mit weniger oder ohne Bonbons', 'kann jetzt eine Mega-Entwicklung durchführen', 'kann Dynamax nutzen', 'kann Gigadynamax nutzen',
              'verteidigt eine Arena', 'durch Tausch erhalten', 'aus einem Ei geschlüpft', 'erlöst', 'in einem Raid gefangen', 'durch Forschung gefangen',
              'von Team GO Rocket erhalten', 'Power-up mit Bonbons XL', 'schlüpft nur aus Eiern', 'mit Ortshintergrund'],
        'xxl': 'XXL', 'xxs': 'XXS',
        'rc': [('Nach dem Community Day', [
                   ('Zuerst entwickeln', 'Pokémon, deren Entwicklung einen neuen Pokédex-Eintrag bringt. Vor dem Aufräumen erledigen.', 'NeuerDex'),
                   ('Exklusive Attacken prüfen', 'Pokémon mit Legacy-Attacke – auch mit niedrigen IV zum Tauschen behalten.', 'Legacy'),
                   ('Heutige Fänge aufräumen', 'Heutige Fänge mit 0–2 Sternen, ohne Schillernde, Glücks-Pokémon, Kostümierte und solche mit Hintergrund.', 'HeuteAufräumen')]),
               ('Aufbewahrung voll', [
                   ('Zuerst entwickeln', 'Erst den Pokédex füllen, dann verschicken.', 'NeuerDex'),
                   ('Kandidaten zum Verschicken', 'Nur 0–2 Sterne, alles Wertvolle ist herausgenommen. Schau trotzdem kurz drüber, bevor du verschickst.', 'Verschicken'),
                   ('Prüfen, was bleibt', 'Alles, was du behalten solltest, auf einen Blick.', 'Behalten')]),
               ('Vor dem Tauschen', [
                   ('Glücks-Pokémon garantiert', 'Pokémon, die 2020 oder früher gefangen wurden, werden beim Tausch garantiert zu Glücks-Pokémon (45 pro Person). IV mindestens 12, halber Sternenstaub beim Power-up.', 'GlückSicher'),
                   ('3 Bonbons pro Tausch', 'Mehr als 100 km voneinander entfernt gefangen. Legendäre aus Fern-Raids sind herausgenommen.', '3Bonbons'),
                   ('Entwickeln ohne Bonbons', 'Entwickeln sich nach einem Tausch mit weniger oder ohne Bonbons.', 'Tauschentw'),
                   ('Legacy-Attacken', 'Beim Tausch bleiben die Attacken gleich, nur die IV werden neu gewürfelt. Spart eine Top-TM.', 'Legacy')]),
               ('Saison der GO-Kampfliga', [
                   ('Streng', 'Angriff im niedrigsten Bereich, Verteidigung und KP auf 15.', 'PvPStreng'),
                   ('Weiter', 'Verteidigung und KP von 11 bis 15.', 'PvPWeit')]),
               ('Vor einem Raid', [
                   ('Beide Attacken vom selben Typ', 'Angreifer, deren Sofort-Attacke und Lade-Attacke beide von diesem Typ sind.', 'Angreifer')])],
        'excl': ['Schillernd', 'Legendär', 'Mysteriös', 'Ultrabestie', 'Glücks-Pokémon', 'Crypto', 'Kostümiert', 'Hintergrund', 'Legacy-Attacke', 'Mit Tag', 'Dynamax'],
        'cond': ['Neuer Pokédex-Eintrag durch Entwicklung', 'Entwicklung mit Item', 'Entwicklung mit Bedingung', 'Tauschentwicklung', 'Mega-Entwicklung möglich'],
        'stars': ['0 Sterne', '1 Stern', '2 Sterne', '3 Sterne', '4 Sterne (100)'],
        'year': ['Egal', '2020 oder früher (Glücks-Pokémon garantiert beim Tausch)', '2016 (das erste Jahr)'],
        'dist': ['Egal', '100 km oder mehr (3 Bonbons pro Tausch)', '1.000 km oder mehr'],
        'samples': ['Ausrufezeichen-Falle', 'Kein Bindestrich', 'Stern fehlt', 'Verschick-Kandidaten in einer Zeile'],
        'stat': ['Angriff', 'Verteidigung', 'KP'],
    },
]

def K(li):
    w = {k: v[li] for k, v in W.items()}
    types = [TYPE_NAMES[t][li].lower() if li in LOWER else TYPE_NAMES[t][li] for t in TYPE_ORDER]
    X = KX[li]
    terms = [[w[k], d] for k, d in zip(DKEYS, X['D'])] + [['xxl', X['xxl']], ['xxs', X['xxs']]]
    # 같은 언어 안에서 키워드끼리·키워드와 타입 이름이 겹치면 뜻풀이가 덮인다 → 빌드에서 멈춘다
    words = [t[0].lower() for t in terms] + [x.lower() for x in types]
    assert len(set(words)) == len(words), (CODES[li], sorted(x for x in set(words) if words.count(x) > 1))
    one = '0*,1*,2*&' + '&'.join('!' + w[k] for k in ['shiny', 'legend', 'myth', 'ub', 'lucky', 'shadow', 'costume', 'bg', 'legacy']) + '&!#'
    keep = '4*,' + ','.join(w[k] for k in ['shiny', 'lucky', 'legend', 'myth', 'shadow', 'costume', 'bg']) + ',#'
    A, Df, H = w['attack'], w['defense'], 'hp'
    queries = [
        [w['evolvenew'], w['legacy'], f"{w['age']}0&0*,1*,2*&!{w['shiny']}&!{w['lucky']}&!{w['costume']}&!{w['bg']}"],
        [w['evolvenew'], one, keep],
        [f"{w['year']}-2020", f"{w['distance']}100-&!{w['legend']}", w['tradeevo'], w['legacy']],
        [f'0-1{A}&4{Df}&4{H}', f'0-1{A}&3-4{Df}&3-4{H}'],
        ['TYPE'],
    ]
    recipes = [{'id': i, 'label': label, 'steps': [[t, why, q, fav] for (t, why, fav), q in zip(steps, qs, strict=True)]}
               for i, (label, steps), qs in zip(['cd', 'full', 'trade', 'pvp', 'raid'], X['rc'], queries, strict=True)]
    e = X['excl']
    excl = [['shiny', e[0], w['shiny'], True], ['legend', e[1], w['legend'], True], ['myth', e[2], w['myth'], True],
            ['ub', e[3], w['ub'], True], ['lucky', e[4], w['lucky'], True], ['shadow', e[5], w['shadow'], True],
            ['costume', e[6], w['costume'], True], ['bg', e[7], w['bg'], True],
            ['legacy', e[8], w['legacy'], True], ['tag', e[9], '#', True], ['dmax', e[10], w['dmax'], False]]
    c = X['cond']
    cond = [['newdex', c[0], w['evolvenew']], ['item', c[1], w['item']],
            ['quest', c[2], w['quest']], ['trade', c[3], w['tradeevo']], ['mega', c[4], w['mega']]]
    stars = [[f'{i}*', s] for i, s in enumerate(X['stars'])]
    y, d, s = X['year'], X['dist'], X['samples']
    year = [['', y[0]], [f"{w['year']}-2020", y[1]], [f"{w['year']}2016", y[2]]]
    dist = [['', d[0]], [f"{w['distance']}100-", d[1]], [f"{w['distance']}1000-", d[2]]]
    samples = [[s[0], f"!{w['shiny']},{w['legend']}"],
               [s[1], f"{w['distance']}100&!{w['legend']}"],
               [s[2], f"{w['dmax']}&4"],
               [s[3], one]]
    st = X['stat']
    return {'terms': terms, 'types': types, 'w': w, 'recipes': recipes, 'excl': excl, 'cond': cond, 'stars': stars,
            'year': year, 'dist': dist, 'samples': samples, 'iceType': types[5],
            'stat': {A: st[0], Df: st[1], 'hp': st[2]},
            'statKw': {'atk': A, 'def': Df, 'hp': 'HP'}, 'default': f"0*,1*,2*&!{w['shiny']},{w['legend']}&{w['distance']}100"}

T_EN = {
    'copied': 'Copied · paste it into the in-game search', 'blocked': 'Auto-copy was blocked · long-press the text to copy',
    'copiedBtn': 'Copied', 'longPress': 'Long-press to copy', 'copy': 'Copy',
    'star': {'0': '0 stars (appraisal 49% or less)', '1': '1 star (51–64%)', '2': '2 stars (67–80%)', '3': '3 stars (82–98%)', '4': '4 stars (100%)'},
    'rAB': '{a}–{b}{u}', 'rUp': '{a}{u} or more', 'rDown': '{b}{u} or less', 'not': 'not {w}', 'or': ' or ',
    'tag': "tagged '{t}'", 'iv': '{s} IV {r}', 'cp': 'CP {r}', 'cpExact': ' exactly',
    'distIn': 'caught within {n} km of where you are now', 'distR': 'caught {r} away from where you are now', 'km': ' km',
    'age0': 'caught today (within 24 hours)', 'ageN': 'caught {n} days ago', 'ageR': 'caught {r} ago', 'days': ' days',
    'yearN': 'caught in {n}', 'yearTo': 'caught in or before {n}', 'yearR': 'caught in {r}',
    'move': 'has a {t}-type {k}', 'moveK': {'1': 'Fast move', '2': 'Charged move', '3': 'second Charged move'}, 'moveAny': 'move',
    'family': 'the whole {t} evolution family', 'dex': 'Pokédex No. {t}', 'type': '{t} type', 'name': "Pokémon whose name starts with '{t}'",
    'pasteT': 'Paste a search string', 'pasteB': 'Or tap one of the examples.',
    'parenT': 'Parentheses don\'t work', 'parenB': 'The in-game search ignores parentheses. Build the order with the rule that commas group before &.',
    'negT': 'An exclamation mark only applies to the one word right after it',
    'negB': '{code} reads as "{read}", so what you wanted to exclude comes back in. Exclude things one at a time with &! . (The fixed line below excludes all of them.)',
    'starT': "'{t}' searches a Pokédex number", 'starB': 'For a star count, add the star: {code}',
    'dashT': "No dash means 'within'", 'dashB': '{code} means within {n} km. To find ones caught far away, use {code2}',
    'remoteT': 'Remote raids are measured from the Gym', 'remoteB': 'Searching for far-away catches pulls in lots of remote-raid legendaries. For trades, add {code}.',
    'unkT': 'Unknown words are read as a name search', 'unkB': "{codes} — if it isn't a Pokémon name or nickname, it may be a typo.",
    'okT': 'The syntax looks right', 'okB': 'It reads like this:',
    'fixCopy': 'Copy the fixed line', 'only': 'Only these', 'excl': 'Excluded', 'mixed': 'Mixed ⚠', 'orSpan': 'or', 'none': 'Nothing yet',
    'typeLabel': 'Type', 'fav': 'Suggested favorite name:', 'pickCond': '(choose some conditions)', 'cleared': 'All choices cleared',
    'pickSeg': '(tap the bars to choose ranges)', 'statName': {'atk': 'Attack', 'def': 'Defense', 'hp': 'HP'},
}
T_JA = {
    'copied': 'コピーしました · ゲームの検索欄に貼り付けてください', 'blocked': '自動コピーがブロックされました · 文字を長押ししてコピーしてください',
    'copiedBtn': 'コピー済み', 'longPress': '長押しでコピー', 'copy': 'コピー',
    'star': {'0': '星0（評価49%以下）', '1': '星1（51〜64%）', '2': '星2（67〜80%）', '3': '星3（82〜98%）', '4': '星4（100%）'},
    'rAB': '{a}〜{b}{u}', 'rUp': '{a}{u}以上', 'rDown': '{b}{u}以下', 'not': '{w}以外', 'or': ' または ',
    'tag': '「{t}」タグ', 'iv': '{s}の個体値 {r}', 'cp': 'CP {r}', 'cpExact': ' ちょうど',
    'distIn': '今いる場所から{n}km以内で捕まえた', 'distR': '今いる場所から{r}離れた所で捕まえた', 'km': 'km',
    'age0': '今日（24時間以内）捕まえた', 'ageN': '{n}日前に捕まえた', 'ageR': '捕まえてから{r}', 'days': '日',
    'yearN': '{n}年に捕まえた', 'yearTo': '{n}年までに捕まえた', 'yearR': '{r}に捕まえた',
    'move': '{t}タイプの{k}を覚えている', 'moveK': {'1': 'ノーマル技', '2': 'スペシャル技', '3': '2つ目のスペシャル技'}, 'moveAny': '技',
    'family': '{t}の進化系統すべて', 'dex': '図鑑番号{t}番', 'type': '{t}タイプ', 'name': '名前が「{t}」で始まるポケモン',
    'pasteT': '検索ワードを貼り付けてみてください', 'pasteB': '例のボタンを押してもOKです。',
    'parenT': 'かっこは使えません', 'parenB': 'ゲームの検索欄はかっこを無視します。カンマが&より先にまとまるルールで順番を組みます。',
    'negT': 'びっくりマークはすぐ後ろの1語にしか付きません',
    'negB': '{code} は「{read}」と読まれるので、除きたいものが戻ってきます。除くものは1つずつ &! でつないでください。（下の修正版はすべて除く意味に直しました）',
    'starT': '「{t}」は図鑑番号で検索されます', 'starB': '星の数なら星マークまで：{code}',
    'dashT': 'ダッシュがないと「以内」です', 'dashB': '{code} は{n}km以内。遠くで捕まえたものを探すなら {code2}',
    'remoteT': 'リモートレイドはジムの場所で測ります', 'remoteB': '遠くで捕まえたものを探すと、リモートレイドの伝説がたくさん混ざります。交換用なら {code} を付けてください。',
    'unkT': '知らない言葉は名前検索として読まれます', 'unkB': '{codes} — ポケモンの名前・ニックネームでなければ打ち間違いかもしれません。',
    'okT': '書き方は合っています', 'okB': 'このように読まれます。',
    'fixCopy': '直してコピー', 'only': 'これだけ', 'excl': '除く', 'mixed': '混在 ⚠', 'orSpan': 'または', 'none': 'まだなし',
    'typeLabel': 'タイプ', 'fav': 'お気に入り名のおすすめ：', 'pickCond': '（条件を選んでください）', 'cleared': '選択をすべて消しました',
    'pickSeg': '（バーを押して区間を選んでください）', 'statName': {'atk': 'こうげき', 'def': 'ぼうぎょ', 'hp': 'HP'},
}
T_ZH = {
    'copied': '已複製 · 請貼到遊戲的搜尋欄', 'blocked': '自動複製被擋下了 · 請長按文字複製',
    'copiedBtn': '已複製', 'longPress': '長按複製', 'copy': '複製',
    'star': {'0': '0星（評價49%以下）', '1': '1星（51～64%）', '2': '2星（67～80%）', '3': '3星（82～98%）', '4': '4星（100%）'},
    'rAB': '{a}～{b}{u}', 'rUp': '{a}{u}以上', 'rDown': '{b}{u}以下', 'not': '非{w}', 'or': ' 或 ',
    'tag': '「{t}」標籤', 'iv': '{s}個體值 {r}', 'cp': 'CP {r}', 'cpExact': ' 剛好',
    'distIn': '在目前位置{n}km以內捕捉的', 'distR': '在距離目前位置{r}的地方捕捉的', 'km': 'km',
    'age0': '今天（24小時內）捕捉的', 'ageN': '{n}天前捕捉的', 'ageR': '捕捉後經過{r}', 'days': '天',
    'yearN': '{n}年捕捉的', 'yearTo': '{n}年（含）以前捕捉的', 'yearR': '捕捉年份 {r}',
    'move': '學會{t}屬性的{k}', 'moveK': {'1': '一般招式', '2': '特殊招式', '3': '第二個特殊招式'}, 'moveAny': '招式',
    'family': '{t}的整個進化系列', 'dex': '圖鑑編號{t}', 'type': '{t}屬性', 'name': '名稱以「{t}」開頭的寶可夢',
    'pasteT': '請貼上搜尋字串', 'pasteB': '也可以點範例按鈕。',
    'parenT': '括號沒有作用', 'parenB': '遊戲的搜尋欄會忽略括號。請用「逗號比&先結合」的規則安排順序。',
    'negT': '驚嘆號只對緊接在後面的一個詞有效',
    'negB': '{code} 會被讀成「{read}」，想排除的反而跑回來。要排除的請一個一個用 &! 連接。（下方修正版已改成全部排除）',
    'starT': '「{t}」會以圖鑑編號搜尋', 'starB': '如果是星數，請加上星號：{code}',
    'dashT': '沒有連字號就是「以內」', 'dashB': '{code} 是{n}km以內。要找在遠處捕捉的，請用 {code2}',
    'remoteT': '遠距團體戰以道館位置計算', 'remoteB': '搜尋在遠處捕捉的，會混進很多遠距團體戰的傳說寶可夢。交換用的話請加上 {code}。',
    'unkT': '不認得的詞會當成名稱搜尋', 'unkB': '{codes} — 如果不是寶可夢的名稱或暱稱，可能是打錯字。',
    'okT': '寫法正確', 'okB': '會這樣解讀：',
    'fixCopy': '複製修正版', 'only': '只留', 'excl': '排除', 'mixed': '混雜 ⚠', 'orSpan': '或', 'none': '尚無',
    'typeLabel': '屬性', 'fav': '建議的最愛名稱：', 'pickCond': '（請選擇條件）', 'cleared': '已清除所有選擇',
    'pickSeg': '（請點選長條選擇區間）', 'statName': {'atk': '攻擊', 'def': '防禦', 'hp': 'HP'},
}
T_ES = {
    'copied': 'Copiado · pégalo en la búsqueda del juego', 'blocked': 'Copia automática bloqueada · mantén pulsado el texto para copiar',
    'copiedBtn': 'Copiado', 'longPress': 'Mantén pulsado', 'copy': 'Copiar',
    'star': {'0': '0 estrellas (valoración del 49 % o menos)', '1': '1 estrella (51–64 %)', '2': '2 estrellas (67–80 %)', '3': '3 estrellas (82–98 %)', '4': '4 estrellas (100 %)'},
    'rAB': '{a}–{b}{u}', 'rUp': '{a}{u} o más', 'rDown': '{b}{u} o menos', 'not': 'no {w}', 'or': ' o ',
    'tag': "con la etiqueta '{t}'", 'iv': 'IV de {s} {r}', 'cp': 'PC {r}', 'cpExact': ' exactos',
    'distIn': 'capturado a {n} km o menos de donde estás ahora', 'distR': 'capturado a {r} de donde estás ahora', 'km': ' km',
    'age0': 'capturado hoy (últimas 24 horas)', 'ageN': 'capturado hace {n} días', 'ageR': 'capturado hace {r}', 'days': ' días',
    'yearN': 'capturado en {n}', 'yearTo': 'capturado en {n} o antes', 'yearR': 'capturado en {r}',
    'move': 'tiene un {k} de tipo {t}', 'moveK': {'1': 'ataque rápido', '2': 'ataque cargado', '3': 'segundo ataque cargado'}, 'moveAny': 'ataque',
    'family': 'toda la familia evolutiva de {t}', 'dex': 'n.º {t} de la Pokédex', 'type': 'tipo {t}', 'name': "Pokémon cuyo nombre empieza por '{t}'",
    'pasteT': 'Pega una cadena de búsqueda', 'pasteB': 'O toca uno de los ejemplos.',
    'parenT': 'Los paréntesis no funcionan', 'parenB': 'La búsqueda del juego ignora los paréntesis. Ordena con la regla de que las comas se agrupan antes que &.',
    'negT': 'La exclamación solo afecta a la palabra que va justo detrás',
    'negB': '{code} se lee como «{read}», así que lo que querías excluir vuelve a entrar. Excluye las cosas de una en una con &! . (La línea corregida de abajo las excluye todas.)',
    'starT': "'{t}' busca un número de la Pokédex", 'starB': 'Si es un número de estrellas, añade el asterisco: {code}',
    'dashT': "Sin guion significa 'dentro de'", 'dashB': '{code} significa a {n} km o menos. Para encontrar los capturados lejos, usa {code2}',
    'remoteT': 'Las incursiones remotas se miden desde el gimnasio', 'remoteB': 'Al buscar capturas lejanas entran muchos legendarios de incursiones remotas. Para intercambios, añade {code}.',
    'unkT': 'Las palabras desconocidas se leen como búsqueda por nombre', 'unkB': '{codes} — si no es un nombre o apodo de Pokémon, puede ser una errata.',
    'okT': 'La sintaxis parece correcta', 'okB': 'Se lee así:',
    'fixCopy': 'Copiar corregida', 'only': 'Solo', 'excl': 'Sin', 'mixed': 'Mixto ⚠', 'orSpan': 'o', 'none': 'Nada aún',
    'typeLabel': 'Tipo', 'fav': 'Nombre de favorito sugerido:', 'pickCond': '(elige condiciones)', 'cleared': 'Selección borrada',
    'pickSeg': '(toca las barras para elegir tramos)', 'statName': {'atk': 'Ataque', 'def': 'Defensa', 'hp': 'PS'},
}
T_PT = {
    'copied': 'Copiado · cole na busca do jogo', 'blocked': 'Cópia automática bloqueada · toque e segure o texto para copiar',
    'copiedBtn': 'Copiado', 'longPress': 'Toque e segure', 'copy': 'Copiar',
    'star': {'0': '0 estrelas (avaliação de 49% ou menos)', '1': '1 estrela (51–64%)', '2': '2 estrelas (67–80%)', '3': '3 estrelas (82–98%)', '4': '4 estrelas (100%)'},
    'rAB': '{a}–{b}{u}', 'rUp': '{a}{u} ou mais', 'rDown': '{b}{u} ou menos', 'not': 'não {w}', 'or': ' ou ',
    'tag': "com a tag '{t}'", 'iv': 'IV de {s} {r}', 'cp': 'PC {r}', 'cpExact': ' exatos',
    'distIn': 'capturado a até {n} km de onde você está agora', 'distR': 'capturado a {r} de onde você está agora', 'km': ' km',
    'age0': 'capturado hoje (últimas 24 horas)', 'ageN': 'capturado há {n} dias', 'ageR': 'capturado há {r}', 'days': ' dias',
    'yearN': 'capturado em {n}', 'yearTo': 'capturado em {n} ou antes', 'yearR': 'capturado em {r}',
    'move': 'tem um {k} do tipo {t}', 'moveK': {'1': 'ataque ágil', '2': 'ataque carregado', '3': 'segundo ataque carregado'}, 'moveAny': 'ataque',
    'family': 'toda a família evolutiva de {t}', 'dex': 'nº {t} da Pokédex', 'type': 'tipo {t}', 'name': "Pokémon cujo nome começa com '{t}'",
    'pasteT': 'Cole um texto de busca', 'pasteB': 'Ou toque em um dos exemplos.',
    'parenT': 'Parênteses não funcionam', 'parenB': 'A busca do jogo ignora parênteses. Monte a ordem com a regra de que as vírgulas se agrupam antes do &.',
    'negT': 'A exclamação só vale para a palavra logo depois dela',
    'negB': '{code} é lido como "{read}", então o que você queria excluir volta. Exclua um de cada vez com &! . (A linha corrigida abaixo exclui todos.)',
    'starT': "'{t}' busca um número da Pokédex", 'starB': 'Se for número de estrelas, adicione o asterisco: {code}',
    'dashT': "Sem hífen significa 'até'", 'dashB': '{code} significa até {n} km. Para achar os capturados longe, use {code2}',
    'remoteT': 'Reides a distância são medidas a partir do ginásio', 'remoteB': 'Buscar capturas distantes traz muitos lendários de reides a distância. Para trocas, adicione {code}.',
    'unkT': 'Palavras desconhecidas são lidas como busca por nome', 'unkB': '{codes} — se não for nome ou apelido de Pokémon, pode ser erro de digitação.',
    'okT': 'A sintaxe parece certa', 'okB': 'É lido assim:',
    'fixCopy': 'Copiar corrigido', 'only': 'Só', 'excl': 'Sem', 'mixed': 'Misto ⚠', 'orSpan': 'ou', 'none': 'Nada ainda',
    'typeLabel': 'Tipo', 'fav': 'Sugestão de nome para favorito:', 'pickCond': '(escolha as condições)', 'cleared': 'Seleção limpa',
    'pickSeg': '(toque nas barras para escolher as faixas)', 'statName': {'atk': 'Ataque', 'def': 'Defesa', 'hp': 'PS'},
}
T_FR = {
    'copied': 'Copié · collez-le dans la recherche du jeu', 'blocked': 'Copie automatique bloquée · appuyez longuement sur le texte pour copier',
    'copiedBtn': 'Copié', 'longPress': 'Appui long', 'copy': 'Copier',
    'star': {'0': '0 étoile (évaluation de 49 % ou moins)', '1': '1 étoile (51–64 %)', '2': '2 étoiles (67–80 %)', '3': '3 étoiles (82–98 %)', '4': '4 étoiles (100 %)'},
    'rAB': '{a}–{b}{u}', 'rUp': '{a}{u} ou plus', 'rDown': '{b}{u} ou moins', 'not': 'pas {w}', 'or': ' ou ',
    'tag': 'avec le mot-clé « {t} »', 'iv': 'IV {s} {r}', 'cp': 'PC {r}', 'cpExact': ' exactement',
    'distIn': 'capturé à {n} km ou moins de votre position actuelle', 'distR': 'capturé à {r} de votre position actuelle', 'km': ' km',
    'age0': 'capturé aujourd’hui (dans les 24 heures)', 'ageN': 'capturé il y a {n} jours', 'ageR': 'capturé il y a {r}', 'days': ' jours',
    'yearN': 'capturé en {n}', 'yearTo': 'capturé en {n} ou avant', 'yearR': 'capturé en {r}',
    'move': 'a une {k} de type {t}', 'moveK': {'1': 'Attaque Immédiate', '2': 'Attaque Chargée', '3': 'deuxième Attaque Chargée'}, 'moveAny': 'attaque',
    'family': 'toute la famille d’évolution de {t}', 'dex': 'n° {t} du Pokédex', 'type': 'type {t}', 'name': 'Pokémon dont le nom commence par « {t} »',
    'pasteT': 'Collez une chaîne de recherche', 'pasteB': 'Ou touchez l’un des exemples.',
    'parenT': 'Les parenthèses ne fonctionnent pas', 'parenB': 'La recherche du jeu ignore les parenthèses. Organisez l’ordre avec cette règle : les virgules se regroupent avant &.',
    'negT': 'Le point d’exclamation ne s’applique qu’au mot qui le suit',
    'negB': '{code} se lit « {read} », donc ce que vous vouliez exclure revient. Excluez les éléments un par un avec &! . (La ligne corrigée ci-dessous les exclut tous.)',
    'starT': '« {t} » cherche un numéro de Pokédex', 'starB': 'Pour un nombre d’étoiles, ajoutez l’astérisque : {code}',
    'dashT': 'Sans tiret, cela veut dire « dans un rayon de »', 'dashB': '{code} signifie à {n} km ou moins. Pour trouver ceux capturés loin, utilisez {code2}',
    'remoteT': 'Les Raids à distance sont mesurés depuis l’Arène', 'remoteB': 'Chercher les captures lointaines fait remonter beaucoup de légendaires de Raids à distance. Pour les échanges, ajoutez {code}.',
    'unkT': 'Les mots inconnus sont lus comme une recherche par nom', 'unkB': '{codes} — si ce n’est pas un nom ou un surnom de Pokémon, c’est peut-être une faute de frappe.',
    'okT': 'La syntaxe semble correcte', 'okB': 'Elle se lit ainsi :',
    'fixCopy': 'Copier corrigé', 'only': 'Seuls', 'excl': 'Sans', 'mixed': 'Mixte ⚠', 'orSpan': 'ou', 'none': 'Rien pour l’instant',
    'typeLabel': 'Type', 'fav': 'Nom de favori suggéré :', 'pickCond': '(choisissez des conditions)', 'cleared': 'Sélection effacée',
    'pickSeg': '(touchez les barres pour choisir les tranches)', 'statName': {'atk': 'Attaque', 'def': 'Défense', 'hp': 'PV'},
}
T_DE = {
    'copied': 'Kopiert · in die Suche im Spiel einfügen', 'blocked': 'Automatisches Kopieren blockiert · Text lange drücken zum Kopieren',
    'copiedBtn': 'Kopiert', 'longPress': 'Lange drücken', 'copy': 'Kopieren',
    'star': {'0': '0 Sterne (Bewertung 49 % oder weniger)', '1': '1 Stern (51–64 %)', '2': '2 Sterne (67–80 %)', '3': '3 Sterne (82–98 %)', '4': '4 Sterne (100 %)'},
    'rAB': '{a}–{b}{u}', 'rUp': '{a}{u} oder mehr', 'rDown': '{b}{u} oder weniger', 'not': 'nicht {w}', 'or': ' oder ',
    'tag': 'mit Tag „{t}“', 'iv': '{s}-IV {r}', 'cp': 'WP {r}', 'cpExact': ' genau',
    'distIn': 'höchstens {n} km von deinem jetzigen Standort gefangen', 'distR': '{r} von deinem jetzigen Standort entfernt gefangen', 'km': ' km',
    'age0': 'heute gefangen (innerhalb von 24 Stunden)', 'ageN': 'vor {n} Tagen gefangen', 'ageR': 'vor {r} gefangen', 'days': ' Tagen',
    'yearN': '{n} gefangen', 'yearTo': '{n} oder früher gefangen', 'yearR': 'Fangjahr {r}',
    'move': 'hat eine {k} vom Typ {t}', 'moveK': {'1': 'Sofort-Attacke', '2': 'Lade-Attacke', '3': 'zweite Lade-Attacke'}, 'moveAny': 'Attacke',
    'family': 'die ganze Entwicklungsreihe von {t}', 'dex': 'Pokédex-Nr. {t}', 'type': 'Typ {t}', 'name': 'Pokémon, deren Name mit „{t}“ beginnt',
    'pasteT': 'Füge einen Suchtext ein', 'pasteB': 'Oder tippe auf eines der Beispiele.',
    'parenT': 'Klammern funktionieren nicht', 'parenB': 'Die Suche im Spiel ignoriert Klammern. Baue die Reihenfolge mit der Regel: Kommas werden vor & zusammengefasst.',
    'negT': 'Ein Ausrufezeichen gilt nur für das eine Wort direkt dahinter',
    'negB': '{code} wird als „{read}“ gelesen – was du ausschließen wolltest, kommt also wieder herein. Schließe Dinge einzeln mit &! aus. (Die korrigierte Zeile unten schließt alle aus.)',
    'starT': '„{t}“ sucht eine Pokédex-Nummer', 'starB': 'Für eine Sternzahl den Stern ergänzen: {code}',
    'dashT': 'Ohne Bindestrich heißt es „innerhalb“', 'dashB': '{code} heißt innerhalb von {n} km. Für weit entfernt Gefangene nimm {code2}',
    'remoteT': 'Fern-Raids werden ab der Arena gemessen', 'remoteB': 'Die Suche nach weit entfernten Fängen bringt viele Legendäre aus Fern-Raids mit. Zum Tauschen ergänze {code}.',
    'unkT': 'Unbekannte Wörter werden als Namenssuche gelesen', 'unkB': '{codes} – wenn es kein Pokémon-Name oder Spitzname ist, ist es vielleicht ein Tippfehler.',
    'okT': 'Die Syntax sieht richtig aus', 'okB': 'So wird es gelesen:',
    'fixCopy': 'Korrigiert kopieren', 'only': 'Nur', 'excl': 'Ohne', 'mixed': 'Mix ⚠', 'orSpan': 'oder', 'none': 'Noch nichts',
    'typeLabel': 'Typ', 'fav': 'Vorschlag für den Favoritennamen:', 'pickCond': '(Bedingungen wählen)', 'cleared': 'Auswahl gelöscht',
    'pickSeg': '(Balken antippen, um Bereiche zu wählen)', 'statName': {'atk': 'Angriff', 'def': 'Verteidigung', 'hp': 'KP'},
}
TS = (T_EN, T_JA, T_ZH, T_ES, T_PT, T_FR, T_DE)

SCRIPT = r'''<script>
  const T = __T__, K = __K__;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  const fill = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k] ?? "");
  const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

  let toastT;
  async function copy(text, btn) {
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch (e) {}
    if (!ok) {
      const ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select(); try { ok = document.execCommand("copy"); } catch (e) {} ta.remove();
    }
    const t = $("toast"); t.textContent = ok ? T.copied : T.blocked;
    t.classList.add("on"); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove("on"), 1800);
    if (btn) { const o = btn.textContent; btn.textContent = ok ? T.copiedBtn : T.longPress; btn.classList.add("done"); setTimeout(() => { btn.textContent = o; btn.classList.remove("done"); }, 1500); }
  }
  document.addEventListener("click", (e) => { const b = e.target.closest("[data-copy]"); if (b) copy(b.dataset.copy, b); });

  /* checker */
  const KW = Object.fromEntries(K.terms.map(([k, d]) => [k.toLowerCase(), d]));
  const TYPES = K.types, W = K.w;
  const BUCKET = { "0": "0", "1": "1~5", "2": "6~10", "3": "11~14", "4": "15" };
  const STAT_RE = new RegExp(`^([0-4])(?:-([0-4]))?(${Object.keys(K.stat).map(reEsc).join("|")})$`);
  const kwRe = (k) => new RegExp(`^${reEsc(k)}\\s?(\\d*)(-?)(\\d*)$`, "i");
  function range(a, b, dash, unit) {
    if (a && b) return fill(T.rAB, { a, b, u: unit });
    if (a && dash) return fill(T.rUp, { a, u: unit });
    if (b) return fill(T.rDown, { b, u: unit });
    return null;
  }
  function readTerm(raw) {
    const t = raw.trim(); if (!t) return null;
    let neg = false, s = t;
    if (s.startsWith("!")) { neg = true; s = s.slice(1).trim(); }
    const low = s.toLowerCase();
    let m, what = null, known = true, note = null;
    if (KW[low] !== undefined) what = KW[low];
    else if (/^#.+/.test(s)) what = fill(T.tag, { t: s.slice(1) });
    else if ((m = s.match(/^([0-4])\*$/))) what = T.star[m[1]];
    else if ((m = low.match(STAT_RE))) what = fill(T.iv, { s: K.stat[m[3]], r: m[2] ? `${BUCKET[m[1]].split("~")[0]}~${BUCKET[m[2]].split("~").pop()}` : BUCKET[m[1]] });
    else if ((m = low.match(/^cp(\d*)(-?)(\d*)$/)) && (m[1] || m[3])) what = fill(T.cp, { r: range(m[1], m[3], m[2], "") || m[1] }) + (m[1] && !m[2] && !m[3] ? T.cpExact : "");
    else if ((m = s.match(kwRe(W.distance))) && (m[1] || m[3])) {
      if (m[1] && !m[2]) what = fill(T.distIn, { n: m[1] });
      else what = fill(T.distR, { r: range(m[1], m[3], m[2], T.km) });
    }
    else if ((m = s.match(kwRe(W.age))) && (m[1] || m[3])) {
      if (m[1] === "0" && !m[2]) what = T.age0;
      else if (m[1] && !m[2]) what = fill(T.ageN, { n: m[1] });
      else what = fill(T.ageR, { r: range(m[1], m[3], m[2], T.days) });
    }
    else if ((m = s.match(kwRe(W.year))) && (m[1] || m[3])) {
      if (m[1] && !m[2]) what = fill(T.yearN, { n: m[1] });
      else if (!m[1] && m[3]) what = fill(T.yearTo, { n: m[3] });
      else what = fill(T.yearR, { r: range(m[1], m[3], m[2], "") });
    }
    else if ((m = low.match(/^@([123])?(.+)$/)) && TYPES.includes(m[2])) what = fill(T.move, { t: m[2], k: T.moveK[m[1]] || T.moveAny });
    else if (/^\+.+/.test(s)) what = fill(T.family, { t: s.slice(1) });
    else if (/^\d+$/.test(s)) { what = fill(T.dex, { t: s }); note = "star"; }
    else if (TYPES.includes(low)) what = fill(T.type, { t: s });
    else { what = fill(T.name, { t: s }); known = false; }
    return { raw: t, neg, what, known, core: s, note };
  }

  function analyze(input) {
    const issues = [];
    const text = input.replace(/\s*&\s*/g, "&").trim();
    if (!text) return { issues: [{ lvl: "warn", title: T.pasteT, body: T.pasteB }], groups: [], fixed: "" };
    if (/[()]/.test(text)) issues.push({ lvl: "bad", title: T.parenT, body: T.parenB });
    const groups = text.split("&").map((g) => g.split(/[,;:]/).map(readTerm).filter(Boolean)).filter((g) => g.length);
    const fixedGroups = [];
    for (const g of groups) {
      const negs = g.filter((t) => t.neg);
      if (g.length > 1 && negs.length) {
        const plain = g.filter((t) => !t.neg);
        const read = negs.map((t) => fill(T.not, { w: t.what })).join(T.or) + (plain.length ? T.or + plain.map((t) => t.what).join(T.or) : "");
        issues.push({ lvl: "bad", title: T.negT, body: fill(T.negB, { code: `<code>${esc(g.map((t) => t.raw).join(","))}</code>`, read: esc(read) }) });
        for (const t of g) fixedGroups.push(["!" + t.core]);
        continue;
      }
      fixedGroups.push(g.map((t) => (t.neg ? "!" : "") + t.core));
    }
    const distOnly = kwRe(W.distance);
    for (const g of groups) for (const t of g) {
      if (t.note === "star") issues.push({ lvl: "warn", title: fill(T.starT, { t: t.core }), body: fill(T.starB, { code: `<code>${esc(t.core)}*</code>` }) });
      const dm = t.core.match(distOnly);
      if (dm && dm[1] && !dm[2] && !dm[3]) issues.push({ lvl: "warn", title: T.dashT, body: fill(T.dashB, { code: `<code>${esc(t.core)}</code>`, n: dm[1], code2: `<code>${esc(t.core.replace(/\s/g, ""))}-</code>` }) });
      if (dm && !t.neg) issues.push({ lvl: "warn", title: T.remoteT, body: fill(T.remoteB, { code: `<code>&amp;!${esc(W.legend)}</code>` }) });
    }
    const unknown = groups.flat().filter((t) => !t.known);
    if (unknown.length) issues.push({ lvl: "warn", title: T.unkT, body: fill(T.unkB, { codes: unknown.map((t) => `<code>${esc(t.core)}</code>`).join(" ") }) });
    const fixed = fixedGroups.map((g) => g.join(",")).join("&");
    if (!issues.some((i) => i.lvl === "bad")) issues.unshift({ lvl: "ok", title: T.okT, body: T.okB });
    return { issues, groups, fixed: fixed !== text ? fixed : "" };
  }

  function renderChecker() {
    const { issues, groups, fixed } = analyze($("q").value);
    $("verdict").innerHTML = issues.map((i) => `<div class="issue ${i.lvl}"><b>${esc(i.title)}</b><div>${i.body}</div></div>`).join("")
      + (fixed ? `<div class="fixed"><code>${esc(fixed)}</code><button class="btn" type="button" data-copy="${esc(fixed)}">${T.fixCopy}</button></div>` : "");
    $("rows").innerHTML = groups.map((g) => {
      const allNeg = g.every((t) => t.neg), anyNeg = g.some((t) => t.neg);
      const cls = !anyNeg ? "show" : (allNeg && g.length === 1 ? "hide" : "unk");
      const tag = !anyNeg ? T.only : (allNeg && g.length === 1 ? T.excl : T.mixed);
      const what = g.map((t) => `${esc(t.neg ? fill(T.not, { w: t.what }) : t.what)}<code>${esc(t.raw)}</code>`).join(`<span class="or">${T.orSpan}</span>`);
      return `<div class="row"><span class="tag ${cls}">${tag}</span><span class="what">${what}</span></div>`;
    }).join("") || `<div class="row"><span class="tag unk">—</span><span class="what">${T.none}</span></div>`;
  }
  $("q").value = K.default;
  $(`samples`).innerHTML = K.samples.map(([l, s]) => `<button type="button" data-s="${esc(s)}">${esc(l)}</button>`).join("");
  $("q").addEventListener("input", renderChecker);
  document.querySelectorAll(".samples button").forEach((b) => b.addEventListener("click", () => { $("q").value = b.dataset.s; renderChecker(); }));
  renderChecker();

  /* recipes */
  const RECIPES = K.recipes;
  let curType = K.iceType;
  const typeQ = (t) => `@1${t}&@2${t},@3${t}`;
  function renderRecipe(id) {
    const r = RECIPES.find((x) => x.id === id);
    document.querySelectorAll("#tabs button").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.id === id)));
    $("recipe").innerHTML = r.steps.map(([t, why, q, fav], i) => {
      const qq = q === "TYPE" ? typeQ(curType) : q;
      const pick = q === "TYPE" ? `<div class="typepick"><label for="tp" style="font-size:13px;color:var(--dim)">${T.typeLabel}</label><select id="tp">${TYPES.map((x) => `<option ${x === curType ? "selected" : ""}>${x}</option>`).join("")}</select></div>` : "";
      return `<div class="step"><span class="n">${i + 1}</span><div class="body"><div class="t">${esc(t)}</div><div class="why">${esc(why)}</div>${pick}
        <div class="q"><code>${esc(qq)}</code><button class="btn" type="button" data-copy="${esc(qq)}">${T.copy}</button></div>
        <div class="fav">${T.fav} <b>${esc(fav)}</b></div></div></div>`;
    }).join("");
    const tp = $("tp"); if (tp) tp.addEventListener("change", () => { curType = tp.value; renderRecipe(id); });
  }
  $("tabs").innerHTML = RECIPES.map((r) => `<button type="button" role="tab" data-id="${r.id}">${esc(r.label)}</button>`).join("");
  $("tabs").addEventListener("click", (e) => { const b = e.target.closest("button[data-id]"); if (b) renderRecipe(b.dataset.id); });
  renderRecipe("cd");

  /* builder */
  const B_EXCL = K.excl, B_COND = K.cond, B_STARS = K.stars, B_YEAR = K.year, B_DIST = K.dist;
  let chipN = 0;
  function chip(group, type, value, label, code, checked) {
    const id = `${group}-${chipN++}`;
    return `<div class="chip"><input type="${type}" id="${id}" name="${group}" value="${esc(value)}" ${checked ? "checked" : ""}><label for="${id}">${esc(label)}${code ? ` <code>${esc(code)}</code>` : ""}</label></div>`;
  }
  $("stars").innerHTML = B_STARS.map(([v, l]) => chip("stars", "checkbox", v, l, "", ["0*", "1*", "2*"].includes(v))).join("");
  $("excl").innerHTML = B_EXCL.map(([k, l, term, on]) => chip("excl", "checkbox", k, l, term === "#" ? "#" : "", on)).join("");
  $("cond").innerHTML = B_COND.map(([k, l, term]) => chip("cond", "checkbox", k, l, term, false)).join("");
  $("year").innerHTML = B_YEAR.map(([v, l], i) => chip("year", "radio", v, l, v, i === 0)).join("");
  $("dist").innerHTML = B_DIST.map(([v, l], i) => chip("dist", "radio", v, l, v, i === 0)).join("");
  function bRange(prefix, a, b) {
    const lo = $(a).value.trim(), hi = $(b).value.trim();
    if (lo === "" && hi === "") return "";
    if (lo !== "" && hi !== "") return lo === hi ? `${prefix}${lo}` : `${prefix}${lo}-${hi}`;
    return lo !== "" ? `${prefix}${lo}-` : `${prefix}-${hi}`;
  }
  function build() {
    const parts = [];
    const onC = new Set([...document.querySelectorAll('input[name="cond"]:checked')].map((i) => i.value));
    for (const [k, , term] of B_COND) if (onC.has(k)) parts.push(term);
    const cp = bRange("cp", "cpMin", "cpMax"), days = bRange(W.age, "dayMin", "dayMax");
    if (cp) parts.push(cp);
    if (days) parts.push(days);
    for (const g of ["year", "dist"]) { const v = document.querySelector(`input[name="${g}"]:checked`)?.value; if (v) parts.push(v); }
    const stars = [...document.querySelectorAll('input[name="stars"]:checked')].map((i) => i.value);
    if (stars.length && stars.length < B_STARS.length) parts.push(stars.join(","));
    const onE = new Set([...document.querySelectorAll('input[name="excl"]:checked')].map((i) => i.value));
    for (const [k, , term] of B_EXCL) if (onE.has(k)) parts.push("!" + term);
    const q = parts.join("&") || T.pickCond;
    $("bq").textContent = q; $("bcopy").dataset.copy = q;
  }
  document.querySelector(".builder").addEventListener("change", build);
  $("breset").addEventListener("click", () => {
    document.querySelectorAll('input[name="stars"], input[name="excl"], input[name="cond"]').forEach((i) => { i.checked = false; });
    document.querySelectorAll('input[name="year"], input[name="dist"]').forEach((i) => { i.checked = i.value === ""; });
    for (const id of ["cpMin", "cpMax", "dayMin", "dayMax"]) $(id).value = "";
    build();
    const t = $("toast"); t.textContent = T.cleared; t.classList.add("on"); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove("on"), 1400);
  });
  document.querySelector(".builder").addEventListener("input", (e) => { if (e.target.matches(".num input")) build(); });
  build();

  /* appraisal */
  const SEG = [["0", "0"], ["1", "1~5"], ["2", "6~10"], ["3", "11~14"], ["4", "15"]];
  const sel = { atk: [0, 1], def: [4, 4], hp: [4, 4] };
  function renderAppraisal() {
    document.querySelectorAll(".stat").forEach((st) => {
      const k = st.dataset.stat, [a, b] = sel[k];
      st.querySelector(".segs").innerHTML = SEG.map(([n, r], i) =>
        `<button type="button" class="seg ${i >= a && i <= b ? "on" : ""} ${i === 4 && i >= a && i <= b ? "full" : ""}" data-i="${i}" aria-pressed="${i >= a && i <= b}" aria-label="${T.statName[k]} ${r}">${n}<small>${r}</small></button>`).join("");
      st.querySelector(".lab em").textContent = a === b ? SEG[a][1] : `${SEG[a][1].split("~")[0]}~${SEG[b][1].split("~").pop()}`;
    });
    const part = (k) => { const [a, b] = sel[k]; return a === 0 && b === 4 ? "" : `${a === b ? a : `${a}-${b}`}${K.statKw[k]}`; };
    const q = ["atk", "def", "hp"].map(part).filter(Boolean).join("&") || T.pickSeg;
    $("apq").textContent = q; $("apcopy").dataset.copy = q;
  }
  document.querySelector(".appraisal").addEventListener("click", (e) => {
    const s = e.target.closest(".seg"); const p = e.target.closest("button[data-p]");
    if (s) {
      const k = s.closest(".stat").dataset.stat, i = +s.dataset.i, [a, b] = sel[k];
      sel[k] = a === b && i !== a ? [Math.min(a, i), Math.max(a, i)] : [i, i];
      renderAppraisal();
    }
    if (p) { const v = p.dataset.p.split(","); ["atk", "def", "hp"].forEach((k, j) => { const [a, b = a] = v[j].split("-").map(Number); sel[k] = [a, b]; }); renderAppraisal(); }
  });
  renderAppraisal();
</script>'''

EXAMPLES = ('Examples:', '例：', '範例：', 'Ejemplos:', 'Exemplos:', 'Exemples :', 'Beispiele:')

def extra(src, li):
    a = src.index('<script>'); b = src.index('</script>', a) + len('</script>')
    k = K(li)
    js = SCRIPT.replace('__T__', json.dumps(TS[li], ensure_ascii=False)).replace('__K__', json.dumps(k, ensure_ascii=False))
    src = src[:a] + js + src[b:]
    # 예시 버튼·기본 검색어는 스크립트가 채운다
    s0 = src.index('<div class="samples">'); s1 = src.index('</div>', s0) + len('</div>')
    src = src[:s0] + '<div class="samples">' + EXAMPLES[li] + '<span id="samples"></span></div>' + src[s1:]
    src = re.sub(r'(<textarea id="q"[^>]*>)[^<]*(</textarea>)', r'\1\2', src)
    # 평가 막대 키는 언어와 무관한 atk/def/hp로
    src = src.replace('data-stat="공격"', 'data-stat="atk"').replace('data-stat="방어"', 'data-stat="def"').replace('data-stat="HP"', 'data-stat="hp"')
    w = k['w']
    src = src.replace('슈퍼리그면 결과 앞에 cp-1500&amp; 를 붙이세요.', 'SL_CP_NOTE')
    src = src.replace('<b>전설</b>', f'<b>{w["legend"]}</b>')
    # 보관함 미리보기(따로 뺀 두 번째 스크립트): 키워드는 그 언어 게임 문구, 예시 칸 이름은 게임 이름으로
    pk = {x: w[x] for x in ['shiny', 'legend', 'myth', 'shadow', 'purified', 'lucky', 'distance', 'year']}
    src, n = re.subn(r'const PK = \{[^}]*\};', 'const PK = ' + json.dumps(pk, ensure_ascii=False) + ';', src)
    assert n == 1, 'PK'
    src = re.sub(r'\{n:(\d+),k:"[^"]*"', lambda m: '{n:%s,k:%s' % (m.group(1), json.dumps(pokemon(int(m.group(1)), li), ensure_ascii=False)), src)
    src = src.replace('<a href="../">도구함</a>', f'<a href="/{CODES[li]}/">도구함</a>')
    return src

# 번역판 키워드는 폰에서 쳐 보지 않은 게임 문구 — 노란 상자로 밝힌다 (제목, 설명)
NOTE = (
    ('Keywords from the game\'s English text — not yet tested on a phone',
     'The symbol rules (&amp; , ! -) were tested in the Korean version. The English words come from the game\'s own text but haven\'t been typed into the English game yet.'),
    ('キーワードはゲームの日本語テキストから — スマホでは未確認',
     '記号のルール（&amp; , ! -）は韓国語版で確認しました。日本語のキーワードはゲーム内テキストから取りましたが、日本語版ではまだ実際に入力していません。'),
    ('關鍵字取自遊戲的繁體中文文字 — 尚未在手機上實測',
     '符號規則（&amp; , ! -）已在韓文版實測。中文關鍵字取自遊戲內文字，但還沒有在中文版遊戲裡實際輸入過。'),
    ('Palabras clave tomadas del texto del juego en español — aún sin probar en un móvil',
     'Las reglas de los símbolos (&amp; , ! -) se probaron en la versión coreana. Las palabras en español vienen del texto del propio juego, pero todavía no se han escrito en el juego en español.'),
    ('Palavras-chave tiradas do texto do jogo em português — ainda não testadas no celular',
     'As regras dos símbolos (&amp; , ! -) foram testadas na versão coreana. As palavras em português vêm do texto do próprio jogo, mas ainda não foram digitadas no jogo em português.'),
    ('Mots-clés tirés du texte français du jeu — pas encore testés sur téléphone',
     'Les règles des symboles (&amp; , ! -) ont été testées dans la version coréenne. Les mots français viennent du texte du jeu, mais n’ont pas encore été saisis dans le jeu en français.'),
    ('Suchwörter aus dem deutschen Spieltext – noch nicht am Handy getestet',
     'Die Zeichenregeln (&amp; , ! -) wurden in der koreanischen Version getestet. Die deutschen Wörter stammen aus dem Text des Spiels, wurden aber noch nicht im deutschen Spiel eingegeben.'),
)
SL_NOTE = ('For Great League, add cp-1500&amp; in front of the result.', 'スーパーリーグなら結果の前に cp-1500&amp; を付けてください。',
           '超級聯盟的話，請在結果前面加上 cp-1500&amp; 。', 'Para la Liga Super Ball, añade cp-1500&amp; delante del resultado.',
           'Para a Grande Liga, adicione cp-1500&amp; antes do resultado.', 'Pour la Ligue Super, ajoutez cp-1500&amp; devant le résultat.',
           'Für die Superliga setze cp-1500&amp; vor das Ergebnis.')
# 미리보기 칸의 CP 글자: 그 언어 게임 표기(general_cp). 영어·일본어·중국어는 CP 그대로
CP_NAME = ('CP', 'CP', 'CP', 'PC', 'PC', 'PC', 'WP')

def post(src, li):
    note = '<div class="issue warn"><b>%s</b><div>%s</div></div>' % NOTE[li]
    src = src.replace('<div class="verdict" id="verdict" aria-live="polite"></div>', note + '\n      <div class="verdict" id="verdict" aria-live="polite"></div>')
    src = src.replace('SL_CP_NOTE', SL_NOTE[li])
    if CP_NAME[li] != 'CP':
        n0 = src.count('CP ${c.cp}')
        assert n0 == 2, 'CP 칸'
        src = src.replace('CP ${c.cp}', CP_NAME[li] + ' ${c.cp}')
    return src

# 자주 묻는 질문(FAQ) — 키워드는 그 언어 게임 문구(W)로
_S, _L, _D = W['shiny'], W['legend'], W['distance']
FAQ = {
    '<summary>이 검사기에는 무엇을 넣으면 되나요?</summary>': ('<summary>What do I put into this checker?</summary>', '<summary>このチェッカーには何を入れればいいですか？</summary>'),
    '<div>포켓몬고 보관함 검색창에 쓰는 검색어를 그대로 붙여넣으면 됩니다. 무슨 뜻인지 말로 풀어주고, 틀린 곳은 짚어서 고친 검색어를 복사할 수 있어요. 한국어판 게임에서 직접 쳐본 결과로 만들었습니다.</div>': (
        '<div>Paste a search string for the Pokémon GO storage search box as it is. It explains what the string means in plain words, points out mistakes and lets you copy a fixed version. The rules were tested by typing them into the Korean version of the game; the English keywords come from the game\'s text.</div>',
        '<div>ポケモンGOのボックス検索欄に入れる検索ワードをそのまま貼り付けてください。意味を言葉で説明し、間違いを指摘して、直した検索ワードをコピーできます。ルールは韓国語版のゲームで実際に入力して確かめ、日本語のキーワードはゲーム内テキストから取りました。</div>'),
    '<summary>포켓몬고 검색어에서 &amp; , ! - 기호는 무슨 뜻인가요?</summary>': ('<summary>What do &amp; , ! and - mean in a Pokémon GO search string?</summary>', '<summary>ポケモンGOの検索ワードで &amp; , ! - の記号はどういう意味ですか？</summary>'),
    '<div><code>&amp;</code>는 그리고, <code>,</code>는 또는, <code>!</code>는 바로 뒤 한 단어 빼고, 숫자 뒤 <code>-</code>는 이상입니다. 쉼표는 &amp;보다 먼저 묶이고, 괄호는 안 됩니다.</div>': (
        '<div><code>&amp;</code> means and, <code>,</code> means or, <code>!</code> excludes the one word right after it, and <code>-</code> after a number means "or more". Commas group before &amp;, and parentheses don\'t work.</div>',
        '<div><code>&amp;</code> は「かつ」、<code>,</code> は「または」、<code>!</code> はすぐ後ろの1語を除く、数字の後ろの <code>-</code> は「以上」です。カンマは&amp;より先にまとまり、かっこは使えません。</div>'),
    '<summary>!색이 다른,전설의 포켓몬 이라고 쓰면 왜 이로치 전설이 안 빠지나요?</summary>': (
        f'<summary>Why doesn\'t !{_S[0]},{_L[0]} exclude shiny legendaries?</summary>', f'<summary>!{_S[1]},{_L[1]} と書くと、なぜ色違いの伝説が除かれないのですか？</summary>'),
    '<div>느낌표는 바로 뒤 한 단어에만 붙어요. <code>!색이 다른,전설의 포켓몬</code> 은 "이로치 아님 또는 전설"로 읽혀서, 빼려던 게 도로 들어와요. 빼는 건 <code>!색이 다른&amp;!전설의 포켓몬</code> 처럼 하나씩 &amp;! 로 이으세요.</div>': (
        f'<div>An exclamation mark only applies to the one word right after it. <code>!{_S[0]},{_L[0]}</code> reads as "not shiny or legendary", so what you wanted to exclude comes back in. Exclude things one at a time with &amp;! , like <code>!{_S[0]}&amp;!{_L[0]}</code>.</div>',
        f'<div>びっくりマークはすぐ後ろの1語にしか付きません。<code>!{_S[1]},{_L[1]}</code> は「色違い以外 または 伝説のポケモン」と読まれるので、除きたいものが戻ってきます。除くものは <code>!{_S[1]}&amp;!{_L[1]}</code> のように1つずつ &amp;! でつないでください。</div>'),
    '<summary>거리100 과 거리100- 는 어떻게 다른가요?</summary>': (
        f'<summary>What is the difference between {_D[0]}100 and {_D[0]}100-?</summary>', f'<summary>{_D[1]}100 と {_D[1]}100- はどう違いますか？</summary>'),
    '<div>대시가 없으면 \'이내\'예요. <code>거리100</code> 은 100km 이내, <code>거리100-</code> 는 100km 이상입니다. 리모트 레이드로 잡은 포켓몬은 거리를 레이드한 체육관 위치로 재서, 멀리서 잡은 걸 찾으면 리모트 레이드 전설이 섞여요. 교환용이면 <code>&amp;!전설의 포켓몬</code> 을 붙이세요.</div>': (
        f'<div>No dash means \'within\'. <code>{_D[0]}100</code> means within 100 km, and <code>{_D[0]}100-</code> means 100 km or more. Pokémon caught in remote raids are measured from the raid Gym, so searching for far-away catches pulls in remote-raid legendaries. For trades, add <code>&amp;!{_L[0]}</code>.</div>',
        f'<div>ダッシュがないと「以内」です。<code>{_D[1]}100</code> は100km以内、<code>{_D[1]}100-</code> は100km以上です。リモートレイドで捕まえたポケモンはレイドしたジムの場所で距離を測るので、遠くで捕まえたものを探すとリモートレイドの伝説が混ざります。交換用なら <code>&amp;!{_L[1]}</code> を付けてください。</div>'),
}
# FAQ 5개 언어판 — FAQ와 같은 순서(질문, 답 × 4). {S} 이로치 {L} 전설 {D} 거리 키워드. 각 줄은 (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)
FAQ_MORE_ROWS = [
    ('<summary>這個檢查器要輸入什麼？</summary>', '<summary>¿Qué pongo en este comprobador?</summary>', '<summary>O que eu coloco neste verificador?</summary>',
     '<summary>Que faut-il saisir dans ce vérificateur ?</summary>', '<summary>Was gebe ich in diesen Prüfer ein?</summary>'),
    ('<div>把要用在Pokémon GO寶可夢盒搜尋欄的搜尋字串直接貼上就行。會用白話說明意思、指出錯誤，並可複製修正後的搜尋字串。規則已在韓文版遊戲中實際輸入確認；中文關鍵字取自遊戲內文字。</div>',
     '<div>Pega tal cual la cadena de búsqueda que usas en el buscador del almacenamiento de Pokémon GO. Te explica con palabras sencillas qué significa, señala los errores y te deja copiar una versión corregida. Las reglas se probaron escribiéndolas en la versión coreana del juego; las palabras clave en español vienen del texto del juego.</div>',
     '<div>Cole do jeito que está o texto de busca usado na busca do estoque do Pokémon GO. A ferramenta explica em palavras simples o que ele significa, aponta os erros e deixa você copiar uma versão corrigida. As regras foram testadas digitando na versão coreana do jogo; as palavras-chave em português vêm do texto do jogo.</div>',
     '<div>Collez telle quelle la chaîne de recherche utilisée dans la recherche du stockage de Pokémon GO. L’outil explique simplement ce qu’elle signifie, signale les erreurs et vous permet de copier une version corrigée. Les règles ont été testées en les saisissant dans la version coréenne du jeu ; les mots-clés français viennent du texte du jeu.</div>',
     '<div>Füge den Suchtext für die Suche in der Pokémon-Aufbewahrung von Pokémon GO einfach so ein, wie er ist. Das Tool erklärt in einfachen Worten, was er bedeutet, zeigt Fehler und lässt dich eine korrigierte Version kopieren. Die Regeln wurden durch Eintippen in der koreanischen Version des Spiels getestet; die deutschen Suchwörter stammen aus dem Spieltext.</div>'),
    ('<summary>Pokémon GO搜尋字串裡的 &amp; , ! - 符號是什麼意思？</summary>', '<summary>¿Qué significan &amp; , ! y - en una búsqueda de Pokémon GO?</summary>',
     '<summary>O que significam &amp; , ! e - em uma busca do Pokémon GO?</summary>', '<summary>Que signifient &amp; , ! et - dans une recherche Pokémon GO ?</summary>',
     '<summary>Was bedeuten &amp; , ! und - in einem Pokémon-GO-Suchtext?</summary>'),
    ('<div><code>&amp;</code> 是「而且」，<code>,</code> 是「或」，<code>!</code> 是排除緊接在後面的一個詞，數字後面的 <code>-</code> 是「以上」。逗號比&amp;先結合，括號不能用。</div>',
     '<div><code>&amp;</code> significa «y», <code>,</code> significa «o», <code>!</code> excluye la palabra que va justo detrás y <code>-</code> tras un número significa «o más». Las comas se agrupan antes que &amp;, y los paréntesis no funcionan.</div>',
     '<div><code>&amp;</code> significa "e", <code>,</code> significa "ou", <code>!</code> exclui a palavra logo depois dele, e <code>-</code> depois de um número significa "ou mais". As vírgulas se agrupam antes do &amp;, e parênteses não funcionam.</div>',
     '<div><code>&amp;</code> signifie « et », <code>,</code> signifie « ou », <code>!</code> exclut le mot qui le suit, et <code>-</code> après un nombre signifie « ou plus ». Les virgules se regroupent avant &amp;, et les parenthèses ne fonctionnent pas.</div>',
     '<div><code>&amp;</code> bedeutet „und“, <code>,</code> bedeutet „oder“, <code>!</code> schließt das eine Wort direkt dahinter aus, und <code>-</code> nach einer Zahl bedeutet „oder mehr“. Kommas werden vor &amp; zusammengefasst, Klammern funktionieren nicht.</div>'),
    ('<summary>為什麼寫 !{S},{L} 排除不了異色傳說？</summary>', '<summary>¿Por qué !{S},{L} no excluye a los legendarios variocolor?</summary>',
     '<summary>Por que !{S},{L} não exclui os lendários brilhantes?</summary>', '<summary>Pourquoi !{S},{L} n’exclut-il pas les légendaires chromatiques ?</summary>',
     '<summary>Warum schließt !{S},{L} schillernde Legendäre nicht aus?</summary>'),
    ('<div>驚嘆號只對緊接在後面的一個詞有效。<code>!{S},{L}</code> 會被讀成「非異色 或 傳說」，想排除的反而跑回來。要排除的請像 <code>!{S}&amp;!{L}</code> 這樣一個一個用 &amp;! 連接。</div>',
     '<div>La exclamación solo afecta a la palabra que va justo detrás. <code>!{S},{L}</code> se lee como «no variocolor o legendario», así que lo que querías excluir vuelve a entrar. Excluye las cosas de una en una con &amp;! , como <code>!{S}&amp;!{L}</code>.</div>',
     '<div>A exclamação só vale para a palavra logo depois dela. <code>!{S},{L}</code> é lido como "não brilhante ou lendário", então o que você queria excluir volta. Exclua um de cada vez com &amp;! , como <code>!{S}&amp;!{L}</code>.</div>',
     '<div>Le point d’exclamation ne s’applique qu’au mot qui le suit. <code>!{S},{L}</code> se lit « pas chromatique ou légendaire », donc ce que vous vouliez exclure revient. Excluez les éléments un par un avec &amp;! , comme <code>!{S}&amp;!{L}</code>.</div>',
     '<div>Ein Ausrufezeichen gilt nur für das eine Wort direkt dahinter. <code>!{S},{L}</code> wird als „nicht schillernd oder legendär“ gelesen – was du ausschließen wolltest, kommt also wieder herein. Schließe Dinge einzeln mit &amp;! aus, etwa <code>!{S}&amp;!{L}</code>.</div>'),
    ('<summary>{D}100 和 {D}100- 有什麼不同？</summary>', '<summary>¿En qué se diferencian {D}100 y {D}100-?</summary>',
     '<summary>Qual é a diferença entre {D}100 e {D}100-?</summary>', '<summary>Quelle est la différence entre {D}100 et {D}100- ?</summary>',
     '<summary>Was ist der Unterschied zwischen {D}100 und {D}100-?</summary>'),
    ('<div>沒有連字號就是「以內」。<code>{D}100</code> 是100km以內，<code>{D}100-</code> 是100km以上。在遠距團體戰捕捉的寶可夢，距離以團體戰的道館位置計算，所以搜尋在遠處捕捉的，會混進遠距團體戰的傳說寶可夢。交換用的話請加上 <code>&amp;!{L}</code>。</div>',
     '<div>Sin guion significa «dentro de». <code>{D}100</code> significa a 100 km o menos, y <code>{D}100-</code> significa 100 km o más. Los Pokémon capturados en incursiones remotas se miden desde el gimnasio de la incursión, así que al buscar capturas lejanas entran legendarios de incursiones remotas. Para intercambios, añade <code>&amp;!{L}</code>.</div>',
     '<div>Sem hífen significa "até". <code>{D}100</code> significa até 100 km, e <code>{D}100-</code> significa 100 km ou mais. Pokémon capturados em reides a distância são medidos a partir do ginásio da reide, então buscar capturas distantes traz lendários de reides a distância. Para trocas, adicione <code>&amp;!{L}</code>.</div>',
     '<div>Sans tiret, cela veut dire « dans un rayon de ». <code>{D}100</code> signifie à 100 km ou moins, et <code>{D}100-</code> signifie 100 km ou plus. Les Pokémon capturés en Raid à distance sont mesurés depuis l’Arène du Raid : chercher les captures lointaines fait donc remonter des légendaires de Raids à distance. Pour les échanges, ajoutez <code>&amp;!{L}</code>.</div>',
     '<div>Ohne Bindestrich heißt es „innerhalb“. <code>{D}100</code> heißt innerhalb von 100 km, <code>{D}100-</code> heißt 100 km oder mehr. Bei Pokémon aus Fern-Raids wird ab der Raid-Arena gemessen, deshalb bringt die Suche nach weit entfernten Fängen Legendäre aus Fern-Raids mit. Zum Tauschen ergänze <code>&amp;!{L}</code>.</div>'),
]
assert len(FAQ_MORE_ROWS) == len(FAQ)
FAQ_MORE = {ko: tuple(t.replace('{S}', _S[i]).replace('{L}', _L[i]).replace('{D}', _D[i]) for i, t in enumerate(row, start=2))
            for ko, row in zip(FAQ, FAQ_MORE_ROWS)}

TABLE = {
    '<h3>내 보관함이 이렇다면</h3>': ('<h3>If your storage looked like this</h3>', '<h3>ボックスがこうなら</h3>'),
    '"{all}마리 중 <b>{n}마리</b> 남아요"': ('"<b>{n}</b> of {all} left"', '"{all}匹中 <b>{n}匹</b> が残ります"'),
    '"미리보기에선 빼고 봤어요: {w}"': ('"Left out of this preview: {w}"', '"このプレビューでは除いて見ました：{w}"'),
    '>이 결과 링크 복사<': ('>Copy link to this result<', '>この結果のリンクをコピー<'),
    '>도구함</a>': ('>Tools</a>', '>ツール</a>'),
    '<title>이로치수집가 검색어 검사기</title>': ('<title>Search String Checker · Shiny Collector Tools</title>', '<title>検索ワードチェッカー · 色違いコレクター</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>Shiny Collector</b> Tools', 'ポケモンGO <b>色違いコレクター</b> ツール'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>Shiny Collector</b>', 'ポケモンGO <b>色違いコレクター</b>'),
    '<span class="here">박스 검색어</span>': ('<span class="here">Storage search</span>', '<span class="here">ボックス検索</span>'),
    '<h1>검색어 검사기</h1>': ('<h1>Search String Checker</h1>', '<h1>検索ワードチェッカー</h1>'),
    '내 검색어, 제대로 쓴 걸까?': ('Is my search string right?', '自分の検索ワード、合ってる？'),
    '>검색어</label>': ('>Search string</label>', '>検索ワード</label>'),
    '<h3>이렇게 읽혀요</h3>': ('<h3>How it reads</h3>', '<h3>こう読まれます</h3>'),
    '"더 보기"': ('"More"', '"もっと見る"'),
    '<b>검색어, 영상으로 보기</b><span>9,168마리 박스가 한 줄로 2,003마리가 되는 과정</span>': ('<b>Watch the video (Korean)</b><span>How one line takes a 9,168-Pokémon storage down to 2,003</span>', '<b>動画で見る（韓国語）</b><span>9,168匹のボックスが1行で2,003匹になるまで</span>'),
    '<b>한 장으로 보는 검색어</b><span>블로그에서 저장해 두고 보기</span>': ('<b>Search strings on one page (Korean)</b><span>Save it from the blog</span>', '<b>1枚で見る検索ワード（韓国語）</b><span>ブログで保存して見る</span>'),
    '>상황별 레시피<': ('>Recipes<', '>場面別レシピ<'),
    '지금 뭐 하려고요?': ('What are you about to do?', '今から何をしますか？'),
    '순서대로 복사해서 쓰세요. 한 번 쓴 건 최근 검색을 길게 눌러 즐겨찾기로 저장해 두면 다음부터 편합니다.': ('Copy them in order. Long-press a recent search to save it as a favorite, and next time is easier.', '順番にコピーして使ってください。一度使ったものは最近の検索を長押ししてお気に入りに保存すると次から楽です。'),
    '>직접 만들기<': ('>Build your own<', '>自分で作る<'),
    '눌러서 조립하기': ('Tap to build', 'タップで組み立て'),
    '고르면 바로 아래에 검색어가 만들어져요. 쉼표·느낌표·대시는 알아서 맞춰 드립니다.': ('Your search string appears right below as you choose. Commas, exclamation marks and dashes are handled for you.', '選ぶとすぐ下に検索ワードができます。カンマ・びっくりマーク・ダッシュは自動で合わせます。'),
    '보여줄 평가<span>아무것도 안 고르면 전체</span>': ('Appraisal to show<span>none chosen = all</span>', '表示する評価<span>何も選ばなければ全部</span>'),
    '빼고 볼 것<span>하나씩 느낌표가 붙어요</span>': ('Exclude<span>each gets its own exclamation mark</span>', '除くもの<span>1つずつびっくりマークが付きます</span>'),
    '진화 · 기술 조건<span>고른 건 모두 만족해야 나와요</span>': ('Evolution conditions<span>all chosen must match</span>', '進化の条件<span>選んだものをすべて満たすものだけ</span>'),
    'CP · 잡은 지 며칠<span>한쪽만 적어도 돼요</span>': ('CP · days since caught<span>one side is enough</span>', 'CP · 捕まえてからの日数<span>片方だけでもOK</span>'),
    '>최소 CP<': ('>Min CP<', '>最小CP<'), '>최대 CP<': ('>Max CP<', '>最大CP<'),
    '>최소 일수<': ('>Min days<', '>最小日数<'), '>최대 일수<': ('>Max days<', '>最大日数<'),
    'placeholder="예: ': ('placeholder="e.g. ', 'placeholder="例: '),
    '일수 0 = 오늘(24시간 안). 최대 CP 1500 = 슈퍼리그, 2500 = 하이퍼리그.': ('Days 0 = today (within 24 hours). Max CP 1500 = Great League, 2500 = Ultra League.', '日数0 = 今日（24時間以内）。最大CP 1500 = スーパーリーグ、2500 = ハイパーリーグ。'),
    '잡은 해<span>하나만</span>': ('Year caught<span>one only</span>', '捕まえた年<span>1つだけ</span>'),
    '잡은 곳 거리<span>대시는 숫자 뒤 = 이상</span>': ('Distance from where caught<span>dash after the number = or more</span>', '捕まえた場所の距離<span>数字の後ろのダッシュ = 以上</span>'),
    '>복사<': ('>Copy<', '>コピー<'),
    '↺ 초기화': ('↺ Reset', '↺ リセット'),
    '리모트 레이드로 잡은 포켓몬은 거리를 레이드한 체육관 위치로 잽니다. 거리 검색엔 ': ('Pokémon caught in remote raids are measured from the raid Gym. For distance searches, also exclude ', 'リモートレイドで捕まえたポケモンは、レイドしたジムの場所で距離を測ります。距離検索では '),
    '도 빼 두면 편해요.': (' to make it easier.', ' も除いておくと便利です。'),
    '>배틀리그<': ('>GO Battle League<', '>バトルリーグ<'),
    '평가 막대로 고르기': ('Pick with appraisal bars', '評価バーで選ぶ'),
    '게임 평가 화면처럼 칸을 누르세요. 누른 구간에 들어가는 포켓몬만 나오는 검색어가 만들어집니다.': ('Tap the bars like the in-game appraisal. You get a search string that shows only Pokémon in the ranges you tapped.', 'ゲームの評価画面のようにバーを押してください。押した区間に入るポケモンだけが出る検索ワードができます。'),
    '<b>개체값 구간</b>': ('<b>IV ranges</b>', '<b>個体値の区間</b>'),
    '<div class="lab">공격 <em>': ('<div class="lab">Attack <em>', '<div class="lab">こうげき <em>'),
    '<div class="lab">방어 <em>': ('<div class="lab">Defense <em>', '<div class="lab">ぼうぎょ <em>'),
    '<div class="lab">체력 <em>': ('<div class="lab">HP <em>', '<div class="lab">HP <em>'),
    '>배틀리그 엄격<': ('>PvP strict<', '>リーグ厳しめ<'), '>배틀리그 넓게<': ('>PvP wide<', '>リーグ広め<'),
    '>100개체<': ('>100% IV<', '>個体値100<'), '>0개체<': ('>0% IV<', '>個体値0<'),
    '공격이 낮을수록 CP 상한 안에서 레벨을 더 올릴 수 있어요. ': ('The lower the Attack, the higher the level you can reach under a CP cap. ', 'こうげきが低いほど、CP上限の中でレベルを上げられます。'),
    '기호는 네 개': ('Just four symbols', '記号は4つ'),
    '쉼표는 &amp;보다 먼저 묶이고, 괄호는 안 됩니다.': ('Commas group before &amp;, and parentheses don\'t work.', 'カンマは&amp;より先にまとまり、かっこは使えません。'),
    '<span>그리고</span>': ('<span>and</span>', '<span>かつ</span>'),
    '<span>또는</span>': ('<span>or</span>', '<span>または</span>'),
    '<span>바로 뒤 한 단어 빼고</span>': ('<span>exclude the next word</span>', '<span>すぐ後ろの1語を除く</span>'),
    '<span>숫자 뒤 = 이상</span>': ('<span>after a number = or more</span>', '<span>数字の後ろ = 以上</span>'),
    '기호 하나면 <em>이로치 전설</em>이 <strong>보낼 목록</strong>에': ('One symbol, and your <em>shiny legendaries</em> end up in the <strong>transfer list</strong>', '記号ひとつで<em>色違いの伝説</em>が<strong>送るリスト</strong>に'),
    '어디서 가져온 검색어든 붙여넣어 보세요. 무슨 뜻인지 말로 풀어주고, 틀린 곳은 짚어서 고친 걸 복사해 드립니다. 한국어판 게임에서 직접 쳐본 결과로 만들었어요.': (
        'Paste a search string from anywhere. It explains what it means in plain words, points out mistakes and gives you a fixed version to copy. The rules were tested by typing them into the Korean version of the game; the English keywords come from the game\'s text.',
        'どこで見つけた検索ワードでも貼り付けてみてください。意味を言葉で説明し、間違いを指摘して直したものをコピーできます。ルールは韓国語版のゲームで実際に入力して確かめ、日本語のキーワードはゲーム内テキストから取りました。'),
    '한국어판에서 직접 확인 (2026.9.19). 결합 규칙 Pokémon GO Wiki · 교환 사탕 Bulbapedia·Pokétory · 반짝반짝 확정 Pokétory·pogoalley. 게임 업데이트로 검색어가 바뀔 수 있어요.': (
        'Rules checked in the Korean version (Sep 19, 2026); English keywords from the game\'s text, not yet tested on a phone. Combining rules: Pokémon GO Wiki · trade Candy: Bulbapedia, Pokétory · guaranteed lucky: Pokétory, pogoalley. Search keywords may change with game updates.',
        'ルールは韓国語版で確認（2026.9.19）、日本語キーワードはゲーム内テキストから（スマホ未確認）。組み合わせルール Pokémon GO Wiki · 交換のアメ Bulbapedia・Pokétory · キラ確定 Pokétory・pogoalley。ゲームのアップデートで検索ワードが変わることがあります。'),
}
# 새 언어 5개: (중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어). TABLE의 모든 키가 있어야 한다
# 게임 용어는 게임 문구 그대로(聯盟·Liga·Ligue 이름, PC/WP, 道館/Gimnasio/Arène/Arena 등). 채널 이름 번역은 다른 도구와 맞출 것
MORE = {
    '<h3>내 보관함이 이렇다면</h3>': ('<h3>假如你的寶可夢盒長這樣</h3>', '<h3>Si tu almacenamiento fuera así</h3>', '<h3>Se o seu estoque fosse assim</h3>', '<h3>Si votre stockage ressemblait à ça</h3>', '<h3>Wenn deine Aufbewahrung so aussähe</h3>'),
    '"{all}마리 중 <b>{n}마리</b> 남아요"': ('"{all}隻中剩下 <b>{n}隻</b>"', '"Quedan <b>{n}</b> de {all}"', '"Sobram <b>{n}</b> de {all}"', '"Il en reste <b>{n}</b> sur {all}"', '"<b>{n}</b> von {all} bleiben übrig"'),
    '"미리보기에선 빼고 봤어요: {w}"': ('"這個預覽先略過：{w}"', '"No se ha tenido en cuenta en esta vista previa: {w}"', '"Ficou de fora desta prévia: {w}"', '"Ignoré dans cet aperçu : {w}"', '"In dieser Vorschau nicht berücksichtigt: {w}"'),
    '>이 결과 링크 복사<': ('>複製這個結果的連結<', '>Copiar enlace al resultado<', '>Copiar link do resultado<', '>Copier le lien du résultat<', '>Link zum Ergebnis kopieren<'),
    '>도구함</a>': ('>工具箱</a>', '>Herramientas</a>', '>Ferramentas</a>', '>Outils</a>', '>Tools</a>'),
    '<title>이로치수집가 검색어 검사기</title>': ('<title>搜尋字串檢查器 · 異色收藏家</title>', '<title>Comprobador de búsquedas · Shiny Collector</title>', '<title>Verificador de buscas · Shiny Collector</title>',
                                       '<title>Vérificateur de recherche · Shiny Collector</title>', '<title>Suchtext-Prüfer · Shiny Collector</title>'),
    '포켓몬고 <b>이로치 수집가</b> 도구함': ('Pokémon GO <b>異色收藏家</b> 工具箱', 'Herramientas <b>Shiny Collector</b>', 'Ferramentas <b>Shiny Collector</b>',
                                 'Outils <b>Shiny Collector</b>', '<b>Shiny Collector</b> Tools'),
    '포켓몬고 <b>이로치 수집가</b>': ('Pokémon GO <b>異色收藏家</b>', 'Pokémon GO <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b>',
                             'Pokémon GO <b>Shiny Collector</b>', 'Pokémon GO <b>Shiny Collector</b>'),
    '<span class="here">박스 검색어</span>': ('<span class="here">寶可夢盒搜尋</span>', '<span class="here">Búsqueda</span>', '<span class="here">Busca</span>', '<span class="here">Recherche</span>', '<span class="here">Suche</span>'),
    '<h1>검색어 검사기</h1>': ('<h1>搜尋字串檢查器</h1>', '<h1>Comprobador de búsquedas</h1>', '<h1>Verificador de buscas</h1>', '<h1>Vérificateur de recherche</h1>', '<h1>Suchtext-Prüfer</h1>'),
    '내 검색어, 제대로 쓴 걸까?': ('我的搜尋字串寫對了嗎？', '¿Está bien escrita mi búsqueda?', 'Minha busca está certa?', 'Ma recherche est-elle correcte ?', 'Ist mein Suchtext richtig?'),
    '>검색어</label>': ('>搜尋字串</label>', '>Cadena de búsqueda</label>', '>Texto de busca</label>', '>Chaîne de recherche</label>', '>Suchtext</label>'),
    '<h3>이렇게 읽혀요</h3>': ('<h3>這樣解讀</h3>', '<h3>Cómo se lee</h3>', '<h3>Como é lido</h3>', '<h3>Comment elle se lit</h3>', '<h3>So wird es gelesen</h3>'),
    '"더 보기"': ('"更多"', '"Más"', '"Mais"', '"Plus"', '"Mehr"'),
    '<b>검색어, 영상으로 보기</b><span>9,168마리 박스가 한 줄로 2,003마리가 되는 과정</span>': (
        '<b>看影片（韓文）</b><span>9,168隻的寶可夢盒如何用一行變成2,003隻</span>',
        '<b>Ver el vídeo (en coreano)</b><span>Cómo una línea deja un almacenamiento de 9168 Pokémon en 2003</span>',
        '<b>Ver o vídeo (em coreano)</b><span>Como uma linha reduz um estoque de 9.168 Pokémon para 2.003</span>',
        '<b>Voir la vidéo (en coréen)</b><span>Comment une ligne fait passer un stockage de 9 168 Pokémon à 2 003</span>',
        '<b>Video ansehen (Koreanisch)</b><span>Wie eine Zeile eine Aufbewahrung von 9.168 Pokémon auf 2.003 bringt</span>'),
    '<b>한 장으로 보는 검색어</b><span>블로그에서 저장해 두고 보기</span>': (
        '<b>一張圖看懂搜尋字串（韓文）</b><span>在部落格存起來看</span>', '<b>Las búsquedas en una página (en coreano)</b><span>Guárdala desde el blog</span>',
        '<b>As buscas em uma página (em coreano)</b><span>Salve pelo blog</span>', '<b>Les recherches en une page (en coréen)</b><span>À enregistrer depuis le blog</span>',
        '<b>Suchtexte auf einer Seite (Koreanisch)</b><span>Im Blog speichern</span>'),
    '>상황별 레시피<': ('>情境配方<', '>Recetas<', '>Receitas<', '>Recettes<', '>Rezepte<'),
    '지금 뭐 하려고요?': ('現在要做什麼？', '¿Qué vas a hacer ahora?', 'O que você vai fazer agora?', 'Que voulez-vous faire ?', 'Was hast du gerade vor?'),
    '순서대로 복사해서 쓰세요. 한 번 쓴 건 최근 검색을 길게 눌러 즐겨찾기로 저장해 두면 다음부터 편합니다.': (
        '請依序複製使用。用過的字串，長按最近的搜尋存成我的最愛，下次就方便了。',
        'Cópialas en orden. Mantén pulsada una búsqueda reciente para guardarla como favorita y la próxima vez será más fácil.',
        'Copie na ordem. Toque e segure uma busca recente para salvá-la como favorita, e da próxima vez fica mais fácil.',
        'Copiez-les dans l’ordre. Appuyez longuement sur une recherche récente pour l’enregistrer en favori : ce sera plus simple la prochaine fois.',
        'Kopiere sie der Reihe nach. Drücke lange auf eine letzte Suche, um sie als Favorit zu speichern – beim nächsten Mal geht es schneller.'),
    '>직접 만들기<': ('>自己組<', '>Crea la tuya<', '>Monte a sua<', '>Créer la vôtre<', '>Selbst bauen<'),
    '눌러서 조립하기': ('點選組合', 'Toca para montar', 'Toque para montar', 'Touchez pour assembler', 'Antippen und zusammenbauen'),
    '고르면 바로 아래에 검색어가 만들어져요. 쉼표·느낌표·대시는 알아서 맞춰 드립니다.': (
        '選了之後，搜尋字串會立刻出現在下方。逗號、驚嘆號、連字號會自動處理。',
        'La cadena de búsqueda aparece justo debajo según eliges. Las comas, exclamaciones y guiones se ponen solos.',
        'O texto de busca aparece logo abaixo conforme você escolhe. Vírgulas, exclamações e hifens são colocados automaticamente.',
        'La chaîne de recherche apparaît juste en dessous au fil de vos choix. Virgules, points d’exclamation et tirets sont gérés pour vous.',
        'Der Suchtext entsteht direkt darunter, während du auswählst. Kommas, Ausrufezeichen und Bindestriche werden automatisch gesetzt.'),
    '보여줄 평가<span>아무것도 안 고르면 전체</span>': ('要顯示的評價<span>都不選＝全部</span>', 'Valoración que mostrar<span>ninguna = todas</span>', 'Avaliação a mostrar<span>nenhuma = todas</span>',
                                        'Évaluation à afficher<span>aucune = toutes</span>', 'Bewertung anzeigen<span>nichts gewählt = alle</span>'),
    '빼고 볼 것<span>하나씩 느낌표가 붙어요</span>': ('要排除的<span>每個都會加上驚嘆號</span>', 'Excluir<span>cada uno lleva su exclamación</span>', 'Excluir<span>cada um ganha sua exclamação</span>',
                                       'Exclure<span>chacun reçoit son point d’exclamation</span>', 'Ausschließen<span>jedes bekommt ein eigenes Ausrufezeichen</span>'),
    '진화 · 기술 조건<span>고른 건 모두 만족해야 나와요</span>': ('進化條件<span>選的要全部符合</span>', 'Condiciones de evolución<span>deben cumplirse todas</span>', 'Condições de evolução<span>todas precisam valer</span>',
                                              'Conditions d’évolution<span>toutes doivent être remplies</span>', 'Entwicklungsbedingungen<span>alle müssen zutreffen</span>'),
    'CP · 잡은 지 며칠<span>한쪽만 적어도 돼요</span>': ('CP · 捕捉後天數<span>只填一邊也可以</span>', 'PC · días desde la captura<span>basta con un lado</span>', 'PC · dias desde a captura<span>um lado já basta</span>',
                                          'PC · jours depuis la capture<span>un seul côté suffit</span>', 'WP · Tage seit dem Fang<span>eine Seite genügt</span>'),
    '>최소 CP<': ('>最低CP<', '>PC mín.<', '>PC mín.<', '>PC min<', '>WP min.<'), '>최대 CP<': ('>最高CP<', '>PC máx.<', '>PC máx.<', '>PC max<', '>WP max.<'),
    '>최소 일수<': ('>最少天數<', '>Días mín.<', '>Dias mín.<', '>Jours min<', '>Tage min.<'), '>최대 일수<': ('>最多天數<', '>Días máx.<', '>Dias máx.<', '>Jours max<', '>Tage max.<'),
    'placeholder="예: ': ('placeholder="例：', 'placeholder="p. ej. ', 'placeholder="ex.: ', 'placeholder="ex. : ', 'placeholder="z. B. '),
    '일수 0 = 오늘(24시간 안). 최대 CP 1500 = 슈퍼리그, 2500 = 하이퍼리그.': (
        '天數 0 = 今天（24小時內）。最高CP 1500 = 超級聯盟，2500 = 高級聯盟。',
        'Días 0 = hoy (últimas 24 horas). PC máx. 1500 = Liga Super Ball, 2500 = Liga Ultra Ball.',
        'Dias 0 = hoje (últimas 24 horas). PC máx. 1500 = Grande Liga, 2500 = Ultra-liga.',
        'Jours 0 = aujourd’hui (dans les 24 heures). PC max 1500 = Ligue Super, 2500 = Ligue Hyper.',
        'Tage 0 = heute (innerhalb von 24 Stunden). WP max. 1500 = Superliga, 2500 = Hyperliga.'),
    '잡은 해<span>하나만</span>': ('捕捉年份<span>只能選一個</span>', 'Año de captura<span>solo uno</span>', 'Ano da captura<span>só um</span>', 'Année de capture<span>un seul choix</span>', 'Fangjahr<span>nur eins</span>'),
    '잡은 곳 거리<span>대시는 숫자 뒤 = 이상</span>': ('捕捉地點的距離<span>數字後的連字號＝以上</span>', 'Distancia al lugar de captura<span>guion tras el número = o más</span>',
                                        'Distância do local de captura<span>hífen depois do número = ou mais</span>', 'Distance du lieu de capture<span>tiret après le nombre = ou plus</span>',
                                        'Entfernung zum Fangort<span>Bindestrich nach der Zahl = oder mehr</span>'),
    '>복사<': ('>複製<', '>Copiar<', '>Copiar<', '>Copier<', '>Kopieren<'),
    '↺ 초기화': ('↺ 重設', '↺ Restablecer', '↺ Limpar', '↺ Réinitialiser', '↺ Zurücksetzen'),
    '리모트 레이드로 잡은 포켓몬은 거리를 레이드한 체육관 위치로 잽니다. 거리 검색엔 ': (
        '在遠距團體戰捕捉的寶可夢，距離是以團體戰的道館位置計算。用距離搜尋時，把 ',
        'Los Pokémon capturados en incursiones remotas se miden desde el gimnasio de la incursión. En las búsquedas por distancia, excluye también ',
        'Pokémon capturados em reides a distância são medidos a partir do ginásio da reide. Nas buscas por distância, exclua também ',
        'Les Pokémon capturés en Raid à distance sont mesurés depuis l’Arène du Raid. Pour les recherches par distance, excluez aussi ',
        'Bei Pokémon aus Fern-Raids wird die Entfernung ab der Raid-Arena gemessen. Schließe bei Entfernungssuchen am besten auch '),
    '도 빼 두면 편해요.': (' 也排除會比較方便。', ' y te será más cómodo.', ' para facilitar.', ' : ce sera plus pratique.', ' aus.'),
    '>배틀리그<': ('>GO對戰聯盟<', '>Liga Combates GO<', '>Liga de Batalha GO<', '>Ligue Combat GO<', '>GO-Kampfliga<'),
    '평가 막대로 고르기': ('用評價長條選', 'Elige con las barras de valoración', 'Escolha pelas barras de avaliação', 'Choisir avec les barres d’évaluation', 'Mit Bewertungsbalken wählen'),
    '게임 평가 화면처럼 칸을 누르세요. 누른 구간에 들어가는 포켓몬만 나오는 검색어가 만들어집니다.': (
        '像遊戲的評價畫面一樣點選長條。會產生只顯示落在所選區間內寶可夢的搜尋字串。',
        'Toca las barras como en la valoración del juego. Obtendrás una cadena de búsqueda que solo muestra los Pokémon dentro de los tramos que toques.',
        'Toque nas barras como na avaliação do jogo. Você recebe um texto de busca que mostra só os Pokémon dentro das faixas tocadas.',
        'Touchez les barres comme dans l’évaluation du jeu. Vous obtenez une chaîne de recherche qui n’affiche que les Pokémon situés dans les tranches choisies.',
        'Tippe die Balken an wie in der Bewertung im Spiel. Du erhältst einen Suchtext, der nur Pokémon in den gewählten Bereichen zeigt.'),
    '<b>개체값 구간</b>': ('<b>個體值區間</b>', '<b>Tramos de IV</b>', '<b>Faixas de IV</b>', '<b>Tranches d’IV</b>', '<b>IV-Bereiche</b>'),
    '<div class="lab">공격 <em>': ('<div class="lab">攻擊 <em>', '<div class="lab">Ataque <em>', '<div class="lab">Ataque <em>', '<div class="lab">Attaque <em>', '<div class="lab">Angriff <em>'),
    '<div class="lab">방어 <em>': ('<div class="lab">防禦 <em>', '<div class="lab">Defensa <em>', '<div class="lab">Defesa <em>', '<div class="lab">Défense <em>', '<div class="lab">Verteidigung <em>'),
    '<div class="lab">체력 <em>': ('<div class="lab">HP <em>', '<div class="lab">PS <em>', '<div class="lab">PS <em>', '<div class="lab">PV <em>', '<div class="lab">KP <em>'),
    '>배틀리그 엄격<': ('>聯盟嚴格<', '>PvP estricto<', '>PvP rigoroso<', '>PvP strict<', '>PvP streng<'),
    '>배틀리그 넓게<': ('>聯盟放寬<', '>PvP amplio<', '>PvP amplo<', '>PvP large<', '>PvP weit<'),
    '>100개체<': ('>個體值100<', '>IV 100 %<', '>IV 100%<', '>IV 100 %<', '>100 % IV<'), '>0개체<': ('>個體值0<', '>IV 0 %<', '>IV 0%<', '>IV 0 %<', '>0 % IV<'),
    '공격이 낮을수록 CP 상한 안에서 레벨을 더 올릴 수 있어요. ': (
        '攻擊越低，在CP上限內能升到的等級越高。', 'Cuanto más bajo el Ataque, más nivel puedes alcanzar dentro de un límite de PC. ',
        'Quanto menor o Ataque, maior o nível que você alcança dentro de um limite de PC. ',
        'Plus l’Attaque est basse, plus le niveau atteignable sous une limite de PC est élevé. ',
        'Je niedriger der Angriff, desto höher das Level innerhalb einer WP-Grenze. '),
    '기호는 네 개': ('符號只有四個', 'Solo cuatro símbolos', 'Só quatro símbolos', 'Seulement quatre symboles', 'Nur vier Zeichen'),
    '쉼표는 &amp;보다 먼저 묶이고, 괄호는 안 됩니다.': ('逗號比&amp;先結合，括號不能用。', 'Las comas se agrupan antes que &amp;, y los paréntesis no funcionan.',
                                       'As vírgulas se agrupam antes do &amp;, e parênteses não funcionam.', 'Les virgules se regroupent avant &amp;, et les parenthèses ne fonctionnent pas.',
                                       'Kommas werden vor &amp; zusammengefasst, Klammern funktionieren nicht.'),
    '<span>그리고</span>': ('<span>而且</span>', '<span>y</span>', '<span>e</span>', '<span>et</span>', '<span>und</span>'),
    '<span>또는</span>': ('<span>或</span>', '<span>o</span>', '<span>ou</span>', '<span>ou</span>', '<span>oder</span>'),
    '<span>바로 뒤 한 단어 빼고</span>': ('<span>排除後面一個詞</span>', '<span>excluye la palabra siguiente</span>', '<span>exclui a palavra seguinte</span>', '<span>exclut le mot suivant</span>', '<span>schließt das nächste Wort aus</span>'),
    '<span>숫자 뒤 = 이상</span>': ('<span>數字後＝以上</span>', '<span>tras un número = o más</span>', '<span>depois do número = ou mais</span>', '<span>après un nombre = ou plus</span>', '<span>nach einer Zahl = oder mehr</span>'),
    '기호 하나면 <em>이로치 전설</em>이 <strong>보낼 목록</strong>에': (
        '一個符號，<em>異色傳說</em>就進了<strong>傳送清單</strong>',
        'Un símbolo, y tus <em>legendarios variocolor</em> acaban en la <strong>lista de transferencia</strong>',
        'Um símbolo, e seus <em>lendários brilhantes</em> vão parar na <strong>lista de transferência</strong>',
        'Un symbole, et vos <em>légendaires chromatiques</em> finissent dans la <strong>liste de transfert</strong>',
        'Ein Zeichen, und deine <em>schillernden Legendären</em> landen in der <strong>Verschick-Liste</strong>'),
    '어디서 가져온 검색어든 붙여넣어 보세요. 무슨 뜻인지 말로 풀어주고, 틀린 곳은 짚어서 고친 걸 복사해 드립니다. 한국어판 게임에서 직접 쳐본 결과로 만들었어요.': (
        '不管哪裡找來的搜尋字串，貼上來試試。會用白話說明意思、指出錯誤，並提供修正版讓你複製。規則已在韓文版遊戲中實際輸入確認；中文關鍵字取自遊戲內文字。',
        'Pega una cadena de búsqueda de donde sea. Te explica con palabras sencillas qué significa, señala los errores y te da una versión corregida para copiar. Las reglas se probaron escribiéndolas en la versión coreana del juego; las palabras clave en español vienen del texto del juego.',
        'Cole um texto de busca de qualquer lugar. A ferramenta explica em palavras simples o que ele significa, aponta os erros e entrega uma versão corrigida para copiar. As regras foram testadas digitando na versão coreana do jogo; as palavras-chave em português vêm do texto do jogo.',
        'Collez une chaîne de recherche trouvée n’importe où. L’outil explique simplement ce qu’elle signifie, signale les erreurs et vous donne une version corrigée à copier. Les règles ont été testées en les saisissant dans la version coréenne du jeu ; les mots-clés français viennent du texte du jeu.',
        'Füge einen Suchtext von irgendwoher ein. Das Tool erklärt in einfachen Worten, was er bedeutet, zeigt Fehler und gibt dir eine korrigierte Version zum Kopieren. Die Regeln wurden durch Eintippen in der koreanischen Version des Spiels getestet; die deutschen Suchwörter stammen aus dem Spieltext.'),
    '한국어판에서 직접 확인 (2026.9.19). 결합 규칙 Pokémon GO Wiki · 교환 사탕 Bulbapedia·Pokétory · 반짝반짝 확정 Pokétory·pogoalley. 게임 업데이트로 검색어가 바뀔 수 있어요.': (
        '規則已在韓文版確認（2026.9.19）；中文關鍵字取自遊戲內文字，尚未在手機上實測。組合規則 Pokémon GO Wiki · 交換糖果 Bulbapedia、Pokétory · 亮晶晶確定 Pokétory、pogoalley。搜尋關鍵字可能隨遊戲更新而改變。',
        'Reglas comprobadas en la versión coreana (19 sep 2026); palabras clave en español tomadas del texto del juego, aún sin probar en un móvil. Reglas de combinación: Pokémon GO Wiki · caramelos de intercambio: Bulbapedia, Pokétory · con suerte garantizado: Pokétory, pogoalley. Las palabras clave pueden cambiar con las actualizaciones del juego.',
        'Regras conferidas na versão coreana (19 set 2026); palavras-chave em português tiradas do texto do jogo, ainda não testadas no celular. Regras de combinação: Pokémon GO Wiki · doces de troca: Bulbapedia, Pokétory · sortudo garantido: Pokétory, pogoalley. As palavras-chave podem mudar com as atualizações do jogo.',
        'Règles vérifiées dans la version coréenne (19 sept. 2026) ; mots-clés français tirés du texte du jeu, pas encore testés sur téléphone. Règles de combinaison : Pokémon GO Wiki · Bonbons d’échange : Bulbapedia, Pokétory · Chanceux garanti : Pokétory, pogoalley. Les mots-clés peuvent changer avec les mises à jour du jeu.',
        'Regeln in der koreanischen Version geprüft (19.09.2026); deutsche Suchwörter aus dem Spieltext, noch nicht am Handy getestet. Kombinationsregeln: Pokémon GO Wiki · Tausch-Bonbons: Bulbapedia, Pokétory · Glücks-Pokémon garantiert: Pokétory, pogoalley. Suchwörter können sich mit Spiel-Updates ändern.'),
}
DESC = ('Pokémon GO search string checker: paste a search string to see what it means, catch mistakes, and build strings for storage cleanup, trades and GO Battle League.',
        'ポケモンGOの検索ワードチェッカー。検索ワードを貼り付けると意味を説明し、間違いを直します。ボックス整理・交換・バトルリーグ用の検索ワードも作れます。',
        'Pokémon GO搜尋字串檢查器：貼上搜尋字串就會說明意思、找出錯誤，還能組出整理寶可夢盒、交換、GO對戰聯盟用的搜尋字串。',
        'Comprobador de búsquedas de Pokémon GO: pega una cadena de búsqueda para ver qué significa, detectar errores y crear cadenas para ordenar el almacenamiento, intercambiar y la Liga Combates GO.',
        'Verificador de buscas do Pokémon GO: cole um texto de busca para ver o que ele significa, achar erros e montar buscas para organizar o estoque, trocar e jogar a Liga de Batalha GO.',
        'Vérificateur de recherche Pokémon GO : collez une chaîne de recherche pour voir ce qu’elle signifie, repérer les erreurs et créer des chaînes pour trier le stockage, les échanges et la Ligue Combat GO.',
        'Suchtext-Prüfer für Pokémon GO: Suchtext einfügen, Bedeutung sehen, Fehler finden und Suchtexte für Aufräumen, Tauschen und die GO-Kampfliga bauen.')
TABLE.update(FAQ)
MORE.update(FAQ_MORE)
