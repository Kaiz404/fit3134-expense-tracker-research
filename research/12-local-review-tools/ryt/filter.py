import json, re, sys, collections, statistics
d = json.load(open(sys.argv[1], encoding="utf-8")); rows = d["rows"]
dates = sorted(r["date"] for r in rows)
print("n", len(rows), "range", dates[0], dates[-1])
print("by lang", collections.Counter(r["langs"][0] for r in rows))
print("mean stars all", statistics.mean(r["rating"] for r in rows), collections.Counter(r["rating"] for r in rows))
print("nonempty text", sum(1 for r in rows if r["text"].strip()))
AI = re.compile(r"(\bryt ?ai\b|\bai\b|\ba\.i\.?|\bchat\w*|\bassistant|\bbot\b|chatbot|\bask(ed|ing)?\b|\breceipts?\b|\bresit\b|screenshot|tangkap ?layar|\bprompt|\bgpt\b|artificial)", re.I)
SP = re.compile(r"(spend\w*|expens\w*|\btrack\w*|insight\w*|budget\w*|categor\w*|perbelanjaan|belanja|bajet|kategori|analy[sz]\w*|analisis)", re.I)
ai = [r for r in rows if AI.search(r["text"])]
sp = [r for r in rows if SP.search(r["text"])]
print("AI regex", len(ai), "SP regex", len(sp), "both", len({r['id'] for r in ai}&{r['id'] for r in sp}))
cand = {r["id"]: r for r in ai+sp}
out = []
for r in sorted(cand.values(), key=lambda r: r["date"], reverse=True):
    out.append({**r, "ai_rx": bool(AI.search(r["text"])), "sp_rx": bool(SP.search(r["text"]))})
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("candidates", len(out))
