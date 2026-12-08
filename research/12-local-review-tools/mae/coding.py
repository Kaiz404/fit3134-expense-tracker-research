# Hand coding by reading every keyword hit. id suffix (last 8 chars) -> (sentiment, depth, themes)
# sentiment: P positive, N negative, M mixed, R request/neutral ; depth: S specific experience, G generic/passing mention
TRACKER = {
"43547e3c":("M","S","edit"), "047fa9a7":("P","G","help"), "106b1db9":("P","G","help"), "3e8a23e4":("P","G","help"),
"3820c666":("P","G","help"), "7bda1db6":("N","S","edit"), "8eda74e2":("N","G","general"), "1931c0ad":("P","G","help"),
"9ad6d239":("P","G","help"), "cff37065":("N","S","slow edit exclude"), "fcfb8ca7":("P","G","help"), "2b3b26c1":("P","G","help"),
"e9b20380":("P","G","help"), "21fbc724":("P","S","auto help"), "aae07fd7":("P","G","help"), "72b0b00c":("P","S","auto"),
"5bd26e54":("M","S","help dup"), "f60d5911":("N","S","dup"), "0af9b3ee":("P","G","help"), "2f28502d":("P","G","help"),
"80a715b1":("P","G","help"), "f6a2c2c9":("P","G","help"), "8d60d613":("P","G","help"), "662aa6c5":("P","G","help"),
"93ad9401":("P","G","help"), "b713567d":("P","G","help"), "1e006a49":("P","G","help"), "2679f60e":("N","S","screenshot"),
"c8630ee3":("N","S","screenshot"), "ddc5e8f3":("N","S","edit"), "20d91645":("P","G","help"), "d157cb85":("N","S","nofeature"),
"28551ffe":("N","S","dup"), "01dfe4d4":("P","G","help"), "9ca63d90":("N","S","dup wrong"), "2178af3c":("N","S","dup"),
"67175844":("N","S","dup edit"), "ba3a4e31":("P","G","help"), "1d624b97":("N","S","slow edit dup abandon"), "11350b54":("N","S","notupdate"),
"b5c753c3":("N","S","manual"), "319b8892":("N","S","edit"), "5f74a303":("M","S","help dup"), "70e0f1a9":("N","S","rules"),
"fbc8dde9":("N","S","slow"), "aad495cf":("N","S","receipt"), "5db20ba0":("P","G","help"), "f2394a8a":("P","G","help"),
"31a6b05b":("N","S","edit wrong"), "d077420c":("N","S","edit"), "3f4555f0":("N","S","ui"), "bfe101ad":("N","S","edit"),
"be43e15b":("M","S","help rules"), "4e1b4b92":("M","S","auto edit slow"), "9ac37feb":("P","G","help"), "b4fb3cb2":("N","S","edit manual"),
"82017bf2":("N","S","wrong edit abandon"), "c756f9b5":("N","S","edit"), "90194c0f":("R","S","nofeature"), "d53c3a4b":("P","G","help"),
"a9bad4fb":("M","S","help manual"), "65809c31":("P","G","help"), "fb6ec2cd":("N","S","manual wrong"), "ec08edf9":("N","S","edit"),
"ca0efe1d":("N","S","edit"), "90c90799":("P","S","help"), "e5871f1a":("P","S","help"), "96d006dd":("N","S","receipt"),
"a4e4cd6c":("P","G","help"), "854f403a":("N","S","notupdate"),
}
THEMES = {
 "help":"Helps track spending / budget / see where money goes (+)", "auto":"Auto-categorisation praised (+)",
 "edit":"Can't edit/save a transaction's category (error, not saved)", "dup":"Duplicate / double-counted transactions",
 "wrong":"Wrong category or wrong/incomplete totals", "manual":"Manual (cash) expense entry fails",
 "slow":"Slow / unresponsive Expenses screen", "rules":"Must recategorise one-by-one (no merchant rules / bulk edit)",
 "exclude":"No 'exclude from expenses' option", "nofeature":"Missing view/filter (income, date range)",
 "screenshot":"Screenshot of Expenses blocked", "receipt":"Receipt problems inside Expenses",
 "notupdate":"Expenses not updating / not loading", "ui":"Layout (can't see expenses + balance together)",
 "abandon":"Stopped using it / moved to another app", "general":"Generic 'poor expense tracking'",
}
# Tabung (goal savings) — Tabung Haji (pilgrimage fund) and off-topic mentions excluded
TABUNG = {}
for s,ids in {
 "P":"8b338e84 14ad551d 25001c6d 2178db00 13184612 9ad6d239 505fd340 c6a71773 1c82d856 dfe7bf0e 21fbc724 f8c62024 b30c9ae9 2f28502d f6a2c2c9 e9197ed1 b20e510d 2b7c3e04 8c1a3eba b4b8987e 52458f5f ff35c5d0 2a626457 d235213e d83684d7 b8854615 18a01c61 40f71f78 dc8405e5 c3221517 878766d0",
 "M":"ad4ad70d dba7ac55 5210afe8 3e87114e e4033716 5d097910",
 "R":"454e434e 9bef8045 9b5d2b24 6d74128f 319ce81a",
 "N":"ce2b8350 b6becf70 faf29b25 0a296ca5 d6776959 30fee826 b6e1ec72 c13d8574 421f7687 2f7b256b afd0686f 92e9d227 a1a9f55a e7b5c36b 04bf77a6 b725eea9 b21f4375 b1e28aeb fc12fa40 bf905387 9f3ea7dd a7dd7ccf 55ec166c d1f06c48 6ec05e89 a6f39f2a 945dce4b b74cbf9e 5641a5ce 11fa2b0f ea5dcea5 3261b107 a189859f 73e3946a ee0557e0 45c40d08 b58e4058 57b58cfe 33eb6741 01f11a1c 2daf60eb 4c45998b 24f14aa4 6c826ff7 333c7e6b f474d962 6ea47a88 d421624d cb50a86e e96c9b85 4933fd0c 089206ef 6868ca93 15613b89 8c2f171c 76e45514 8585c876 8fb4b087 0c8b2c7c 5006b06b 70f53424 7948c7f3 37778218 4a0a05c5 9ff3cdb7 0fdb7dc0 b8b685d9 ee358fa7 40596daf 061d8493 094ca3b0 033d18c3 55805ab1 45c1f792 ca037cbd 8a5cb209 b44ee39f 234eb6d7 854d0d29 b8465a94",
}.items():
    for i in ids.split(): TABUNG[i]=s
