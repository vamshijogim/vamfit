import re
# -*- coding: utf-8 -*-
"""RESTART plan (2026-10-22) - single source for tracker block, calendar text and SKILL.md."""
from urllib.parse import quote_plus
from meals import DB, tot  # same folder

YT = lambda s: "https://www.youtube.com/results?search_query=" + quote_plus(s)

# ---------------------------------------------------------------- MEALS
DB.update({
    "Apple, 1 medium": (95, 0.5),
    "Orange, 1 medium": (62, 1.2),
})
G = "Greek yogurt, plain nonfat, 1 cup"
GAN = ("Ragi ganji (30 g ragi + buttermilk)", 1)
WHEY = ("Whey, 1 scoop in water", 1)

# day -> type, snack(text, items), dinner(dish, plate, items), prep
MEALS = {
 "Sunday": dict(type="Non-veg (Chicken + Egg)",
   snack=("Egg-corn chaat: 2 boiled eggs + 1 cup boiled corn + 1 cup Greek yogurt + 1 apple, lemon + chaat masala",
          [("Boiled egg", 2), ("Sweet corn kernels, boiled, 1 cup", 1), (G, 1), ("Apple, 1 medium", 1)]),
   whey="5:15 PM (rest day)",
   dish="Raju Gari Kodi Pulao (chicken pulao) + onion raita + dal",
   plate="200 g chicken, 1.25 cup pulao rice, 8 cashews, 1 cup Greek-yogurt raita, 1 cup dal",
   items=[("Chicken breast, cooked, 200 g", 1), ("Rice, cooked, 1.25 cup", 1), ("Oil/ghee, 1 tsp", 1), ("Cashews, 8", 1),
          (G, 1), ("Dal (toor/moong), cooked, 1 cup", 1)],
   prep="Same morning: soak rice 20 min, grind green paste (chilli-coriander-mint). Boil 2 eggs + corn for the snack.",
   recipe="Raju gari kodi pulao telugu"),
 "Monday": dict(type="Veg",
   snack=("Corn-sprouts chaat: 1 cup corn + 1 cup steamed moong sprouts + 1 cup Greek yogurt + 1 apple, lemon",
          [("Sweet corn kernels, boiled, 1 cup", 1), ("Steamed moong sprouts, 1 cup", 1), (G, 1), ("Apple, 1 medium", 1)]),
   whey="5:45 PM (after gym)",
   dish="Veg Kheema Biryani (soya kheema) + raita",
   plate="100 g dry soya granules cooked into the biryani, 1.25 cup biryani rice, 1 cup veg, 1 cup raita, 1/2 cup dal",
   items=[("Soya chunks/granules, dry 100 g", 1), ("Rice, cooked, 1.25 cup", 1), ("Veg curry/palya, 1 cup (1 tsp oil)", 1),
          ("Oil/ghee, 1 tsp", 2), (G, 1), ("Dal (toor/moong), cooked, 1 cup", 0.5)],
   prep="Sunday night: soak soya granules 10 min in hot water + squeeze, chop veg fine, hang curd for raita, sprout moong.",
   recipe="veg kheema biryani soya telugu"),
 "Tuesday": dict(type="Veg (Paneer)",
   snack=("Chana-yogurt bowl: 50 g roasted chana (putnalu) + 1.5 cup Greek yogurt + 1 guava",
          [("Roasted chana, 50 g", 1), (G, 1.5), ("Guava, 1 medium", 1)]),
   whey="5:45 PM (after gym)",
   dish="Methi ka Chaman (paneer-methi) + jowar roti + dal",
   plate="150 g paneer in the gravy, 2 jowar roti, 1 cup dal, 1.5 cup Greek-yogurt raita",
   items=[("Paneer, 150 g", 1), ("Cashew-methi gravy", 1), ("Jowar roti, 1", 2), ("Dal (toor/moong), cooked, 1 cup", 1), (G, 1.5)],
   prep="Monday night: pick methi leaves, salt + squeeze them, soak cashews for the paste, soak dal.",
   recipe="methi chaman paneer recipe"),
 "Wednesday": dict(type="Non-veg (Egg)",
   snack=("Corn-egg bhurji: 1 egg + 3 whites scrambled with onion + 1 cup corn + 1 cup Greek yogurt + 1 apple",
          [("Boiled egg", 1), ("Egg white", 3), ("Sweet corn kernels, boiled, 1 cup", 1), (G, 1), ("Apple, 1 medium", 1)]),
   whey="5:45 PM (after gym)",
   dish="Andhra Kodi Guddu Pulusu (egg curry) + rice + dal",
   plate="3 eggs + 5 egg whites in the pulusu, 1.25 cup rice, 1 cup dal, 1 cup veg, 1 cup Greek-yogurt raita",
   items=[("Boiled egg", 3), ("Egg white", 5), ("Gravy base (onion-tomato-spice, 1 tsp oil)", 1), ("Rice, cooked, 1.25 cup", 1),
          ("Dal (toor/moong), cooked, 1 cup", 1), ("Veg curry/palya, 1 cup (1 tsp oil)", 1), (G, 1)],
   prep="Tuesday night: boil eggs, soak tamarind, soak dal.",
   recipe="kodi guddu pulusu andhra telugu"),
 "Thursday": dict(type="Veg",
   snack=("Soya-makhana chaat: 30 g dry soya chunks (boiled, squeezed) + 30 g roasted makhana + 1 cup Greek yogurt + 1 orange",
          [("Soya chunks/granules, dry 30 g", 1), ("Makhana, 30 g", 1), (G, 1), ("Orange, 1 medium", 1)]),
   whey="5:45 PM (after gym)",
   dish="Gongura Soya Chunks curry + rice + jowar roti + dal",
   plate="75 g dry soya chunks in gongura gravy, 1.25 cup rice, 1 jowar roti, 1 cup dal, 1 cup Greek-yogurt raita",
   items=[("Soya chunks/granules, dry 75 g", 1), ("Gongura gravy", 1), ("Oil/ghee, 1 tsp", 1), ("Rice, cooked, 1.25 cup", 1),
          ("Jowar roti, 1", 1), ("Dal (toor/moong), cooked, 1 cup", 1), (G, 1)],
   prep="Wednesday night: wash + dry gongura, soak soya chunks, soak dal.",
   recipe="gongura soya chunks curry telugu"),
 "Friday": dict(type="Non-veg (Chicken)",
   snack=("Corn-tofu bites: 1 roasted corn on the cob + 100 g air-fried tofu cubes + 1 cup Greek yogurt + 1 guava",
          [("Corn on the cob, roasted, 1 ear", 1), ("Air-fried tofu cubes, 100 g (1 tsp oil)", 1), (G, 1), ("Guava, 1 medium", 1)]),
   whey="5:45 PM (after gym)",
   dish="Andhra Kodi Kura (chicken curry) + sambar + rice",
   plate="200 g skinless chicken curry, 1 cup sambar, 1.25 cup rice, 1 cup veg, 1/2 cup Greek-yogurt raita, 1/2 cup dal",
   items=[("Chicken breast, cooked, 200 g", 1), ("Gravy base (onion-tomato-spice, 1 tsp oil)", 1), ("Sambar, 1 cup", 1), ("Rice, cooked, 1.25 cup", 1),
          ("Veg curry/palya, 1 cup (1 tsp oil)", 1), ("Greek yogurt 1/2 cup", 1), ("Dal (toor/moong), cooked, 1 cup", 0.5)],
   prep="Thursday night: cut + marinate chicken (curd, turmeric, chilli), soak toor dal, press tofu.",
   recipe="andhra chicken curry telugu"),
 "Saturday": dict(type="Veg",
   snack=("Chana sundal (1 cup) + 1 cup Greek yogurt + 1 orange",
          [("Chana sundal, 1 cup cooked", 1), (G, 1), ("Orange, 1 medium", 1)]),
   whey="5:15 PM (rest day)",
   dish="Tofu Pepper Fry + sambar + foxtail millet (korralu)",
   plate="300 g tofu pepper fry, 1.5 cup sambar, 1 cup foxtail millet, 1 cup veg, 1 cup Greek-yogurt raita",
   items=[("Tofu, firm, 100 g", 3), ("Oil/ghee, 1 tsp", 1), ("Sambar, 1.5 cup", 1), ("Millet (foxtail), cooked, 1 cup", 1),
          ("Veg curry/palya, 1 cup (1 tsp oil)", 1), (G, 1)],
   prep="Friday night: soak kabuli chana for sundal, press + cube tofu, soak toor dal, wash millet.",
   recipe="tofu pepper fry indian"),
}
DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

