import json, sys, statistics, collections
sys.stdout.reconfigure(encoding="utf-8")
D = sys.argv[1]
rows = json.load(open(D + "/ryt_reviews.json", encoding="utf-8"))["rows"]
cand = json.load(open(D + "/candidates.json", encoding="utf-8"))
extra = {a: next(r for r in rows if r["author"] == a) for a in ("Elriq Gonzales", "ToNY MoNTaNa", "Eddie WZ WT")}
# AI coding: tier S = evaluates Ryt AI assistant/AI features; B = AI label/branding only; O = other AI (eKYC, AI collection call, sarcasm about non-AI processes)
S = dict(  # idx: (sentiment, themes)
 [(0,("neg","N3")),(2,("pos","T2 T1")),(5,("pos","T3")),(6,("pos","T1")),(10,("pos","T3")),(13,("pos","T3")),(15,("pos","T3")),
  (16,("pos","T5")),(22,("pos","T3")),(25,("pos","T3")),(29,("pos","T3")),(30,("neg","N3")),(36,("pos","T1 T5")),(38,("pos","T3")),
  (40,("pos","T2 T1")),(48,("neg","N3")),(49,("pos","T1")),(51,("pos","T1")),(57,("neg","N1 N5")),(59,("pos","T1")),(60,("pos","T1")),
  (62,("pos","T3")),(63,("pos","T5")),(64,("neg","N1")),(65,("pos","T1 T6")),(66,("pos","T5")),(67,("pos","T2 T1")),(68,("pos","T1")),
  (69,("pos","T3")),(70,("pos","T3")),(72,("pos","T2 T6")),(73,("pos","T1")),(76,("pos","T1")),(77,("pos","T3")),(79,("pos","T3")),
  (81,("pos","T1 T2")),(85,("pos","T1")),(86,("pos","T1")),(89,("neg","N4")),(91,("pos","T1")),(92,("pos","T1")),(95,("pos","T4")),
  (97,("pos","T3")),(98,("pos","T3")),(99,("pos","T1")),(100,("pos","T3")),(101,("pos","T3")),(102,("pos","T4")),(104,("pos","T4")),
  (105,("pos","T2")),(106,("pos","T1")),(108,("pos","T3")),(109,("neg","N6")),(110,("pos","T1")),(111,("neg","N5")),(113,("pos","T3")),
  (116,("pos","T1")),(119,("pos","T1 T4")),(121,("pos","T1")),(122,("pos","T1 T4")),(123,("pos","T3")),(124,("pos","T3")),(126,("pos","T1")),
  (129,("pos","T3")),(130,("pos","T2 T1")),(131,("neg","N2")),(132,("pos","T3")),(136,("mix","N1 T2")),(138,("pos","T3")),(141,("pos","T3")),
  (142,("pos","T5")),(143,("mix","N4 T1")),(147,("pos","T1")),(148,("pos","T4")),(149,("pos","T1")),(150,("pos","T1")),(151,("pos","T3")),
  (152,("pos","T3")),(153,("pos","T3")),(154,("pos","T1")),(156,("pos","T2 T1")),(158,("pos","T1")),(159,("pos","T3")),(160,("pos","T1")),
  (162,("pos","T3")),(164,("pos","T1")),(167,("pos","T2 T1")),(168,("pos","T1"))])
B = {4:"pos",8:"pos",12:"pos",14:"pos",20:"pos",21:"pos",31:"pos",32:"pos",35:"pos",37:"pos",39:"pos",42:"pos",50:"pos",52:"neu",54:"pos",55:"pos",
     56:"pos",61:"neu",74:"pos",75:"neu",82:"pos",84:"pos",87:"pos",90:"pos",94:"pos",103:"pos",112:"pos",114:"pos",115:"pos",117:"pos",
     133:"pos",134:"pos",139:"pos",145:"pos",146:"pos",157:"neu",161:"pos",165:"pos",166:"pos"}
