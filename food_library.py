# -*- coding: utf-8 -*-
"""Three real meals a day (option B, 2026-12-02). Every dish is a video from the five chosen YouTube channels, nothing else.
The page picks each day's breakfast, lunch and dinner from these pools by date, on the phone: no server, no AI, no cost.
Calories come from the PLATE (what goes on it), not from the video, so a dish can change without breaking the plan.
check() proves every possible combination stays at or under CAP kcal and at or over MIN_P g protein."""
from meals import DB, tot

CAP, MIN_P = 2050, 150
CH = {"VK": ("Vishnu's Kitchen", "UCJSoaKB2xkZNgbjBBDvHccg"), "CT": ("Colour Talkies", "UCVimgcUG-RO2sZ8nSSEh_Lw"),
      "AC": ("Amma Chethi Vanta", "UCP2JIsLWvpPoS82e49YAAlw"), "VF": ("Vismai Food", "UCBSwcEOp0PMwhvE6FVjgITw"),
      "MM": ("Mane Mane Rasadoota", "UCnolQJ_QMttixHj4IFPLsnA")}

DB.update({
    "Idli, 1": (65, 2.5), "Dosa, 1 (1/2 tsp oil)": (125, 4.5), "Upma/pongal, 1 cup": (210, 6), "Ragi/jowar roti, 1": (110, 3),
    "Chutney, 1 tbsp": (30, 1), "Salad, 1 cup": (30, 1), "Khichdi/millet bath, 1 cup": (230, 8), "Legume curry, 1 cup": (200, 13),
    "Legume curry, 1.5 cup": (300, 19.5), "Rice, cooked, 1/2 cup": (100, 2), "Tofu, firm, 150 g": (216, 25.5), "Paneer, 100 g": (265, 18),
    "Chicken breast, cooked, 150 g": (248, 46), "Millet biryani, 1 cup": (220, 7), "Apple, 1 medium": (95, 0.5),
    "Sprout salad, 1.5 cup": (160, 10),
})
GY, GH = "Greek yogurt, plain nonfat, 1 cup", "Greek yogurt 1/2 cup"
GRAVY, DAL, SOYA = "Gravy base (onion-tomato-spice, 1 tsp oil)", "Dal (toor/moong), cooked, 1 cup", "Soya chunks/granules, dry 75 g"
MUDDE, RICE, VEG, OIL = "Ragi sangati ball, 1", "Rice, cooked, 1 cup", "Veg curry/palya, 1 cup (1 tsp oil)", "Oil/ghee, 1 tsp"
ROTI = "Ragi/jowar roti, 1"

