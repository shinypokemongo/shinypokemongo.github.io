# 첫 화면 5개 언어판(zh es pt fr de) 만들기 + 8개 언어 첫 화면의 언어 고르기·hreflang 맞추기 (2026-11-28)
# 영어 첫 화면(en/index.html)을 틀로 삼아 문구만 바꾼다. 카드의 도구 이름은 그 언어 도구 페이지의 <h1>을 그대로 읽어 온다(도구 페이지와 이름이 어긋나지 않게).
# 사용: python -X utf8 _첫화면_새언어.py   (도구별 새 언어판을 다 만든 뒤에 돌릴 것)
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from _언어 import NAMES, HREFLANG
SITE = 'https://shinypokemongo.github.io'
ALL = ['ko', 'en', 'ja', 'zh', 'es', 'pt', 'fr', 'de']
NEW = ['zh', 'es', 'pt', 'fr', 'de']
LOCALE = {'zh': 'zh_TW', 'es': 'es_ES', 'pt': 'pt_BR', 'fr': 'fr_FR', 'de': 'de_DE'}
TOOLS = ['search', 'showcase', 'pick', 'powerup', 'mega', 'research', 'legacy', 'bg', 'trade', 'damage', 'circle', 'shop']

# 영어 카드 설명 → 각 언어 (도구 이름은 도구 페이지 h1에서)
DESC = {
 'search':   ('貼上搜尋字串就能看懂意思，並修正錯誤後複製', 'Pega una cadena de búsqueda para ver qué significa, corregir errores y copiarla', 'Cole um termo de busca para ver o que significa, corrigir erros e copiar', 'Collez une recherche pour voir ce qu’elle veut dire, corriger les erreurs et la copier', 'Suchbegriff einfügen, Bedeutung sehen, Fehler korrigieren und kopieren'),
 'showcase': ('輸入身高、體重和個體值，看看能拿幾分', 'Introduce altura, peso y PS/IV para ver la puntuación', 'Insira altura, peso e IVs para ver a pontuação', 'Entrez la taille, le poids et les IV pour voir le score', 'Größe, Gewicht und IVs eingeben und die Punktzahl sehen'),
 'pick':     ('比較同一種寶可夢的個體值，以進化後的樣子判斷，也能用屬性或招式搜尋', 'Compara los IV del mismo Pokémon, juzgados en su forma evolucionada; busca también por tipo o ataque', 'Compare os IVs do mesmo Pokémon, avaliados na forma evoluída; busque também por tipo ou ataque', 'Comparez les IV d’un même Pokémon, jugés sous sa forme évoluée ; cherchez aussi par type ou capacité', 'IVs desselben Pokémon vergleichen, bewertet in der Entwicklung; auch nach Typ oder Attacke suchen'),
 'powerup':  ('只要選強化按鈕上的數字，就知道需要多少星星沙子', 'Elige el número del botón de mejorar y verás cuánto polvoestelar hace falta', 'Escolha o número no botão de evoluir e veja quanta poeira estelar é preciso', 'Choisissez le nombre sur le bouton Améliorer pour voir combien de poussière Étoile il faut', 'Zahl auf dem Power-up-Knopf wählen und sehen, wie viel Sternenstaub nötig ist'),
 'mega':     ('超級進化後的寶可夢在超級、高級、大師聯盟會變成多少CP，連等級和超級進化後的個體值排名都看得到', 'CP que obtiene un Pokémon megaevolucionado en las ligas Super Ball, Ultra Ball y Master Ball, con nivel y rango de IV', 'CP de um Pokémon Megaevoluído na Grande, Ultra e Liga Mestra, com nível e posição de IV da Mega', 'PC d’un Pokémon méga-évolué en Ligue Super, Hyper et Master, avec son niveau et le rang de ses IV', 'WP eines megaentwickelten Pokémon in Super-, Hyper- und Meisterliga, mit Level und IV-Rang der Mega-Form'),
 'research': ('現在的田野調查課題和獎勵寶可夢一頁看完，活動課題排最上面', 'Las tareas de investigación de campo actuales y sus Pokémon de recompensa en una página; primero las de evento', 'As tarefas de pesquisa de campo atuais e os Pokémon de recompensa em uma página; as de evento primeiro', 'Les études de terrain du moment et leurs Pokémon en récompense sur une page, celles d’évènement en premier', 'Aktuelle Feldforschungen und ihre Belohnungs-Pokémon auf einer Seite – Event-Aufgaben zuerst'),
 'legacy':   ('只能用厲害招式學習器學到的招式，依進化系列整理', 'Ataques que solo se aprenden con MT élite, por línea evolutiva', 'Ataques que só se aprendem com MT elite, por linha evolutiva', 'Capacités qu’on n’apprend qu’avec une CT d’élite, par famille d’évolution', 'Attacken, die nur mit Top-TM lernbar sind, nach Entwicklungsreihe'),
 'bg':       ('幫極巨化、超極巨化寶可夢套上特別背景和地點背景，加上極巨化標誌後存成圖片', 'Pon fondos especiales y de ubicación a Pokémon Dinamax y Gigamax, añade la marca Dinamax y guarda la tarjeta', 'Coloque planos de fundo especiais e de local em Pokémon Dinamax e Gigantamax, com a marca Dinamax, e salve o cartão', 'Mettez des fonds spéciaux et de lieu sur des Pokémon Dynamax et Gigamax, ajoutez la marque Dynamax et enregistrez la carte', 'Spezial- und Ortshintergründe auf Dynamax- und Gigadynamax-Pokémon legen, Dynamax-Zeichen dazu und als Bild speichern'),
 'trade':    ('把「想要」和「可交換」做成一張圖，連異色、服裝和背景都能放', 'Tus listas de «busco» y «ofrezco» en una imagen, con variocolores, disfraces y fondos', 'Suas listas de “procuro” e “ofereço” em uma imagem, com brilhantes, trajes e planos de fundo', 'Vos listes « recherche » et « échange » en une image, avec chromatiques, costumes et fonds', '„Suche“- und „Biete“-Liste in einem Bild, mit schillernden Pokémon, Kostümen und Hintergründen'),
 'damage':   ('屬性一致、天氣加成、超級進化、好友，全部疊起來是幾倍', 'Bonificación por tipo, clima, Mega, amigos: cuánto suma todo junto', 'Bônus de tipo, clima, Mega, amigos: quanto tudo soma junto', 'Bonus de type, météo, Méga, amis : combien tout cela fait au total', 'Typ-Bonus, Wetter, Mega, Freunde – wie viel das alles zusammen ergibt'),
 'circle':   ('從Nice到Excellent，練習投球時機', 'De Nice a Excellent: practica el momento del lanzamiento', 'De Nice a Excellent: pratique o momento do arremesso', 'De Nice à Excellent : entraînez-vous au bon moment pour lancer', 'Von Nice bis Excellent – das Wurf-Timing üben'),
 'shop':     ('輸入禮盒價格和內容，看出真正的折扣、一場團體戰的價格和歷來最低價', 'Introduce precio y contenido de una caja: descuento real, coste por incursión y mínimo histórico', 'Insira preço e conteúdo de uma caixa: desconto real, custo por reide e menor preço já visto', 'Entrez le prix et le contenu d’une boîte : vraie réduction, coût par raid et prix le plus bas', 'Preis und Inhalt einer Box eingeben: echter Rabatt, Kosten pro Raid und Tiefstpreis'),
}
LI = {l: i for i, l in enumerate(NEW)}
# 영어 첫 화면의 고정 문구 → 각 언어
TEXT = {
 '<title>Shiny Collector Tools · Pokémon GO': ('<title>異色收藏家工具箱 · Pokémon GO', '<title>Herramientas Shiny Collector · Pokémon GO', '<title>Ferramentas Shiny Collector · Pokémon GO', '<title>Outils Shiny Collector · Pokémon GO', '<title>Shiny Collector Tools · Pokémon GO'),
 '<h1>Shiny Collector <b>Tools</b></h1>': ('<h1>異色收藏家<b>工具箱</b></h1>', '<h1>Herramientas <b>Shiny Collector</b></h1>', '<h1>Ferramentas <b>Shiny Collector</b></h1>', '<h1>Outils <b>Shiny Collector</b></h1>', '<h1>Shiny Collector <b>Tools</b></h1>'),
 '<h2>Watch the video, <b>use it right here</b></h2>': ('<h2>看完影片，<b>馬上在這裡用</b></h2>', '<h2>Mira el vídeo y <b>úsalo aquí mismo</b></h2>', '<h2>Assista ao vídeo e <b>use aqui mesmo</b></h2>', '<h2>Regardez la vidéo, <b>utilisez-la ici</b></h2>', '<h2>Video ansehen, <b>hier direkt nutzen</b></h2>'),
 '<p>Tools made so you can put what the YouTube videos explain to use right away. Built from game data and results checked in the game.</p>': (
   '<p>把YouTube影片裡講解的內容做成馬上能用的工具。根據遊戲資料和在遊戲中實際確認的結果製作。</p>',
   '<p>Herramientas para poner en práctica al momento lo que explican los vídeos de YouTube. Hechas con datos del juego y resultados comprobados en el juego.</p>',
   '<p>Ferramentas para usar na hora o que os vídeos do YouTube explicam. Feitas com dados do jogo e resultados conferidos no jogo.</p>',
   '<p>Des outils pour mettre tout de suite en pratique ce qu’expliquent les vidéos YouTube. Faits à partir des données du jeu et de vérifications en jeu.</p>',
   '<p>Werkzeuge, mit denen sich das, was die YouTube-Videos erklären, sofort anwenden lässt. Gebaut aus Spieldaten und im Spiel geprüften Ergebnissen.</p>'),
 'Questions or requests: ': ('問題或需求請寄到 ', 'Preguntas o peticiones: ', 'Dúvidas ou pedidos: ', 'Questions ou demandes : ', 'Fragen oder Wünsche: '),
 'A fan-made tool, not affiliated with Nintendo or Niantic.': ('粉絲自製工具，與任天堂、Niantic無關。', 'Herramienta hecha por fans, sin relación con Nintendo ni Niantic.', 'Ferramenta feita por fãs, sem ligação com a Nintendo ou a Niantic.', 'Outil de fan, sans lien avec Nintendo ni Niantic.', 'Ein Fan-Werkzeug, nicht mit Nintendo oder Niantic verbunden.'),
 '@ShinyPokemongo (Korean)': ('@ShinyPokemongo（韓文）', '@ShinyPokemongo (en coreano)', '@ShinyPokemongo (em coreano)', '@ShinyPokemongo (en coréen)', '@ShinyPokemongo (auf Koreanisch)'),
 '<b>▤ Blog</b><span>One-page guides (Korean)</span>': ('<b>▤ 部落格</b><span>一頁看懂的整理（韓文）</span>', '<b>▤ Blog</b><span>Guías en una página (en coreano)</span>', '<b>▤ Blog</b><span>Guias em uma página (em coreano)</span>', '<b>▤ Blog</b><span>Guides en une page (en coréen)</span>', '<b>▤ Blog</b><span>Übersichten auf einer Seite (auf Koreanisch)</span>'),
 'aria-label="Tools"': ('aria-label="工具"', 'aria-label="Herramientas"', 'aria-label="Ferramentas"', 'aria-label="Outils"', 'aria-label="Werkzeuge"'),
 'aria-label="Channels"': ('aria-label="頻道"', 'aria-label="Canales"', 'aria-label="Canais"', 'aria-label="Chaînes"', 'aria-label="Kanäle"'),
}
SITENAME = {'zh': '異色收藏家工具箱', 'es': 'Herramientas Shiny Collector', 'pt': 'Ferramentas Shiny Collector', 'fr': 'Outils Shiny Collector', 'de': 'Shiny Collector Tools'}  # 브랜드: 중국어만 번역, 나머지는 영어 그대로(2026-11-28 통일)
META = {
 'zh': '異色收藏家的Pokémon GO工具：搜尋字串檢查、展示分數計算、個體值比較、強化花費、超級進化對戰聯盟CP、田野調查、絕版招式清單、交換清單、背景預覽、傷害倍率、投球練習、禮盒計算。根據遊戲資料製作。',
 'es': 'Herramientas de Pokémon GO de Shiny Collector: comprobador de búsquedas, puntuación de exhibición, comparador de IV, coste de mejora, PC Mega en la Liga Combates GO, investigación de campo, ataques legado, lista de intercambio, fondos, multiplicadores de daño, práctica de lanzamiento y cajas de la tienda. Hechas con datos del juego.',
 'pt': 'Ferramentas de Pokémon GO: verificador de buscas, pontuação de exibição, comparador de IVs, custo de evolução, PC Mega na Liga de Batalha GO, pesquisa de campo, ataques de legado, lista de trocas, planos de fundo, multiplicadores de dano, treino de arremesso e caixas da loja. Feitas com dados do jogo.',
 'fr': 'Outils Pokémon GO : vérificateur de recherche, score de vitrine, comparateur d’IV, coût d’amélioration, PC Méga en Ligue de Combat GO, études de terrain, attaques legacy, liste d’échanges, fonds, multiplicateurs de dégâts, entraînement au lancer et boîtes de la boutique. Faits à partir des données du jeu.',
 'de': 'Pokémon-GO-Werkzeuge: Suchbegriff-Prüfer, Präsentations-Punkte, IV-Vergleich, Power-up-Kosten, Mega-WP in der GO-Kampfliga, Feldforschung, Legacy-Attacken, Tauschliste, Hintergründe, Schadensmultiplikatoren, Wurftraining und Shop-Boxen. Gebaut aus Spieldaten.',
}