O = {11:"neg",78:"neg",96:"neg",127:"neg",144:"neg",163:"neg"}
FP_AI = [80,1,3,7,9,17,18,19,23,24,26,27,28,33,34,41,43,44,45,46,47,53,58,71,83,88,93,107,118,120,125,128,135,137,140,155]
# Tracking coding: core = spending tracking / insights / transaction records; broad = budgeting / money management (pockets etc.)
TRK_CORE = {36:("pos","asks Ryt AI to pull up past transactions"),44:("neg","Insights page takes 11 s to load"),
            142:("pos","'insights & AI chat is something useful'"),"ToNY MoNTaNa":("pos","'proper record for all transaction'")}
TRK_BROAD = {26:"pos",34:"pos",46:"pos",118:"pos","Eddie WZ WT":"pos"}
allidx = set(S)|set(B)|set(O)|set(FP_AI)|{68,129,142}
missing = [i for i,r in enumerate(cand) if r["ai_rx"] and i not in set(S)|set(B)|set(O)|set(FP_AI)]
assert not (set(S)&set(B)) and not (set(S)&set(O)) and not (set(B)&set(O))
assert not (set(FP_AI)&(set(S)|set(B)|set(O))), set(FP_AI)&(set(S)|set(B)|set(O))
print("uncoded AI-regex candidates:", missing)
get = lambda k: extra[k] if isinstance(k,str) else cand[k]
Sx = dict(S); Sx["Elriq Gonzales"] = ("pos","T1")
N = len(rows); mean_all = statistics.mean(r["rating"] for r in rows)
def summ(name, items):
    rs = [get(k) for k in items]; sent = collections.Counter(v for v in items.values())
    n = len(rs); m = statistics.mean(r["rating"] for r in rs)
    print(f"{name}: n={n} ({100*n/N:.1f}% of all) mean stars={m:.2f} " + " ".join(f"{k}={v} ({100*v/n:.0f}%)" for k,v in sent.most_common()))
    return rs
print(f"ALL: n={N} mean stars={mean_all:.2f} 5*share={100*sum(r['rating']==5 for r in rows)/N:.1f}% 1-2*share={100*sum(r['rating']<=2 for r in rows)/N:.1f}%")
s_rs = summ("AI substantive (S)", {k:v[0] for k,v in Sx.items()})
allai = {**{k:v[0] for k,v in Sx.items()}, **B, **O}
summ("AI any genuine mention (S+B+O)", allai)
summ("AI label-only (B)", B); summ("AI other (O)", O)
summ("Tracking core", {k:v[0] for k,v in TRK_CORE.items()})
summ("Tracking core+broad", {**{k:v[0] for k,v in TRK_CORE.items()}, **TRK_BROAD})
nonai = [r for r in rows if r["id"] not in {get(k)["id"] for k in allai}]
print(f"non-AI-mention reviews: n={len(nonai)} mean={statistics.mean(r['rating'] for r in nonai):.2f}")
print("S star dist", collections.Counter(r["rating"] for r in s_rs))
print("AI regex raw hits", sum(r["ai_rx"] for r in cand), "tracking regex raw hits", sum(r["sp_rx"] for r in cand))
print("FP AI-regex dropped", sum(1 for i in FP_AI if cand[i]["ai_rx"]))
th = collections.Counter(t for k,(s,ts) in Sx.items() for t in ts.split())
print("themes (S tier, multi-tag):", th.most_common())
# date split
for half,cond in (("<=2025-12-31", lambda d: d<="2025-12-31"), (">=2026-01-01", lambda d: d>="2026-01-01")):
    sub = {k:v for k,v in Sx.items() if cond(get(k)["date"][:10])}
    c = collections.Counter(v[0] for v in sub.values())
    tot = [r for r in rows if cond(r["date"][:10])]
    print(half, "S n", len(sub), dict(c), "all reviews in period", len(tot))
json.dump([{**get(k), "tier":"S", "sent":v[0], "themes":v[1]} for k,v in Sx.items()] +
          [{**get(k), "tier":"B", "sent":v} for k,v in B.items()] + [{**get(k), "tier":"O", "sent":v} for k,v in O.items()],
          open(D + "/ai_coded.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
for k in [36,44,142,"ToNY MoNTaNa"]+[0,57,64,30,48,131,89,136,143, 40,72,81,156,167,36,65]:
    r = get(k); print(k, r["rating"], r["date"][:10], r["author"], r["link"])