def meal_totals(day):
    m = MEALS[day]
    g = tot([GAN]); w = tot([WHEY]); s = tot(m["snack"][1]); d = tot(m["items"])
    return dict(ganji=g, whey=w, snack=s, dinner=d,
                cal=g[0] + w[0] + s[0] + d[0], pro=g[1] + w[1] + s[1] + d[1])

# ---------------------------------------------------------------- EXERCISE
# move = (name, sets, rest, cue, search, tag)  tag: Anchor / New
def M(name, sets, rest, cue, q=None, tag="New"):
    return dict(name=name, sets=sets, rest=rest, cue=cue, link=YT(q or (name + " proper form")), tag=tag)

WARM = M("Bike warm-up + arm circles", "5 min easy", "-", "Easy pace, just get warm; 10 arm circles each way.", "5 minute gym warm up beginner", "Fixed")
WALL = M("Wall Squat (BP protocol)", "4 x 2 min", "2 min",
         "Back flat on the wall, slide down until it feels like 5-6 out of 10 effort (you can still talk). "
         "Breathe normally the WHOLE time - never hold your breath. Stand up and rest 2 min between holds. "
         "Too hard? Slide up higher. Skip if resting BP >= 160/100 that day.", "isometric wall squat blood pressure", "Fixed")
INCL = M("Incline Treadmill Walk", "10 min", "-", "Incline 6-10, 2.8-3.2 mph, conversational pace (fat burn, BP-friendly).",
         "incline treadmill walk beginner form", "Fixed")
STRETCH = M("Cool-down stretch", "3-5 min", "-", "Chest, lats, hips, hamstrings - 30 s each, slow breathing.", "post workout stretch 5 minutes", "Fixed")

def _fx(name, dose, cue, q): return M(name, dose, "-", cue, q, "Fixed")
WARMS = [WARM,
    _fx("Elliptical warm-up + arm circles", "5 min easy", "Easy pace; 10 arm circles each way.", "elliptical warm up beginner form"),
    _fx("Treadmill walk warm-up + leg swings", "5 min easy", "Brisk easy walk, then 10 small leg swings each side holding the rail.", "treadmill walking warm up leg swings"),
    _fx("Rowing-machine warm-up + shoulder rolls", "5 min easy", "Light pulls, tall chest; 10 shoulder rolls each way.", "rowing machine beginner technique"),
    _fx("Stair-climber warm-up (slow) + hip circles", "4 min easy", "Slow steps, hands light; 10 hip circles each way.", "stairmaster beginner form")]
COOLS = [STRETCH,
    _fx("Cool-down: hips + hamstrings", "3-5 min", "Figure-4, half-kneeling hip flexor, seated hamstring - 30 s each, slow breathing.", "hip and hamstring cool down stretch 5 minutes"),
    _fx("Cool-down: chest + shoulders", "3-5 min", "Doorway chest, cross-body shoulder, triceps - 30 s each, slow breathing.", "upper body cool down stretch 5 minutes"),
    _fx("Cool-down: back + neck", "3-5 min", "Cat-cow, child's pose (head up), neck side stretch - 30 s each, slow breathing.", "back and neck cool down stretch 5 minutes"),
    _fx("Cool-down: calves + quads", "3-5 min", "Wall calf, standing quad, ankle circles - 30 s each, slow breathing.", "calf and quad cool down stretch 5 minutes")]
GLUTES = [_fx("Glute Bridge (bodyweight)", "2 x 12", "Feet flat, drive hips up, squeeze 1 s.", "glute bridge bodyweight proper form"),
    _fx("Bodyweight good morning (warm-up)", "2 x 10", "Hands on hips, push hips back, flat back, stand tall.", "bodyweight good morning form"),
    _fx("Side-lying clamshell (warm-up)", "2 x 12/side", "Feet together, open the top knee, hips still.", "clamshell exercise form"),
    _fx("Standing hip abduction (warm-up)", "2 x 12/side", "Hold a rail, leg straight out to the side, no leaning.", "standing hip abduction form"),
    _fx("Bodyweight box squat (warm-up)", "2 x 10", "Sit back to a bench, stand up, exhale up.", "bodyweight box squat form")]

# ---- Planned variation (step 6, 2026-11-29) ---------------------------------------------------------------
# A day = sections; a section = slots; a slot = a pool of choices (each choice = one or more moves).
#   F(...)  fixed            W(...)  new choice every week          G([..],[..])  weekly, groups of moves
#   B(...)  new choice every 4-week block (main lifts: hold long enough to add weight)
# o= offsets the rotation so slots don't all turn over together. Week 1 = week of Oct 26, 2026.
def F(*moves): return dict(e=1, o=0, p=[list(moves)])
def W(*moves, o=0): return dict(e=1, o=o, p=[[m] for m in moves])
def G(*groups, o=0): return dict(e=1, o=o, p=[list(g) for g in groups])
def B(*moves, o=0): return dict(e=4, o=o, p=[[m] for m in moves if not re.search(r"bodyweight", m["name"], re.I)])