def url(l): return '/' if l == 'ko' else f'/{l}/'
def menu(cur):
    links = ''.join(f'<a href="{url(l)}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}"' + (' aria-current="page"' if l == cur else '') + f'>{NAMES[l]}</a>' for l in ALL)
    return f'<details class="lang langmenu"><summary aria-label="Language">{NAMES[cur]}</summary><nav>{links}</nav></details>'
ALT = ''.join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{SITE}{url(l)}">\n' for l in ALL) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/">\n'

def fix_common(t, cur):
    # 언어 고르기를 8개 언어 접는 메뉴로, hreflang 8개로
    t = re.sub(r'<nav class="lang" aria-label="Language">.*?</nav>|<details class="lang langmenu">.*?</details>', menu(cur), t, count=1, flags=re.S)
    t = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', ALT, t, count=1)
    if 'id="langmenu"' not in t:
        from _머리 import LANGCSS
        t = t.replace('</head>', LANGCSS + '</head>', 1)
    return t

def h1_of(lang, tool):
    p = os.path.join(lang, tool, 'index.html')
    if not os.path.exists(p): sys.exit(f'{p} 없음 — 도구별 새 언어판을 먼저 만들 것')
    m = re.search(r'<h1[^>]*>(.*?)</h1>', open(p, encoding='utf-8').read(), re.S)
    h = ' '.join(re.sub(r'<[^>]+>', '', m.group(1)).split())
    m2 = re.match(r'^(.+?[?？])\s', h)   # 「뭘 키울까?」처럼 질문 + 설명인 제목은 질문만(한국어 첫 화면 카드와 같게)
    return m2.group(1) if m2 else h

