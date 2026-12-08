import json, sys, csv, collections, statistics as st
sys.path.insert(0, sys.argv[2]); import coding as C
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
rows = json.load(open(R+"/mae_reviews.json", encoding="utf-8"))["rows"]
by = {}
for r in rows: by.setdefault(r["id"][-8:], []).append(r)
assert all(len(by[k])==1 for k in list(C.TRACKER)+list(C.TABUNG)), "suffix clash"
mean = lambda xs: sum(xs)/len(xs)
allstars = [r["rating"] for r in rows]
print(f"ALL: n={len(rows)} mean={mean(allstars):.2f} dates {min(r['date'] for r in rows)[:10]}..{max(r['date'] for r in rows)[:10]}")
for lang in ("en","ms"):
    s=[r["rating"] for r in rows if r["lang_req"]==lang]; print(f"  {lang}: n={len(s)} mean={mean(s):.2f}")
win = [r for r in rows if r["date"]>="2023-12-09"]
print(f"common window >=2023-12-09: n={len(win)} mean={mean([r['rating'] for r in win]):.2f}")
def report(name, codes, themes=None):
    sel = [(by[k][0], v if isinstance(v,tuple) else (v,"","")) for k,v in codes.items()]
    n=len(sel); c=collections.Counter(v[0] for _,v in sel)
    stars=[r["rating"] for r,_ in sel]
    print(f"\n{name}: N={n}  share of all={100*n/len(rows):.2f}%  share of window={100*sum(1 for r,_ in sel if r['date']>='2023-12-09')/len(win):.2f}% (n in window={sum(1 for r,_ in sel if r['date']>='2023-12-09')})")
    for s in "PNMR": print(f"  {s}: {c[s]} ({100*c[s]/n:.0f}%)")
    print(f"  mean stars={mean(stars):.2f} median={st.median(stars)} dist={sorted(collections.Counter(stars).items())}")
    print(f"  dates {min(r['date'] for r,_ in sel)[:10]}..{max(r['date'] for r,_ in sel)[:10]}")
    for s in "PNMR":
        ss=[r["rating"] for r,v in sel if v[0]==s]
        if ss: print(f"  mean stars {s}: {mean(ss):.2f}")
    if themes:
        for d in "SG":
            sub=[(r,v) for r,v in sel if v[1]==d]; cc=collections.Counter(v[0] for _,v in sub)
            print(f"  depth {d}: n={len(sub)} {dict(cc)} mean stars={mean([r['rating'] for r,_ in sub]):.2f}")
        tc=collections.Counter(t for _,v in sel for t in v[2].split())
        print("  themes:"); [print(f"    {k:10s} {n_:3d}  {themes[k]}") for k,n_ in tc.most_common()]
        yrs=collections.defaultdict(collections.Counter)
        for r,v in sel: yrs[r["date"][:4]][v[0]]+=1
        print("  by year:", {y:dict(c) for y,c in sorted(yrs.items())})
    with open(f"{R}/coded_{name}.csv","w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["reviewId","date","stars","lang_req","author","sentiment","depth","themes","text","link"])
        for r,v in sorted(sel,key=lambda x:x[0]["date"],reverse=True):
            w.writerow([r["id"],r["date"],r["rating"],r["lang_req"],r["author"],v[0],v[1],v[2],r["text"],r["link"]])
report("tracker", C.TRACKER, C.THEMES)
report("tabung", C.TABUNG)
