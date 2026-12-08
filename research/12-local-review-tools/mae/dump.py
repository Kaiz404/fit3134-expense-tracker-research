import json, sys
sys.stdout.reconfigure(encoding="utf-8")
rows = json.load(open(sys.argv[1], encoding="utf-8"))
rows.sort(key=lambda r: r["date"], reverse=True)
for i,r in enumerate(rows):
    print(f"#{i} {r['id'][-8:]} {r['rating']}* {r['date'][:10]} {r['lang_req']} {r.get('kw','')} :: {r['text']}")
