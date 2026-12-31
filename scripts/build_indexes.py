#!/usr/bin/env python3
"""
Generate structured Timeline, Region, Person, and Relationship Graph indexes
from the 120 public-domain Shiji volumes in data/volumes/.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")

catalog = json.load(open(os.path.join(DATA_DIR, "catalog.json"), encoding="utf-8"))
vol_titles = {c["volume"]: c["title"] for c in catalog}

# 1. Historical Eras
def era_of(year):
    if not year or year <= 0:
        return "上古三代"
    if year > 770:
        return "上古三代"
    if year > 475:
        return "春秋"
    if year > 221:
        return "战国"
    if year >= 202:
        return "秦汉之际"
    if year >= 141:
        return "西汉前期"
    return "汉武盛世"

# 2. Historical Geography Regions (bounding heuristics + ancient place keywords)
REGIONS = [
    {"id": "guanzhong", "name": "关中 · 秦地", "desc": "咸阳、长安、函谷关、雍、栎阳一带，秦汉帝业根基。", "center": [108.9, 34.4, 22], "kws": ["长安", "咸阳", "雍", "栎阳", "函谷", "灞上", "鸿门", "镐", "丰", "岐", "关中", "陈仓", "武关", "渭"]},
    {"id": "zhongyuan", "name": "中原 · 河洛", "desc": "洛阳、大梁、荥阳、阳翟、鸿沟，天下兵家必争之枢。", "center": [113.6, 34.5, 20], "kws": ["洛", "雒", "大梁", "荥阳", "成皋", "鸿沟", "阳翟", "郑", "宋", "商丘", "陈", "宛", "南阳", "许", "周", "朝歌", "殷", "商"]},
    {"id": "jiangdong", "name": "江东 · 楚吴越", "desc": "吴中、彭城、下相、会稽、郢、寿春、乌江，东南人文与霸业之地。", "center": [118.2, 31.6, 16], "kws": ["吴", "会稽", "越", "下相", "彭城", "垓下", "乌江", "寿春", "郢", "楚", "江东", "淮阴", "沛", "徐", "广陵", "丹阳", "姑苏", "长沙", "汨罗", "江陵"]},
    {"id": "qilu", "name": "齐鲁 · 东方", "desc": "临淄、曲阜、定陶、即墨，礼乐与海盐富庶之邦。", "center": [117.8, 36.1, 20], "kws": ["临淄", "齐", "曲阜", "鲁", "定陶", "即墨", "泰山", "胶东", "济", "琅邪", "莒", "滕", "薛", "邹"]},
    {"id": "yanzhao", "name": "燕赵 · 河北", "desc": "邯郸、蓟、巨鹿、易水、代地，慷慨悲歌之土。", "center": [115.2, 38.4, 18], "kws": ["邯郸", "赵", "蓟", "燕", "巨鹿", "易水", "代", "井陉", "中山", "常山", "涿", "渔阳", "上谷", "邺"]},
    {"id": "jin", "name": "三晋 · 河东", "desc": "绛、晋阳、平阳、河东、长平，表里山河。", "center": [112.0, 36.4, 20], "kws": ["晋阳", "绛", "平阳", "河东", "长平", "上党", "太原", "安邑", "魏", "韩", "晋", "蒲坂", "汾"]},
    {"id": "bashu", "name": "巴蜀 · 汉中", "desc": "汉中、成都、巴地，天府之国与还定三秦之跳板。", "center": [105.6, 31.8, 18], "kws": ["汉中", "南郑", "蜀", "成都", "巴", "褒", "斜", "剑阁"]},
    {"id": "frontier", "name": "塞北 · 西域 · 四裔", "desc": "漠北、河西、大宛、南越、朝鲜、西南夷，大汉开疆拓土之路。", "center": [96.0, 39.5, 9], "kws": ["匈奴", "漠", "祁连", "河西", "酒泉", "敦煌", "大宛", "西域", "楼兰", "月氏", "康居", "南越", "番禺", "东越", "闽越", "朝鲜", "西南夷", "夜郎", "滇", "朔方", "云中", "雁门", "九原", "陇西"]},
]

def classify_regions(sec):
    found = set()
    places = [p[2] for p in sec.get("route", []) if len(p) >= 3]
    text_probe = " ".join(places)  # Avoid matching unrelated names in prose.
    for reg in REGIONS:
        if any(kw in text_probe for kw in reg["kws"]):
            found.add(reg["id"])
    # Fallback to primary coordinate
    if not found and sec.get("route"):
        lon, lat = sec["route"][0][0], sec["route"][0][1]
        if lon < 102 or lat > 40.5 or lat < 25.5:
            found.add("frontier")
        elif lon < 108 and lat < 33.5:
            found.add("bashu")
        elif 106.5 <= lon <= 110.8 and 33.2 <= lat <= 35.8:
            found.add("guanzhong")
        elif 110.5 <= lon <= 113.8 and 35.0 <= lat <= 38.5:
            found.add("jin")
        elif 113.0 <= lon <= 117.5 and 36.8 <= lat <= 41.0:
            found.add("yanzhao")
        elif 115.5 <= lon <= 122.5 and 34.5 <= lat <= 38.0:
            found.add("qilu")
        elif lat < 33.8:
            found.add("jiangdong")
        else:
            found.add("zhongyuan")
    return sorted(found) if found else ["zhongyuan"]

# 3. Curated Key Historical Figures (with aliases, main volume, era, and short bio)
PEOPLE_SPEC = [
    # 上古三代
    ("黄帝", ["轩辕", "黄帝"], 1, "上古三代", "华夏人文初祖，五帝之首，败蚩尤于涿鹿。"),
    ("尧", ["帝尧", "放勋", "唐尧"], 1, "上古三代", "上古贤君，禅让帝位于舜。"),
    ("舜", ["帝舜", "重华", "虞舜"], 1, "上古三代", "上古贤君，以孝闻，禅位于禹。"),
    ("大禹", ["夏禹", "文命", "禹乃", "帝禹"], 2, "上古三代", "疏通九州洪水，建立夏朝。"),
    ("商汤", ["成汤", "天乙", "汤乃"], 3, "上古三代", "灭夏桀，建立商朝。"),
    ("周文王", ["西伯", "文王", "姬昌"], 4, "上古三代", "周朝奠基者，演《周易》，仁德布于天下。"),
    ("周武王", ["武王", "姬发"], 4, "上古三代", "牧野之战灭商纣，建立周朝。"),
    ("周公", ["周公旦", "周公"], 33, "上古三代", "辅佐成王，平定三监之乱，制礼作乐。"),
    ("姜太公", ["太公望", "吕尚", "姜尚", "师尚父"], 32, "上古三代", "辅周灭商，封于齐，为齐国始祖。"),
    # 春秋孔门
    ("齐桓公", ["齐桓公", "小白"], 32, "春秋", "春秋首霸，任用管仲，九合诸侯。"),
    ("管仲", ["管仲", "管夷吾"], 62, "春秋", "齐国名相，辅佐齐桓公成霸业。"),
    ("晏婴", ["晏婴", "晏平仲", "晏子"], 62, "春秋", "齐国贤相，节俭力行，以智辩闻名诸侯。"),
    ("晋文公", ["晋文公", "重耳"], 39, "春秋", "流亡十九年归晋，城濮之战大破楚军，成春秋霸主。"),
    ("秦穆公", ["秦穆公", "任好"], 5, "春秋", "任百里奚、蹇叔，称霸西戎。"),
    ("楚庄王", ["楚庄王"], 40, "春秋", "三年不鸣、一鸣惊人，邲之战败晋，问鼎中原。"),
    ("孔子", ["孔子", "仲尼", "孔丘"], 47, "春秋", "儒家学派创始人，周游列国十四年，删诗书、定礼乐、作春秋。"),
    ("老子", ["老子", "老聃", "李耳"], 63, "春秋", "道家学派创始人，著《道德经》五千言。"),
    ("子贡", ["子贡", "端木赐"], 67, "春秋", "孔门十哲，善言语与货殖，存鲁乱齐破吴强晋霸越。"),
    ("颜回", ["颜回", "颜渊"], 67, "春秋", "孔子最得意弟子，安贫乐道。"),
    ("子路", ["子路", "仲由", "季路"], 67, "春秋", "孔门勇者，性直好勇，死于卫国之难。"),
    ("伍子胥", ["伍子胥", "伍员", "子胥"], 66, "春秋", "楚人奔吴，助阖闾破楚入郢，终遭夫差赐死。"),
    ("孙武", ["孙武", "孙子"], 65, "春秋", "兵圣，著《孙子兵法》十三篇，助吴破楚。"),
    ("吴王夫差", ["夫差"], 31, "春秋", "吴王，败越于夫椒，终因轻敌亡于勾践。"),
    ("越王勾践", ["句践", "勾践"], 41, "春秋", "卧薪尝胆十余年，终灭吴国称霸江南。"),
    ("范蠡", ["范蠡", "陶朱公"], 41, "春秋", "助勾践灭吴，功成身退，泛舟五湖经商致富。"),
    ("子产", ["子产", "公孙侨"], 42, "春秋", "郑国贤相，铸刑书、施惠政，孔子赞为古之遗爱。"),
    # 战国纵横
    ("商鞅", ["商鞅", "卫鞅", "商君"], 68, "战国", "入秦变法，废井田、奖耕战，奠定秦帝国强盛之基。"),
    ("吴起", ["吴起"], 65, "战国", "战国名将与改革家，练魏武卒，相楚变法。"),
    ("孙膑", ["孙膑"], 65, "战国", "齐国军师，围魏救赵、马陵之战大破庞涓。"),
    ("庞涓", ["庞涓"], 65, "战国", "魏国大将，陷害同门孙膑，终兵败马陵自刭。"),
    ("苏秦", ["苏秦"], 69, "战国", "纵横家，合纵六国抗秦，佩六国相印。"),
    ("张仪", ["张仪"], 70, "战国", "纵横家，相秦连横破六国合纵。"),
    ("屈原", ["屈原", "屈平"], 84, "战国", "楚国大夫、伟大诗人，作《离骚》，投汨罗江而死。"),
    ("孟子", ["孟子", "孟轲"], 74, "战国", "儒家亚圣，倡仁政、民贵君轻。"),
    ("荀子", ["荀卿", "荀况", "孙卿"], 74, "战国", "战国儒家集大成者，韩非与李斯之师。"),
    ("韩非", ["韩非"], 63, "战国", "法家思想集大成者，入秦被害。"),
    ("孟尝君", ["孟尝君", "田文"], 75, "战国", "战国四公子之一，齐国宗室，食客三千。"),
    ("平原君", ["平原君", "赵胜"], 76, "战国", "战国四公子之一，赵国宗室，毛遂自荐典出于此。"),
    ("信陵君", ["信陵君", "魏无忌", "魏公子"], 77, "战国", "战国四公子之首，窃符救赵，率五国联军破秦。"),
    ("春申君", ["春申君", "黄歇"], 78, "战国", "战国四公子之一，相楚二十余年。"),
    ("廉颇", ["廉颇"], 81, "战国", "赵国老将，与蔺相如刎颈之交，负荆请罪。"),
    ("蔺相如", ["蔺相如"], 81, "战国", "完璧归赵、渑池会盟，以智勇折服秦王。"),
    ("白起", ["白起", "武安君"], 73, "战国", "秦国战神，伊阙、鄢郢、长平之战歼敌百万。"),
    ("王翦", ["王翦"], 73, "战国", "秦国名将，灭赵、燕、楚，统一六国首功。"),
    ("乐毅", ["乐毅"], 80, "战国", "燕国名将，率五国伐齐，连下七十余城。"),
    ("田单", ["田单"], 82, "战国", "齐国名将，以火牛阵大破燕军，收复齐国。"),
    ("范雎", ["范雎", "张禄"], 79, "战国", "秦相，提出“远交近攻”之策。"),
    ("吕不韦", ["吕不韦"], 85, "战国", "奇货可居，扶庄襄王即位，相秦修《吕氏春秋》。"),
    ("荆轲", ["荆轲"], 86, "战国", "风萧萧兮易水寒，受燕太子丹之托入秦刺秦王。"),
    ("燕太子丹", ["太子丹"], 86, "战国", "燕国太子，质秦归燕，遣荆轲刺秦。"),
    # 秦汉之际
    ("秦始皇", ["秦始皇", "始皇", "嬴政", "秦王政"], 6, "秦汉之际", "灭六国、一统华夏，废分封行郡县，书同文车同轨。"),
    ("李斯", ["李斯"], 87, "秦汉之际", "秦朝丞相，助始皇一统天下，定郡县与小篆。"),
    ("蒙恬", ["蒙恬"], 88, "秦汉之际", "秦国名将，北击匈奴、收河套、筑万里长城。"),
    ("赵高", ["赵高"], 87, "秦汉之际", "秦末权宦，沙丘之谋害扶苏、指鹿为马，加速秦亡。"),
    ("陈胜", ["陈胜", "陈涉"], 48, "秦汉之际", "大泽乡揭竿而起，喊出“王侯将相宁有种乎”。"),
    ("项梁", ["项梁"], 7, "秦汉之际", "项羽叔父，吴中起兵反秦，战死定陶。"),
    ("项羽", ["项羽", "项籍", "西楚霸王"], 7, "秦汉之际", "力能扛鼎、破釜沉舟，巨鹿灭秦主力，终败于垓下自刎乌江。"),
    ("范增", ["范增", "亚父"], 7, "秦汉之际", "项羽首席谋士，尊为亚父，鸿门宴力主杀刘邦。"),
    ("刘邦", ["刘邦", "高祖", "沛公", "汉王"], 8, "秦汉之际", "起兵沛县，暗度陈仓、垓下灭楚，建立大汉王朝。"),
    ("张良", ["张良", "子房", "留侯"], 55, "秦汉之际", "汉初三杰，运筹帷幄之中，决胜千里之外。"),
    ("萧何", ["萧何", "酇侯"], 53, "秦汉之际", "汉初三杰，月下追韩信，镇抚关中保障后勤。"),
    ("韩信", ["韩信", "淮阴侯"], 92, "秦汉之际", "汉初三杰、兵仙，明修栈道暗度陈仓、背水一战、十面埋伏。"),
    ("陈平", ["陈平"], 56, "秦汉之际", "汉初奇谋之士，六出奇计，助平诸吕。"),
    ("樊哙", ["樊哙"], 95, "秦汉之际", "刘邦猛将，鸿门宴闯帐护主。"),
    ("周勃", ["周勃", "绛侯"], 57, "秦汉之际", "汉初重臣，厚重少文，平定诸吕迎立文帝。"),
    ("曹参", ["曹参"], 54, "秦汉之际", "汉初名将名相，萧规曹随，以黄老治国。"),
    ("英布", ["黥布", "英布"], 91, "秦汉之际", "汉初异姓王，原为项羽大将，后归汉击楚。"),
    ("彭越", ["彭越"], 90, "秦汉之际", "汉初名将，擅游击绝楚粮道，封梁王。"),
    ("章邯", ["章邯"], 7, "秦汉之际", "秦末名将，率骊山刑徒横扫义军，巨鹿败后降项羽。"),
    ("吕雉", ["吕太后", "吕后", "吕雉"], 9, "西汉前期", "汉高祖皇后，汉初实际掌权者，为政宽简。"),
    # 西汉前期与汉武盛世
    ("汉文帝", ["孝文", "文帝", "代王"], 10, "西汉前期", "轻徭薄赋、废除肉刑，开创文景之治。"),
    ("汉景帝", ["孝景", "景帝"], 11, "西汉前期", "平定七国之乱，延续文景之治。"),
    ("周亚夫", ["周亚夫"], 57, "西汉前期", "细柳营治军严明，三个月平定吴楚七国之乱。"),
    ("贾谊", ["贾生", "贾谊"], 84, "西汉前期", "西汉政论家，著《过秦论》《治安策》。"),
    ("晁错", ["晁错", "鼂错"], 101, "西汉前期", "西汉政治家，力主削藩，七国之乱时被腰斩。"),
    ("汉武帝", ["孝武", "武帝", "今上"], 12, "汉武盛世", "北击匈奴、通西域、推恩令、独尊儒术，缔造大汉盛世。"),
    ("卫青", ["卫青", "大将军"], 111, "汉武盛世", "七出击匈奴，收复河朔，漠北之战大破单于。"),
    ("霍去病", ["霍去病", "骠骑将军"], 111, "汉武盛世", "年少冠军侯，奔袭河西、封狼居胥，匈奴远遁。"),
    ("李广", ["李广", "飞将军"], 109, "汉武盛世", "汉代飞将军，镇守北边数十年，数奇不封侯。"),
    ("张骞", ["张骞"], 123, "汉武盛世", "两度出使西域，凿空丝绸之路。"),
    ("司马相如", ["司马相如", "长卿"], 117, "汉武盛世", "汉赋代表作家，著《子虚赋》《上林赋》，通西南夷。"),
    ("主父偃", ["主父偃"], 112, "汉武盛世", "献“推恩令”化解诸侯尾大不掉之患。"),
    ("公孙弘", ["公孙弘"], 112, "汉武盛世", "以布衣儒生封侯拜相，兴太学。"),
    ("司马迁", ["司马迁", "太史公"], 130, "汉武盛世", "西汉史学家，忍辱负重著成《史记》一百三十篇。"),
    ("冒顿单于", ["冒顿"], 110, "西汉前期", "匈奴一代雄主，白登之围困汉高祖。"),
    ("赵佗", ["赵佗", "尉佗"], 113, "西汉前期", "秦将割据岭南，建南越国，称南越武王。"),
    ("扁鹊", ["扁鹊", "秦越人"], 105, "战国", "春秋战国神医，望闻问切之祖。"),
    ("东方朔", ["东方朔"], 126, "汉武盛世", "汉武帝近臣，诙谐机智，善讽谏。"),
]

# 4. Curated Relationship Graph Edges (grouped by cluster)
RELATIONS = [
    # 楚汉争霸
    {"cluster": "楚汉争霸", "from": "项梁", "to": "项羽", "type": "亲族", "label": "叔侄·吴中起兵"},
    {"cluster": "楚汉争霸", "from": "范增", "to": "项羽", "type": "君臣", "label": "亚父·首席谋士"},
    {"cluster": "楚汉争霸", "from": "项羽", "to": "刘邦", "type": "宿敌", "label": "楚汉争霸·垓下决战"},
    {"cluster": "楚汉争霸", "from": "项羽", "to": "章邯", "type": "宿敌", "label": "巨鹿破秦·受降"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "张良", "type": "君臣", "label": "运筹帷幄"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "萧何", "type": "君臣", "label": "镇抚关中"},
    {"cluster": "楚汉争霸", "from": "萧何", "to": "韩信", "type": "知己", "label": "月下追韩信·力荐拜将"},
    {"cluster": "楚汉争霸", "from": "韩信", "to": "项羽", "type": "宿敌", "label": "十面埋伏·垓下合围"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "韩信", "type": "君臣", "label": "登坛拜将·终忌其功"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "陈平", "type": "君臣", "label": "六出奇计"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "樊哙", "type": "亲族", "label": "连襟·鸿门护主"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "吕雉", "type": "亲族", "label": "夫妻·共定汉室"},
    {"cluster": "楚汉争霸", "from": "吕雉", "to": "韩信", "type": "宿敌", "label": "长乐宫计杀淮阴侯"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "英布", "type": "同盟", "label": "弃楚归汉"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "彭越", "type": "同盟", "label": "绝楚粮道"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "曹参", "type": "君臣", "label": "萧规曹随"},
    {"cluster": "楚汉争霸", "from": "刘邦", "to": "周勃", "type": "君臣", "label": "安刘氏者必勃也"},
    {"cluster": "楚汉争霸", "from": "项羽", "to": "陈胜", "type": "同盟", "label": "皆反秦义军先声"},
    # 大秦帝国
    {"cluster": "大秦帝国", "from": "商鞅", "to": "秦始皇", "type": "传承", "label": "商鞅变法奠定秦制"},
    {"cluster": "大秦帝国", "from": "吕不韦", "to": "秦始皇", "type": "君臣", "label": "仲父·奇货可居"},
    {"cluster": "大秦帝国", "from": "荀子", "to": "李斯", "type": "师徒", "label": "荀门弟子"},
    {"cluster": "大秦帝国", "from": "荀子", "to": "韩非", "type": "师徒", "label": "荀门弟子"},
    {"cluster": "大秦帝国", "from": "李斯", "to": "韩非", "type": "宿敌", "label": "同门相忌·陷害入狱"},
    {"cluster": "大秦帝国", "from": "秦始皇", "to": "李斯", "type": "君臣", "label": "丞相·废分封行郡县"},
    {"cluster": "大秦帝国", "from": "秦始皇", "to": "王翦", "type": "君臣", "label": "灭赵燕楚统一六国"},
    {"cluster": "大秦帝国", "from": "秦始皇", "to": "蒙恬", "type": "君臣", "label": "北逐匈奴·筑长城"},
    {"cluster": "大秦帝国", "from": "赵高", "to": "李斯", "type": "宿敌", "label": "沙丘合谋·后反目腰斩"},
    {"cluster": "大秦帝国", "from": "赵高", "to": "蒙恬", "type": "宿敌", "label": "矫诏赐死蒙氏"},
    {"cluster": "大秦帝国", "from": "燕太子丹", "to": "荆轲", "type": "知己", "label": "易水送别·托付刺秦"},
    {"cluster": "大秦帝国", "from": "荆轲", "to": "秦始皇", "type": "宿敌", "label": "图穷匕见·咸阳刺秦"},
    {"cluster": "大秦帝国", "from": "陈胜", "to": "章邯", "type": "宿敌", "label": "大泽乡起义·秦军镇压"},
    # 战国纵横
    {"cluster": "战国纵横", "from": "苏秦", "to": "张仪", "type": "宿敌", "label": "合纵 vs 连横"},
    {"cluster": "战国纵横", "from": "孙膑", "to": "庞涓", "type": "宿敌", "label": "同门相残·马陵复仇"},
    {"cluster": "战国纵横", "from": "廉颇", "to": "蔺相如", "type": "知己", "label": "负荆请罪·刎颈之交"},
    {"cluster": "战国纵横", "from": "白起", "to": "廉颇", "type": "宿敌", "label": "长平对峙"},
    {"cluster": "战国纵横", "from": "范雎", "to": "白起", "type": "宿敌", "label": "相将失和·赐死杜邮"},
    {"cluster": "战国纵横", "from": "信陵君", "to": "平原君", "type": "亲族", "label": "姻亲·窃符救赵"},
    {"cluster": "战国纵横", "from": "孟尝君", "to": "信陵君", "type": "同盟", "label": "战国四公子"},
    {"cluster": "战国纵横", "from": "春申君", "to": "平原君", "type": "同盟", "label": "战国四公子"},
    {"cluster": "战国纵横", "from": "乐毅", "to": "田单", "type": "宿敌", "label": "五国伐齐 vs 火牛复齐"},
    {"cluster": "战国纵横", "from": "屈原", "to": "张仪", "type": "宿敌", "label": "力主联齐抗秦 vs 欺楚绝齐"},
    {"cluster": "战国纵横", "from": "吴起", "to": "商鞅", "type": "传承", "label": "战国两大变法先驱"},
    # 春秋孔门
    {"cluster": "春秋孔门", "from": "齐桓公", "to": "管仲", "type": "君臣", "label": "一箭之仇·尊为仲父"},
    {"cluster": "春秋孔门", "from": "管仲", "to": "晏婴", "type": "传承", "label": "齐国前后两大贤相"},
    {"cluster": "春秋孔门", "from": "孔子", "to": "老子", "type": "师徒", "label": "入周问礼于老聃"},
    {"cluster": "春秋孔门", "from": "孔子", "to": "颜回", "type": "师徒", "label": "最得意门生"},
    {"cluster": "春秋孔门", "from": "孔子", "to": "子贡", "type": "师徒", "label": "孔门外交奇才"},
    {"cluster": "春秋孔门", "from": "孔子", "to": "子路", "type": "师徒", "label": "孔门勇者"},
    {"cluster": "春秋孔门", "from": "孔子", "to": "子产", "type": "知己", "label": "赞其为古之遗爱"},
    {"cluster": "春秋孔门", "from": "伍子胥", "to": "孙武", "type": "知己", "label": "共辅吴国破楚入郢"},
    {"cluster": "春秋孔门", "from": "伍子胥", "to": "吴王夫差", "type": "君臣", "label": "忠谏被赐属镂自刎"},
    {"cluster": "春秋孔门", "from": "越王勾践", "to": "吴王夫差", "type": "宿敌", "label": "卧薪尝胆·终灭吴国"},
    {"cluster": "春秋孔门", "from": "越王勾践", "to": "范蠡", "type": "君臣", "label": "共谋复国·功成身退"},
    {"cluster": "春秋孔门", "from": "晋文公", "to": "秦穆公", "type": "同盟", "label": "秦晋之好"},
    {"cluster": "春秋孔门", "from": "晋文公", "to": "楚庄王", "type": "宿敌", "label": "晋楚争霸"},
    # 汉武盛世
    {"cluster": "汉武盛世", "from": "汉文帝", "to": "汉景帝", "type": "亲族", "label": "父子·共创文景之治"},
    {"cluster": "汉武盛世", "from": "汉景帝", "to": "汉武帝", "type": "亲族", "label": "父子·盛世接力"},
    {"cluster": "汉武盛世", "from": "汉景帝", "to": "周亚夫", "type": "君臣", "label": "平七国之乱"},
    {"cluster": "汉武盛世", "from": "汉景帝", "to": "晁错", "type": "君臣", "label": "削藩生变"},
    {"cluster": "汉武盛世", "from": "汉文帝", "to": "贾谊", "type": "君臣", "label": "宣室夜问"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "卫青", "type": "亲族", "label": "外戚大将军·七击匈奴"},
    {"cluster": "汉武盛世", "from": "卫青", "to": "霍去病", "type": "亲族", "label": "舅甥·大汉帝国双璧"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "霍去病", "type": "君臣", "label": "冠军侯·封狼居胥"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "李广", "type": "君臣", "label": "飞将军数奇不封侯"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "张骞", "type": "君臣", "label": "凿空西域"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "司马迁", "type": "君臣", "label": "李陵之祸·发愤著《史记》"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "主父偃", "type": "君臣", "label": "献推恩令"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "公孙弘", "type": "君臣", "label": "布衣封侯拜相"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "司马相如", "type": "君臣", "label": "辞赋大家·通西南夷"},
    {"cluster": "汉武盛世", "from": "汉武帝", "to": "东方朔", "type": "君臣", "label": "滑稽讽谏"},
    {"cluster": "汉武盛世", "from": "刘邦", "to": "冒顿单于", "type": "宿敌", "label": "白登之围"},
    {"cluster": "汉武盛世", "from": "刘邦", "to": "赵佗", "type": "同盟", "label": "遣陆贾招抚南越"},
]

timeline = []
region_map = {r["id"]: [] for r in REGIONS}
people_hits = {spec[0]: [] for spec in PEOPLE_SPEC}

for item in catalog:
    v = item["volume"]
    vp = os.path.join(DATA_DIR, f"volumes/{v}.json")
    vd = json.load(open(vp, encoding="utf-8"))
    for s_idx, sec in enumerate(vd["sections"]):
        y = sec.get("year") or 0
        era = era_of(y)
        regs = classify_regions(sec)
        places = [p[2] for p in sec.get("route", []) if len(p) >= 3]
        first_pt = sec["route"][0] if sec.get("route") else [108.94, 34.26, "长安"]

        entry = {
            "v": v,
            "s": s_idx,
            "title": vd["title"],
            "head": sec.get("head") or f"第 {s_idx + 1} 节",
            "year": y,
            "era": era,
            "regions": regs,
            "places": places[:4],
            "coord": [first_pt[0], first_pt[1], first_pt[2] if len(first_pt) >= 3 else ""],
        }
        timeline.append(entry)
        for rid in regs:
            region_map[rid].append(entry)

        # Match people in section title + head + desc + text
        sec_blob = vd["title"] + " " + sec.get("head", "") + " " + sec.get("description", "") + " " + " ".join(sec.get("text", []))
        for name, aliases, main_vol, p_era, bio in PEOPLE_SPEC:
            if any(al in sec_blob for al in aliases):
                people_hits[name].append({
                    "v": v,
                    "s": s_idx,
                    "title": vd["title"],
                    "head": entry["head"],
                    "year": y,
                    "primary": (v == main_vol),
                })

# Sort timeline chronologically: largest BCE first (earliest), then 0 (上古) first
timeline.sort(key=lambda e: (-99999 if e["year"] == 0 else -e["year"], e["v"], e["s"]))

regions_out = []
for reg in REGIONS:
    items = region_map[reg["id"]]
    items.sort(key=lambda e: (-99999 if e["year"] == 0 else -e["year"], e["v"], e["s"]))
    regions_out.append({
        "id": reg["id"],
        "name": reg["name"],
        "desc": reg["desc"],
        "center": reg["center"],
        "count": len(items),
        "items": items,
    })

people_out = []
for name, aliases, main_vol, p_era, bio in PEOPLE_SPEC:
    hits = people_hits[name]
    if not hits:
        continue
    # Sort so primary biography sections come first, then chronological
    hits.sort(key=lambda h: (0 if h["primary"] else 1, -h["year"] if h["year"] else -99999, h["v"], h["s"]))
    vols = sorted(set(h["v"] for h in hits))
    people_out.append({
        "name": name,
        "mainVol": main_vol,
        "mainTitle": vol_titles.get(main_vol, ""),
        "era": p_era,
        "bio": bio,
        "volCount": len(vols),
        "secCount": len(hits),
        "hits": hits,
    })

people_out.sort(key=lambda p: (-p["volCount"], -p["secCount"], p["mainVol"]))

out = {
    "timeline": timeline,
    "regions": regions_out,
    "people": people_out,
    "relations": RELATIONS,
}

out_path = os.path.join(DATA_DIR, "indexes.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

print(f"[OK] Built {out_path} ({os.path.getsize(out_path)//1024} KB)")
print(f"     timeline={len(timeline)} | regions={len(regions_out)} | people={len(people_out)} | relations={len(RELATIONS)}")
for r in regions_out:
    print(f"     region {r['name']}: {r['count']} sections")