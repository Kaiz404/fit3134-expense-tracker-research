import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
rows = json.load(open(sys.argv[1], encoding="utf-8"))["rows"]
hit = {r["id"] for r in json.load(open(sys.argv[2], encoding="utf-8"))}
rx = re.compile(r"\bgra(ph|f)\w*|\bchart|carta|analy[sz]\w*|analisis|pie\b|label\w*|uncategor|\bkategori|tag(ging)?\b|money (in|out)|cash ?flow|monthly (summary|report)|laporan|catat\w*|\bjejak\w*|pantau\w*|\bpfm\b|financial (planner|insight|tool)|duit (keluar|masuk) (bulanan|sebulan)", re.I)
for r in rows:
    if r["id"] in hit: continue
    if rx.search(r["text"]): print(f"{r['id'][-8:]} {r['rating']}* {r['date'][:10]} :: {r['text'][:300]}")
