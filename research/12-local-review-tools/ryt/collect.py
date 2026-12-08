import json, sys, time
from google_play_scraper import reviews, Sort, app
PID = "my.rytbank.app"
OUT = sys.argv[1]
rows = {}
meta = {}
try:
    a = app(PID, lang="en", country="my")
    meta = {k: a.get(k) for k in ("title","score","ratings","reviews","installs","released","updated","version")}
except Exception as ex:
    meta = {"err": str(ex)}
print("meta", meta, flush=True)
for lang in ("en", "ms"):
    token = None; got = 0
    while got < 10000:
        for attempt in range(3):
            try:
                res, token = reviews(PID, lang=lang, country="my", sort=Sort.NEWEST, count=200, continuation_token=token)
                break
            except Exception as ex:
                print("err", ex); time.sleep(5); res = []
        if not res: break
        for x in res:
            rid = x["reviewId"]
            if rid in rows:
                rows[rid]["langs"].append(lang); continue
            rows[rid] = {"id": rid, "langs": [lang], "rating": x["score"], "text": x["content"] or "",
                         "date": str(x["at"]), "author": x["userName"], "version": x.get("reviewCreatedVersion"),
                         "thumbs": x.get("thumbsUpCount"), "reply": x.get("replyContent"),
                         "link": f"https://play.google.com/store/apps/details?id={PID}&reviewId={rid}"}
        got += len(res)
        print(lang, got, len(rows), flush=True)
        if token is None or getattr(token, "token", None) is None: break
        time.sleep(0.5)
json.dump({"meta": meta, "rows": list(rows.values())}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, default=str)
print("total unique", len(rows))
