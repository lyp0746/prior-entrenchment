import json,ssl,time,urllib.request,urllib.parse
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA="PriorEntrenchment/1.0 (research@sqz.app)"
f="pool_v2.json"
rows=json.load(open(f,encoding="utf-8"))
def pv(title,tries=2):
    u=("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/"
       +urllib.parse.quote(title,safe="")+"/monthly/20180101/20241231")
    for i in range(tries):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":UA})
            d=json.load(urllib.request.urlopen(r,timeout=20,context=CTX))
            it=d.get("items",[])
            return (sum(x["views"] for x in it)/len(it)) if it else 0.0
        except Exception:
            time.sleep(1)
    return None
n=0
for r in rows:
    if r.get("pv") is not None: continue
    r["pv"]=pv(r["title"].replace(" ","_"))
    n+=1
    if n%25==0:
        json.dump(rows,open(f,"w",encoding="utf-8"),ensure_ascii=False,indent=1); print("saved at",n,flush=True)
json.dump(rows,open(f,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("done, fetched",n, "missing pv:",sum(1 for x in rows if x.get("pv") is None))
