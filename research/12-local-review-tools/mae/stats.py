import json, sys, collections
d = json.load(open(sys.argv[1], encoding="utf-8")); rows = d["rows"]
for lang in ("en","ms"):
    r = [x for x in rows if x["lang_req"]==lang]
    ds = sorted(x["date"] for x in r)
    print(lang, len(r), ds[0], ds[-1], "mean", round(sum(x["rating"] for x in r)/len(r),3), collections.Counter(x["rating"] for x in r))
    print("  empty text", sum(1 for x in r if not x["text"].strip()))
for x in [x for x in rows if x["lang_req"]=="ms"][:8]: print(" ms sample:", x["text"][:100])
