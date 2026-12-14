import re,json,subprocess,sys,html
def fetch(slug):
    p=subprocess.run(["curl","-s","-H","User-Agent: Mozilla/5.0",
      f"https://openstax.org/books/{slug}/pages/1-introduction"],capture_output=True,timeout=60)
    h=p.stdout.decode("utf-8","replace")
    i=h.find('"tree":')
    if i<0: return None
    s=h[i+7:]
    depth=0; end=None
    for k,ch in enumerate(s):
        if ch=='{':depth+=1
        elif ch=='}':
            depth-=1
            if depth==0: end=k+1; break
    try: tree=json.loads(s[:end])
    except Exception as e: return None
    out=[]
    def clean(t): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))).strip()
    def walk(node,level=0):
        for c in node.get("contents",[]):
            tt=clean(c.get("title",""))
            if c.get("toc_type") in ("chapter",) or (level==0 and c.get("toc_type")=="unit"):
                out.append(("  "*level)+tt)
            walk(c,level+1)
    walk(tree)
    return out
for slug in sys.argv[1:]:
    r=fetch(slug)
    print("="*60); print(slug, len(r) if r else "FAIL")
    if r:
        for x in r[:40]: print("  ",x[:90])