# kind -> plate (what goes on the plate), items for the maths, prep the night before, shopping
KIND = {
    # breakfast
    "idli": dict(plate="3 idli, 1 tbsp chutney, 1/2 cup Greek yogurt", items=[("Idli, 1", 3), ("Chutney, 1 tbsp", 1), (GH, 1)],
                 prep="soak or mix the idli batter", buy="Ragi flour, oats, idli rava, mixed dals"),
    "dosa": dict(plate="2 dosa (1/2 tsp oil each), 1 tbsp chutney, 1/2 cup Greek yogurt", items=[("Dosa, 1 (1/2 tsp oil)", 2), ("Chutney, 1 tbsp", 1), (GH, 1)],
                 prep="soak or grind the dosa batter", buy="Jowar/ragi flour, oats, mixed dals, dosa rice"),
    "upma": dict(plate="1 cup, 1/2 cup Greek yogurt", items=[("Upma/pongal, 1 cup", 1), (GH, 1)],
                 prep="chop onion and vegetables", buy="Oats, jowar rava, foxtail millet, thick poha"),
    "roti": dict(plate="2 roti, 1 tbsp chutney, 1/2 cup Greek yogurt", items=[(ROTI, 2), ("Chutney, 1 tbsp", 1), (GH, 1)],
                 prep="make the chutney, chop onion and greens", buy="Ragi flour, jowar flour, green chilli, peanuts"),
    # lunch
    "khichdi": dict(plate="1 cup, 1 cup Greek-yogurt raita, 1 cup salad", items=[("Khichdi/millet bath, 1 cup", 1), (GY, 1), ("Salad, 1 cup", 1)],
                    prep="soak millet and dal, chop vegetables", buy="Foxtail millet, jowar, toor/moong dal, palak, mixed vegetables"),
    "legume": dict(plate="1 cup, 1 roti, 1/2 cup Greek yogurt, 1 cup salad", items=[("Legume curry, 1 cup", 1), (ROTI, 1), (GH, 1), ("Salad, 1 cup", 1)],
                   prep="soak (or sprout) the beans overnight", buy="Horsegram, moong, avarekalu, alasande, coconut"),
    "rajma": dict(plate="1 cup rajma, 1/2 cup rice, 1 cup Greek yogurt, 1 cup salad", items=[("Legume curry, 1 cup", 1), ("Rice, cooked, 1/2 cup", 1), (GY, 1), ("Salad, 1 cup", 1)],
                  prep="soak rajma overnight", buy="Rajma, tomatoes, onions"),
    "tofu": dict(plate="150 g tofu, 1 roti, 1 cup salad", items=[("Tofu, firm, 150 g", 1), (ROTI, 1), ("Salad, 1 cup", 1)],
                 prep="press the tofu", buy="Firm tofu, capsicum, onions"),
    "salad": dict(plate="1.5 cup salad, 100 g tofu, 1/2 cup Greek yogurt", items=[("Sprout salad, 1.5 cup", 1), ("Tofu, firm, 100 g", 1), (GH, 1)],
                  prep="sprout or soak the beans, press the tofu", buy="Moong sprouts, chana, tofu, cucumber, lemon"),
    # dinner
    "soya": dict(plate="75 g dry soya in the curry, 1 roti or ragi mudde, 1/2 cup dal, 1/2 cup raita", items=[(SOYA, 1), (GRAVY, 1), (MUDDE, 1), (DAL, 0.5), (GH, 1)],
                 prep="soak soya 10 min in hot water and squeeze; soak dal", buy="Soya chunks, toor dal, ragi flour"),
    "soyarice": dict(plate="75 g dry soya in the rice, 1 cup rice, 1 cup raita", items=[(SOYA, 1), (RICE, 1), (OIL, 1), (GY, 1)],
                     prep="soak soya 10 min and squeeze; make raita", buy="Soya chunks, rice, mint, coriander"),
    "millet": dict(plate="1 cup, 150 g tofu, 1 cup raita", items=[("Millet biryani, 1 cup", 1), ("Tofu, firm, 150 g", 1), (GY, 1)],
                   prep="soak the millet, press the tofu", buy="Sama/foxtail millet, tofu, mixed vegetables"),
    "beans": dict(plate="1.5 cup, 1 ragi mudde or roti, 150 g tofu, 1/2 cup raita", items=[("Legume curry, 1.5 cup", 1), (MUDDE, 1), ("Tofu, firm, 150 g", 1), (GH, 1)],
                  prep="soak the beans overnight, press the tofu", buy="Avarebele/avarekalu, brinjal, ragi flour, tofu"),
    "paneer": dict(plate="100 g paneer, 1 jowar roti, 1/2 cup dal, 1 cup raita", items=[("Paneer, 100 g", 1), (GRAVY, 1), (ROTI, 1), (DAL, 0.5), (GY, 1)],
                   prep="soak dal, wash palak", buy="Paneer, palak, jowar flour, toor dal"),
    "paneerrice": dict(plate="100 g paneer in the rice, 3/4 cup rice, 3/4 cup dal, 1 cup raita", items=[("Paneer, 100 g", 1), (RICE, 0.75), (OIL, 1), (DAL, 0.75), (GY, 1)],
                       prep="soak rice and dal, chop vegetables", buy="Paneer, basmati rice, toor dal, peas"),
    "egg": dict(plate="3 eggs + 4 whites, 1 roti, 1/2 cup dal, 1/2 cup raita", items=[("Boiled egg", 3), ("Egg white", 4), (GRAVY, 1), (ROTI, 1), (DAL, 0.5), (GH, 1)],
                prep="boil the eggs, soak dal", buy="Eggs, tomatoes, onions, toor dal"),
    "chicken": dict(plate="150 g cooked chicken, 1 ragi mudde, 1 cup vegetable palya, 1/2 cup raita", items=[("Chicken breast, cooked, 150 g", 1), (GRAVY, 1), (MUDDE, 1), (VEG, 1), (GH, 1)],
                    prep="marinate the chicken in the fridge", buy="Chicken breast, ragi flour, beans or cabbage"),
}
GANJI = [(GH, 1)]  # Week 1 of 16:8 (Vamshi 12/14): no 5:40 AM ragi ganji; ½ cup Greek yogurt with breakfast keeps protein ≥150 g
WHEY = [("Whey, 1 scoop in water", 1)]
FRUITS = [("Apple, 1 medium", "1 apple"), ("Guava, 1 medium", "1 guava"), ("Orange, 1 medium", "1 orange")]
DB.setdefault("Orange, 1 medium", (62, 1.2))

