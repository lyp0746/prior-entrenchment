# -*- coding: utf-8 -*-
"""荣誉分类：把 Wikidata P166 的奖项分成「硬国家奖」「同行学术奖」。

产出：
  data/pool_v2_awards.csv  —— 每人 n_state / n_peer / n_hard / 命中项
  data/pool_v2_summary.json —— 汇总（30/16/14 类数字的复算入口）
"""
import json, os, ssl, time, urllib.parse, urllib.request, csv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "PriorEntrenchment/1.0 (research@sqz.app)"
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE

STATE = ("order of", "hero of", "stalin prize", "lenin prize", "state prize", "ussr state",
         "people's artist", "people's scientist", "honoured", "honored", "merited",
         "red banner", "socialist labour", "national prize of", "prime minister",
         "presidential", "medal of the order", "glory", "state award", "dprk", "kim",
         "labour red banner", "patriotic war", "friendship of peoples")
HARD = ("hero of socialist labour", "stalin prize", "lenin prize", "ussr state prize",
        "state prize of the russian", "honoured scientist", "honoured doctor",
        "merited scientist", "honoured worker", "people's artist", "people's scientist",
        "socialist labour", "national prize of", "state prize")
PEER = ("nobel", "fields", "abel", "wolf", "turing", "lasker", "pritzker", "balzan",
        "kyoto", "chern", "shaw", "breakthrough", "crafoord", "gairdner", "copley",
        "rumford", "franklin medal", "dirac", "max planck medal", "priestley", "welch",
        "rolf schock", "kluge", "berggruen", "holberg", "national medal of science",
        "templeton", "guggenheim", "macarthur", "royal society", "academy")


def sparql(q, tries=5):
    u = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for i in range(tries):
        try:
            r = urllib.request.Request(u, headers={"User-Agent": UA,
                                                   "Accept": "application/sparql-results+json"})
            with urllib.request.urlopen(r, timeout=150, context=CTX) as resp:
                return json.load(resp)
        except Exception:
            time.sleep(6 + 4 * i)
    return None


def main():
    rows = json.load(open(os.path.join(ROOT, "data", "pool_v2.json"), encoding="utf-8"))
    qids = [r["qid"] for r in rows]
    aw = {}
    for i in range(0, len(qids), 120):
        v = " ".join("wd:" + x for x in qids[i:i + 120])
        d = sparql("""SELECT ?p ?awLabel WHERE { VALUES ?p { %s } ?p wdt:P166 ?aw .
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }""" % v)
        if d:
            for b in d["results"]["bindings"]:
                aw.setdefault(b["p"]["value"].rsplit("/", 1)[-1], []).append(b["awLabel"]["value"])
        time.sleep(2)

    out = []
    for r in rows:
        L = [x.lower() for x in aw.get(r["qid"], [])]
        st = sorted({x for x in L if any(k in x for k in STATE)})
        hd = sorted({x for x in L if any(k in x for k in HARD)})
        pr = sorted({x for x in L if any(k in x for k in PEER)})
        out.append(dict(title=r["title"], qid=r["qid"], disc=r["disc"], stratum=r["stratum"],
                        pv=r.get("pv"), n_top=r.get("n_top"),
                        n_state=len(st), n_peer=len(pr), n_hard=len(hd),
                        hard_items="; ".join(hd)[:180], peer_items="; ".join(pr)[:180]))
    with open(os.path.join(ROOT, "data", "pool_v2_awards.csv"), "w", newline="",
              encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

    life = [x for x in out if x["pv"] is not None]
    hard = [x for x in life if x["n_hard"] >= 1]
    hard_nopeer = [x for x in hard if x["n_peer"] == 0]
    both = [x for x in hard if x["n_peer"] >= 1]
    summ = dict(n=len(out), n_with_pv=len(life),
                n_hard=len(hard), n_hard_nopeer=len(hard_nopeer), n_hard_and_peer=len(both),
                hard_nopeer_names=[x["title"] for x in hard_nopeer],
                hard_and_peer_names=[x["title"] for x in both][:20],
                n_peer_any=sum(1 for x in out if x["n_peer"] >= 1))
    json.dump(summ, open(os.path.join(ROOT, "data", "pool_v2_summary_2.json"), "w",
                         encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False, indent=1)[:2000])


if __name__ == "__main__":
    main()
