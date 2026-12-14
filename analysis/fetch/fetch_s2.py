# -*- coding: utf-8 -*-
"""百级学者 A_in(Semantic Scholar h) / A_out(Wikipedia 月均浏览) 采集
分区目的性抽样：elite / mid / edge 三层，九个学科。
增量落盘 JSONL，超时不丢数据。"""
import json, time, os, sys, ssl, urllib.parse, urllib.request

OUT = os.path.dirname(os.path.abspath(__file__))
JSONL = os.path.join(OUT, "rows.jsonl")
UA = "series-research/1.0 (mailto:research@example.org)"
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE

S = []
def add(disc, stratum, pairs):
    for label, wiki in pairs:
        S.append((label, wiki, disc, stratum))

add("math","elite",[("Terence Tao","Terence_Tao"),("Grigori Perelman","Grigori_Perelman"),
 ("Andrew Wiles","Andrew_Wiles"),("Paul Erdos","Paul_Erd%C5%91s"),("John Nash","John_Forbes_Nash_Jr."),
 ("Alexander Grothendieck","Alexander_Grothendieck"),("John Conway","John_Horton_Conway"),
 ("William Thurston","William_Thurston"),("John Milnor","John_Milnor"),("Stephen Smale","Stephen_Smale"),
 ("Maryam Mirzakhani","Maryam_Mirzakhani"),("June Huh","June_Huh")])
add("math","edge",[("Yitang Zhang","Yitang_Zhang"),("Louis de Branges","Louis_de_Branges_de_Bourcia"),
 ("Shinichi Mochizuki","Shinichi_Mochizuki")])
add("physics","elite",[("Albert Einstein","Albert_Einstein"),("Niels Bohr","Niels_Bohr"),
 ("Werner Heisenberg","Werner_Heisenberg"),("Richard Feynman","Richard_Feynman"),
 ("Murray Gell-Mann","Murray_Gell-Mann"),("Freeman Dyson","Freeman_Dyson"),
 ("Edward Witten","Edward_Witten"),("Steven Weinberg","Steven_Weinberg"),
 ("Stephen Hawking","Stephen_Hawking"),("Roger Penrose","Roger_Penrose"),
 ("Julian Schwinger","Julian_Schwinger"),("Robert Oppenheimer","J._Robert_Oppenheimer")])
add("physics","mid",[("Ilya Prigogine","Ilya_Prigogine"),("Peter Woit","Peter_Woit"),
 ("Carlo Rovelli","Carlo_Rovelli"),("Lee Smolin","Lee_Smolin")])
add("physics","edge",[("Fred Hoyle","Fred_Hoyle"),("Halton Arp","Halton_Arp"),
 ("Brian Josephson","Brian_Josephson"),("Garrett Lisi","Garrett_Lisi")])
add("chem","elite",[("Linus Pauling","Linus_Pauling"),("Frederick Sanger","Frederick_Sanger"),
 ("Elias James Corey","Elias_James_Corey"),("K. Barry Sharpless","K._Barry_Sharpless"),
 ("Roald Hoffmann","Roald_Hoffmann"),("Walter Kohn","Walter_Kohn"),
 ("Harry Kroto","Harry_Kroto"),("Ahmed Zewail","Ahmed_Zewail")])
add("life","elite",[("Gertrude Elion","Gertrude_B._Elion"),("James Watson","James_Watson"),
 ("Francis Crick","Francis_Crick"),("E. O. Wilson","E._O._Wilson"),("Lynn Margulis","Lynn_Margulis"),
 ("Katalin Kariko","Katalin_Karik%C3%B3"),("Shinya Yamanaka","Shinya_Yamanaka"),
 ("David Baltimore","David_Baltimore"),("Elizabeth Blackburn","Elizabeth_Blackburn"),
 ("Craig Mello","Craig_Mello"),("Bruce Ames","Bruce_Ames")])
add("life","mid",[("Barry Marshall","Barry_Marshall"),("Richard Dawkins","Richard_Dawkins"),
 ("Stephen Jay Gould","Stephen_Jay_Gould"),("Craig Venter","Craig_Venter"),
 ("Aubrey de Grey","Aubrey_de_Grey")])
add("life","edge",[("Rupert Sheldrake","Rupert_Sheldrake"),("Marc Tessier-Lavigne","Marc_Tessier-Lavigne"),
 ("Piero Anversa","Piero_Anversa"),("Andrew Wakefield","Andrew_Wakefield"),
 ("Peter Duesberg","Peter_Duesberg"),("Kary Mullis","Kary_Mullis")])
