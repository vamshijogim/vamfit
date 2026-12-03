# -*- coding: utf-8 -*-
"""Step 11 (2026-12-02): every video checked by its written ingredient list or spoken words; unverifiable ones replaced. One-time patch."""
import re
p = "food_library.py"; s = open(p, encoding="utf-8").read()
def entry(old, new):
    global s
    r = re.compile(r'\("' + re.escape(old) + r'", "[A-Z]{2}", "[^"]*", "[a-z]+"\)(,\s*)?')
    assert len(r.findall(s)) == 1, old
    s = r.sub((lambda m: ('("%s", "%s", "%s", "%s")' % new + (m.group(1) or ""))) if new else "", s)
R = {
 "X3b4--c_Gss": ("_dVtJP53FJ4", "VK", "Ragi-wheat instant dosa (first of the two)", "dosa"),
 "9N7OigDqFfg": ("2FQrRbymX_8", "VK", "Tappale toor-dal dosa", "dosa"),
 "uwFxjTUKzTw": ("KD2ya9ZPqjI", "VF", "Jowar buttermilk upma", "upma"),
 "vuIbR02aITU": ("ps0C2RDb_pY", "VF", "Broken-wheat upma", "upma"),
 "eT5OgSCXVgs": ("5bE1ETeF_tY", "VF", "Oats kichidi with sprouts", "upma"),
 "yNDmKqhkSzM": ("HjpPW3nQDjs", "VK", "Brinjal + sprouted horsegram gravy", "legume"),
 "gea_QaXQTyQ": ("BlHO_scRl68", "VK", "Broken-wheat moong khichdi", "khichdi"),
 "tR6BvgcbaIY": ("zLizfgc7ANA", "VF", "Rajma masala", "rajma"),
 "s6xTeg_mZ2c": ("5hT15GlcPdQ", "VK", "Cabbage + sprouted horsegram huli", "legume"),
 "HWe7zSZwKHY": ("JFL7Hom2JZM", "VF", "Soya sukka", "soya"),
 "07binZiwiG8": ("DKev9aLdh6g", "VK", "Brown chana masala", "beans"),
 "X1uSjzlIYhQ": ("n3pvo6oPyZk", "VK", "Palak + black-eyed beans masala", "beans"),
 "6slodXiCFgw": None, "MdMgeesq59M": None, "F5tPbZWxV5Y": None,
 "VyjzRppKTsA": ("pt6xRr57emA", "VF", "Paneer capsicum masala", "paneer"),
 "sYzZgZJ6vNc": ("yoa_L9cfkaw", "VF", "Paneer masala curry", "paneer"),
 "P8x1FduJHaw": ("mpP2qWa9jBQ", "VF", "Dhaba tomato paneer", "paneer"),
 "ip-ZR4L6UNY": None, "y6wBGuklYkc": None,
 "7iCyrJNFcBA": ("8DUJXi80nac", "VF", "Drumstick egg masala", "egg"),
 "Mtt8cZecmBo": ("-oPcqzW-L8U", "VF", "Palak egg bhurji", "egg"),
 "uC_ZmvJNfQs": ("1p8UUar-PqI", "VF", "Hyderabadi egg salan", "egg"),
 "YsEhAcx2ANM": ("j8ITE2zf9-0", "VF", "Egg masala curry (Vismai)", "egg"),
 "_bj3aq3L56E": ("mW-x2nwYTQI", "VF", "Cabbage egg bhurji", "egg"),
 "50_DSEwNhCo": ("m8ncF348nQo", "CT", "Dhaba egg curry with palak", "egg"),
 "OQGWDonIKY4": None, "qz18_-L6BjE": None,
 "u5WCZpe7y10": ("9JwATWPguwc", "VF", "Chicken curry (Vismai)", "chicken"),
 "9dZpVmemtUY": ("pcfn6q-0Hd8", "VF", "Gongura chicken", "chicken"),
 "o1QRGvhTaVA": ("LKsi_KYft2A", "VF", "Natukodi pulusu", "chicken"),
 "9j9coTaNlsg": ("g8soMvNe03U", "VF", "Chicken rasam", "chicken"),
 "wfzjXv1mj9U": None, "3kvcRnwunoI": None, "LdnEBD0KEjg": None, "J-0e0iCdFOg": None}
