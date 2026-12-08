import json, sys, time
from google_play_scraper import reviews, Sort, app
PID = "com.maybank2u.life"
OUT = sys.argv[1]; TARGET = int(sys.argv[2])
rows = []; seen = set()
try:
    a = app(PID, lang="en", country="my")
    meta = {k: a.get(k) for k in ("title","score","ratings","reviews","installs","version","updated")}
except Exception as ex:
    meta = {"err": str(ex)}
print("meta", meta, flush=True)
for lang in ("en", "ms"):
    tok = None; got = 0
    while got < TARGET:
        for attempt in range(3):
            try:
                res, tok = reviews(PID, lang=lang, country="my", sort=Sort.NEWEST, count=min(200, TARGET-got), continuation_token=tok)
                break
            except Exception as ex:
                print("err", ex, flush=True); time.sleep(5); res = []
        if not res: break
        for x in res:
            got += 1
            if x["reviewId"] in seen: continue
            seen.add(x["reviewId"])
            rows.append({"id": x["reviewId"], "lang_req": lang, "rating": x["score"], "text": x["content"] or "",
                         "date": str(x["at"]), "author": x["userName"], "version": x.get("reviewCreatedVersion") or x.get("appVersion"),
                         "thumbs": x.get("thumbsUpCount"), "reply": x.get("replyContent"),
                         "link": f"https://play.google.com/store/apps/details?id={PID}&reviewId={x['reviewId']}"})
        if tok is None or getattr(tok, "token", 1) is None: break
        time.sleep(0.5)
    print(lang, "fetched", got, "unique total", len(rows), flush=True)
json.dump({"meta": meta, "rows": rows}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, default=str)
print("total", len(rows))
