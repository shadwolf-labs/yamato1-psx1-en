"""font0 text lists: the battle / bridge screens' menus, crew roster, weapon list, repair, production, star map
and fighter-formation lists. They are not in the text catalogue: each character is a 16-byte record with flags 0
and code = font0 byte offset / 4 (glyph = code / 28), drawn from font\font0.fnt (877 glyphs 16x14, 4-bit).

  python -X utf8 -I tools/font0.py [OUT.txt]   -> every distinct list, decoded (default work/font0_lists.txt)

GLYPHS maps glyph number -> character (transcribed by eye from the font; '?' = half-drawn glyphs never used).
"""
import collections
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths

GLYPHS = {}
for i, c in enumerate("0123456789", 1):
    GLYPHS[i] = c
GLYPHS.update({12:'ー',13:'∞',19:'ア',20:'イ',21:'ウ',22:'エ',23:'オ',24:'カ',25:'キ',26:'ク',27:'ケ',28:'コ',29:'サ',30:'シ',31:'ス',32:'セ',38:'タ',41:'テ',42:'ト',43:'ナ',46:'ネ',50:'フ',51:'ヘ',57:'マ',58:'ミ',60:'メ',61:'モ',62:'ヤ',65:'ラ',66:'リ',67:'ル',68:'レ',69:'ロ',70:'ワ',72:'ン',76:'ガ',77:'ギ',78:'グ',81:'ザ',82:'ジ',84:'ゼ',86:'ダ',90:'ド',95:'バ',97:'ブ',98:'ベ',100:'パ',102:'プ',108:'ェ',110:'ッ',111:'ー',114:'ャ',116:'ョ',117:'ヴ',133:'A',134:'B',135:'C',140:'H',144:'L',146:'N',148:'P',150:'R',154:'U',155:'V',156:'W',185:'o',221:'／',231:'.',232:'・',233:'：',266:'あ',267:'い',272:'き',273:'く',276:'さ',277:'し',287:'つ',294:'の',308:'も',313:'り',314:'る',315:'れ',318:'を',323:'が',343:'び',345:'べ',381:'[i1]',382:'[i2]',389:'▶'})
_ROWS = {399:'一二三全激励移動艦長室手砲撃第主副',416:'左?舷対空機銃右煙突魚雷連波門術',432:'補佐席個?操縦目的地設定準備実行',448:'解除航受信参照?医務通修理指示載',464:'射出口自装置居住区械?工作関部制',480:'御内管隊集中治療帰還生産両?宇宙',496:'戦闘揮疲労度古代進島大介森雪沖田',512:'?十真志朗徳川彦衛相原義南康雄太',528:'健郎加?藤渡酒造班活分析場攻員白',544:'兵武所各損傷?率新配先糧衝群垂直',560:'軸程多弾頭迎収束後?高精遠距離用',576:'測推般残状態正常回転能停?止使不',592:'可索能休息式上総首人敵現存数確?',608:'認在断発開始変更我々倒何終辛痛待',624:'方忘?血気盛熱漢派系統歳情報冷静',640:'知舵士同路?障害物等力併持紅点女',656:'性歴勇学者合天才?科技師仲間思優',672:'男万面飲友達頑固若談役?最年繊細',688:'几帳倍球事半径狭慎重脳根他共?食',704:'駆乗腕秀獣復低下前続木選択向換切',720:'替?皆耐命運背負今言心引締抜時来',736:'奉仕杯位?少異火器及戻業了起史破',752:'薬消耗品充電傍?陽星恒強危険水惑',768:'軌道金故郷邦観小微体?注意追従近',784:'陣形密着型円平散字号接零土?天王',800:'海冥軍線基α帯属質恐Ω座β団磁箇',816:'?底壊赤色巨子脈光黄列青七混成要',832:'塞日超?振九法図'}
for b, s in _ROWS.items():
    for i, c in enumerate(s):
        if c != "?":
            GLYPHS[b + i] = c
GLYPHS[555] = "cm"      # 三連装46cm衝撃波砲 (drawn in the kanji area)


def lists(d):
    """[(start, end, [glyph numbers])] of every font0 record list (ending FFFF 0000) in the bytes d"""
    out = []
    for m in re.finditer(rb"\x00\x00..(?:..){3}\x67\x3a\x0e\x00\x0e\x00", d, re.S):
        s = m.start()
        if s % 2 or (out and s < out[-1][1]):
            continue
        recs, p = [], s
        while p + 16 <= len(d):
            f, c = struct.unpack_from("<HH", d, p)
            if f in (0, 0x10) and d[p + 10:p + 16] == b"\x67\x3a\x0e\x00\x0e\x00" and c % 28 == 0:
                recs.append(c // 28)
                p += 16
            else:
                break
        if recs and d[p:p + 4] == b"\xff\xff\x00\x00":
            out.append((s, p + 4, recs))
    return out


def text(glyphs):
    return "".join(GLYPHS.get(g, "{%d}" % g) for g in glyphs)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(paths.ROOT, "work", "font0_lists.txt")
    seen = collections.OrderedDict()
    for name in ("DATA00.DAT", "DATA03.DAT"):
        d = open(os.path.join(paths.DISCDIR, name), "rb").read()
        for s, e, g in lists(d):
            seen.setdefault(text(g), []).append("%s:%x" % (name[4:6], s))
    with open(out, "w", encoding="utf-8") as f:
        for t, where in seen.items():
            f.write("%d\t%s\t%s\n" % (len(where), t, " ".join(where[:4])))
    print(len(seen), "distinct lists ->", out)