def pick_slot(slot, wk):
    i = ((wk - 6) // 4 + 2 if slot["e"] == 4 else wk - 1) + slot["o"]  # fresh start 11/30: blocks begin week 6, unseen main lifts
    return slot["p"][i % len(slot["p"])]

A = lambda *a, **k: M(*a, tag="Anchor", **k)
POWER = " Power: lift FAST, lower slow (3 s), light weight; breathe out on the lift."

WALK = M("Walk after dinner", "10 min minimum", "-", "Straight out after dinner, shoes by the door. Stay out longer if you feel like it. Dark Nov-Feb: lit route + LED clip, or indoors.",
         "10 minute walk after eating blood sugar", "Home")
BIKE = M("Bike Intervals", "10 min", "-", "30 s brisk / 60 s easy x 6, then easy spin. Brisk = breathing hard but can talk.", "stationary bike interval beginner", "Fixed")
ROW = M("Rower: easy + 5 pushes", "10 min", "-", "Easy rowing, every 2 min row 20 s harder. Legs-then-arms, tall back.", "rowing machine technique beginner", "Fixed")
STAIR = M("Stair Climber (easy-moderate)", "8-10 min", "-", "Slow steady steps, light hands on rails, stand tall.", "stair climber proper form", "Fixed")
ELLIP = M("Elliptical Intervals", "10 min", "-", "1 min moderate / 1 min easy x 5. Moderate = short sentences only.", "elliptical interval workout beginner", "Fixed")
HIIT = M("Incline Walk 4x4-lite", "12 min", "-", "3 rounds: 2 min brisk uphill (incline 8-10, short sentences only) + 2 min easy flat. Based on the Norwegian 4x4 heart study, made gentle.",
         "norwegian 4x4 interval treadmill walking", "Fixed")


def _yoga(day):
    return [dict(M("Yoga: " + n, "30 min", "-", YOGA_RULES, tag="Home"), link="https://youtu.be/" + v) for n, v in YOGA_POOL[day]]


def day_spec(day):
    """(title, [(section, [slots])]) for a day, before choosing moves for a week."""
    after = ("After dinner", [F(WALK)])
    if day == "Saturday":
        return ("RECOVERY - yoga, easy walk, BP wall squat", [("5:05 AM", [W(*_yoga(day), o=0)]),
                ("8:00 AM", [F(M("Easy walk", "45-60 min", "-", "Conversational pace.", "easy walking pace benefits", "Home"), WALL)]), after])
    if day == "Sunday":
        return ("REST DAY - yoga + walk", [("5:05 AM", [W(*_yoga(day), o=0)]), after])
    title, secs = _cliff(day, *_focus(day, *_gym_spec(day)))
    morning = [("5:05 AM (bonus)", [W(*_yoga(day), o=0)])] if day in YOGA else []
    return title, morning + secs + [after]


def day_plan(day, wk):
    """Moves for week wk. Week 4 of every block = deload: one set fewer on gym moves, ~20% lighter."""
    title, secs = day_spec(day)
    deload = (wk - 6) % 4 == 3
    out = []
    for sec, slots in secs:
        moves = [m for sl in slots for m in pick_slot(sl, wk)]
        if deload:
            moves = [deload_move(m) for m in moves]
        out.append((sec, moves))
    return (title + " - DELOAD WEEK" if deload else title), out


def deload_move(m):
    if m["tag"] in ("Anchor", "New") and " x " in m["sets"]:
        n, rest = m["sets"].split(" x ", 1)
        if n.isdigit() and int(n) > 1:
            return dict(m, sets=f"{int(n) - 1} x {rest}", cue=m["cue"] + " DELOAD week: ~20% lighter.")
    return m


# Step 7: focus on impact. (slot that becomes a 3rd main lift, slot dropped) in each "2)" section.
# Cliff Booth build (12/7/2026): Mon + Thu keep their arm superset (None = drop nothing).
FOCUS = {"Monday": (3, None), "Tuesday": (2, 4), "Thursday": (2, None), "Friday": (2, 4)}
DAY_I = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4}


def _to_main(sl):
    # main lifts must be loadable (the weight log adds lb), so no bodyweight / ball / isolation picks
    ok = [ch for ch in sl["p"] if not re.search(r"Bodyweight|Ball|Straight-Arm|Half-Kneeling|Step-Down|Cyclist|Slider|Walking Lunge", ch[0]["name"], re.I)]
    return dict(e=4, o=sl["o"], p=[[dict(m, tag="Anchor") for m in ch] for ch in ok])


def _singles(sl, o):
    seen, moves = set(), []
    for ch in sl["p"]:
        for m in ch:
            if m["name"] not in seen:
                seen.add(m["name"]); moves.append(m)
    return dict(e=1, o=o, p=[[m] for m in moves])


def _focus(day, title, secs):
    title = title.replace("agility finisher", "cardio finisher")
    out = []
    for name, slots in secs:
        if name.startswith("2)") and day in FOCUS:
            a, d = FOCUS[day]
            slots = [(_to_main(sl) if i == a else sl) for i, sl in enumerate(slots) if i != d]
        elif "Abs" in name:
            slots = [_singles(slots[0], DAY_I[day] * 2)]
            name = re.sub(r"\(~\d+ min\)", "(1 move, ~4 min)", name)
        elif name.startswith("2) Agility"):
            slots = [dict(slots[0], p=[ch[:2] for ch in slots[0]["p"]])]
            name = "2) Agility (~8 min, walk-jog pace)"
        elif name.startswith("4) Agility finisher"):
            name, slots = "4) Finisher (cardio for belly fat + glucose)", [W(HIIT, BIKE, ROW, ELLIP, INCL, o=1)]
        out.append((name, slots))
    return title, out


# ---- GOAL: the Cliff Booth build (Vamshi 12/7/2026: "a body like Brad Pitt in Once Upon a Time in Hollywood") ----------
# Lean + wide shoulders + wide back + defined arms + upper chest, legs kept athletic not bulky. Side delts 4x/week (light,
# seated or cable, 12-15 reps: small muscle, recovers fast, BP-friendly). Body fat comes off in the kitchen + walks.
GOAL = "Cliff Booth build: lean, wide shoulders, visible abs"
def _pool(day, word):
    for n, slots in _gym_spec(day)[1]:
        for sl in slots:
            if any(word in ch[0]["name"] for ch in sl["p"]):
                return [ch[0] for ch in sl["p"]]
    raise KeyError(word)
def _cliff(day, title, secs):
    if day not in FOCUS:
        return title, secs
    out = []
    for name, slots in secs:
        if name.startswith("2)"):
            slots = list(slots)
            if day == "Monday":   # second press = upper chest only (the "shelf" under the collarbone)
                for i, sl in enumerate(slots):
                    if any("Incline Dumbbell Press" == ch[0]["name"] for ch in sl["p"]):
                        keep = [ch for ch in sl["p"] if any(k in ch[0]["name"] for k in ("Incline", "Landmine"))]
                        keep.append([M("Low-Incline Cable Fly", "3 x 12", "60 s", "Bench at 15-30 deg between cables, hug up toward the chin, 2-s return.")])
                        slots[i] = dict(sl, p=keep)
            if day == "Thursday":  # chest fly -> side delts (width beats a bigger chest for this look)
                slots = [W(*_pool("Monday", "Lateral Raise"), o=3) if any("Pec Fly" in ch[0]["name"] for ch in sl["p"]) else sl for sl in slots]
            if day == "Tuesday":
                slots.append(W(*_pool("Monday", "Lateral Raise"), o=1))
            if day == "Friday":
                slots.append(W(*_pool("Thursday", "Rear"), o=1))
            if day in ("Tuesday", "Friday"):
                name = name.replace("2) Legs (~38 min)", "2) Legs + shoulder width (~42 min)")
        out.append((name, slots))
    return title + " · " + GOAL.split(":")[0], out