add("clinical","mid",[("Ignaz Semmelweis","Ignaz_Semmelweis"),("John Ioannidis","John_Ioannidis"),
 ("Ben Goldacre","Ben_Goldacre"),("Peter Gotzsche","Peter_C._G%C3%B8tzsche"),("John Snow","John_Snow")])
add("clinical","edge",[("Mehmet Oz","Mehmet_Oz")])
add("phil","elite",[("Michel Foucault","Michel_Foucault"),("Jacques Derrida","Jacques_Derrida"),
 ("Thomas Kuhn","Thomas_Kuhn"),("Karl Popper","Karl_Popper"),("Noam Chomsky","Noam_Chomsky"),
 ("Martha Nussbaum","Martha_Nussbaum"),("Daniel Dennett","Daniel_Dennett"),
 ("Paul Feyerabend","Paul_Feyerabend")])
add("phil","edge",[("Jacques Lacan","Jacques_Lacan"),("Slavoj Zizek","Slavoj_%C5%BDi%C5%BEek"),
 ("Judith Butler","Judith_Butler"),("Bruno Latour","Bruno_Latour")])
add("soc","elite",[("Daniel Kahneman","Daniel_Kahneman"),("Amos Tversky","Amos_Tversky"),
 ("Gary Becker","Gary_Becker"),("Milton Friedman","Milton_Friedman"),
 ("Paul Samuelson","Paul_Samuelson"),("Paul Krugman","Paul_Krugman"),
 ("Joseph Stiglitz","Joseph_Stiglitz"),("Esther Duflo","Esther_Duflo"),
 ("Steven Pinker","Steven_Pinker")])
add("soc","edge",[("Nassim Taleb","Nassim_Nicholas_Taleb")])
add("cs","elite",[("Donald Knuth","Donald_Knuth"),("Edsger Dijkstra","Edsger_W._Dijkstra"),
 ("C. A. R. Hoare","C._A._R._Hoare"),("Geoffrey Hinton","Geoffrey_Hinton"),
 ("Yann LeCun","Yann_LeCun"),("Yoshua Bengio","Yoshua_Bengio"),("Fei-Fei Li","Fei-Fei_Li"),
 ("Alan Kay","Alan_Kay"),("Judea Pearl","Judea_Pearl")])
add("cs","mid",[("Linus Torvalds","Linus_Torvalds"),("Richard Stallman","Richard_Stallman")])
add("cs","edge",[("Ted Nelson","Ted_Nelson")])
add("arch","mid",[("Christopher Alexander","Christopher_Alexander"),
 ("Buckminster Fuller","Buckminster_Fuller"),("Rem Koolhaas","Rem_Koolhaas")])

def get(url, tries=5):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
                return json.load(r), None
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code == 429:
                time.sleep(3 + 3 * i); continue
            return None, last
        except Exception as e:
            last = str(e)[:60]
            time.sleep(2 + i)
    return None, last

def s2(name):
    u = ("https://api.semanticscholar.org/graph/v1/author/search?query="
         + urllib.parse.quote(name) + "&fields=name,hIndex,citationCount,paperCount&limit=10")
    d, e = get(u)
    if d is None:
        return None, e
    best = None
    for a in d.get("data", []):
        if (a.get("paperCount") or 0) >= 5:
            if best is None or (a.get("citationCount") or 0) > (best.get("citationCount") or 0):
                best = a
    if best is None:
        return None, "no-match"
    return best, None

def pv(wiki):
    u = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
         "en.wikipedia/all-access/user/" + wiki + "/monthly/20180101/20241231")
    d, e = get(u, tries=3)
    if d is None:
        return None, e
    it = d.get("items", [])
    if not it:
        return None, "no-views"
    return round(sum(i["views"] for i in it) / len(it), 1), None

done = set()
if os.path.exists(JSONL):
    for line in open(JSONL, encoding="utf-8"):
        done.add(json.loads(line)["label"])
f = open(JSONL, "a", encoding="utf-8")
for label, wiki, disc, stratum in S:
    if label in done:
        continue
    a, e1 = s2(label)
    time.sleep(1.1)
    v, e2 = pv(wiki)
    time.sleep(0.2)
    row = dict(label=label, wiki=wiki, disc=disc, stratum=stratum,
               h=(a or {}).get("hIndex"), cites=(a or {}).get("citationCount"),
               works=(a or {}).get("paperCount"), s2_name=(a or {}).get("name"),
               pv=v, e_in=e1, e_out=e2)
    f.write(json.dumps(row, ensure_ascii=False) + "\n"); f.flush()
    print(f'{label:<24}{disc:<9}h={str(row["h"]):>4} pv={str(v):>8}  {e1 or ""}{e2 or ""}', flush=True)
f.close()
print("done")
