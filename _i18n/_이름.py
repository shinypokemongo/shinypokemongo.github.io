# 포켓몬·기술·타입·폼·검색어 이름을 게임 문구 그대로 바꾸는 표 — 직역·기억 금지
# 출처: 공용/명칭/i18n_korean.json · i18n_english.json · i18n_japanese.json (PokeMiners, 게임 APK 문구)
#   names('pokemon_name_') → {한국어: (영어, 일본어, 중국어 번체, 스페인어, 포르투갈어, 프랑스어, 독일어)}   키 앞부분: pokemon_name_ / move_name_ / pokemon_type_ / form_ / filter_key_
#   by_key('move_name_0013') → (한국어, 영어, 일본어)
# 같은 한국어가 다른 뜻으로 두 번 나오면(예: 폼 이름) conflicts에 남긴다 — 그 이름은 키로 직접 찾을 것
import json, os
DIR = 'C:/Users/user/OneDrive/바탕 화면/클로드/공용/명칭'
_cache = {}
# 언어 순서(li): 0 영어 1 일본어 2 중국어 번체 3 스페인어 4 포르투갈어(브라질) 5 프랑스어 6 독일어 — _언어판.py LANGS와 같은 순서 (2026-11-28 5개 추가)
FILES = ('english', 'japanese', 'chinesetraditional', 'spanish', 'brazilianportuguese', 'french', 'german')
CODES = ('en', 'ja', 'zh', 'es', 'pt', 'fr', 'de')
def game(li): return _load(FILES[li])

def _load(lang):
    if lang not in _cache:
        a = json.load(open(os.path.join(DIR, f'i18n_{lang}.json'), encoding='utf-8'))['data']
        _cache[lang] = dict(zip(a[::2], a[1::2]))
    return _cache[lang]

def by_key(key):
    return tuple(_load(l).get(key) for l in ('korean',) + FILES)

conflicts = {}

def names(prefix):
    ko = _load('korean'); tabs = [_load(l) for l in FILES]
    out = {}
    for k, v in ko.items():
        if not k.startswith(prefix) or any(k not in tb for tb in tabs):
            continue
        tr = tuple(' '.join(tb[k].split()) for tb in tabs)
        if v in out and out[v] != tr:
            conflicts.setdefault(v, {out[v]}).add(tr)
            continue
        out[v] = tr
    return out

# 1009~1025번: 포켓몬고 게임 문구에 아직 이름이 없다 → PokeAPI pokemon_species_names(1~1008번은 게임 문구와 전부 일치 확인)
# 2026-11-28: 7개 언어로 넓힘(PokeAPI csv, 포르투갈어는 자료 없어 영어). 영어는 포고에셋/_names.json과도 같음. 게임 문구가 생기면 pokemon_name_XXXX가 먼저 쓰인다
LATE = {1009: ('Walking Wake', 'ウネルミナモ', '波盪水', 'Ondulagua', 'Walking Wake', 'Serpente-Eau', 'Windewoge'),
        1010: ('Iron Leaves', 'テツノイサハ', '鐵斑葉', 'Ferroverdor', 'Iron Leaves', 'Vert-de-Fer', 'Eisenblatt'),
        1011: ('Dipplin', 'カミッチュ', '裹蜜蟲', 'Dipplin', 'Dipplin', 'Pomdramour', 'Sirapfel'),
        1012: ('Poltchageist', 'チャデス', '斯魔茶', 'Poltchageist', 'Poltchageist', 'Poltchageist', 'Mortcha'),
        1013: ('Sinistcha', 'ヤバソチャ', '來悲粗茶', 'Sinistcha', 'Sinistcha', 'Théffroyable', 'Fatalitcha'),
        1014: ('Okidogi', 'イイネイヌ', '夠讚狗', 'Okidogi', 'Okidogi', 'Félicanis', 'Boninu'),
        1015: ('Munkidori', 'マシマシラ', '願增猿', 'Munkidori', 'Munkidori', 'Fortusimia', 'Benesaru'),
        1016: ('Fezandipiti', 'キチキギス', '吉雉雞', 'Fezandipiti', 'Fezandipiti', 'Favianos', 'Beatori'),
        1017: ('Ogerpon', 'オーガポン', '厄鬼椪', 'Ogerpon', 'Ogerpon', 'Ogerpon', 'Ogerpon'),
        1018: ('Archaludon', 'ブリジュラス', '鋁鋼橋龍', 'Archaludon', 'Archaludon', 'Pondralugon', 'Briduradon'),
        1019: ('Hydrapple', 'カミツオロチ', '蜜集大蛇', 'Hydrapple', 'Hydrapple', 'Pomdorochi', 'Hydrapfel'),
        1020: ('Gouging Fire', 'ウガツホムラ', '破空焰', 'Flamariete', 'Gouging Fire', 'Feu-Perçant', 'Keilflamme'),
        1021: ('Raging Bolt', 'タケルライコ', '猛雷鼓', 'Electrofuria', 'Raging Bolt', 'Ire-Foudre', 'Furienblitz'),
        1022: ('Iron Boulder', 'テツノイワオ', '鐵磐岩', 'Ferromole', 'Iron Boulder', 'Roc-de-Fer', 'Eisenfels'),
        1023: ('Iron Crown', 'テツノカシラ', '鐵頭殼', 'Ferrotesta', 'Iron Crown', 'Chef-de-Fer', 'Eisenhaupt'),
        1024: ('Terapagos', 'テラパゴス', '太樂巴戈斯', 'Terapagos', 'Terapagos', 'Terapagos', 'Terapagos'),
        1025: ('Pecharunt', 'モモワロウ', '桃歹郎', 'Pecharunt', 'Pecharunt', 'Pêchaminus', 'Infamomo')}

def pokemon(no, li):
    # 도감번호 → 그 언어 이름(li 0=영어 1=일본어). 게임 문구 먼저, 없으면 LATE
    v = _load(FILES[li]).get(f'pokemon_name_{no:04d}')
    return ' '.join(v.split()) if v else LATE.get(no, (None,) * 7)[li]