def _gym_spec(day):
    if day == "Monday":
        return ("UPPER A - chest, back, shoulders, arms + ABS (flexion) + BP wall squat", [
          ("1) Warm-up (5 min)", [W(*WARMS, o=0)]),
          ("2) Upper body (~40 min)", [
            B(A("Machine Chest Press", "3 x 10-12", "90 s", "Handles at mid-chest, press out, 2-sec return. Exhale as you push."),
              A("Plate-Loaded Chest Press (Hammer Strength)", "3 x 10-12", "90 s", "Handles at mid-chest, press out, 2-sec return. Exhale as you push."),
              A("Dumbbell Bench Press", "3 x 8-10", "90 s", "Flat bench, DBs over chest, elbows ~45 deg, 2-sec lower. Exhale up."),
              A("Smith Machine Incline Press (light)", "3 x 8-10", "90 s", "Bench at 30 deg, bar to upper chest, smooth press. Exhale up.")),
            B(A("Seated Cable Row", "3 x 10-12", "90 s", "Sit tall, pull handle to belly button, squeeze shoulder blades, no rocking."),
              A("Chest-Supported Machine Row", "3 x 10-12", "90 s", "Chest on the pad, pull handles to ribs, squeeze shoulder blades."),
              A("Low Row Machine (Hammer Strength)", "3 x 10-12", "90 s", "Chest on pad, one or both arms, elbows close to the body."),
              A("Chest-Supported T-Bar Row", "3 x 8-10", "90 s", "Chest on the pad, pull handles to lower ribs, slow lower.")),
            W(M("Incline Dumbbell Press", "3 x 10", "75 s", "Bench at 30 deg, press over upper chest, control down."),
              M("Incline Chest Press Machine", "3 x 10-12", "75 s", "Seat so handles start at upper chest, press up and out."),
              M("Flat Dumbbell Press (neutral grip)", "3 x 10", "75 s", "Palms facing each other, elbows ~45 deg, slow lower."),
              M("Half-Kneeling Landmine Press", "3 x 10/arm", "60 s", "Bar end at shoulder, press up and forward, ribs down."),
              M("Standing Cable Chest Press", "3 x 12", "60 s", "Staggered stance, cables at chest height, press forward, slow back."),
              M("Single-Arm Dumbbell Bench Press", "3 x 10/arm", "60 s", "One DB, the other hand on your belly, don't let the body roll.")),
            W(M("Lat Pulldown (neutral grip)", "3 x 10-12", "75 s", "V-handle, pull to upper chest, elbows down to ribs."),
              M("Half-Kneeling Single-Arm Cable Pulldown", "3 x 10/arm", "60 s", "Kneel side-on, pull elbow down to your hip, stretch up."),
              M("Wide-Grip Lat Pulldown", "3 x 10-12", "75 s", "Grip wider than shoulders, pull bar to collarbone, no leaning back."),
              M("Straight-Arm Cable Pulldown", "3 x 12", "60 s", "Rope or bar, arms nearly straight, sweep down to thighs."),
              M("Machine High Row (Hammer Strength)", "3 x 10-12", "75 s", "Pull handles down and back to the chest, squeeze."),
              M("Lat Pulldown (close underhand grip)", "3 x 10-12", "75 s", "Palms facing you, hands close, pull to upper chest."), o=1),
            W(M("Dumbbell Lateral Raise", "2 x 12-15", "45 s", "Light weight, slight elbow bend, raise to shoulder height, 2-s lower."),
              M("Single-Arm Cable Lateral Raise", "2 x 12/side", "45 s", "Cable at lowest setting, raise arm out to shoulder height, 2-s lower."),
              M("Machine Lateral Raise", "2 x 12-15", "45 s", "Pads on outer arms, raise to shoulder height, slow return."),
              M("Lean-Away Dumbbell Lateral Raise", "2 x 12/side", "45 s", "Hold a post, lean away, raise the DB to shoulder height."),
              M("Cable Y-Raise", "2 x 12", "45 s", "Low cables crossed, raise arms up and out to a Y, thumbs up."),
              M("Seated Dumbbell Lateral Raise", "2 x 12-15", "45 s", "Seated tall, no swinging, 2-s lower."), o=2),
            W(M("Superset: DB Hammer Curl + Rope Pushdown", "2 x 12 each", "60 s", "Curl with palms facing in; then rope pushdown, elbows pinned."),
              M("Superset: Cable Bar Curl + Overhead DB Triceps Ext.", "2 x 12 each", "60 s", "Elbows still on the curl; one DB overhead, lower behind head."),
              M("Superset: Incline DB Curl + DB Kickback", "2 x 12 each", "60 s", "Lie back at 60 deg for curls; hinge, upper arm still for kickbacks."),
              M("Superset: EZ-Bar Curl + Cable Overhead Triceps Ext.", "2 x 10-12 each", "60 s", "Elbows by your sides on curls; face away, rope overhead."),
              M("Superset: Rope Hammer Curl + Single-Arm Overhead DB Ext.", "2 x 12 each", "60 s", "Rope on a low cable, palms in; one DB overhead, elbow up.")),
          ]),
          ("3) Abs - flexion (~8 min)", [G(
            [M("Bicycle Crunch (slow)", "3 x 12/side", "45 s", "Elbow toward opposite knee, shoulder blade off floor, exhale on each twist."),
             M("Reverse Crunch", "3 x 12", "45 s", "Knees bent 90 deg, curl hips off the floor toward ribs, lower slowly.")],
            [M("Stability-Ball Crunch", "3 x 12-15", "45 s", "Lower back on the ball, curl ribs toward hips a few inches, exhale up."),
             M("Toe-Touch Crunch", "3 x 12", "45 s", "Legs straight up, reach hands toward toes, exhale as you reach.")],
            [M("Tuck V-Up (bent knee)", "3 x 10", "45 s", "Sit on the floor, lean back, pull knees and chest together, exhale."),
             M("Heel Taps (obliques)", "3 x 12/side", "45 s", "Knees bent, shoulders up, reach side to side to touch heels.")],
            [M("Kneeling Cable Crunch", "3 x 12", "45 s", "Rope by your head, curl ribs to hips, hips stay still, exhale down."),
             M("Bent-Knee Lying Leg Raise", "3 x 10", "45 s", "Low back pressed down, lift bent knees over hips, slow lower.")],
            [M("Ab Crunch Machine", "3 x 12", "45 s", "Light weight, curl forward from the ribs, exhale, slow return."),
             M("Dead Bug", "3 x 8/side", "45 s", "Low back pressed down, extend opposite arm + leg slowly, breathe out.")],
            [M("Weighted Crunch (light plate)", "3 x 12", "45 s", "Plate on chest, small curl up, exhale, slow down."),
             M("Seated Knee Tuck (bench edge)", "3 x 12", "45 s", "Sit on the bench edge, lean back, pull knees in, exhale.")], o=3)]),
          ("4) BP finisher (14 min)", [F(WALL)]),
          ("5) Cool-down", [W(*COOLS, o=0)]),
        ])
    if day == "Tuesday":
        return ("LOWER A - quads, glutes, calves + ABS (anti-extension)", [
          ("1) Warm-up (7 min)", [W(*WARMS, o=1), W(
              M("Banded Side Walks", "2 x 15 steps/side", "30 s", "Mini-band above knees, quarter squat, keep band tight."),
              M("Bodyweight Box Squat", "2 x 10", "30 s", "Sit back to a bench, stand up tall, slow and smooth."),
              M("Glute Bridge (bodyweight)", "2 x 12", "30 s", "Feet flat, drive hips up, squeeze glutes 1 s."),
              M("Bodyweight Good Morning", "2 x 10", "30 s", "Hands on hips, push hips back with a flat back, stand tall."),
              M("Spiderman Lunge Stretch", "2 x 5/side", "30 s", "Lunge forward, elbow to the inside of the front foot, breathe."))]),
          ("2) Legs (~38 min)", [
            B(A("Leg Press", "3 x 10-12", "90 s", "Feet shoulder-width, lower to ~90 deg knees, push through heels. Exhale on the push - never hold breath."),
              A("Hack Squat Machine (light-moderate)", "3 x 10-12", "90 s", "Back flat on the pad, lower to ~90 deg knees, push through heels. Exhale up."),
              A("Single-Leg Leg Press", "3 x 10/leg", "75 s", "Light weight, one foot centered, lower slowly, knee in line with toes."),
              A("Leg Press (feet high and wide)", "3 x 10-12", "90 s", "Feet high on the platform for glutes, lower slowly, exhale on the push.")),
            B(A("Goblet Squat to Bench", "3 x 10", "90 s", "Dumbbell at chest, sit back to touch the bench, stand tall."),
              A("Smith Machine Box Squat (light)", "3 x 10", "90 s", "Bar on upper back, sit back to the bench, stand tall. Exhale up, never hold breath."),
              A("Heels-Elevated Goblet Squat", "3 x 10", "90 s", "Heels on a small plate, DB at chest, sit straight down, stand tall."),
              A("Landmine Squat", "3 x 10", "90 s", "Hold the bar end at your chest, sit down between your heels, stand tall.")),
            W(M("Dumbbell Reverse Lunge", "2 x 10/leg", "60 s", "Step back, lower back knee toward the floor, push through front heel."),
              M("Split Squat (static, bodyweight/light DB)", "2 x 10/leg", "60 s", "Long stance, drop straight down, hold a rail if needed."),
              M("Walking Lunge (bodyweight)", "2 x 10/leg", "60 s", "Long steps, tall chest, soft knee touch-down."),
              M("Lateral Lunge (bodyweight or light DB)", "2 x 8/side", "60 s", "Big step sideways, sit back into that hip, other leg straight."),
              M("Smith Machine Split Squat", "2 x 10/leg", "60 s", "Bar on upper back, long stance, drop straight down."),
              M("Goblet Reverse Lunge", "2 x 8/leg", "60 s", "DB at chest, step back, tall chest, push through the front heel.")),
            W(M("Leg Extension", "2 x 12-15", "60 s", "Pad on lower shin, straighten knees, 1-sec squeeze, 2-sec lower."),
              M("Lateral Step-Down (low box)", "2 x 10/leg", "60 s", "Stand on a low step, slowly tap the other heel to the floor, knee over toes."),
              M("Leg Extension (3-sec lower)", "2 x 12", "60 s", "Same machine, lighter weight, slow 3-second lowering."),
              M("Single-Leg Leg Extension", "2 x 10/leg", "60 s", "One leg at a time, light, squeeze at the top."),
              M("Cyclist Squat (heels raised, bodyweight)", "2 x 12", "60 s", "Heels on a plate, feet close, sit straight down, knees forward.")),
            W(M("Hip Abduction Machine", "2 x 15", "45 s", "Sit tall, press knees out, 1-sec hold, slow return."),
              M("Cable Hip Abduction", "2 x 12/side", "45 s", "Ankle strap, stand side-on, sweep leg out, don't lean."),
              M("Side-Lying Band Abduction", "2 x 15/side", "45 s", "Band above knees, lie on side, lift top knee/leg slowly."),
              M("Hip Adduction Machine", "2 x 15", "45 s", "Squeeze knees together, slow return, light weight."),
              M("Banded Clamshell", "2 x 15/side", "45 s", "On your side, knees bent, open the top knee, hips still."),
              M("Short Copenhagen Plank (knee on bench)", "2 x 15 s/side", "45 s", "Top knee on the bench, lift hips, breathe the whole time."), o=1),
            W(M("Standing Calf Raise", "3 x 15", "45 s", "Rise onto the balls of your feet, pause, lower slowly."),
              M("Leg-Press Calf Raise", "3 x 15", "45 s", "Balls of feet on the platform edge, push through toes, slow return."),
              M("Single-Leg DB Calf Raise", "2 x 12/leg", "45 s", "Hold a rail + dumbbell, full range, slow."),
              M("Seated Calf Raise", "3 x 15", "45 s", "Pad on knees, full range, pause at the top."),
              M("Tibialis Raise (back to wall)", "2 x 15", "45 s", "Heels forward, lean on the wall, lift toes up high, slow down."),
              M("Smith Machine Calf Raise", "3 x 12", "45 s", "Toes on a plate, bar on back, full range, pause at top."), o=2),
          ]),
          ("3) Abs - anti-extension (~8 min)", [G(
            [M("Kneeling Ab Rollout (wheel or ball)", "3 x 8", "60 s", "From knees, roll out only as far as your back stays flat, exhale coming back."),
             M("Dead Bug", "3 x 8/side", "45 s", "Low back pressed down, extend opposite arm + leg slowly, breathe out.")],
            [M("Stability-Ball Stir-the-Pot (from knees)", "3 x 6 circles/dir", "60 s", "Forearms on ball, small circles, hips still, keep breathing."),
             M("Hollow Tuck Hold", "3 x 20 s", "45 s", "Knees bent, low back down, arms by ears - breathe the whole time.")],
            [M("Long-Lever Plank", "3 x 20 s", "45 s", "Elbows a little ahead of shoulders, squeeze glutes, breathe."),
             M("Band Dead Bug", "3 x 8/side", "45 s", "Hold a band anchored behind you, arms straight, lower opposite leg slowly.")],
            [M("Bear Plank Hold", "3 x 20 s", "45 s", "On hands and toes, knees 2 inches off the floor, back flat, breathe."),
             M("Dead Bug with Ball Squeeze", "3 x 8/side", "45 s", "Squeeze a ball between hand and opposite knee, extend the other side.")],
            [M("Stability-Ball Rollout", "3 x 8", "60 s", "Forearms on the ball, roll forward a little, back flat, exhale back."),
             M("Plank (hard squeeze)", "3 x 15 s", "45 s", "Squeeze glutes, fists and quads hard, short breaths, never hold breath.")], o=1)]),
          ("4) Finisher", [W(INCL, BIKE, HIIT, ROW, STAIR, ELLIP)]),
          ("5) Cool-down", [W(*COOLS, o=1)]),
        ])
    if day == "Wednesday":
        return ("ATHLETIC DAY - agility + full-body circuit + ABS (anti-rotation) + BP wall squat", [
          ("1) Warm-up (5 min)", [W(*WARMS, o=2)]),
          ("2) Agility (~12 min, walk-jog pace)", [G(
            [M("Agility Ladder Lateral In-In-Out-Out", "3 x 1 min", "30 s", "Side-on to the ladder, both feet in, both out, move along. Walk it first."),
             M("5-10-5 Shuttle (walk-jog)", "3 rounds", "45 s", "Cones 5 yd apart: start middle, 5 right, 10 left, 5 back. Bend knees to turn."),
             M("Carioca (grapevine)", "3 x 20 s/dir", "30 s", "Sideways, trailing foot crosses behind then in front, hips rotate.")],
            [M("Agility Ladder Icky Shuffle", "3 x 1 min", "30 s", "In-in-out pattern moving diagonally down the ladder."),
             M("T-Drill (walk-jog)", "3 rounds", "45 s", "Forward 5 yd, shuffle left, shuffle right, shuffle back, backpedal."),
             M("Lateral Shuffle to Cone Touch", "3 x 20 s", "30 s", "Two cones 4 yd apart, shuffle and touch each cone, stay low.")],
            [M("Agility Ladder One-Foot Run", "3 x 1 min", "30 s", "One foot in each box, quick light steps, arms pumping."),
             M("Cone Box Drill", "3 rounds", "45 s", "4 cones in a 5-yd square: forward, shuffle, backpedal, shuffle."),
             M("Low-Impact Speed Skaters", "3 x 20 s", "30 s", "Step wide side to side, land soft, tap the other foot behind. Step, don't jump.")],
            [M("Agility Ladder Two-In Forward", "3 x 1 min", "30 s", "Both feet in each box, quick small steps, eyes up."),
             M("Drop Step + Shuffle", "3 x 20 s/side", "30 s", "Open the hip back at 45 deg, then shuffle 3 steps, reset."),
             M("Backpedal to Forward Walk-Jog", "3 x 15 yd", "45 s", "Backpedal slowly, plant, turn, brisk walk/jog back.")],
            [M("Agility Ladder Side Shuffle (two in)", "3 x 1 min", "30 s", "Sideways, both feet in each box, stay low."),
             M("Mirror Drill (shuffle to a target)", "3 x 20 s", "30 s", "Shuffle left or right to touch cones in random order, quick feet."),
             M("Lateral Step-and-Stick", "3 x 6/side", "30 s", "Big step sideways, land soft on one leg, hold 2 s for balance.")])]),
          ("3) Full-body circuit (3 rounds, 60 s rest between rounds, ~15 min)", [G(
            [M("Incline Push-Up (bench)", "10", "-", "Hands on a bench, body straight, chest to bench, exhale up."),
             M("Cable Face Pull", "15", "-", "Rope at eye height, pull to forehead, elbows high."),
             M("Bodyweight Step-Up", "10/leg", "-", "Knee-height box, drive through front heel, step down slowly."),
             M("Farmer's Carry (light-moderate)", "30 s", "-", "Dumbbell in each hand, walk tall, keep breathing.")],
            [M("Standing Cable Chest Press", "12", "-", "Cables at chest height, staggered stance, press forward."),
             M("Band Pull-Apart", "15", "-", "Arms straight at chest height, pull the band to your chest."),
             M("Goblet Box Squat (light)", "10", "-", "Light DB, sit to the bench, stand tall."),
             M("Suitcase Carry", "30 s/side", "-", "One dumbbell, walk without leaning, breathe.")],
            [M("Push-Up (knees or bench)", "8-10", "-", "Body straight from knees/feet, chest down, exhale up."),
             M("Inverted Row (high Smith bar)", "8-10", "-", "Bar at waist height, body straight, pull chest to bar."),
             M("Reverse Lunge (bodyweight)", "8/leg", "-", "Step back, lower, push through the front heel."),
             M("Farmer's Carry (heavier)", "30 s", "-", "Slightly heavier than week 1, tall posture, keep breathing.")],
            [M("Med-Ball Chest Pass (to wall)", "8", "-", "Light ball, step and push it hard at the wall, catch soft." + POWER),
             M("Single-Arm Cable Row", "10/arm", "-", "Pull elbow back past the ribs, slow return."),
             M("Kettlebell Deadlift", "10", "-", "Bell between feet, hips back, flat back, stand tall. Exhale up."),
             M("Med-Ball Slam (light)", "8", "-", "Ball overhead, slam down in front, squat to pick up." + POWER)],
            [M("Half-Kneeling Landmine Press", "8/arm", "-", "Press up and forward, ribs down."),
             M("TRX or Cable High Row", "12", "-", "Pull hands to face level, elbows high, squeeze."),
             M("Dumbbell Step-Up (fast up)", "8/leg", "-", "Light DBs, drive up quickly, step down slowly." + POWER),
             M("Goblet Carry", "30 s", "-", "One DB held at chest, walk tall, breathe.")], o=1)]),
          ("4) Abs - anti-rotation + side (~8 min)", [G(
            [M("Cable Pallof Press", "3 x 10/side", "45 s", "Side-on to a chest-height cable, press straight out, resist the twist, exhale."),
             M("Side Plank (knees or feet)", "2 x 25 s/side", "45 s", "Straight line, hips up, breathe."),
             M("Bird Dog", "2 x 8/side", "30 s", "Opposite arm + leg long, 2-s hold, hips level.")],
            [M("Half-Kneeling Cable Lift (low to high)", "3 x 10/side", "45 s", "Kneel side-on, pull rope from low hip to high across the body, hips still."),
             M("Side Plank with Reach-Through", "2 x 8/side", "45 s", "From side plank, thread top arm under and back up, slow."),
             M("Dead Bug", "2 x 8/side", "30 s", "Low back down, slow opposite arm + leg.")],
            [M("Pallof Press Walk-Out", "3 x 5 steps/side", "45 s", "Hold the press, step sideways away from the cable and back."),
             M("Suitcase March", "2 x 30 s/side", "45 s", "One DB at your side, march in place, don't lean."),
             M("Bird Dog Row", "2 x 8/side", "30 s", "On a bench, one hand on bench, row a light DB, keep hips square.")],
            [M("Bear Crawl (slow)", "3 x 10 yd", "45 s", "Knees 2 inches off the floor, opposite hand and foot together, back flat."),
             M("Side Plank (feet staggered)", "2 x 20 s/side", "45 s", "Hips high, straight line, breathe."),
             M("Pallof Press with Overhead Reach", "2 x 8/side", "45 s", "Press out, then raise arms overhead, hips still.")],
            [M("Single-Arm Farmer's Carry", "3 x 30 s/side", "45 s", "Heavy-ish DB in one hand, walk tall, don't lean."),
             M("Half-Kneeling Pallof Press", "2 x 10/side", "45 s", "Kneel side-on, press out, resist the twist."),
             M("Quadruped Shoulder Taps", "2 x 10/side", "30 s", "On hands and knees, lift knees an inch, tap opposite shoulder slowly.")], o=2)]),
          ("5) BP finisher (14 min)", [F(WALL)]),
          ("6) Cool-down", [W(*COOLS, o=2)]),
        ])
    if day == "Thursday":
        return ("UPPER B - shoulders, back, chest, arms + ABS (lower abs)", [
          ("1) Warm-up (5 min)", [W(*WARMS, o=3)]),
          ("2) Upper body (~40 min)", [
            B(A("Machine Shoulder Press", "3 x 10-12", "90 s", "Handles at shoulder height, press up, don't arch lower back. Exhale up."),
              A("Seated Dumbbell Shoulder Press", "3 x 10", "90 s", "Back supported, press DBs up from ear height, don't arch. Exhale up."),
              A("Seated Arnold Press (light)", "3 x 10", "90 s", "Start palms facing you, rotate out as you press up. Exhale up."),
              A("Smith Machine Seated Shoulder Press (light)", "3 x 10", "90 s", "Back supported, bar to chin height, press up, don't arch. Exhale up.")),
            B(A("Assisted Pull-Up (machine)", "3 x 6-8", "90 s", "Enough assist for clean reps, chin over bar, slow lower."),
              A("Lat Pulldown (underhand grip)", "3 x 10-12", "90 s", "Palms facing you, shoulder width, pull to upper chest."),
              A("Assisted Chin-Up (machine)", "3 x 6-8", "90 s", "Palms facing you, enough assist for clean reps, slow lower."),
              A("Lat Pulldown (wide, 3-sec lower)", "3 x 8-10", "90 s", "Wide grip, pull to collarbone, 3 seconds up.")),
            W(M("One-Arm Dumbbell Row", "3 x 10/arm", "60 s", "Hand + knee on bench, pull DB to hip, flat back."),
              M("Chest-Supported Dumbbell Row", "3 x 10-12", "60 s", "Chest on a 30-45 deg bench, row DBs to hips."),
              M("Single-Arm Cable Row", "3 x 10/arm", "60 s", "Low cable, pull elbow back past ribs, slight twist allowed."),
              M("Seated Row Machine (wide grip)", "3 x 10-12", "60 s", "Elbows out, pull to upper chest, squeeze upper back."),
              M("Seated Row Machine (neutral grip)", "3 x 8-10", "60 s", "Chest on the pad, elbows close, pull to the ribs, slow return."),
              M("Single-Arm Machine Row", "3 x 10/arm", "60 s", "One handle at a time, chest on the pad, elbow close.")),
            W(M("Machine Pec Fly", "2 x 12-15", "60 s", "Slight elbow bend, bring handles together, slow return."),
              M("Cable Crossover (high to low)", "2 x 12-15", "60 s", "Pulleys high, sweep hands down and together."),
              M("Cable Fly (low to high)", "2 x 12-15", "60 s", "Pulleys low, sweep up and together to chest height."),
              M("Flat Dumbbell Fly (light)", "2 x 12", "60 s", "Soft elbows, open wide only to a comfortable stretch, hug back up."),
              M("Single-Arm Cable Fly", "2 x 12/side", "60 s", "Side-on to the cable, sweep one arm across the chest."),
              M("Push-Up Plus (hands on bench)", "2 x 10", "60 s", "Push-up, then push the floor away at the top to spread the shoulder blades."), o=1),
            W(M("Reverse Pec Deck (rear delts)", "2 x 15", "45 s", "Face the pad, arms out wide to a T, squeeze, slow return."),
              M("Cable Rear Delt Fly", "2 x 12-15", "45 s", "Cables crossed at shoulder height, pull out wide."),
              M("Cable Face Pull", "2 x 15", "45 s", "Rope to forehead, elbows high, squeeze."),
              M("Prone Y-T Raise (incline bench)", "2 x 8 each", "45 s", "Chest on a 30 deg bench, very light DBs, raise to a Y then a T."),
              M("Band Pull-Apart", "2 x 15", "45 s", "Arms straight at chest height, pull the band to your chest."),
              M("Bent-Over Dumbbell Reverse Fly", "2 x 12", "45 s", "Hinge forward, flat back, raise light DBs out wide."), o=2),
            W(M("Superset: Cable Bar Curl + Overhead Cable Triceps Ext.", "2 x 12 each", "60 s", "Elbows pinned on curls; face away, rope overhead, straighten arms."),
              M("Superset: Incline DB Curl + Close-Grip Bench Push-Up", "2 x 10-12 each", "60 s", "Arms hang straight on curls; hands close on a bench, elbows in."),
              M("Superset: Preacher Curl Machine + Single-Arm Cable Pushdown", "2 x 12 each", "60 s", "Upper arm on pad; one arm at a time on the pushdown."),
              M("Superset: Spider Curl + Cable Kickback", "2 x 12 each", "60 s", "Chest on an incline bench, curl straight down; cable kickback, upper arm still."),
              M("Superset: Concentration Curl + Triceps Pushdown (V-bar)", "2 x 12 each", "60 s", "Elbow on inner thigh; elbows pinned on the pushdown."), o=3),
          ]),
          ("3) Abs - lower abs (~8 min)", [G(
            [M("Captain's Chair Knee Raise", "3 x 10", "45 s", "Back on the pad, lift knees to hip height, slow down, no swinging."),
             M("Bent-Knee Leg Lowers", "2 x 10", "45 s", "On your back, knees bent, lower heels to tap the floor, low back down.")],
            [M("Bench Reverse Crunch", "3 x 12", "45 s", "Hold the bench behind your head, curl hips up, lower slowly."),
             M("Flutter Kicks (small)", "3 x 20 s", "30 s", "Low back pressed down, small fast kicks, breathe.")],
            [M("Captain's Chair Knee Raise with Twist", "3 x 8/side", "45 s", "Lift knees toward one shoulder, then the other."),
             M("Dead Bug Leg Lowers", "2 x 8/side", "45 s", "Arms up, lower one straight leg at a time, low back down.")],
            [M("Stability-Ball Knee Tuck (hands on bench)", "3 x 10", "45 s", "Shins on the ball, roll knees toward chest, back flat."),
             M("Bent-Knee Lying Leg Raise", "2 x 12", "45 s", "Low back down, lift bent knees over hips, slow lower.")],
            [M("Slow Mountain Climber (hands on bench)", "3 x 10/side", "45 s", "Hands on a bench, drive one knee to chest at a time, slow."),
             M("Hip Lift (legs up)", "3 x 10", "45 s", "Legs straight up, lift hips an inch off the floor, exhale.")],
            [M("Hanging Knee Tuck (captain's chair, 2-s hold)", "3 x 8", "45 s", "Knees up, hold 2 s, slow down. Breathe out on the lift."),
             M("Reverse Crunch", "2 x 12", "45 s", "Curl hips toward ribs, lower slowly.")], o=4)]),
          ("4) Finisher", [W(INCL, ROW, STAIR, BIKE, ELLIP, HIIT, o=2)]),
          ("5) Cool-down", [W(*COOLS, o=3)]),
        ])
    if day == "Friday":
        return ("LOWER B - hamstrings, glutes, calves + ABS (rotation + carry) + agility finisher", [
          ("1) Warm-up (7 min)", [W(*WARMS, o=4), W(*GLUTES)]),
          ("2) Legs (~38 min)", [
            B(A("Dumbbell Romanian Deadlift", "3 x 10", "90 s", "Soft knees, push hips BACK, DBs to mid-shin, flat back. Exhale coming up."),
              A("Dumbbell Sumo Deadlift (light)", "3 x 10", "90 s", "Wide stance, toes out, one DB between legs, hips back, stand tall. Exhale up."),
              A("Trap-Bar Deadlift (light-moderate)", "3 x 8", "90 s", "Stand in the middle, hips back, flat back, push the floor away. No trap bar: DB RDL."),
              A("Kettlebell Romanian Deadlift", "3 x 10", "90 s", "Bell at thighs, hips back, flat back, squeeze glutes at the top.")),
            B(A("Hip Thrust (bench)", "3 x 12", "75 s", "Upper back on a bench, DB on hips (or none), drive up to a straight line, squeeze."),
              A("Glute Bridge Machine / Barbell Glute Bridge", "3 x 12", "75 s", "Drive hips up to a straight line, squeeze 1 s, slow lower."),
              A("Smith Machine Hip Thrust", "3 x 10", "75 s", "Pad on the bar, upper back on the bench, drive up, chin tucked."),
              A("Single-Leg Hip Thrust (bodyweight)", "3 x 10/leg", "60 s", "One foot planted, other knee up, drive the hips up level.")),
            W(M("Seated Leg Curl", "3 x 10-12", "60 s", "Knee in line with the pivot, curl, pause, lower slowly."),
              M("Lying Leg Curl", "3 x 10-12", "60 s", "Hips down on the pad, curl heels to glutes, slow lower."),
              M("Stability-Ball Hamstring Curl", "3 x 10", "60 s", "Heels on ball, hips up, roll the ball in and out."),
              M("Single-Leg Lying Leg Curl", "3 x 8/leg", "60 s", "One leg at a time, light, 3-sec lower."),
              M("Slider Hamstring Curl", "3 x 8", "60 s", "Heels on sliders or towels, hips up, slide out slowly, pull back in."),
              M("Seated Leg Curl (3-sec lower)", "3 x 10", "60 s", "Lighter weight, 3 seconds back up.")),
            W(M("Dumbbell Step-Up", "2 x 10/leg", "60 s", "Knee-height box, whole foot on box, drive through the heel."),
              M("Bulgarian Split Squat (bodyweight)", "2 x 8/leg", "60 s", "Rear foot on a bench, drop straight down, hold a rail if needed."),
              M("Single-Leg RDL (bodyweight, hold rail)", "2 x 8/side", "45 s", "Hinge on one leg, back leg long, hips square."),
              M("Reverse Lunge from Low Step", "2 x 8/leg", "60 s", "Stand on a 4-inch step, step back and down, push through the front heel."),
              M("Skater Squat to Bench (hold rail)", "2 x 6/leg", "60 s", "One leg, lower the back knee toward a pad, stand tall."),
              M("Kickstand RDL (light DB)", "2 x 10/side", "45 s", "Back toes down for balance, hinge on the front leg, flat back."), o=1),
            W(M("Cable Pull-Through", "2 x 12", "60 s", "Face away from a low cable, hinge hips back, stand tall squeezing glutes."),
              M("45-Degree Back Extension", "2 x 12", "60 s", "Hips on the pad, hinge down with flat back, rise to a straight line."),
              M("Cable Glute Kickback", "2 x 12/side", "45 s", "Ankle strap, kick leg back without arching your back."),
              M("Kettlebell Swing (light, hip hinge)", "2 x 12", "60 s", "Hinge, snap hips forward, bell floats to chest height, arms relaxed." + POWER),
              M("Reverse Hyper on Bench", "2 x 12", "45 s", "Lie face-down on a bench, hips at the edge, lift straight legs to level."),
              M("Banded Good Morning", "2 x 12", "45 s", "Band under feet and behind neck, hips back, flat back, stand tall."), o=2),
            W(M("Seated Calf Raise", "3 x 15", "45 s", "Pad on knees, full range, pause at the top."),
              M("Standing Calf Raise", "3 x 15", "45 s", "Rise onto the balls of your feet, pause, lower slowly."),
              M("Leg-Press Calf Raise", "3 x 15", "45 s", "Balls of feet on the platform edge, slow."),
              M("Tibialis Raise (back to wall)", "2 x 15", "45 s", "Heels forward, lean on the wall, lift toes up high, slow down."),
              M("Calf Raise on Step (slow)", "3 x 12", "45 s", "Heels hang off a step, 3-sec lower, pause at the top."), o=3),
          ]),
          ("3) Abs - rotation + carry (~7 min)", [G(
            [M("Cable Woodchop (high to low)", "2 x 10/side", "45 s", "Side-on to a high cable, pull diagonally down across the body, pivot back foot."),
             M("Plank Shoulder Taps (hands on bench)", "2 x 10/side", "45 s", "Hands on a bench, tap opposite shoulder, hips still.")],
            [M("Cable Woodchop (low to high)", "2 x 10/side", "45 s", "Low cable, pull up and across, exhale."),
             M("Suitcase Carry", "2 x 30 s/side", "45 s", "One DB, walk tall without leaning.")],
            [M("Half-Kneeling Pallof Press", "2 x 10/side", "45 s", "Kneel side-on, press out, resist the twist."),
             M("Side Plank Hip Dips", "2 x 8/side", "45 s", "From side plank, lower hip a few inches and lift.")],
            [M("Landmine Rotation (light)", "2 x 8/side", "45 s", "Arms long, swing the bar end side to side, pivot the feet, slow."),
             M("Waiter's Carry (light)", "2 x 30 s/side", "45 s", "Light DB held overhead, arm locked, walk tall.")],
            [M("Seated Medicine-Ball Twist (feet down)", "2 x 10/side", "45 s", "Feet on the floor, lean back a little, turn the ball side to side, exhale."),
             M("Farmer's Carry (heavy-ish)", "2 x 40 s", "45 s", "Heavy DB in each hand, short quick steps, tall posture.")], o=1)]),
          ("4) Agility finisher (~8 min)", [G(
            [M("Low-Impact Speed Skaters", "3 x 20 s", "30 s", "Step wide side to side, land soft. Step, don't jump."),
             M("Lateral Shuffle", "3 x 20 s", "30 s", "Low athletic stance, quick side steps, don't cross feet.")],
            [M("Side-to-Side Line Hops (low)", "3 x 20 s", "30 s", "Tiny quick hops over a floor line, or step over if knees complain."),
             M("Agility Ladder Lateral Steps", "3 x 1 min", "30 s", "Sideways, both feet in each box.")],
            [M("Cone Weave (walk-jog)", "3 rounds", "30 s", "5 cones in a line, weave through forward, then backward slowly."),
             M("Backpedal + Sprint-Walk", "3 x 20 yd", "30 s", "Backpedal 10 yd, turn and brisk walk/jog back.")],
            [M("Quick Feet in Place", "3 x 15 s", "30 s", "Fast tiny steps on the balls of your feet, arms pumping."),
             M("Single-Leg Balance Reach", "2 x 5/side", "30 s", "Stand on one leg, reach the other foot forward, side, back.")],
            [M("Agility Ladder Hopscotch (step version)", "3 x 1 min", "30 s", "Two feet in, one foot out each side, step not jump."),
             M("Shuttle Walk-Jog (10 yd)", "3 rounds", "45 s", "Touch a line 10 yd away and back, turn low.")], o=2)]),
          ("5) Cool-down", [W(*COOLS, o=4)]),
        ])
    raise KeyError(day)


