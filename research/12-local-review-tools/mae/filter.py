import json, sys, re, collections
d = json.load(open(sys.argv[1], encoding="utf-8")); rows = d["rows"]
KW = {
 "expense": r"expen[sc]\w*",
 "tracker/track": r"\btrack\w*",
 "budget/bajet": r"\bbudget\w*|\bbajet\w*",
 "categor/kategori": r"categor\w*|kategori\w*",
 "perbelanjaan/belanja": r"perbelanjaan|\bbelanja\w*",
 "spending/spend": r"\bspend\w*|\bspent\b",
 "insight": r"insight\w*",
 "cash record": r"cash (entry|record|expense)|manual(ly)? (entry|add|record)|rekod",
 "pengeluaran/pengurusan wang": r"pengurusan (wang|kewangan)|money management|financial management",
}
TAB = r"\btabung\w*"
RX = {k: re.compile(v, re.I) for k,v in KW.items()}
hits=[]; c=collections.Counter(); tab=[]
for r in rows:
    t=r["text"]; ks=[k for k,rx in RX.items() if rx.search(t)]
    if ks:
        for k in ks: c[k]+=1
        r["kw"]=ks; hits.append(r)
    if re.search(TAB,t,re.I): tab.append(r)
print("keyword hits", len(hits), dict(c)); print("tabung", len(tab))
json.dump(hits, open(sys.argv[2],"w",encoding="utf-8"), ensure_ascii=False)
json.dump(tab, open(sys.argv[3],"w",encoding="utf-8"), ensure_ascii=False)