for k, v in R.items(): entry(k, v)
NOTE = {
 "_FOeR3D7L_Y": "Video uses 3-4 tbsp oil or ghee", "VbHvX2YWH6s": "Leave out the sugar and the chiroti rava", "fGFk960sLzs": "Video uses 2 tbsp oil",
 "hryvv4nv4sc": "Leave out the ghee", "QbAVT_W8EMY": "Leave out the jaggery and the butter on top", "MI9A0Dhkeq8": "Leave out the butter",
 "SYd5l_paVYE": "Leave out the jaggery in the chutney", "FGUFYsD4fCU": "Leave out the jaggery", "aCa_CI4I7cQ": "Video uses 1/4 cup oil and fries in oil: skip that, also the potato and ghee",
 "9-pwOiHs3yE": "Leave out the potato and ghee", "omdnHA10JN0": "Leave out the ghee", "_dVtJP53FJ4": "Make only the first dosa (wheat + ragi); 1 tsp oil in the chutney",
 "2FQrRbymX_8": "Half the rice, double the dal; skip the ghee", "KD2ya9ZPqjI": "Video uses 2-3 tbsp ghee; skip the fried chillies", "ps0C2RDb_pY": "Video uses 4-5 tbsp oil + ghee; skip the cashews",
 "5bE1ETeF_tY": "Video uses 2 tbsp oil + 1 tbsp ghee", "m9ALI5ec_7E": "Use 1 tsp oil in the chutney",
 "nDQ-ogxKZZw": "Video uses 2 tbsp oil", "halBK7sXqMI": "Skip the ghee (the video adds a lot)", "UNJEhwH8CAY": "Video uses 5-6 tbsp oil; use tofu only, no paneer",
 "ahoX-g4k6Cs": "Leave out the potato and ghee", "iA23xbQPqBE": "Leave out the potato; the video uses a ladle of oil", "WXJHT9MP-KQ": "Leave out the potato; video uses 4 tbsp oil and ghee",
 "Lt0YKbh37e8": "Leave out the jaggery", "QOIc3VQ1igA": "Video uses several spoons of oil", "Y9TQaFHjYyE": "Leave out the jaggery and potato; video uses 4 tbsp oil and ghee",
 "nVYZa-dbZCU": "Video uses 8 tbsp oil and ghee", "1erhUOGotZI": "Leave out the jaggery and ghee", "pyGMp-f-P8k": "Leave out the potato and ghee", "YPguVoYJrHI": "Leave out the sugar and butter",
 "9DY7Gnu2yp8": "Use half the rice; video uses 4-6 tbsp oil and ghee", "-V0-pBoECTk": "Video uses 2 tbsp oil", "lDJZNLskJcM": "Leave out the jaggery, potato and ghee", "2-8Qqq_7FJQ": "Video uses 2-3 tbsp oil or ghee",
 "BAxwmGD8y-o": "Leave out the butter and potato", "amHOSM9Lbro": "Skip the ghee and butter (the video adds a lot)", "7AWQd-McJ5I": "Leave out the ghee", "44wISVI4lYc": "Skip any butter or ghee",
 "HjpPW3nQDjs": "Video uses 4 tbsp oil; skip the cashews", "BlHO_scRl68": "Video uses 2 tbsp oil + 2 tbsp ghee", "zLizfgc7ANA": "Video uses 2 tbsp oil + 1 tbsp ghee", "5hT15GlcPdQ": "Leave out the potato; 1 tsp ghee",
 "jSY-Do5TbpI": "Leave out the jaggery, potato and ghee", "-FlNtb6rxIo": "Skip the deep-fried onions and the butter", "4Da84HvE9cQ": "Video uses 3 tbsp oil + 2 tbsp ghee", "lUZmOnRbllI": "Video uses about 100 g oil",
 "7HHYUioJtnc": "Leave out the potato and ghee", "dPwrKWPWT10": "Leave out the potato; video uses 3 tbsp oil and ghee", "pf_uI_oY_x8": "Skip the butter and ghee", "EaDUwRS4_C8": "Video uses 1/3 cup oil",
 "5H9gN75dNPw": "Video uses 5 tbsp oil", "EpNErKU58BU": "Leave out the jaggery and ghee", "2Ys0Xhibn4g": "Video uses 8-10 tbsp oil", "JFL7Hom2JZM": "Video uses 5 tbsp oil",
 "DKev9aLdh6g": "Leave out the potato; video uses 3 tbsp oil + ghee", "n3pvo6oPyZk": "Leave out the potato and cashews; video uses 1 tbsp oil + 1 tbsp ghee", "w8AzKxEjSec": "Video pours oil freely",
 "cjGDsV6FvNE": "Leave out the butter and cream", "LkMr5G_2Q-s": "Video deep-fries the paneer: pan-sear it", "QlaDvndcL6o": "Video uses 3-4 tbsp ghee", "XBQ0UROJ8tU": "Leave out the butter",
 "pt6xRr57emA": "Leave out the cream; video uses 3 tbsp oil", "yoa_L9cfkaw": "Video uses 6-7 tbsp oil; skip the cashews", "mpP2qWa9jBQ": "Leave out the butter and cream; video uses 6 tbsp oil",
 "3ZNqpWiFbv4": "Video uses 4 tsp oil", "znb0M_RJVow": "Leave out the potato", "FLSkB6B5Jiw": "Video fries in oil: boil the eggs, don't fry", "P3HxDc48-Ec": "Leave out the butter", "8DUJXi80nac": "Leave out the jaggery; video uses 6 tbsp oil",
 "-oPcqzW-L8U": "Video uses 1/4 cup oil", "1p8UUar-PqI": "Video uses 1/4 cup oil; half the peanuts and coconut", "j8ITE2zf9-0": "Video uses 8 tbsp oil: don't fry the eggs; half the dry coconut",
 "mW-x2nwYTQI": "Video uses 8 tbsp oil", "m8ncF348nQo": "Video uses 100 ml oil; skip the cashews, half the coconut",
 "kD_SZKhwDuU": "Video uses 3 tbsp oil", "6I-Exwqarqk": "Leave out the ghee; video uses 3 tbsp oil", "N9s_OVdbhBk": "Video uses 4 tbsp oil or more", "Sc9LlEZ0MAc": "Video uses a lot of coconut oil",
 "9JwATWPguwc": "Video uses 1/4 cup oil; skip the cashews", "pcfn6q-0Hd8": "Video uses 1/4 cup oil", "LKsi_KYft2A": "Video uses 1/3 cup oil; skip the cashews", "g8soMvNe03U": "Video uses 3 tbsp oil",
}
SPOKEN = ("m9ALI5ec_7E hryvv4nv4sc gGUeiQulfTw QbAVT_W8EMY -6xh9CX3VLw omdnHA10JN0 MI9A0Dhkeq8 SYd5l_paVYE 7AWQd-McJ5I halBK7sXqMI ahoX-g4k6Cs iA23xbQPqBE Lt0YKbh37e8 QOIc3VQ1igA 44wISVI4lYc "
          "pyGMp-f-P8k YPguVoYJrHI lDJZNLskJcM amHOSM9Lbro w8AzKxEjSec -FlNtb6rxIo lUZmOnRbllI 7HHYUioJtnc pf_uI_oY_x8 cjGDsV6FvNE LkMr5G_2Q-s XBQ0UROJ8tU znb0M_RJVow FLSkB6B5Jiw P3HxDc48-Ec Sc9LlEZ0MAc").split()
