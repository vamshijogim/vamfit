"""Puts the menu data of food_library.py in the two pages that hold a copy: docs/index.html (VamFit) and ../mana-illu/food/index.html (Food plan).
Run from the vamfit folder: python3 tools/put_food.py"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
from food_library import page_data
D = page_data(); dec = json.JSONDecoder()
def put(path, mark, data):
    s = open(path, encoding="utf-8").read(); assert s.count(mark) == 1, path
    i = s.index(mark) + len(mark); _, n = dec.raw_decode(s[i:])
    open(path, "w", encoding="utf-8").write(s[:i] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + s[i + n:]); print("put", path)
put(os.path.join(R, "docs", "index.html"), '"food":', D)
put(os.path.join(R, "..", "mana-illu", "food", "index.html"), "const VF=", {**{k: v for k, v in D.items() if k not in ("pools", "dinner")}, "pools": {k: D["pools"][k] for k in ("breakfast", "lunch")}})