# (video id, channel, name, kind). Order is mixed on purpose so neighbours differ in kind and channel.
# Dishes from the YouTube playlists Vamshi sent (12/23), first in line for breakfast and lunch; the older dishes stay as choices under Change.
SRC = {"SK": "Shri Krishna Leelaamrutha", "SU": "Sudha's Kitchen", "VA": "Vahchef Telugu", "NA": "Namma Adige"}
MINE = {
 "breakfast": [
  ("sBwEieGUu4k", "SK", "Proso millet (baragu) dosa", "dosa"),
  ("CcKs8ZNjBg0", "SK", "Avarekalu uppittu", "upma"),
  ("s7LwH2DHxDM", "SK", "Dill and ragi rotti", "roti"),
  ("O2FrMUTMtHo", "SU", "Little millet (saame) idli", "idli"),
  ("BN5XGUq7SdA", "SK", "Dill leaves uppittu", "upma"),
  ("-C-4wLkZOF8", "SK", "Barnyard millet (udalu) dosa", "dosa"),
  ("YpRIy38LlRQ", "SK", "Multigrain rotti", "roti"),
  ("qVM3HyETbww", "SK", "Foxtail millet pongal", "upma"),
  ("9BA-5SLvT_U", "SK", "Ragi dosa, soft and crisp", "dosa"),
  ("iVvbrC22EgA", "SU", "Jowar idli, Karnataka style", "idli"),
  ("jO0C9BeFVbc", "SK", "Jolada rotti", "roti"),
  ("WkuHW8gTosI", "SU", "Foxtail millet uppittu", "upma"),
  ("HE98gcXtq9Q", "SK", "High-protein adai dosa", "dosa"),
  ("mWobnQsAQOA", "SU", "Little millet (saame) uppittu", "upma"),
  ("pCqtCdiLKzA", "AC", "Jowar idli (jonna idli)", "idli"),
  ("JsC77_cNIhg", "VA", "Multigrain dosa (jowar, ragi, wheat)", "dosa"),
  ("VIR2tZqqlAI", "SU", "Soft jowar roti", "roti"),
  ("L-oasBlHGKM", "SU", "Ragi uppittu", "upma"),
  ("6fW7rp6v5Yo", "SU", "Foxtail millet (navane) dosa", "dosa"),
  ("DzrKDmNL8XE", "SU", "Jolada masala rotti", "roti"),
  ("-slhN6qBKyo", "AC", "Vegetable ragi idli", "idli"),
  ("hszvcecB0EI", "AC", "Atukula (poha) upma", "upma"),
  ("wu2HxL9sXpA", "SU", "Crispy foxtail millet dosa", "dosa"),
  ("DHd4AhvRRx8", "NA", "Avalakki oggarane", "upma"),
  ("ydnZvaRihDY", "SU", "Bajra (sajje) masala rotti", "roti"),
  ("ZIs9cFdcVV0", "SU", "Little millet (saame) roast dosa", "dosa"),
  ("KKN0cYZglOU", "VK", "Greens and avarekalu rava idli", "idli"),
  ("mpMvrMTNFoE", "VK", "Tomato gojjavalakki", "upma"),
  ("AU7ZKQJyGBQ", "VK", "Ragi rotti with horsegram chutney", "roti"),
  ("JvXX2PlpehA", "AC", "Mixed millet dosa", "dosa"),
  ("hiOODyRYxOA", "VK", "Vegetable uppittu with chutney", "upma"),
  ("1KnZCqtGUAA", "VK", "Poha idli with neer chutney", "idli"),
  ("WrPO4kPRsRg", "VA", "Ragi rotti with garlic chutney", "roti"),
  ("21BCGi2EaiE", "AC", "Multi-dal instant adai", "dosa"),
  ("K_kM-7bsdgA", "VK", "Avarekalu rice rava upma", "upma"),
 ],
 "lunch": [
  ("8cAT8GheOLU", "SU", "Foxtail millet masala khichdi", "khichdi"),
  ("p6sV13Bsrco", "SK", "Sprouted horsegram saaru and palya", "legume"),
  ("lsBT4DHDc0k", "SU", "Bajra khichdi", "khichdi"),
  ("CroEIs5LLRE", "SU", "Foxtail millet bele bath", "khichdi"),
  ("shUBXNrZ_Rs", "VK", "Sprouts diet salad", "salad"),
  ("h4DdSnhjNLs", "SK", "Alasande kalu gojju", "legume"),
  ("sWU5atGWYJU", "SU", "Foxtail millet bisibele bath", "khichdi"),
  ("5nFeIoW6x90", "SK", "Avarekalu saagu", "legume"),
  ("4Cu95Asr_2o", "SK", "Broken wheat khichdi (huggi)", "khichdi"),
  ("bu7U2btrk2M", "SK", "Hesaru kalu usli", "legume"),
  ("pNqOxKyzaIo", "SK", "Broken wheat and moong bisibele bath", "khichdi"),
  ("wiYkZlW9EY8", "VK", "Avarekalu khichdi", "khichdi"),
  ("x3fUtyMSX0M", "SK", "Protein salads, four kinds", "salad"),
  ("qFEAQkfi-cI", "VK", "Dal khichdi, restaurant style", "khichdi"),
  ("g2PvjTD-9hI", "SK", "Navane bisibele bath", "khichdi"),
  ("m55VyyLaAuE", "SK", "Beans and moong palya", "legume"),
  ("rdQxrbo_CQc", "VK", "Kabuli chana rice bath", "khichdi"),
 ],
}
# What each of these dishes needs (the kind's own list is too general for them)
BUY = {
 "sBwEieGUu4k": "Proso millet, urad dal, methi seeds",
 "CcKs8ZNjBg0": "Upma rava, avarekalu, coconut",
 "s7LwH2DHxDM": "Ragi flour, dill leaves, onions",
 "O2FrMUTMtHo": "Little millet, urad dal",
 "BN5XGUq7SdA": "Upma rava, dill leaves, onions",
 "-C-4wLkZOF8": "Barnyard millet, urad dal, methi seeds",
 "YpRIy38LlRQ": "Multigrain flour, onions, green chilli",
 "qVM3HyETbww": "Foxtail millet, moong dal, black pepper",
 "9BA-5SLvT_U": "Ragi flour, urad dal",
 "iVvbrC22EgA": "Jowar rava, urad dal",
 "jO0C9BeFVbc": "Jowar flour, peanuts",
 "WkuHW8gTosI": "Foxtail millet, coconut, onions",
 "HE98gcXtq9Q": "Mixed dals, dosa rice, ginger",
 "mWobnQsAQOA": "Little millet, onions, mixed vegetables",
 "pCqtCdiLKzA": "Jowar rava, urad dal",
 "JsC77_cNIhg": "Jowar flour, ragi flour, whole wheat flour, rice flour, peanuts",
 "VIR2tZqqlAI": "Jowar flour, peanuts",
 "L-oasBlHGKM": "Ragi flour, onions, peanuts",
 "6fW7rp6v5Yo": "Foxtail millet, urad dal, methi seeds",
 "DzrKDmNL8XE": "Jowar flour, onions, sesame seeds",
 "-slhN6qBKyo": "Ragi flour, idli rava, carrot, beans",
 "hszvcecB0EI": "Thick poha, onions, peanuts",
 "wu2HxL9sXpA": "Foxtail millet, urad dal, methi seeds",
 "DHd4AhvRRx8": "Thick poha, onions, peanuts",
 "ydnZvaRihDY": "Bajra flour, onions, sesame seeds",
 "ZIs9cFdcVV0": "Little millet, urad dal, methi seeds",
 "KKN0cYZglOU": "Upma rava, avarekalu, dill leaves",
 "mpMvrMTNFoE": "Thick poha, tomatoes, peanuts",
 "AU7ZKQJyGBQ": "Ragi flour, horsegram, onions",
 "JvXX2PlpehA": "Mixed millets, urad dal",
 "hiOODyRYxOA": "Upma rava, mixed vegetables, coconut",
 "1KnZCqtGUAA": "Thick poha, upma rava, roasted gram",
 "WrPO4kPRsRg": "Ragi flour, chana dal, garlic",
 "21BCGi2EaiE": "Mixed dals, dosa rice, ginger",
 "K_kM-7bsdgA": "Rice rava, avarekalu, coconut",
 "8cAT8GheOLU": "Foxtail millet, moong dal, mixed vegetables",
 "p6sV13Bsrco": "Horsegram, onions, coconut",
 "lsBT4DHDc0k": "Bajra, moong dal, mixed vegetables",
 "CroEIs5LLRE": "Foxtail millet, toor dal, mixed vegetables",
 "shUBXNrZ_Rs": "Moong sprouts, cucumber, carrot, tofu",
 "h4DdSnhjNLs": "Alasande, tomatoes, coconut",
 "sWU5atGWYJU": "Foxtail millet, toor dal, mixed vegetables",
 "g2PvjTD-9hI": "Foxtail millet, toor dal, mixed vegetables",
 "5nFeIoW6x90": "Avarekalu, onions, coconut",
 "4Cu95Asr_2o": "Broken wheat, moong dal, black pepper",
 "bu7U2btrk2M": "Moong, coconut, lemon",
 "pNqOxKyzaIo": "Broken wheat, moong dal, mixed vegetables",
 "wiYkZlW9EY8": "Rice, avarekalu, pumpkin",
 "x3fUtyMSX0M": "Moong sprouts, chana, cucumber, tofu",
 "qFEAQkfi-cI": "Toor dal, moong dal, masoor dal, basmati rice",
 "m55VyyLaAuE": "Moong, green beans, coconut",
 "rdQxrbo_CQc": "Kabuli chana, rice, tomatoes"
}

