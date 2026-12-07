import json, re, sys, collections

TAX = {
    "P1 bank sync breaks": r"\b(sync|syncing|synced|disconnect\w*|reconnect\w*|re-?link\w*|connection (issue|error|problem)s?|won'?t connect|can'?t connect|not connecting|plaid|yodlee|mx\b|finicity|stopped (pulling|importing|updating)|not updating|missing transactions|duplicate transactions|duplicat\w+)",
    "P2 wrong auto-categorisation": r"(categori[sz]\w*|miscategori\w*|recategori\w*|wrong category|categories (are|were) wrong|rules? (don'?t|doesn'?t|do not) )",
    "P3 manual entry fatigue": r"(manual(ly)? (entry|enter|input|add)|enter (every|each) (transaction|expense|purchase)|tedious|time[- ]consuming|too much (work|effort)|forget to (log|enter|add|track))",
    "P4 price / paying to save irony": r"(subscription|too expensive|overpriced|price (increase|hike)|raised (the|their) price|paywall|\$\d+ ?(a|per|/) ?(year|yr|month|mo)|pay(ing)? to (save|budget)|cancel(led|ed)? my subscription|free version|premium|rip ?off|money grab|cash grab)",
    "P5 privacy / trust connecting banks": r"(privacy|my data|sell(ing)? (my )?data|bank (login|credentials|password)|don'?t trust|security concern|share my (bank|login)|third[- ]party access|screen ?scrap)",
    "P6 guilt / shame / avoidance": r"(anxiety|anxious|stress(ed|ful)?|ashamed|shame|guilt\w*|avoid(ing|ed)? (looking|checking|the app)|depress\w*|scared to look|overwhelm\w*|fell off|gave up|give up|quit (budgeting|tracking))",
    "P7 too complex / learning curve": r"(too complicated|complicated|confusing|learning curve|not intuitive|unintuitive|hard to (use|understand|figure)|steep|clunky|too many (steps|features|clicks))",
    "P8 no shared / couples support": r"(partner|spouse|wife|husband|couple|shared (budget|account)|joint account|household|family sharing|share with my)",
    "P9 no cash / multi-currency": r"(multi[- ]?currenc\w*|currenc(y|ies)|exchange rate|cash (spending|transactions|expenses|envelope)|track cash|foreign)",
    "P10 tells what happened, not what to do": r"(insight\w*|advice|what to do|actionable|recommendations?|forecast\w*|predict\w*|just (shows|tells)|doesn'?t (help|tell) me (how|what))",
    "P11 bugs / crashes / data loss": r"(crash\w*|bug\w*|glitch\w*|freez\w*|lost (all )?(my )?data|data (is )?gone|won'?t (load|open)|keeps logging me out|slow)",
    "P12 customer support": r"(customer (service|support)|no response|never (heard|responded|replied)|support team|refund)",
}
RX = {k: re.compile(v, re.I) for k, v in TAX.items()}

def code_reviews(path):
    rows = json.load(open(path, encoding="utf-8"))
    neg = [r for r in rows if r["rating"] <= 3]
    print(f"reviews total={len(rows)} negative(<=3*)={len(neg)}")
    apps = sorted({r["app"] for r in neg})
    per_app = collections.Counter(r["app"] for r in neg)
    tab = {k: collections.Counter() for k in TAX}
    for r in neg:
        t = (r.get("title", "") + " " + r["text"])
        for k, rx in RX.items():
            if rx.search(t):
                tab[k][r["app"]] += 1
    print("| Pain point | All neg reviews | " + " | ".join(apps) + " |")
    print("|---|---|" + "---|" * len(apps))
    print("| n (negative reviews) | " + str(len(neg)) + " | " + " | ".join(str(per_app[a]) for a in apps) + " |")
    for k in TAX:
        tot = sum(tab[k].values())
        cells = [f"{100*tab[k][a]/per_app[a]:.0f}%" if per_app[a] else "-" for a in apps]
        print(f"| {k} | {tot} ({100*tot/len(neg):.0f}%) | " + " | ".join(cells) + " |")

def code_corpus(path, label):
    rows = json.load(open(path, encoding="utf-8"))
    seen, uniq = set(), []
    for r in rows:
        if r["id"] in seen: continue
        seen.add(r["id"]); uniq.append(r)
    c = collections.Counter()
    for r in uniq:
        for k, rx in RX.items():
            if rx.search(r["text"] or ""):
                c[k] += 1
    print(f"{label}: unique docs={len(uniq)}")
    for k in TAX:
        print(f"  {k}: {c[k]} ({100*c[k]/len(uniq):.1f}%)")

if __name__ == "__main__":
    code_reviews("reviews.json")
    code_corpus("hn.json", "HN")
    if len(sys.argv) > 1:
        rows = [r for r in json.load(open("reddit.json", encoding="utf-8")) if r["code"] == "which_app"]
        json.dump(rows, open("reddit_neutral.json", "w", encoding="utf-8"), ensure_ascii=False)
        code_corpus("reddit_neutral.json", "Reddit (neutral 'which/best budgeting app' queries only)")
