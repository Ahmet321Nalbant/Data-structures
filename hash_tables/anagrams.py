words = ["silent", "listen"]
groups = {}
for w in words:
    key = "".join(sorted(w))
    groups.setdefault(key, []).append(w) # setdefault şunu der: "Bu key varsa listesini ver; yoksa önce boş liste koy, sonra onu ver." Ardından append kelimeyi o listeye ekler