POOLS = {
 "breakfast": [
  ("m9ALI5ec_7E", "AC", "Ragi idli", "idli"), ("_FOeR3D7L_Y", "VF", "Oats upma", "upma"), ("VbHvX2YWH6s", "MM", "Adai dosa", "dosa"),
  ("_dVtJP53FJ4", "VK", "Ragi-wheat instant dosa", "dosa"), ("hfjzb6vr62M", "VK", "Mixed-dal idli", "idli"),
  ("hryvv4nv4sc", "AC", "Jowar upma", "upma"), ("2FQrRbymX_8", "VK", "Tappale toor-dal dosa", "dosa"), ("gGUeiQulfTw", "MM", "Protein jolada rotti", "roti"),
  ("BtcIy1OkDL0", "VF", "Oats idli", "idli"), ("fGFk960sLzs", "VK", "Bansi rava avarekalu upma", "upma"), ("QbAVT_W8EMY", "CT", "Adai dosa (RVR)", "dosa"),
  ("-6xh9CX3VLw", "AC", "Ragi roti", "roti"), ("omdnHA10JN0", "MM", "Ragi idli (Trupthi)", "idli"), ("5bE1ETeF_tY", "VF", "Oats kichidi with sprouts", "upma"),
  ("FGUFYsD4fCU", "VK", "Jowar rava dosa", "dosa"), ("MI9A0Dhkeq8", "MM", "Jowar thalipeeth", "roti"), ("KD2ya9ZPqjI", "VF", "Jowar buttermilk upma", "upma"),
  ("SYd5l_paVYE", "MM", "Ragi dosa", "dosa"), ("ps0C2RDb_pY", "VF", "Broken-wheat upma", "upma"), ("aCa_CI4I7cQ", "VK", "Ragi upma", "upma"),
  ("9-pwOiHs3yE", "MM", "Bansi rave uppittu", "upma"),
 ],
 "lunch": [
  ("7AWQd-McJ5I", "AC", "Rajma chawal", "rajma"), ("nDQ-ogxKZZw", "VF", "Mixed sprouts curry", "legume"), ("halBK7sXqMI", "MM", "Dal palak khichdi", "khichdi"),
  ("HjpPW3nQDjs", "VK", "Brinjal + sprouted horsegram gravy", "legume"), ("BlHO_scRl68", "VK", "Broken-wheat moong khichdi", "khichdi"),
  ("UNJEhwH8CAY", "VF", "Tofu bhurji (use all tofu, no paneer)", "tofu"), ("ahoX-g4k6Cs", "AC", "Millet khichdi", "khichdi"),
  ("iA23xbQPqBE", "MM", "Sprouted horsegram saaru", "legume"), ("WXJHT9MP-KQ", "VK", "Foxtail millet pulao", "khichdi"), ("5hT15GlcPdQ", "VK", "Cabbage + sprouted horsegram huli", "legume"),
  ("Lt0YKbh37e8", "CT", "Alasande kalu huli", "legume"), ("QOIc3VQ1igA", "AC", "Jowar khichdi", "khichdi"), ("44wISVI4lYc", "MM", "Hesaru kaalu palya", "legume"),
  ("Y9TQaFHjYyE", "VK", "Broken wheat bisi bele bath", "khichdi"), ("FrJ1UtLFPcM", "VF", "Sprouts chaat", "salad"), ("zLizfgc7ANA", "VF", "Rajma masala", "rajma"),
  ("nVYZa-dbZCU", "VF", "Sajja (bajra) khichdi", "khichdi"), ("1erhUOGotZI", "VK", "Horsegram + greens kootu", "legume"), ("pyGMp-f-P8k", "CT", "Dal khichdi", "khichdi"),
  ("YPguVoYJrHI", "MM", "Madaki kalu palya", "legume"), ("9DY7Gnu2yp8", "VF", "Sprouts khichdi", "khichdi"), ("-V0-pBoECTk", "VK", "Avarekalu gravy", "legume"),
  ("lDJZNLskJcM", "MM", "Korle (browntop millet) bath", "khichdi"), ("2-8Qqq_7FJQ", "VF", "Quinoa khichdi", "khichdi"), ("BAxwmGD8y-o", "VK", "Sprouted moong gravy", "legume"),
  ("amHOSM9Lbro", "MM", "Dal khichdi (Shuchi Ruchi)", "khichdi"),
 ],
 "veg": [
  ("JFL7Hom2JZM", "VF", "Soya sukka", "soya"), ("w8AzKxEjSec", "CT", "Soya chunks gravy", "soya"), ("jSY-Do5TbpI", "VK", "Hidukavare huli + ragi mudde", "beans"),
  ("-FlNtb6rxIo", "AC", "Meal maker curry", "soya"), ("4Da84HvE9cQ", "VF", "Millet veg dum biryani", "millet"), ("lUZmOnRbllI", "MM", "Soya chunks masala (GFC)", "soya"),
  ("7HHYUioJtnc", "AC", "Soya pulao", "soyarice"), ("dPwrKWPWT10", "VK", "Avarekalu masala + ragi roti", "beans"),
  ("DKev9aLdh6g", "VK", "Brown chana masala", "beans"), ("pf_uI_oY_x8", "MM", "Hithikbele huli + ragi mudde", "beans"), ("EaDUwRS4_C8", "VF", "Soya dum biryani", "soyarice"), ("5H9gN75dNPw", "VF", "Palak soya bhurji", "soya"),
  ("EpNErKU58BU", "VK", "Hidukavare sambar", "beans"), ("n3pvo6oPyZk", "VK", "Palak + black-eyed beans masala", "beans"), ("2Ys0Xhibn4g", "VF", "Spicy soya chunks curry", "soya"),
 ],
 "paneer": [
  ("cjGDsV6FvNE", "VF", "Palak paneer", "paneer"), ("LkMr5G_2Q-s", "MM", "Paneer pepper dry", "paneer"), ("pt6xRr57emA", "VF", "Paneer capsicum masala", "paneer"),
  ("QlaDvndcL6o", "VK", "Paneer pulao", "paneerrice"), ("XBQ0UROJ8tU", "AC", "Home-style paneer curry", "paneer"), ("yoa_L9cfkaw", "VF", "Paneer masala curry", "paneer"),
  ("mpP2qWa9jBQ", "VF", "Dhaba tomato paneer", "paneer"), ],
 "egg": [
  ("3ZNqpWiFbv4", "CT", "Egg masala", "egg"), ("znb0M_RJVow", "MM", "Oil-free egg curry", "egg"), ("8DUJXi80nac", "VF", "Drumstick egg masala", "egg"),
  ("-oPcqzW-L8U", "VF", "Palak egg bhurji", "egg"), ("FLSkB6B5Jiw", "CT", "Dhaba egg curry", "egg"), ("1p8UUar-PqI", "VF", "Hyderabadi egg salan", "egg"),
  ("P3HxDc48-Ec", "AC", "Egg masala curry", "egg"), ("j8ITE2zf9-0", "VF", "Egg masala curry (Vismai)", "egg"), ("mW-x2nwYTQI", "VF", "Cabbage egg bhurji", "egg"),
  ("m8ncF348nQo", "CT", "Dhaba egg curry with palak", "egg"), ],
 "chicken": [
  ("kD_SZKhwDuU", "AC", "Andhra kodi kura", "chicken"), ("6I-Exwqarqk", "CT", "Nati koli saaru + ragi mudde", "chicken"), ("9JwATWPguwc", "VF", "Chicken curry (Vismai)", "chicken"),
  ("Sc9LlEZ0MAc", "MM", "Kundapura koli saaru", "chicken"), ("pcfn6q-0Hd8", "VF", "Gongura chicken", "chicken"), ("LKsi_KYft2A", "VF", "Natukodi pulusu", "chicken"),
  ("g8soMvNe03U", "VF", "Chicken rasam", "chicken"), ("N9s_OVdbhBk", "CT", "Chicken sambar", "chicken"), ],
}
for _p, _v in MINE.items():
    POOLS[_p] = _v + POOLS[_p]
