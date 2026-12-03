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
GANJI = [("Ragi ganji (30 g ragi + buttermilk)", 1)]
WHEY = [("Whey, 1 scoop in water", 1)]
FRUITS = [("Apple, 1 medium", "1 apple"), ("Guava, 1 medium", "1 guava"), ("Orange, 1 medium", "1 orange")]
DB.setdefault("Orange, 1 medium", (62, 1.2))

# (video id, channel, name, kind). Order is mixed on purpose so neighbours differ in kind and channel.
POOLS = {
 "breakfast": [
  ("m9ALI5ec_7E", "AC", "Ragi idli", "idli"), ("_FOeR3D7L_Y", "VF", "Oats upma", "upma"), ("VbHvX2YWH6s", "MM", "Adai dosa", "dosa"),
  ("X3b4--c_Gss", "CT", "Ragi rotti + green chilli chutney", "roti"), ("hfjzb6vr62M", "VK", "Mixed-dal idli", "idli"),
  ("hryvv4nv4sc", "AC", "Jowar upma", "upma"), ("9N7OigDqFfg", "VF", "Oats dosa", "dosa"), ("gGUeiQulfTw", "MM", "Protein jolada rotti", "roti"),
  ("BtcIy1OkDL0", "VF", "Oats idli", "idli"), ("fGFk960sLzs", "VK", "Bansi rava avarekalu upma", "upma"), ("QbAVT_W8EMY", "CT", "Adai dosa (RVR)", "dosa"),
  ("-6xh9CX3VLw", "AC", "Ragi roti", "roti"), ("omdnHA10JN0", "MM", "Ragi idli (Trupthi)", "idli"), ("eT5OgSCXVgs", "VF", "Sprouts poha", "upma"),
  ("FGUFYsD4fCU", "VK", "Jowar rava dosa", "dosa"), ("MI9A0Dhkeq8", "MM", "Jowar thalipeeth", "roti"), ("uwFxjTUKzTw", "VF", "Korra (foxtail) pongal", "upma"),
  ("SYd5l_paVYE", "MM", "Ragi dosa", "dosa"), ("vuIbR02aITU", "VF", "Ragi chapathi", "roti"), ("aCa_CI4I7cQ", "VK", "Ragi upma", "upma"),
  ("9-pwOiHs3yE", "MM", "Bansi rave uppittu", "upma"),
 ],
 "lunch": [
  ("7AWQd-McJ5I", "AC", "Rajma chawal", "rajma"), ("nDQ-ogxKZZw", "VF", "Mixed sprouts curry", "legume"), ("halBK7sXqMI", "MM", "Dal palak khichdi", "khichdi"),
  ("yNDmKqhkSzM", "VK", "Sprouted horsegram saaru + palya", "legume"), ("gea_QaXQTyQ", "CT", "Foxtail millet bisi bele bath", "khichdi"),
  ("UNJEhwH8CAY", "VF", "Tofu bhurji (use all tofu, no paneer)", "tofu"), ("ahoX-g4k6Cs", "AC", "Millet khichdi", "khichdi"),
  ("iA23xbQPqBE", "MM", "Sprouted horsegram saaru", "legume"), ("WXJHT9MP-KQ", "VK", "Foxtail millet pulao", "khichdi"), ("s6xTeg_mZ2c", "VF", "Sprouts tofu salad", "salad"),
  ("Lt0YKbh37e8", "CT", "Alasande kalu huli", "legume"), ("QOIc3VQ1igA", "AC", "Jowar khichdi", "khichdi"), ("44wISVI4lYc", "MM", "Hesaru kaalu palya", "legume"),
  ("Y9TQaFHjYyE", "VK", "Broken wheat bisi bele bath", "khichdi"), ("FrJ1UtLFPcM", "VF", "Sprouts chaat", "salad"), ("tR6BvgcbaIY", "VK", "Rajma masala", "rajma"),
  ("nVYZa-dbZCU", "VF", "Sajja (bajra) khichdi", "khichdi"), ("1erhUOGotZI", "VK", "Horsegram + greens kootu", "legume"), ("pyGMp-f-P8k", "CT", "Dal khichdi", "khichdi"),
  ("YPguVoYJrHI", "MM", "Madaki kalu palya", "legume"), ("9DY7Gnu2yp8", "VF", "Sprouts khichdi", "khichdi"), ("-V0-pBoECTk", "VK", "Avarekalu gravy", "legume"),
  ("lDJZNLskJcM", "MM", "Korle (browntop millet) bath", "khichdi"), ("2-8Qqq_7FJQ", "VF", "Quinoa khichdi", "khichdi"), ("BAxwmGD8y-o", "VK", "Sprouted moong gravy", "legume"),
  ("amHOSM9Lbro", "MM", "Dal khichdi (Shuchi Ruchi)", "khichdi"),
 ],
 "veg": [
  ("HWe7zSZwKHY", "MM", "Soya biryani", "soyarice"), ("w8AzKxEjSec", "CT", "Soya chunks gravy", "soya"), ("jSY-Do5TbpI", "VK", "Hidukavare huli + ragi mudde", "beans"),
  ("-FlNtb6rxIo", "AC", "Meal maker curry", "soya"), ("4Da84HvE9cQ", "VF", "Millet veg dum biryani", "millet"), ("lUZmOnRbllI", "MM", "Soya chunks masala (GFC)", "soya"),
  ("7HHYUioJtnc", "AC", "Soya pulao", "soyarice"), ("6slodXiCFgw", "CT", "Soya chunks curry, restaurant style", "soya"), ("dPwrKWPWT10", "VK", "Avarekalu masala + ragi roti", "beans"),
  ("MdMgeesq59M", "VF", "Meal maker kurma", "soya"), ("07binZiwiG8", "MM", "Soya biryani (GFC)", "soyarice"), ("F5tPbZWxV5Y", "AC", "Meal maker masala curry", "soya"),
  ("pf_uI_oY_x8", "MM", "Hithikbele huli + ragi mudde", "beans"), ("EaDUwRS4_C8", "VF", "Soya dum biryani", "soyarice"), ("5H9gN75dNPw", "VF", "Palak soya bhurji", "soya"),
  ("EpNErKU58BU", "VK", "Hidukavare sambar", "beans"), ("X1uSjzlIYhQ", "AC", "Soya chunks biryani", "soyarice"), ("2Ys0Xhibn4g", "VF", "Spicy soya chunks curry", "soya"),
 ],
 "paneer": [
  ("cjGDsV6FvNE", "VF", "Palak paneer", "paneer"), ("LkMr5G_2Q-s", "MM", "Paneer pepper dry", "paneer"), ("VyjzRppKTsA", "CT", "Kadai paneer", "paneer"),
  ("QlaDvndcL6o", "VK", "Paneer pulao", "paneerrice"), ("XBQ0UROJ8tU", "AC", "Home-style paneer curry", "paneer"), ("sYzZgZJ6vNc", "MM", "Palak paneer (GFC)", "paneer"),
  ("P8x1FduJHaw", "AC", "Palak paneer curry", "paneer"), ("ip-ZR4L6UNY", "CT", "Paneer pulao (wedding style)", "paneerrice"), ("y6wBGuklYkc", "AC", "Palak paneer (restaurant style)", "paneer"),
 ],
 "egg": [
  ("3ZNqpWiFbv4", "CT", "Egg masala", "egg"), ("znb0M_RJVow", "MM", "Oil-free egg curry", "egg"), ("7iCyrJNFcBA", "AC", "Egg curry, no masala", "egg"),
  ("Mtt8cZecmBo", "VF", "Tomato egg drop pulusu", "egg"), ("FLSkB6B5Jiw", "CT", "Dhaba egg curry", "egg"), ("uC_ZmvJNfQs", "MM", "Egg saaru (GFC)", "egg"),
  ("P3HxDc48-Ec", "AC", "Egg masala curry", "egg"), ("YsEhAcx2ANM", "VF", "Telangana masala egg curry", "egg"), ("_bj3aq3L56E", "MM", "Nugge soppu egg burji", "egg"),
  ("50_DSEwNhCo", "CT", "Instant egg masala", "egg"), ("OQGWDonIKY4", "VF", "Guddu karam pulusu", "egg"), ("qz18_-L6BjE", "VF", "Menthi guddu koora", "egg"),
 ],
 "chicken": [
  ("kD_SZKhwDuU", "AC", "Andhra kodi kura", "chicken"), ("6I-Exwqarqk", "CT", "Nati koli saaru + ragi mudde", "chicken"), ("u5WCZpe7y10", "VF", "Pepper chicken", "chicken"),
  ("Sc9LlEZ0MAc", "MM", "Kundapura koli saaru", "chicken"), ("9dZpVmemtUY", "CT", "Chicken curry", "chicken"), ("o1QRGvhTaVA", "AC", "Chicken masala curry", "chicken"),
  ("9j9coTaNlsg", "VF", "Easy chicken curry", "chicken"), ("wfzjXv1mj9U", "CT", "Pepper chicken (GFC)", "chicken"), ("3kvcRnwunoI", "MM", "Naati koli saaru (GFC)", "chicken"),
  ("LdnEBD0KEjg", "AC", "Beginner chicken curry", "chicken"), ("N9s_OVdbhBk", "CT", "Chicken sambar", "chicken"), ("J-0e0iCdFOg", "VF", "Pressure-cooker chicken curry", "chicken"),
 ],
}
# Monday..Sunday -> dinner pool (chicken Fri + Sun, egg Wed, paneer Tue, veg the rest)
DINNER = ["veg", "paneer", "egg", "veg", "chicken", "veg", "chicken"]


def ids():
    return [v[0] for p in POOLS.values() for v in p]


def check():
    assert len(ids()) == len(set(ids())), "a video is used twice"
    for name, p in POOLS.items():
        for v in p:
            assert v[1] in CH and v[3] in KIND, v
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
    return dict(pools=POOLS, dinner=DINNER, ch={k: v[0] for k, v in CH.items()},
                kind={k: dict(plate=v["plate"], prep=v["prep"], buy=v["buy"], n=t(v["items"])) for k, v in KIND.items()},
                fixed=[round(tot(GANJI + WHEY)[0]), round(tot(GANJI + WHEY)[1], 1)],
                snacks=[dict(t=f"1 cup Greek yogurt + {w}", n=t([(GY, 1), (f, 1)])) for f, w in FRUITS])


if __name__ == "__main__":
    print({k: len(v) for k, v in POOLS.items()}, "kcal low/high, protein low:", check())
