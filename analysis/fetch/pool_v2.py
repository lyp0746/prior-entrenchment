# -*- coding: utf-8 -*-
"""800 人分层抽样 v2：Wikidata 以「工作领域 P101」取人（排除仅有该训练背景的名人），
含 en-wiki 条目、出生年、sitelinks；批量取 P166/P463/顶级奖。"""
import json, os, ssl, time, random, urllib.parse, urllib.request

OUT = os.path.dirname(os.path.abspath(__file__))
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = "PriorEntrenchment/1.0 (research@sqz.app)"
FIELD = {"math": "Q395", "physics": "Q413", "chem": "Q2329", "life": "Q420",
         "clinical": "Q11190", "phil": "Q5891", "soc": "Q8134", "cs": "Q21198"}

def sparql(q, tries=5):
    u = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for i in range(tries):
        try:
            r = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
            with urllib.request.urlopen(r, timeout=120, context=CTX) as resp:
                return json.load(resp)
        except Exception as e:
            if i == tries - 1:
                print("  FAIL", str(e)[:60], flush=True); return None
            time.sleep(6 + 4 * i)

people = {}
for disc, q in FIELD.items():
    d = sparql(f"""SELECT ?p ?birth ?sites ?article WHERE {{
      ?p wdt:P101 wd:{q} ; wdt:P569 ?birth .
      ?article schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/> .
      ?p wikibase:sitelinks ?sites .
      FILTER(?sites >= 15)
      FILTER(YEAR(?birth) >= 1850 && YEAR(?birth) <= 1985)
    }} ORDER BY DESC(?sites) LIMIT 200""")
    rows = []
    if d:
        for b in d["results"]["bindings"]:
            rows.append(dict(qid=b["p"]["value"].rsplit("/", 1)[-1],
                             birth=int(b["birth"]["value"][:4]),
                             sites=int(b["sites"]["value"]),
                             title=urllib.parse.unquote(b["article"]["value"].rsplit("/", 1)[-1])))
    people[disc] = rows
    print(f"{disc:<9}{len(rows)}", flush=True)
    time.sleep(1.5)

random.seed(20261214)
sample = []
for disc, rows in people.items():
    n = len(rows)
    if n <= 40:
        elite, mid, edge = rows, [], []
    else:
        elite = rows[:40]
        mid = random.sample(rows[40:min(100, n)], k=min(30, max(0, min(100, n) - 40)))
        tail = rows[max(100, n - 70):]
        edge = random.sample(tail, k=min(30, len(tail)))
    for r, st in [(x, "elite") for x in elite] + [(x, "mid") for x in mid] + [(x, "edge") for x in edge]:
        r = dict(r); r["disc"] = disc; r["stratum"] = st; sample.append(r)
print("sample", len(sample), flush=True)

qids = [r["qid"] for r in sample]
counts, top = {}, {}
TOP = ["Nobel", "Fields", "Abel", "Wolf", "Turing", "Lasker", "Pritzker", "Balzan", "Kyoto",
       "Chern", "Shaw", "Breakthrough", "Crafoord", "Gairdner", "National Medal of Science",
       "Copley", "Rumford", "Franklin Medal", "Dirac", "Max Planck Medal", "Priestley",
       "Welch", "Rolf Schock", "Kluge", "Berggruen", "Holberg", "Templeton"]
for i in range(0, len(qids), 100):
    chunk = qids[i:i + 100]
    v = " ".join("wd:" + x for x in chunk)
    d = sparql(f"""SELECT ?p (COUNT(DISTINCT ?a) AS ?aw) (COUNT(DISTINCT ?m) AS ?mb) WHERE {{
      VALUES ?p {{ {v} }} OPTIONAL {{ ?p wdt:P166 ?a }} OPTIONAL {{ ?p wdt:P463 ?m }}
    }} GROUP BY ?p""")
    if d:
        for b in d["results"]["bindings"]:
            counts[b["p"]["value"].rsplit("/", 1)[-1]] = (int(b["aw"]["value"]), int(b["mb"]["value"]))
    d = sparql(f"""SELECT ?p ?awLabel WHERE {{ VALUES ?p {{ {v} }} ?p wdt:P166 ?aw .
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}""")
    if d:
        for b in d["results"]["bindings"]:
            if any(k.lower() in b["awLabel"]["value"].lower() for k in TOP):
                q0 = b["p"]["value"].rsplit("/", 1)[-1]
                top[q0] = top.get(q0, 0) + 1
    print(f"  batch {i//100+1} counts={len(counts)} top={len(top)}", flush=True)
    time.sleep(2)

for r in sample:
    a, m = counts.get(r["qid"], (0, 0))
    r["n_awards"] = a; r["n_member"] = m; r["n_top"] = top.get(r["qid"], 0)

json.dump(sample, open(os.path.join(OUT, "pool_v2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("saved", len(sample))
