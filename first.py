result = []

candidates = [
    {"name": "Sarah", "Score":70}, 
    {"name": "Anu", "Score":60},
    {"name": "Meera", "Score":58},
    {"name": "Anil", "Score":80},
    {"name": "Riya", "Score":80},
]

for c in candidates:
    if c["Score"] >= 60:
        found = False

        for r in result:
            if r['name'] == c['name']:
                found = True
                if c["Score"] > r["Score"]:
                    r["Score"] = c["Score"]

        if not found:
            result.append(c)

result.sort(key = lambda x: x["Score"], reverse = True)

print(result)