def main():
    en = open('en/index.html', encoding='utf-8').read()
    for lang in NEW:
        i = LI[lang]; t = en
        for a, v in TEXT.items():
            assert a in t, a[:50]; t = t.replace(a, v[i])
        for tool in TOOLS:
            m = re.search(r'(<a class="tool" href="' + tool + r'/">.*?<b>)(.*?)(</b><span>)(.*?)(</span>)', t, re.S)
            assert m, tool
            t = t[:m.start()] + m.group(1) + h1_of(lang, tool) + m.group(3) + DESC[tool][i] + m.group(5) + t[m.end():]
        t = t.replace('<html lang="en">', f'<html lang="{HREFLANG[lang]}">', 1)
        t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{META[lang]}">', t, 1)
        t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{META[lang]}">', t, 1)
        t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{SITENAME[lang]}">', t, 1)
        t = re.sub(r'<meta property="og:site_name" content="[^"]*">', f'<meta property="og:site_name" content="{SITENAME[lang]}">', t, 1)
        t = re.sub(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{LOCALE[lang]}">', t, 1)
        t = t.replace(f'<link rel="canonical" href="{SITE}/en/">', f'<link rel="canonical" href="{SITE}/{lang}/">')
        t = re.sub(r'"name": ?"Shiny Collector Tools", ?"url": ?"https://shinypokemongo.github.io/en/", ?"inLanguage": ?"en"',
                   json.dumps({"name": SITENAME[lang], "url": f"{SITE}/{lang}/", "inLanguage": HREFLANG[lang]}, ensure_ascii=False)[1:-1], t)
        if lang == 'zh':
            t = t.replace('word-break: keep-all', 'word-break: normal; line-break: strict')
            t = t.replace('Pokémon GO Shiny Collector', 'Pokémon GO 異色收藏家')
        elif 'keep-all' in t:
            t = t.replace('word-break: keep-all', 'word-break: normal; overflow-wrap: break-word')
        t = fix_common(t, lang)
        os.makedirs(lang, exist_ok=True)
        open(os.path.join(lang, 'index.html'), 'w', encoding='utf-8').write(t)
        left = re.findall(r'[가-힣]+', t.replace('>한국어<', '><'))
        print('built', lang, 'Korean left:', left[:5])
    for lang, p in [('ko', 'index.html'), ('en', 'en/index.html'), ('ja', 'ja/index.html')]:
        t = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(fix_common(t, lang)); print('menu', lang)

if __name__ == '__main__':
    main()