# RULE: no video goes in a pool until its ingredients were read. WRITTEN = ingredient list in the video description; SPOKEN = scanned spoken captions.
WRITTEN = """_FOeR3D7L_Y VbHvX2YWH6s _dVtJP53FJ4 hfjzb6vr62M 2FQrRbymX_8 BtcIy1OkDL0 fGFk960sLzs 5bE1ETeF_tY FGUFYsD4fCU KD2ya9ZPqjI ps0C2RDb_pY aCa_CI4I7cQ 9-pwOiHs3yE nDQ-ogxKZZw HjpPW3nQDjs BlHO_scRl68 UNJEhwH8CAY WXJHT9MP-KQ 5hT15GlcPdQ Y9TQaFHjYyE FrJ1UtLFPcM zLizfgc7ANA nVYZa-dbZCU 1erhUOGotZI 9DY7Gnu2yp8 -V0-pBoECTk 2-8Qqq_7FJQ BAxwmGD8y-o JFL7Hom2JZM jSY-Do5TbpI 4Da84HvE9cQ dPwrKWPWT10 DKev9aLdh6g EaDUwRS4_C8 5H9gN75dNPw EpNErKU58BU n3pvo6oPyZk 2Ys0Xhibn4g pt6xRr57emA QlaDvndcL6o yoa_L9cfkaw mpP2qWa9jBQ 3ZNqpWiFbv4 8DUJXi80nac -oPcqzW-L8U 1p8UUar-PqI j8ITE2zf9-0 mW-x2nwYTQI m8ncF348nQo kD_SZKhwDuU 6I-Exwqarqk 9JwATWPguwc pcfn6q-0Hd8 LKsi_KYft2A g8soMvNe03U N9s_OVdbhBk""".split()
SPOKEN = """m9ALI5ec_7E hryvv4nv4sc gGUeiQulfTw QbAVT_W8EMY -6xh9CX3VLw omdnHA10JN0 MI9A0Dhkeq8 SYd5l_paVYE 7AWQd-McJ5I halBK7sXqMI ahoX-g4k6Cs iA23xbQPqBE Lt0YKbh37e8 QOIc3VQ1igA 44wISVI4lYc pyGMp-f-P8k YPguVoYJrHI lDJZNLskJcM amHOSM9Lbro w8AzKxEjSec -FlNtb6rxIo lUZmOnRbllI 7HHYUioJtnc pf_uI_oY_x8 cjGDsV6FvNE LkMr5G_2Q-s XBQ0UROJ8tU znb0M_RJVow FLSkB6B5Jiw P3HxDc48-Ec Sc9LlEZ0MAc""".split()
# What to change when cooking it (page adds: 1 tsp oil per dish)
NOTE = {
 "_FOeR3D7L_Y": "Video uses 3-4 tbsp oil or ghee",
 "VbHvX2YWH6s": "Leave out the sugar and the chiroti rava",
 "fGFk960sLzs": "Video uses 2 tbsp oil",
 "hryvv4nv4sc": "Leave out the ghee",
 "QbAVT_W8EMY": "Leave out the jaggery and the butter on top",
 "MI9A0Dhkeq8": "Leave out the butter",
 "SYd5l_paVYE": "Leave out the jaggery in the chutney",
 "FGUFYsD4fCU": "Leave out the jaggery",
 "aCa_CI4I7cQ": "Video uses 1/4 cup oil and fries in oil: skip that, also the potato and ghee",
 "9-pwOiHs3yE": "Leave out the potato and ghee",
 "omdnHA10JN0": "Leave out the ghee",
 "_dVtJP53FJ4": "Make only the first dosa (wheat + ragi); 1 tsp oil in the chutney",
 "2FQrRbymX_8": "Half the rice, double the dal; skip the ghee",
 "KD2ya9ZPqjI": "Video uses 2-3 tbsp ghee; skip the fried chillies",
 "ps0C2RDb_pY": "Video uses 4-5 tbsp oil + ghee; skip the cashews",
 "5bE1ETeF_tY": "Video uses 2 tbsp oil + 1 tbsp ghee",
 "m9ALI5ec_7E": "Use 1 tsp oil in the chutney",
 "nDQ-ogxKZZw": "Video uses 2 tbsp oil",
 "halBK7sXqMI": "Skip the ghee (the video adds a lot)",
 "UNJEhwH8CAY": "Video uses 5-6 tbsp oil; use tofu only, no paneer",
 "ahoX-g4k6Cs": "Leave out the potato and ghee",
 "iA23xbQPqBE": "Leave out the potato; the video uses a ladle of oil",
 "WXJHT9MP-KQ": "Leave out the potato; video uses 4 tbsp oil and ghee",
 "Lt0YKbh37e8": "Leave out the jaggery",
 "QOIc3VQ1igA": "Video uses several spoons of oil",
 "Y9TQaFHjYyE": "Leave out the jaggery and potato; video uses 4 tbsp oil and ghee",
 "nVYZa-dbZCU": "Video uses 8 tbsp oil and ghee",
 "1erhUOGotZI": "Leave out the jaggery and ghee",
 "pyGMp-f-P8k": "Leave out the potato and ghee",
 "YPguVoYJrHI": "Leave out the sugar and butter",
 "9DY7Gnu2yp8": "Use half the rice; video uses 4-6 tbsp oil and ghee",
 "-V0-pBoECTk": "Video uses 2 tbsp oil",
 "lDJZNLskJcM": "Leave out the jaggery, potato and ghee",
 "2-8Qqq_7FJQ": "Video uses 2-3 tbsp oil or ghee",
 "BAxwmGD8y-o": "Leave out the butter and potato",
 "amHOSM9Lbro": "Skip the ghee and butter (the video adds a lot)",
 "7AWQd-McJ5I": "Leave out the ghee",
 "44wISVI4lYc": "Skip any butter or ghee",
 "HjpPW3nQDjs": "Video uses 4 tbsp oil; skip the cashews",
 "BlHO_scRl68": "Video uses 2 tbsp oil + 2 tbsp ghee",
 "zLizfgc7ANA": "Video uses 2 tbsp oil + 1 tbsp ghee",
 "5hT15GlcPdQ": "Leave out the potato; 1 tsp ghee",
 "jSY-Do5TbpI": "Leave out the jaggery, potato and ghee",
 "-FlNtb6rxIo": "Skip the deep-fried onions and the butter",
 "4Da84HvE9cQ": "Video uses 3 tbsp oil + 2 tbsp ghee",
 "lUZmOnRbllI": "Video uses about 100 g oil",
 "7HHYUioJtnc": "Leave out the potato and ghee",
 "dPwrKWPWT10": "Leave out the potato; video uses 3 tbsp oil and ghee",
 "pf_uI_oY_x8": "Skip the butter and ghee",
 "EaDUwRS4_C8": "Video uses 1/3 cup oil",
 "5H9gN75dNPw": "Video uses 5 tbsp oil",
 "EpNErKU58BU": "Leave out the jaggery and ghee",
 "2Ys0Xhibn4g": "Video uses 8-10 tbsp oil",
 "JFL7Hom2JZM": "Video uses 5 tbsp oil",
 "DKev9aLdh6g": "Leave out the potato; video uses 3 tbsp oil + ghee",
 "n3pvo6oPyZk": "Leave out the potato and cashews; video uses 1 tbsp oil + 1 tbsp ghee",
 "w8AzKxEjSec": "Video pours oil freely",
 "cjGDsV6FvNE": "Leave out the butter and cream",
 "LkMr5G_2Q-s": "Video deep-fries the paneer: pan-sear it",
 "QlaDvndcL6o": "Video uses 3-4 tbsp ghee",
 "XBQ0UROJ8tU": "Leave out the butter",
 "pt6xRr57emA": "Leave out the cream; video uses 3 tbsp oil",
 "yoa_L9cfkaw": "Video uses 6-7 tbsp oil; skip the cashews",
 "mpP2qWa9jBQ": "Leave out the butter and cream; video uses 6 tbsp oil",
 "3ZNqpWiFbv4": "Video uses 4 tsp oil",
 "znb0M_RJVow": "Leave out the potato",
 "FLSkB6B5Jiw": "Video fries in oil: boil the eggs, don't fry",
 "P3HxDc48-Ec": "Leave out the butter",
 "8DUJXi80nac": "Leave out the jaggery; video uses 6 tbsp oil",
 "-oPcqzW-L8U": "Video uses 1/4 cup oil",
 "1p8UUar-PqI": "Video uses 1/4 cup oil; half the peanuts and coconut",
 "j8ITE2zf9-0": "Video uses 8 tbsp oil: don't fry the eggs; half the dry coconut",
 "mW-x2nwYTQI": "Video uses 8 tbsp oil",
 "m8ncF348nQo": "Video uses 100 ml oil; skip the cashews, half the coconut",
 "kD_SZKhwDuU": "Video uses 3 tbsp oil",
 "6I-Exwqarqk": "Leave out the ghee; video uses 3 tbsp oil",
 "N9s_OVdbhBk": "Video uses 4 tbsp oil or more",
 "Sc9LlEZ0MAc": "Video uses a lot of coconut oil",
 "9JwATWPguwc": "Video uses 1/4 cup oil; skip the cashews",
 "pcfn6q-0Hd8": "Video uses 1/4 cup oil",
 "LKsi_KYft2A": "Video uses 1/3 cup oil; skip the cashews",
 "g8soMvNe03U": "Video uses 3 tbsp oil",
}
NOTE.update({
 "sBwEieGUu4k": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "CcKs8ZNjBg0": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "s7LwH2DHxDM": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "O2FrMUTMtHo": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "BN5XGUq7SdA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "-C-4wLkZOF8": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "YpRIy38LlRQ": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "qVM3HyETbww": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "9BA-5SLvT_U": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "iVvbrC22EgA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "jO0C9BeFVbc": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "WkuHW8gTosI": "Leave out the sugar; 1 tsp oil",
 "HE98gcXtq9Q": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "mWobnQsAQOA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "pCqtCdiLKzA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "JsC77_cNIhg": "Use half the rice flour; 1 tsp oil in the chutney",
 "VIR2tZqqlAI": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "L-oasBlHGKM": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "6fW7rp6v5Yo": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "DzrKDmNL8XE": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "-slhN6qBKyo": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "hszvcecB0EI": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "wu2HxL9sXpA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "DHd4AhvRRx8": "Video uses 2-3 tbsp oil",
 "ydnZvaRihDY": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "ZIs9cFdcVV0": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "KKN0cYZglOU": "Video uses 2 tbsp oil",
 "mpMvrMTNFoE": "Video uses 3 tbsp oil; half the dry coconut",
 "AU7ZKQJyGBQ": "Half the dry coconut in the chutney",
 "JvXX2PlpehA": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "hiOODyRYxOA": "Video uses 3 tbsp oil and 2 tbsp ghee",
 "1KnZCqtGUAA": "Video uses 3-4 tbsp oil",
 "WrPO4kPRsRg": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "21BCGi2EaiE": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "K_kM-7bsdgA": "Skip the ghee; half the coconut",
 "8cAT8GheOLU": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "p6sV13Bsrco": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "lsBT4DHDc0k": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "CroEIs5LLRE": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "shUBXNrZ_Rs": "Leave out the honey",
 "h4DdSnhjNLs": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "sWU5atGWYJU": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "g2PvjTD-9hI": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "5nFeIoW6x90": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "4Cu95Asr_2o": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "bu7U2btrk2M": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "pNqOxKyzaIo": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "wiYkZlW9EY8": "Half the rice; skip the ghee",
 "x3fUtyMSX0M": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "qFEAQkfi-cI": "Video uses 3 tbsp ghee: use 1 tsp",
 "m55VyyLaAuE": "Use 1 tsp oil; leave out any sugar, jaggery, butter or ghee the video adds",
 "rdQxrbo_CQc": "Half the rice; skip the ghee"
})
# Monday..Sunday -> dinner pool (chicken Fri + Sun, egg Wed, paneer Tue, veg the rest)
DINNER = ["veg", "paneer", "egg", "veg", "chicken", "veg", "chicken"]


