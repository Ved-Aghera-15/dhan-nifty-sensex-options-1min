import gzip, json, sys
d = json.load(gzip.open(sys.argv[1]))
print({k: (v if not isinstance(v, (dict, list)) else type(v).__name__) for k, v in d.items()})
if "series" in d:
    for name, s in list(d["series"].items())[:2]:
        print(name, {k: (len(v), v[:3]) for k, v in s.items()})
else:
    for name, c in list(d["contracts"].items())[:2]:
        print(name, c["strike"], c["type"], {k: (len(v), v[:3]) for k, v in c["data"].items()})