YOGA_POOL = {
    "Tuesday": [("Hips + hamstrings (Boho Beautiful)", "w2TfswY2_rg"), ("Hips + hamstrings, slow flow (Kassandra)", "lQ7xA9dzwcA"),
        ("Low back + hamstrings (Adriene)", "2xF_teT2_V0"), ("Release hip tension (Charlie Follows)", "34ppQHbaHI8"), ("Sore legs, hips, lower back (Boho Beautiful)", "RFk9SDvhpHM"),
        ("Hips + lower back, beginner (Kassandra)", "ybgqdffxrQE"), ("Hips + spine (Charlie Follows)", "gk5DqDFbOBQ"), ("Yin, tight hips (Boho Beautiful)", "DYQHo7OboEM"),
        ("Gentle flexibility (Kassandra)", "S6PQeVpmSfY")],
    "Thursday": [("Yin, upper back (Kassandra)", "94hMk05dTws"), ("Neck, shoulders, upper back (Jessica Richburg)", "gnVIx5z9-Fk"),
        ("Tension relief (Adriene)", "aKsu112bzHE"), ("Text neck (Adriene)", "JUP_YdYyfQw"), ("Chest, shoulders, back stretches (Kassandra)", "Jhh2WX-Ki7I"),
        ("Neck + upper spine posture (Adriene)", "n1E8aTKJmVg"), ("Yin, neck + shoulders (Kassandra)", "uQQiFsm_qZI"), ("Better posture (Adriene)", "eQeNhnAHXP4")],
    "Saturday": [("Full-body morning flow (Charlie Follows)", "o347AwF9IDs"), ("Gentle flow for everyone (Jessica Richburg)", "YGkFlq-g_4Y"),
        ("Morning full-body stretch (Jessica Richburg)", "C9etpDm7f3c"), ("Morning yoga (Kassandra)", "hHhxKkskHDg"), ("Gentle full body, beginner (Charlie Follows)", "QcsvuCQd53k"),
        ("Calm gentle morning, beginner (Kassandra)", "8aamtgabSP0"), ("Beginner full-body stretch (Boho Beautiful)", "Ex6Nv5gIa9Y"), ("Gentle beginner flow (Jessica Richburg)", "zA5oxYvIx0c")],
    "Sunday": [("Yoga for high blood pressure (BodyWisdom)", "F4u2AO60gzw"), ("Gentle seated yoga (Kassandra)", "O_26cYivi-M"), ("Gentle seated yoga (Jessica Richburg)", "nQwKKCqkJxg"),
        ("Restorative (Yoga with Bird)", "ptQZ77P8OTg"), ("Gentle + slow flow (Jessica Richburg)", "A9F2jdMvk0s"), ("Restorative, stress relief (Jessica Richburg)", "40bPxbFUCj4"),
        ("Slow and gentle (Adriene)", "kFhG-ZzLNN4"), ("Restorative, relaxation (Yoga with Bird)", "tV2FuUq2tBQ")],
}
YOGA = {d: (v[0][0], "https://youtu.be/" + v[0][1]) for d, v in YOGA_POOL.items()}
YOGA_RULES = ("Home, 5:05-5:35 AM. Finish with 3 min slow breathing (in 4 s, out 6 s). No headstand / shoulder stand / "
              "handstand, never hold the breath, come up from forward folds slowly. Spare core class: https://youtu.be/oMOgnSMcfM0")

