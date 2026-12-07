import json, time, sys, requests
from google_play_scraper import reviews, Sort

OUT = sys.argv[1]
IOS = [
    ("YNAB", "us", 1010865877), ("YNAB", "au", 1010865877),
    ("Monarch", "us", 1459319842), ("Copilot", "us", 1447330651),
    ("Rocket Money", "us", 1130616675), ("PocketGuard", "us", 949467937),
    ("EveryDollar", "us", 942571931),
    ("WeMoney", "au", 1524236901), ("Frollo", "au", 1179563005),
    ("Goodbudget", "us", 471112395), ("Spendee", "au", 635861140),
    ("Money Manager", "au", 560481810), ("Wallet", "au", 1032467659),
]
PLAY = [
    ("YNAB", "com.youneedabudget.evergreen.app"), ("Monarch", "com.monarchmoney.mobile"),
    ("Rocket Money", "com.truebill"), ("PocketGuard", "com.pocketguard.android.app"),
    ("Goodbudget", "com.dayspringtech.envelopes"), ("Spendee", "com.cleevio.spendee"),
    ("Wallet", "com.droid4you.application.wallet"), ("Money Manager", "com.realbyteapps.moneymanagerfree"),
    ("Quicken Simplifi", "com.quicken.acme"),
]
rows = []
for name, cc, aid in IOS:
    got = 0
    for page in range(1, 11):
        url = f"https://itunes.apple.com/{cc}/rss/customerreviews/page={page}/id={aid}/sortby=mostrecent/json"
        for attempt in range(3):
            r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
            if r.status_code == 200 and r.text.strip().startswith("{"):
                break
            time.sleep(5)
        try:
            entries = r.json()["feed"].get("entry", [])
        except Exception:
            entries = []
        if isinstance(entries, dict):
            entries = [entries]
        entries = [e for e in entries if "im:rating" in e]
        if not entries:
            break
        for e in entries:
            rows.append({"src": "ios", "app": name, "cc": cc, "rating": int(e["im:rating"]["label"]),
                         "title": e["title"]["label"], "text": e["content"]["label"],
                         "date": e.get("updated", {}).get("label", ""), "author": e["author"]["name"]["label"],
                         "link": f"https://apps.apple.com/{cc}/app/id{aid}?see-all=reviews"})
            got += 1
        time.sleep(1.5)
    print("ios", name, cc, got, flush=True)
for name, pid in PLAY:
    try:
        res, _ = reviews(pid, lang="en", country="us", sort=Sort.NEWEST, count=600)
    except Exception as ex:
        print("play ERR", name, ex); continue
    for x in res:
        rows.append({"src": "play", "app": name, "cc": "us", "rating": x["score"], "title": "",
                     "text": x["content"] or "", "date": str(x["at"]), "author": x["userName"],
                     "link": f"https://play.google.com/store/apps/details?id={pid}&reviewId={x['reviewId']}"})
    print("play", name, len(res), flush=True)
json.dump(rows, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print("total", len(rows))