def ids():
    return [v[0] for p in POOLS.values() for v in p]


def check():
    assert len(ids()) == len(set(ids())), "a video is used twice"
    assert set(ids()) == set(WRITTEN) | set(SPOKEN) | {v[0] for p in MINE.values() for v in p}, "unchecked video in a pool"
    for name, p in POOLS.items():
        for v in p:
            assert (v[1] in CH or v[1] in SRC) and v[3] in KIND, v
    fixed = [tot(GANJI), tot(WHEY)]
    snack = [tot([(GY, 1), (f, 1)]) for f, _ in FRUITS]
    k = lambda pool: {v[3]: tot(KIND[v[3]]["items"]) for v in POOLS[pool]}.values()
    lo_p, hi_c, lo_c = 999, 0, 9999
    for pool in set(DINNER):
        for s in snack:
            for b in k("breakfast"):
                for l in k("lunch"):
                    for d in k(pool):
                        c = sum(x[0] for x in fixed + [s, b, l, d]); p = sum(x[1] for x in fixed + [s, b, l, d])
                        lo_p, hi_c, lo_c = min(lo_p, p), max(hi_c, c), min(lo_c, c)
    assert hi_c <= CAP and lo_p >= MIN_P, (hi_c, lo_p)
    return round(lo_c), round(hi_c), round(lo_p, 1)


def page_data():
    check()
    t = lambda items: [round(x, 1) for x in tot(items)]
    return dict(note=NOTE, pools=POOLS, dinner=DINNER, ch={**{k: v[0] for k, v in CH.items()}, **SRC}, mine={k: len(v) for k, v in MINE.items()}, buy=BUY,
                kind={k: dict(plate=v["plate"], prep=v["prep"], buy=v["buy"], n=t(v["items"])) for k, v in KIND.items()},
                fixed=[round(tot(GANJI + WHEY)[0]), round(tot(GANJI + WHEY)[1], 1)],
                snacks=[dict(t=f"1 cup Greek yogurt + {w}", n=t([(GY, 1), (f, 1)])) for f, w in FRUITS])


if __name__ == "__main__":
    print({k: len(v) for k, v in POOLS.items()}, "kcal low/high, protein low:", check())