SCHEDULE = [
    ("5:00 AM", "Wake"),
    ("5:05-5:35 AM", "Yoga at home (Tue, Thu, Sat, Sun). Fri 5:10 AM = weigh-in."),
    ("5:40 AM", "Ragi ganji + saunf water (black coffee OK)"),
    ("6:30 AM", "Leave for office"),
    ("3:00-3:30 PM", "Home -> snack within 10 min. Gym clothes on BEFORE you sit down."),
    ("4:15 PM", "Leave for gym"),
    ("4:30-5:45 PM", "Gym (Mon-Fri)"),
    ("5:45 PM", "Whey in water (weekends 5:15 PM)"),
    ("6:10 PM", "HEAVY early dinner - kitchen closed after"),
    ("6:45 PM", "Walk, 10 min minimum, every day (dark Nov-Feb: lit route + LED clip, or indoors)"),
    ("9:00 PM", "Screens off, wind down"),
    ("9:30 PM", "Sleep"),
]

if __name__ == "__main__":
    for d in DAYS:
        t = meal_totals(d)
        print(d, round(t["cal"]), round(t["pro"]), "snack", round(t["snack"][0]), round(t["snack"][1]), "dinner", round(t["dinner"][0]), round(t["dinner"][1]))
        assert t["cal"] <= 2050 and t["pro"] >= 150, d
    for wk in (1, 2, 3, 4):
        for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"):
            title, secs = day_plan(d, wk)
            n = sum(len(m) for _, m in secs)
            print("W", wk, d, n, "moves")