allids = re.findall(r'\("([\w-]{11})", "[A-Z]{2}", "', s)
written = [i for i in allids if i not in SPOKEN]
assert set(SPOKEN) <= set(allids) and set(NOTE) <= set(allids), (set(SPOKEN) - set(allids), set(NOTE) - set(allids))
blk = '# RULE: no video goes in a pool until its ingredients were read. WRITTEN = ingredient list in the video description; SPOKEN = scanned spoken captions.\nWRITTEN = """' + " ".join(written) + '""".split()\nSPOKEN = """' + " ".join(SPOKEN) + '""".split()\n# What to change when cooking it (page adds: 1 tsp oil per dish)\nNOTE = {\n' + "".join(' "%s": "%s",\n' % kv for kv in NOTE.items()) + "}\n"
a = "# Monday..Sunday -> dinner pool"; assert s.count(a) == 1; s = s.replace(a, blk + a)
a = '    for name, p in POOLS.items():\n        for v in p:\n'; assert s.count(a) == 1
s = s.replace(a, '    assert set(ids()) == set(WRITTEN) | set(SPOKEN), "unchecked video in a pool"\n' + a)
a = "return dict(pools=POOLS,"; assert s.count(a) == 1; s = s.replace(a, "return dict(note=NOTE, pools=POOLS,")
open(p, "w", encoding="utf-8", newline="\n").write(s)

p = "plan_library.py"; s = open(p, encoding="utf-8").read()
for old, new in {
 "44HtKnUI5dU": ("Gentle flexibility (Kassandra)", "S6PQeVpmSfY"), "1BvRgpLC2vU": ("Yin, upper back (Kassandra)", "94hMk05dTws"), "xpxnMbYoC5g": ("Neck + upper spine posture (Adriene)", "n1E8aTKJmVg"),
 "Is8tMCpv4F8": ("Calm gentle morning, beginner (Kassandra)", "8aamtgabSP0"), "hJbRpHZr_d0": ("Gentle seated yoga (Kassandra)", "O_26cYivi-M"),
 "sVqH6qPDdh0": ("Restorative (Yoga with Bird)", "ptQZ77P8OTg"), "fmh58tykgpo": ("Slow and gentle (Adriene)", "kFhG-ZzLNN4")}.items():
    r = re.compile(r'\("[^"]*", "' + re.escape(old) + r'"\)'); assert len(r.findall(s)) == 1, old
    s = r.sub('("%s", "%s")' % new, s)
open(p, "w", encoding="utf-8", newline="\n").write(s)

p = "gym_card_template.html"; s = open(p, encoding="utf-8").read()
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
one("return { id, ch: DATA.food.ch[ch], name, kind,", 'return { id, note: DATA.food.note[id] || "", ch: DATA.food.ch[ch], name, kind,')
one('· your plate: ${esc(f.plate)} <button', '· your plate: ${esc(f.plate)}${f.note ? `<br><b>Change:</b> ${esc(f.note)}.` : ""} <button')
one("1 tsp oil per dish, half the salt, no sugar or jaggery, whatever the video uses.", "Every dish: 1 tsp oil per serving, half the salt, no sugar or jaggery, whatever the video uses.")
open(p, "w", encoding="utf-8", newline="\n").write(s)
p = "build_site.py"; s = open(p, encoding="utf-8").read(); one("vamfit-v20", "vamfit-v21"); open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok", len(allids), "written", len(written), "spoken", len(SPOKEN))
