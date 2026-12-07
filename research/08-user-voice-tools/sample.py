import json, random, sys, re
sys.path.insert(0,'.')
from code import RX
rows=[r for r in json.load(open('reviews.json',encoding='utf-8')) if r['rating']<=3]
random.seed(7)
code=sys.argv[1]; n=int(sys.argv[2]); minlen=int(sys.argv[3]) if len(sys.argv)>3 else 80
hits=[r for r in rows if RX[code].search(r.get('title','')+' '+r['text']) and len(r['text'])>=minlen]
for r in random.sample(hits,min(n,len(hits))):
    print(f"[{r['app']}|{r['src']}|{r['rating']}*|{r['date'][:10]}] {r['title']} :: {r['text'][:420]}\n  {r['link']}")
