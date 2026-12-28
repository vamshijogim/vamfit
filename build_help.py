"""Writes docs/help.json, the library behind "What should I do?" (VamFit and Mana Illu Health). General information only:
no personal health detail belongs here, this file is public. Every tip names its source and how strong the proof is:
S tested in studies, W small or mixed studies, G advice from doctor groups or NIH, C common sense with no study named, A traditional Ayurveda, not well tested."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
SRC = {
 'aadhair': ['American Academy of Dermatology', 'https://www.aad.org/public/diseases/hair-loss/treatment/tips'],
 'te': ['PubMed: stress and hair shedding, 2021', 'https://doi.org/10.1016/j.jdermsci.2021.01.007'],
 'keto': ['PubMed: ketoconazole review, 2020', 'https://doi.org/10.1111/dth.13202'],
 'cons': ['PubMed: dermatologist panel, 2025', 'https://doi.org/10.1177/12034754251368849'],
 'rose': ['PubMed: rosemary trial, 100 men, 2015', 'https://pubmed.ncbi.nlm.nih.gov/25842469/'],
 'pump': ['PubMed: pumpkin seed oil trial, 76 men, 2014', 'https://doi.org/10.1155/2014/549721'],
 'vika': ['Ministry of Ayush booklet on Vikaspedia', 'https://vikaspedia.in/health/ayush/iec-material-for-frontline-workers/management-of-common-ailments-using-home-remedies'],
 'tto': ['PubMed: tea tree shampoo trial, 126 people, 2002', 'https://doi.org/10.1067/mjd.2002.122734'],
 'acne': ['American Academy of Dermatology', 'https://www.aad.org/public/diseases/acne/diy/adult-acne-treatment'],
 'dry': ['American Academy of Dermatology', 'https://www.aad.org/public/everyday-care/skin-care-basics/dry'],
 'heel': ['American Academy of Dermatology', 'https://www.aad.org/public/everyday-care/skin-care-basics/dry/dry-heels'],
 'coco': ['PubMed: coconut oil trial, 34 people, 2004', 'https://doi.org/10.2310/6620.2004.04006'],
 'yoga': ['PubMed: Cochrane review of yoga for back pain, 2022', 'https://doi.org/10.1002/14651858.CD010671.pub3'],
 'back': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/article/007425.htm'],
 'neck': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/article/003025.htm'],
 'curc': ['PubMed: supplements for knee pain, 69 trials, 2018', 'https://doi.org/10.1136/bjsports-2016-097333'],
 'turm': ['NIH NCCIH: turmeric', 'https://www.nccih.nih.gov/health/turmeric'],
 'plan': ['PubMed: heel pain trial, 48 people, 2015', 'https://doi.org/10.1111/sms.12313'],
 'head': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/patientinstructions/000421.htm'],
 'ging': ['PubMed: ginger for migraine, 3 trials, 2021', 'https://doi.org/10.1016/j.ajem.2020.11.030'],
 'refl': ['PubMed: night reflux review, 31 studies, 2022', 'https://doi.org/10.1111/nmo.14385'],
 'gerd': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/patientinstructions/000197.htm'],
 'psy': ['PubMed: fiber for constipation, 16 trials, 2022', 'https://doi.org/10.1093/ajcn/nqac184'],
 'cons2': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/patientinstructions/000120.htm'],
 'gas': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/article/003123.htm'],
 'fenn': ['PubMed: fennel review, 2014', 'https://doi.org/10.1155/2014/842674'],
 'fat': ['MedlinePlus (NIH)', 'https://medlineplus.gov/ency/article/003088.htm'],
 'iron': ['NIH Office of Dietary Supplements: iron', 'https://ods.od.nih.gov/factsheets/Iron-Consumer/'],
 'b12': ['NIH Office of Dietary Supplements: vitamin B12', 'https://ods.od.nih.gov/factsheets/VitaminB12-HealthProfessional/'],
 'slp': ['NIH NHLBI: insomnia', 'https://www.nhlbi.nih.gov/health/insomnia/treatment'],
 'ashw': ['PubMed: ashwagandha and sleep, 5 trials, 2021', 'https://doi.org/10.1371/journal.pone.0257843'],
 'ashl': ['PubMed: liver injury from ashwagandha, 2023', 'https://doi.org/10.1097/HC9.0000000000000270'],
 'hon': ['PubMed: honey for coughs and colds, 14 studies, 2021', 'https://doi.org/10.1136/bmjebm-2020-111336'],
 'sal': ['PubMed: Cochrane review of salt water rinse, 2018', 'https://doi.org/10.1002/14651858.CD012597.pub2'],
 'dash': ['NIH NHLBI: DASH eating plan', 'https://www.nhlbi.nih.gov/health/dash/health-benefits'],
 'garl': ['PubMed: garlic and blood pressure, 20 trials, 2016', 'https://doi.org/10.3945/jn.114.202192'],
 'garn': ['NIH NCCIH: garlic', 'https://www.nccih.nih.gov/health/garlic'],
 'psyl': ['PubMed: psyllium and LDL, 28 trials, 2018', 'https://doi.org/10.1093/ajcn/nqy115'],
 'amla': ['PubMed: amla, 5 trials, 2023', 'https://doi.org/10.1016/j.dsx.2023.102729'],
 'fenu': ['PubMed: fenugreek and sugar, 10 trials, 2023', 'https://doi.org/10.3390/ijms241813999'],
 'walk': ['PubMed: walking after meals, 8 trials, 2023', 'https://doi.org/10.1007/s40279-022-01808-7'],
 'cramp': ['PubMed: bedtime stretching trial, 80 people, 2012', 'https://doi.org/10.1016/S1836-9553(12)70068-1'],
 'ulc': ['PubMed: honey for mouth ulcers trial, 94 people, 2014', 'https://doi.org/10.3290/j.qi.a32241'],
 'aaomy': ['American Academy of Ophthalmology: exercises and myopia', 'https://www.aao.org/eye-health/ask-ophthalmologist-q/will-eye-exercises-cure-myopia'],
 'exmy': ['Review of eye exercise trials, Eye, 2023', 'https://doi.org/10.1038/s41433-023-02739-x'],
 'sugr': ['PubMed: diabetes and glasses changes, review, 2018', 'https://doi.org/10.1080/08820538.2018.1519582'],
 'r202': ['PubMed: testing the 20-20-20 rule, 29 people, 2022', 'https://doi.org/10.1016/j.clae.2022.101744'],
 'warm': ['PubMed: eyelid warming, 4 trials, 2026', 'https://doi.org/10.1007/s44402-026-00024-4'],
 'dream': ['PubMed: fish oil for dry eye trial, 2018', 'https://doi.org/10.1056/NEJMoa1709691'],
 'eye': ['American Academy of Ophthalmology', 'https://www.aao.org/eye-health/diseases/what-is-eye-strain'],
 'brea': ['MedlinePlus (NIH)', 'https://medlineplus.gov/badbreath.html'],
 'adab': ['American Dental Association', 'https://www.mouthhealthy.org/all-topics-a-z/bad-breath'],
 'ket2': ['PubMed: dandruff shampoo trial, 246 people, 1993', 'https://doi.org/10.1016/0190-9622(93)70282-X'],
 'kexe': ['PubMed: Cochrane review of exercise for knee arthritis, 2015', 'https://doi.org/10.1136/bjsports-2015-095424'],
 'bphome': ['MedlinePlus (NIH): high blood pressure', 'https://medlineplus.gov/highbloodpressure.html'],
 'rebound': ['MedlinePlus encyclopedia: headache', 'https://medlineplus.gov/ency/article/003024.htm'],
 'mhead': ['PubMed: morning headache, 18,980 people, 2004', 'https://doi.org/10.1001/archinte.164.1.97'],
 'apnea': ['MedlinePlus (NIH): sleep apnea', 'https://medlineplus.gov/sleepapnea.html'],
 'angm': ['PubMed: what calms anger, 154 studies, 2024', 'https://doi.org/10.1016/j.cpr.2024.102414'],
 'angv': ['PubMed: anger and blood vessels, 280 adults, 2024', 'https://doi.org/10.1161/JAHA.123.032698'],
 'angn': ['MedlinePlus (NIH): learn to manage your anger', 'https://medlineplus.gov/ency/patientinstructions/000858.htm'],
 'brth': ['PubMed: breathing for stress, 12 trials, 2023', 'https://doi.org/10.1038/s41598-022-27247-y'],
 'asan': ['PubMed: ashwagandha for stress, 12 trials, 2022', 'https://doi.org/10.1002/ptr.7598'],
 'trip': ['PubMed: triphala review, 2021', 'https://doi.org/10.1016/j.jep.2021.113829'],
 'cold': ['NIH NCCIH: colds and flu', 'https://www.nccih.nih.gov/health/colds-flu-and-complementary-health-approaches'],
 'lead': ['PubMed: metals in Ayurvedic medicines, JAMA 2008', 'https://doi.org/10.1001/jama.300.8.915'],
 'ayu': ['NIH NCCIH: Ayurvedic medicine', 'https://www.nccih.nih.gov/health/ayurvedic-medicine-in-depth'],
}
# name, rating, number of ratings (0 = the site did not show it), rating site, insurance (1 = a listing says yes), what it treats or a warning, address, ZIP, phone
D = lambda n, r, c, s, a, w, ad, z, ph='': dict(n=n, r=r, c=c, s=s, a=a, w=w, ad=ad, z=z, ph=ph)
DOCS = {
 'skin': {'t': 'Skin and hair doctor (dermatologist)', 'L': [
  D('Natalie Wright, MD', 5.0, 0, 'Healthline', 1, 'Board certified. Hair loss is on the list of what this doctor treats most.', '6100 Windhaven Pkwy, Plano, TX', '75093', '214-615-1735'),
  D('Ryan Pham, DO', 4.76, 62, 'Zocdoc', 1, 'Wellworx Dermatology. At the same office Lynn Nguyen, a physician assistant, has 4.91 from 380.', '5899 Preston Rd, Suite 803, Frisco, TX', '75034', '972-645-1677'),
  D('Brent Spencer, MD', 4.7, 173, 'Healthgrades', 1, 'Board certified skin doctor and skin surgeon.', '3535 Victory Group Way, Frisco, TX', '75034', '972-712-5100')]},
 'bone': {'t': 'Bone and joint doctor (orthopedic)', 'L': [
  D('Jason Alder, MD', 5.0, 45, 'US News', 1, 'Orthopedic surgeon. Ask if the office treats your joint.', '4031 W Plano Pkwy, Suite 100, Plano, TX', '75093', '972-985-1072'),
  D('Daniel Maurer, DO', 4.9, 108, 'Healthgrades', 1, 'Orthopedic surgeon.', '14660 State Highway 121, Suite 100, Frisco, TX', '75035', '214-705-6611'),
  D('Brian Fuller, MD', 4.9, 101, 'Healthgrades', 0, 'Orthopedic surgeon.', '4780 N Josey Ln, Carrollton, TX', '75010', '972-492-1334')]},
 'gut': {'t': 'Stomach doctor (gastroenterologist)', 'L': [
  D('Aris Tsiakos, MD', 4.9, 107, 'Healthgrades', 0, '', '3032 Communications Pkwy, Plano, TX', '75093', '972-943-8440'),
  D('Sangeethapriya Duraiswamy, MD', 4.8, 0, 'Healthgrades', 1, '', '3880 Parkwood Blvd, Suite 602, Frisco, TX', '75034', '469-980-2708'),
  D('Andrew Bolin, MD', 4.8, 0, 'Healthgrades', 0, 'Same office as Aris Tsiakos.', '3032 Communications Pkwy, Plano, TX', '75093', '972-943-8440')]},
 'main': {'t': 'Family doctor (primary care)', 'L': [
  D('Daniel Um, MD', 5.0, 15, 'Zocdoc', 1, 'Few ratings so far.', '9255 Dallas Pkwy, Suite 110, Frisco, TX', '75033', '972-468-9999'),
  D('Jamison Albracht, DO', 4.93, 30, 'Zocdoc', 1, '', '9990 Dallas Pkwy, Suite 200, Frisco, TX', '75033', '214-387-8288'),
  D('Texas Primary Care Specialists', 4.81, 0, 'Zocdoc', 1, 'A practice with several doctors.', '9191 Kyser Way, Frisco, TX', '75033')]},
 'alrg': {'t': 'Allergy doctor', 'L': [
  D('Gregg Santilli, MD', 4.95, 39, 'Zocdoc', 1, 'Southwest Allergy and Asthma Center.', '12950 Dallas Pkwy, Suite 700, Frisco, TX', '75033', '972-473-7544'),
  D('Gerald Moore, MD', 4.8, 16, 'Healthgrades', 0, 'Few ratings so far.', '3140 Legacy Dr, Frisco, TX', '75034'),
  D('John Meiser, MD', 4.7, 164, 'Healthgrades', 0, '', '6946 Lebanon Rd, Frisco, TX', '75034', '972-377-9987')]},
 'hart': {'t': 'Heart doctor (cardiologist)', 'L': [
  D('Abraham Jacob, MD', 5.0, 5, 'Zocdoc', 1, 'Only 5 ratings so far.', '2840 Legacy Dr, Suite 400, Frisco, TX', '75034', '972-588-4393'),
  D('Dorothy Pei, MD', 4.59, 49, 'Zocdoc', 1, 'Texas Partners Healthcare Group. Listed for video visits.', 'Frisco, TX (ask for the office address)', '')],
  'n': 'No third heart doctor nearby with a readable rating was found.'},
 'horm': {'t': 'Hormone and sugar doctor (endocrinologist)', 'L': [
  D('Brian Welch, MD', 4.8, 247, 'Healthgrades', 1, '', '3800 Gaylord Pkwy, Suite 910, Frisco, TX', '75034', '469-800-4080')],
  'n': 'Only one is listed. The others found nearby were rated under 4, so they are left out.'},
 'foot': {'t': 'Foot doctor (podiatrist)', 'L': [
  D('Gary Heredia, DPM', 4.94, 766, 'Zocdoc', 1, 'Frisco Foot and Ankle Specialists.', '3550 Parkwood Blvd, Suite 702, Frisco, TX', '75034', '972-559-0051'),
  D('Christopher Witt, DPM', 4.9, 163, 'Healthgrades', 0, 'Also listed at 5531 Virginia Pkwy, McKinney.', '301 N Preston Rd, Suite A, Prosper, TX', '75078', '972-542-2155'),
  D('Melissa Sgro, DPM', 4.8, 115, 'Healthgrades', 0, '', '301 N Preston Rd, Suite A, Prosper, TX', '75078')]},
 'nerv': {'t': 'Headache and nerve doctor (neurologist)', 'L': [
  D('Anu Baweja, MD', 5.0, 31, 'Zocdoc', 1, 'One review says the wait for a visit was four months.', '4433 Punjab Way, Frisco, TX', '75033'),
  D('Ahmad Ata, MD', 4.64, 22, 'Zocdoc', 0, 'Often sees headache, migraine and sleep problems.', '5550 Warren Pkwy, Frisco, TX', '75034')],
  'n': 'No third nerve doctor nearby with a readable rating was found.'},
 'slep': {'t': 'Sleep doctor', 'L': [
  D('Nicholas Scalzitti, MD', 5.0, 53, 'Healthgrades', 0, 'Ear, nose and throat surgeon who treats sleep apnea. Listed in Plano; the national registry shows this Dallas office.', '11970 N Central Expy, Suite 400, Dallas, TX', '75243', '214-382-5100'),
  D('Michael William, MD', 5.0, 0, 'Buoy Health', 1, 'Sleep medicine.', '2840 Legacy Dr, Suite 400, Frisco, TX', '75034', '469-200-6100'),
  D('Rajiv Joseph, MD', 4.0, 48, 'Healthgrades', 0, '', 'Plano, TX (ask for the office address)', '')]},
 'eyes': {'t': 'Eye doctor (optometrist)', 'v': 'VSP', 'L': [
  D('Albert Pang, OD', 5.0, 225, 'Healthgrades', 0, 'Treats dry eye.', 'Plano, TX (ask for the office address)', ''),
  D('Loan Thi Lao, OD', 4.9, 16, 'Healthgrades', 0, 'Few ratings so far.', 'Frisco, TX (ask for the office address)', ''),
  D('Jamie Yee, OD', 4.82, 1074, 'Zocdoc', 1, 'Avant-Garde Optometry. Trained in dry eye.', '9255 Dallas Pkwy, Frisco, TX', '75033')]},
 'mind': {'t': 'Stress and mood doctor', 'L': [
  D('Psychiatric Associates of North Texas (Rubina Shakil, MD)', 4.64, 75, 'Zocdoc', 1, '', '8072 Preston Rd, Suite 204, Frisco, TX', '75034', '214-618-2225')],
  'n': 'Only one with a rating and Aetna was found nearby. In a crisis call or text 988, any time.'},
 'dent': {'t': 'Dentist', 'v': 'your dental PPO', 'L': [
  D('Destinie Carroll, DDS', 5.0, 17, 'Zocdoc', 0, 'Few ratings so far.', 'Frisco, TX (ask for the office address)', ''),
  D('Amy Nguyen, DDS', 4.98, 65, 'Zocdoc', 0, '', 'Frisco, TX (ask for the office address)', ''),
  D('Nelson Wu, DDS', 4.93, 352, 'Zocdoc', 0, 'The most ratings by far.', '8300 Gaylord Pkwy, Suite 15, Frisco, TX', '75034', '972-335-7666')]},
}
ZIP = {'75034': [33.148, -96.84], '75035': [33.155, -96.77], '75033': [33.185, -96.845], '75093': [33.036, -96.805], '75010': [33.03, -96.89], '75078': [33.24, -96.80], '75243': [32.91, -96.74]}
W = 'walmart'
B = lambda n, w, s='Walmart', p=None, d='', u='', q='': dict(n=n, w=w, s=s, p=p, d=d, u=u, q=q or n)
NIZ = B('Nizoral 1% ketoconazole shampoo, 7 oz', 'Calms dandruff and scalp yeast; may help thinning a little', 'Walmart', 15.88, '2026-12-23', 'https://www.walmart.com/ip/131537114', 'ketoconazole shampoo')
CER = B('CeraVe Moisturizing Cream, 16 oz', 'Fragrance free cream, thicker than a lotion', 'Walmart', 15.97, '2026-12-23', 'https://www.walmart.com/ip/681955595', 'moisturizing cream')
PSY = B('Psyllium husk (isabgol), plain and sugar free', 'The fiber with the best proof', 'Walmart', q='psyllium husk')
IRONF = [['Spinach, methi and drumstick leaves', 'iron', r'palak|spinach|methi|drumstick|moringa|soppu|greens|keerai'], ['Dal, sprouts, rajma and chana', 'iron and protein', r'dal|sprout|rajma|chana|moong|alasande|lentil|pesarattu|adai|sambar|usli'], ['Curd, milk and paneer', 'protein', r'paneer|curd|yogurt|raita'], ['Eggs', 'protein', r'\begg'], ['Lemon, amla, guava', 'vitamin C, which helps you take in the iron', r'lemon|amla|tomato']]
P = []
def prob(id, t, ic, kw, spec, red, tips, eat, avoid, buy, add, dish='', warn=(), top=''):
    P.append(dict(id=id, t=t, ic=ic, kw=kw, spec=spec, red=red, tips=[dict(t=a, k=k, s=s) for a, k, s in tips], eat=eat, avoid=avoid, buy=buy, add=add, dish=dish.split(), warn=list(warn), top=top))
A = lambda b=None, l=None, d=None: {k: v for k, v in dict(b=b, l=l, d=d).items() if v}   # each: [what to add, how it helps, kcal]
prob('hair', 'Hair fall or thinning', '💇', 'hair fall falling loss losing thinning thin bald balding baldness receding hairline temples forehead shedding scalp alopecia', 'skin',
 ['Round bald patches, or hair coming out in clumps', 'Scalp is red, painful, scaly or has sores', 'It started suddenly, or with tiredness or weight change: ask for blood tests (iron, thyroid, vitamin D)'],
 [['Get it checked early. Treatment works best when little hair is lost, and the cause decides the treatment.', 'G', 'aadhair'],
  ['Minoxidil on the scalp every day is the store treatment with the best proof for hereditary thinning at the front and sides. Give it 6 months. It stops working when you stop.', 'S', 'cons'],
  ['Ketoconazole shampoo 2 times a week, left on 3 to 5 minutes. Studies are small but point the right way.', 'W', 'keto'],
  ['Think back 2 to 4 months: a big weight drop, a strict diet, illness or stress can make hair shed. That kind usually grows back.', 'S', 'te'],
  ['Eat enough protein and iron. Too little of either can cause hair loss. Do not take extra vitamins without a blood test: too much of some makes hair fall worse.', 'G', 'aadhair'],
  ['Pat hair dry, no tight styles, no hot dryer on the scalp.', 'G', 'aadhair'],
  ['Rosemary oil, a few drops in a spoon of plain oil, massaged in. One trial matched weak 2% minoxidil after 6 months, but a 2025 panel of skin doctors does not recommend it. Low risk, unsure result.', 'W', 'rose'],
  ['Pumpkin seed oil capsules, 400 mg a day: 40% more hair in 6 months against 10% with a dummy pill. One trial of 76 men, and the capsule held other plants too.', 'W', 'pump'],
  ['Amla, 1 or 2 fresh fruits in the morning. Good food with vitamin C, but the same 2025 panel does not recommend amla syrup as a hair treatment.', 'A', ''],
  ['Methi seed paste on the hair for 20 minutes as a conditioner.', 'A', '']],
 IRONF, [['Crash diets and very long fasts', 'a known trigger for shedding'], ['Skipping protein at a meal', 'hair is made of protein'], ['Tea or coffee right with iron foods', 'they block some of the iron: wait an hour'], ['High dose vitamin A, E or selenium pills', 'too much can cause hair loss']],
 [NIZ, B('Kirkland 5% minoxidil liquid, 6 month supply', 'The treatment with the best proof', 'Costco', 16.99, '2026-12-23', '', 'minoxidil')],
 A(['1 tsp roasted sesame seeds on top', 'iron and zinc for hair', 18], ['½ cup cooked spinach or methi, with lemon squeezed on', 'iron, and the lemon helps you take it in', 22], ['1 tbsp pumpkin seeds on the salad', 'iron and zinc; a trial of its oil (as a capsule) showed more hair', 50]),
 'rUb3nwNSpZg gUnBNMLYiXU FffkSfNorh0 gTxaLsI6Nzs VdZUw7dTMMw',
 ['Minoxidil: ask your doctor first if you have heart trouble or take blood pressure medicine. Keep it away from children and pets.', 'Long fasts and fast weight loss can start shedding. If you are fasting often, tell the doctor and ask before going longer.'],
 'Thinning at the front and sides is most often hereditary, and shedding after stress or weight loss is the other common one. Only an exam can tell which.')
prob('dand', 'Dandruff or itchy scalp', '❄️', 'dandruff itchy itching scalp flakes flaky', 'skin', ['No better after 4 weeks of the shampoo', 'Thick, red or bleeding patches'],
 [['Ketoconazole shampoo twice a week, left on 3 to 5 minutes. The trial used 2% (prescription); 1% is the store strength.', 'S', 'ket2'], ['Tea tree shampoo (5%): 41% better in 4 weeks, against 11% with a plain shampoo.', 'S', 'tto']],
 [['Curd and idli, dosa', 'fermented food, easy on the gut', r'idli|dosa|curd'], ['Nuts and flax seed', 'healthy fats for skin', r'peanut|flax|almond']], [['Leaving oil on a flaky scalp overnight', 'the yeast behind dandruff feeds on oil'], ['Too much sugar', 'not proven, but easy to cut']],
 [NIZ, B('Tea tree shampoo, 5%', 'Check that the label says 5%', q='tea tree shampoo')], A(['1 tbsp ground flax seed', 'healthy fats for skin', 37]), 't1lZ1BQoiZg pCqtCdiLKzA')
prob('acne', 'Acne or pimples', '🔴', 'acne pimple pimples breakout blackheads oily face', 'skin', ['Deep, painful lumps or scars', 'No change after 3 months'],
 [['Adapalene gel 0.1% at night (no prescription). A pea size for the whole face. Allow 2 to 3 months.', 'G', 'acne'], ['Benzoyl peroxide, start with 2.5%. Every other day if it stings.', 'G', 'acne'], ['Gentle wash twice a day and after sweating. No scrubbing, no picking.', 'G', 'acne'], ['Sunscreen SPF 30 or more: these treatments make skin burn faster.', 'G', 'acne']],
 [['Dal, vegetables, jowar and ragi', 'keep sugar steady', r'dal|jowar|ragi|sprout|veg']], [['Sugary drinks and sweets', 'high sugar food is linked with acne'], ['Whey protein, if breakouts began with it', 'some people react: test 4 weeks without it']],
 [B('Adapalene gel 0.1% (Differin)', 'Sold without a prescription', q='adapalene gel'), B('Benzoyl peroxide wash, 2.5% to 5%', 'Start low', q='benzoyl peroxide wash')], A(None, ['1 cup cut cucumber and carrot', 'fills you up without sugar', 35]), '8MZC1zbK9hs', ['Do not use adapalene in pregnancy.'])
prob('dry', 'Dry or itchy skin', '🧴', 'dry skin itchy itching rough scaly eczema flaky winter', 'skin', ['Cracks that bleed or look infected', 'Itch that keeps you awake, or a spreading rash'],
 [['Cream or ointment (not lotion) within 5 minutes of a bath, on damp skin.', 'G', 'dry'], ['Warm, not hot, showers of 5 to 10 minutes. Fragrance free products only.', 'G', 'dry'], ['Virgin coconut oil after a bath worked as well as mineral oil in a trial, and it is the traditional choice too.', 'S', 'coco']],
 [['Water, soup and rasam', 'keeps you hydrated', r'soup|rasam|buttermilk'], ['Nuts, sesame and flax', 'healthy fats', r'peanut|sesame|flax']], [['Very hot showers', 'strip the skin oils'], ['Scented soap', 'a common irritant']],
 [CER], A(['1 tbsp ground flax seed', 'healthy fats for skin', 37]), 'BR67V-U72s8')
prob('heel2', 'Cracked heels', '🦶', 'cracked heels heel cracks feet foot dry', 'foot', ['Bleeding, pus or strong pain', 'You have diabetes: see a doctor for any crack'],
 [['Cream with 10 to 25% urea right after a bath.', 'G', 'heel'], ['Petroleum jelly at bedtime, then cotton socks.', 'G', 'heel'], ['Closed shoes, not flip-flops, until they heal.', 'G', 'heel']],
 [['Water, dal and nuts', 'skin repair needs protein and water', r'dal|peanut|sprout']], [['Cutting the hard skin yourself', 'it can get infected']], [B('Urea foot cream, 20 to 25%', 'Softens the hard skin', q='urea foot cream')], A(), '')
prob('dark', 'Dark circles under the eyes', '👁️', 'dark circles under eye eyes bags puffy tired', 'skin', ['Swelling in only one eye, pain, or a change in sight'],
 [['Sleep 7 hours or more at the same time each night.', 'G', 'slp'], ['Ask for an iron test if you are also tired. Dark circles often run in families, and then creams do little.', 'C', '']],
 IRONF[:2], [['Late caffeine', 'cuts into sleep']], [B('Mineral sunscreen SPF 30 or more', 'Sun makes them darker', q='sunscreen')], A(None, ['½ cup cooked spinach or methi, with lemon', 'iron, if yours is low', 22]), 'rUb3nwNSpZg', (), 'Skin doctors have little strong proof for home cures here, so none is promised.')
prob('back', 'Back pain', '🔙', 'back pain lower lowback spine backache sciatica stiff', 'bone', ['Loss of bladder or bowel control, or numbness between the legs: emergency room now', 'Weakness in a leg, fever, weight loss, or pain after a fall', 'Severe, or no better after a few days'],
 [['Keep moving. Rest only the first day or two; long bed rest makes it worse.', 'G', 'back'], ['Ice for the first 2 to 3 days, then heat for 15 to 20 minutes.', 'G', 'back'], ['No heavy lifting or twisting while it hurts. Skip deadlifts and loaded squats.', 'G', 'back'], ['Gentle yoga once the sharp pain settles. 21 trials: a small gain, about the same as other back exercise. A few people get sorer, so go easy.', 'S', 'yoga'], ['Warm sesame oil massage. Pleasant, low risk, thin proof.', 'A', '']],
 [['Milk, curd, ragi and sesame', 'calcium for bones', r'ragi|curd|sesame|paneer']], [['Sitting more than 45 minutes', 'stand and walk 2 minutes']], [B('Heating pad', 'Heat after the first 2 to 3 days', q='heating pad')], A(['1 tsp sesame seeds on top', 'calcium', 18]), 'PIPOJGdzYiY', ['Ibuprofen type pain pills can raise blood pressure. Ask first if you take blood pressure medicine.'])
prob('knee', 'Knee pain', '🦵', 'knee knees joint joints pain arthritis swelling runner running hip', 'bone', ['You cannot put weight on it, or it locks or gives way', 'Hot, red and swollen, or with fever'],
 [['Cut running for 1 to 2 weeks. Walk, cycle or swim if it does not hurt.', 'C', ''], ['Strengthen thighs and hips: wall sits, bridges, slow step-ups. Exercise eases knee arthritis pain for months after the program ends.', 'S', 'kexe'], ['Turmeric (curcumin) and boswellia eased arthritis pain in short trials. The proof is weak and there is no long-term gain.', 'W', 'curc']],
 [['Turmeric with black pepper in dal', 'the safe food form of curcumin', r'dal|sambar|khichdi|curry'], ['Curd, paneer and sprouts', 'protein for the muscle that protects the knee', r'curd|paneer|sprout|egg']], [['Deep squats and downhill runs while it hurts', 'most load on the knee']], [B('Knee sleeve', 'Support while you heal', q='knee brace')], A(None, ['¼ tsp turmeric and a pinch of black pepper in the dal', 'the food form of curcumin', 5]), 'qFEAQkfi-cI', ['Strong turmeric pills have been linked to liver damage [turm]. Ask first if you take a blood thinner. Food amounts are fine.'])
prob('neck', 'Neck or shoulder pain', '🧣', 'neck shoulder shoulders stiff desk posture trapezius', 'bone', ['Fever, headache and a neck too stiff to touch chin to chest: call 911', 'Numb or weak arm or hand', 'Longer than a week'],
 [['Ice for 2 to 3 days, then heat. Never fall asleep on a heating pad.', 'G', 'neck'], ['Slow movements: up and down, side to side, ear to shoulder, several times a day.', 'G', 'neck'], ['Screen at eye level. Stretch neck and shoulders every 45 minutes.', 'G', 'head'], ['Light massage with warm sesame oil.', 'A', '']],
 [['Water through the day', 'nothing you eat fixes a stiff neck, but this helps headaches with it', r'soup|buttermilk']], [['High pillow, phone in bed', 'bends the neck for hours']], [B('Heating pad for neck', 'Heat after the first 2 to 3 days', q='heating pad')], A(), '')
prob('heel', 'Heel pain', '👟', 'heel foot plantar fasciitis arch sole morning step', 'foot', ['Cannot walk, or pain after a fall', 'Numb, swollen or hot foot'],
 [['Slow heel raises with a rolled towel under the toes, every second day. Better than stretching at 3 months in a trial.', 'S', 'plan'], ['Shoe inserts, and no bare feet on hard floors.', 'S', 'plan'], ['Stretch the arch before the first step in the morning.', 'S', 'plan']],
 [['Your normal plan', 'less body weight means less load on the heel', r'$^']], [['Running through the pain', 'it lasts longer']], [B('Heel or arch insoles', 'Used in the trial with the exercise', q='insoles')], A(), '')
prob('head', 'Headache or migraine', '🤕', 'headache head migraine ache', 'nerv', ['The worst headache of your life, or sudden like a thunderclap: call 911', 'With fever and stiff neck, confusion, weakness, vision loss, or after a blow to the head: emergency room', 'You need pain pills more than 3 days a week'],
 [['Water, food if you skipped a meal, and a quiet dark room with a cool cloth.', 'G', 'head'], ['Keep a diary: sleep, meals, caffeine, screen time, stress.', 'G', 'head'], ['Ginger at the start of a migraine: more people were pain free in 2 hours, in 3 small trials.', 'S', 'ging'], ['Massage the neck and temples; relax the shoulders.', 'G', 'head']],
 [['Ginger in tea or food', 'helped migraine in trials', r'ginger|rasam'], ['Regular meals', 'long gaps can set off a headache', r'$^']], [['Skipped meals or a long fast when headaches are active', 'a common trigger'], ['Pain pills more than 3 days a week', 'causes rebound headaches']], [B('Ground ginger or ginger tea', 'Used in the trials', 'Patel Brothers', q='ginger')], A(['Ginger tea, no sugar', 'helped migraine in 3 small trials', 3]), 'hWgEwKIBtEI', ['Check your blood pressure when you have a bad headache.', 'Large amounts of ginger can clash with blood thinners.'])
prob('acid', 'Acidity or heartburn', '🔥', 'acidity acid heartburn reflux gerd gas burning chest sour burp stomach', 'gut', ['Chest pain with sweating, breathlessness, or arm or jaw pain: call 911', 'Trouble swallowing, black stool, vomiting blood, weight loss', 'More than twice a week for 3 weeks'],
 [['Raise the head of the bed 4 to 6 inches with blocks or a wedge, not more pillows.', 'S', 'refl'], ['Finish dinner 3 to 4 hours before you lie down.', 'S', 'refl'], ['Sleep on your left side.', 'S', 'refl'], ['Smaller meals. Lose a little weight if you carry extra.', 'G', 'gerd'], ['Amla powder, 3 to 5 g on an empty stomach.', 'A', 'vika']],
 [['Idli, moong khichdi, oats and banana', 'soft and low in fat', r'idli|khichdi|oats|moong|pongal|upma']], [['Fried and very spicy food, coffee, mint', 'relax the valve above the stomach'], ['Lying down after food', 'acid flows up']], [B('Bed wedge pillow', 'Used in the studies', q='wedge pillow')], A(None, None, ['Half a portion less at dinner, eaten early', 'a smaller, earlier dinner means less night acid', 0]), 'qFEAQkfi-cI EtbGv4WtQkk', ['Mint tea makes reflux worse for many people.'])
prob('cons', 'Constipation', '🚽', 'constipation constipated motion stool hard bowel piles toilet', 'gut', ['Blood in the stool, strong belly pain or vomiting', 'No movement in 3 days, or a new change after age 45'],
 [['Psyllium (isabgol): build up to 10 g a day, with a full glass of water, for 4 weeks. The best proof of any fiber.', 'S', 'psy'], ['Water through the day and a walk every day.', 'G', 'cons2'], ['Sit on the toilet at the same time, 15 to 45 minutes after breakfast. Do not rush.', 'G', 'cons2'], ['Triphala, 3 to 5 g in warm water at bedtime. Old and widely used, few good trials.', 'A', 'trip']],
 [['Ragi, jowar, oats and dal with skin', 'fiber', r'ragi|jowar|oats|dal|sprout|chana|rajma|millet'], ['Papaya, guava, raisins', 'fiber and water', r'papaya|guava'], ['Greens and beans', 'fiber', r'palak|spinach|bean|greens|methi']], [['White rice and maida without vegetables', 'little fiber'], ['Adding a lot of fiber in one day', 'causes gas: go up slowly']], [PSY], A(['2 tsp psyllium in a full glass of water, before the meal', 'the fiber with the best proof', 20], ['1 cup extra cooked vegetables', 'fiber and water', 50]), 'GVnNZgPTsio dZt6BatT4mI Fy2Iiu19HE0', ['Take psyllium 2 hours apart from medicines. Never swallow it dry.'])
prob('bloat', 'Gas or bloating', '🎈', 'gas bloating bloated flatulence indigestion fullness stomach belly', 'gut', ['Weight loss, vomiting, blood, or belly pain that will not stop', 'New and lasting more than 3 weeks'],
 [['Eat slowly, no gum, no fizzy drinks, and walk 10 to 15 minutes after meals.', 'G', 'gas'], ['Test one food at a time for a week: milk, onion, beans, wheat.', 'G', 'gas'], ['Soak beans overnight and throw that water away.', 'C', ''], ['Saunf (fennel) after meals. Long tradition; the lab work is good, but proof in people is thin.', 'A', 'fenn'], ['Hing and jeera cooked into dal.', 'A', '']],
 [['Moong dal, curd rice, idli', 'lighter than chana or rajma', r'moong|idli|curd|khichdi']], [['Rajma, chana, cabbage and raw onion on bad days', 'make the most gas'], ['Sugar-free gum and sweets', 'the sweetener ferments']], [B('Saunf (fennel seed)', 'You already take saunf water', 'Patel Brothers', q='fennel seeds')], A(None, ['½ tsp saunf after the meal', 'traditional, low risk', 3], ['A 10 minute walk after dinner', 'moves gas along', 0]), 'qFEAQkfi-cI')
prob('tire', 'Tired or low energy', '🔋', 'tired tiredness fatigue energy weak weakness sleepy exhausted lethargic', 'main', ['With chest pain, breathlessness or fainting: call 911', 'Weight loss, fever or night sweats', 'Longer than 2 weeks: ask for blood count, iron, B12, vitamin D, thyroid and sugar tests'],
 [['Get the blood tests before buying any pill. Low iron, low B12, thyroid and poor sleep are the common causes.', 'G', 'fat'], ['Eating mostly vegetarian raises the chance of low B12. Plants have none: use milk, curd, eggs or fortified cereal.', 'G', 'b12'], ['Vegetarians need about 1.8 times more iron. Add lemon or amla to each iron food.', 'G', 'iron'], ['7 hours of sleep at a fixed time.', 'G', 'slp']],
 IRONF, [['Tea or coffee with meals', 'blocks some iron'], ['Sweets for energy', 'a quick lift, then a drop']], [B('Vitamin B12, 500 mcg', 'Only if a test shows it is low', q='vitamin b12')], A(None, ['½ cup sprouts with lemon', 'iron, protein and vitamin C', 40]), 'FffkSfNorh0 rUb3nwNSpZg gUnBNMLYiXU', ['Iron pills only after a blood test. Too much iron is harmful.'], 'Hard training plus eating less can also cause this.')
prob('sleep', 'Poor sleep', '😴', 'sleep insomnia sleepless awake snore snoring night waking apnea', 'slep', ['Loud snoring, gasping, or falling asleep while driving: ask for a sleep test', '3 nights a week for 3 months'],
 [['Same bedtime and wake time every day, weekends too.', 'G', 'slp'], ['No caffeine after noon. It can take 6 to 8 hours to wear off.', 'G', 'slp'], ['Sleep therapy (CBT-I) for 6 to 8 weeks is the first choice for long-term trouble, before any pill.', 'S', 'slp'], ['Ashwagandha: a small gain in 5 trials, best at 600 mg for 8 weeks. Read the warning first.', 'W', 'ashw']],
 [['Warm milk with a pinch of nutmeg', 'a calming habit; not a proven medicine', r'milk']], [['Heavy or late dinner', 'keeps the stomach working'], ['Screens in the last hour', 'keep the brain awake']], [B('Sleep mask or blackout curtain', 'A dark room helps', q='sleep mask')], A(None, None, ['Finish dinner 3 hours before bed', 'less waking at night', 0]), 'qFEAQkfi-cI', ['Ashwagandha has caused liver injury in some people [ashl]. Not with thyroid or liver problems, before surgery, in pregnancy, or with sedatives. Ask a doctor first.'])
prob('cold', 'Cold or cough', '🤧', 'cold cough sore throat runny nose fever flu phlegm chest congestion', 'main', ['Trouble breathing, chest pain, blue lips or confusion: call 911', 'Fever over 103 °F, or fever longer than 3 days', 'Cough longer than 3 weeks'],
 [['Honey, 1 to 2 teaspoons, plain or in warm water. Better than usual care for cough in 14 studies. Never for a baby under 1.', 'S', 'hon'], ['Salt water nose rinse with distilled or boiled and cooled water, never straight from the tap.', 'W', 'cold'], ['Rest and warm fluids. Antibiotics do not help a cold.', 'C', ''], ['Hold a small piece of mulethi (licorice) or a clove in the mouth for a dry cough.', 'A', 'vika'], ['Warm milk with turmeric at night.', 'A', 'vika']],
 [['Rasam, soup and khichdi', 'warm fluids', r'rasam|soup|khichdi|dal'], ['Ginger, tulsi and pepper', 'traditional, soothing', r'ginger|pepper']], [['Hard training with fever', 'risky for the heart']], [B('Honey', 'The remedy with the best proof', 'Costco', q='honey'), B('Saline nose rinse kit', 'Use distilled water', q='saline nasal rinse')], A(['Ginger and tulsi tea with 1 tsp honey', 'honey eases cough', 23], None, ['1 cup rasam or soup', 'warm fluid', 60]), 'hWgEwKIBtEI UckN-zcIzgU', ['Mulethi raises blood pressure. Skip it if yours is high or you take medicine for it.', 'Cold pills with a decongestant raise blood pressure too.'])
prob('alrg', 'Allergy or sneezing', '🌲', 'allergy allergies sneezing cedar pollen itchy eyes runny nose sinus hay ragweed', 'alrg', ['Swelling of lips or tongue, or trouble breathing: call 911', 'Wheezing, or no relief after 2 weeks of store medicine'],
 [['Salt water nose rinse once or twice a day: a large gain for up to 3 months in a Cochrane review, though the studies were small. Distilled or boiled water only.', 'W', 'sal'], ['Windows shut on high cedar days (December to February here). Shower and change after being outside.', 'C', ''], ['Turmeric milk or tulsi tea is soothing, not a treatment.', 'A', '']],
 [['Warm soup and rasam', 'thins the mucus', r'soup|rasam']], [['Outdoor runs on high cedar mornings', 'most pollen']], [B('Saline nose rinse kit', 'Used in the studies', q='saline nasal rinse'), B('Allergy pill, cetirizine or loratadine', 'Buy the plain one, without "D"', 'Costco', q='allergy medicine')], A(['Ginger or tulsi tea', 'soothing', 3]), 'hWgEwKIBtEI', ['Allergy pills with a "D" raise blood pressure.', 'Honey does not cure allergies.'])
prob('bp', 'High blood pressure', '🩺', 'blood pressure bp hypertension high', 'hart', ['180/120 or higher with chest pain, breathlessness, weakness or vision change: call 911', '180/120 with no symptoms: rest 5 minutes, test again, call your doctor the same day', 'Never stop or change your medicine without the doctor'],
 [['DASH style eating: vegetables, fruit, dal, low fat curd. It can show within 2 weeks.', 'S', 'dash'], ['Cut salt toward 1,500 mg sodium a day. Watch pickle, papad, sambar powder and restaurant food.', 'S', 'dash'], ['At least 2½ hours of brisk walking or cycling a week.', 'G', 'dash'], ['Garlic: about 5 points lower on top in 20 trials, about 9 in people with high pressure. The trials used supplements.', 'S', 'garl']],
 [['Banana, greens, dal, curd', 'potassium and calcium from food', r'banana|palak|spinach|dal|curd|sprout|greens'], ['Garlic in dal and chutney', 'small help', r'garlic|dal'], ['Beetroot', 'may widen blood vessels', r'beet']], [['Pickle, papad, instant food, salty snacks', 'hidden salt'], ['Mulethi, and "D" cold pills', 'raise pressure']], [B('Upper arm blood pressure monitor', 'Same time every day, seated', q='blood pressure monitor')], A(None, ['1 extra clove of garlic in the dal, no extra salt', 'a small drop in trials of garlic', 4], ['Salad with lemon in place of pickle or papad', 'less salt', 20]), 'gTxaLsI6Nzs UckN-zcIzgU s0HOE97eEzw', ['If your medicine name ends in "sartan" or "pril", do not use salt substitutes or potassium pills without asking.', 'Garlic pills raise bleeding risk and can clash with blood thinners and surgery [garn]. Garlic in food is fine.'])
prob('chol', 'High cholesterol', '🫀', 'cholesterol ldl triglycerides lipid heart', 'hart', ['Chest pain or pressure: call 911', 'LDL 190 or higher, or heart disease in the family before 55: see a doctor soon'],
 [['Psyllium (isabgol), about 10 g a day: LDL about 13 points lower in 28 trials.', 'S', 'psyl'], ['Oats, barley, beans and dal every day, for the same kind of fiber.', 'G', 'dash'], ['Amla: lower LDL and triglycerides in 5 small trials of 3 to 12 weeks.', 'W', 'amla'], ['Garlic: up to 10% lower after 2 months if slightly high.', 'W', 'garl']],
 [['Oats, barley, rajma, chana', 'the fiber that pulls cholesterol out', r'oats|barley|rajma|chana|dal|sprout'], ['Walnuts, almonds, flax', 'healthy fats in place of ghee', r'flax|almond|walnut']], [['Ghee, butter, coconut and full fat paneer in large amounts', 'raise LDL'], ['Bakery and fried snacks', 'the worst fats']], [PSY], A(['2 tsp psyllium in a full glass of water', 'lowers LDL', 20], ['½ cup cooked beans or sprouts in place of some rice', 'soluble fiber', 20]), 'GVnNZgPTsio HPP6XrFfFzM 8MZC1zbK9hs', ['Never swap a prescribed statin for a herb without your doctor.', 'Take psyllium 2 hours apart from medicines.'])
prob('sugar', 'High sugar or prediabetes', '🍬', 'sugar diabetes prediabetes a1c glucose insulin diabetic', 'horm', ['Very thirsty, passing urine often, weight loss: get tested now', 'Sugar over 300, or vomiting and confusion: emergency room', 'Sugar under 70: take 15 g of sugar and test again in 15 minutes'],
 [['Walk 10 to 15 minutes right after each meal. Sooner is better than later, in 8 trials.', 'S', 'walk'], ['Vegetables and dal first, rice last, and half the rice.', 'C', ''], ['Methi (fenugreek) seeds: lower fasting sugar and A1c in 10 trials.', 'S', 'fenu'], ['Amla: lower fasting sugar in 5 small trials.', 'W', 'amla']],
 [['Ragi, jowar, millet in place of white rice', 'slower sugar', r'ragi|jowar|millet|navane|korra'], ['Dal, sprouts, paneer, eggs', 'protein slows the rise', r'dal|sprout|paneer|egg|moong|chana'], ['Methi leaves and seeds', 'helped in trials', r'methi']], [['Juice, sweets, white rice alone', 'fast sugar']], [B('Methi seeds', 'Used in the trials', 'Patel Brothers', q='fenugreek seeds')], A(['1 tsp soaked methi seeds', 'lower sugar in 10 trials', 12], ['A 10 minute walk right after lunch', 'flattens the sugar rise', 0], ['A 10 minute walk right after dinner', 'flattens the sugar rise', 0]), 's0HOE97eEzw Fy2Iiu19HE0 VdZUw7dTMMw', ['Methi and amla can add to diabetes medicine and drop sugar too low. Tell your doctor.', 'Do not start long fasts on diabetes medicine without a doctor.'])
prob('weight', 'Weight stuck', '⚖️', 'weight fat plateau stuck belly obese overweight losing', 'main', ['Weight dropping with no effort', 'Fast gain with swelling or breathlessness'],
 [['Weigh the oil, nuts and rice for 7 days. Small extras are the usual reason.', 'C', ''], ['Protein at every meal, and keep lifting, so you lose fat and not muscle.', 'C', ''], ['Take your waist and photos too. Muscle gain can hide fat loss on the scale.', 'C', ''], ['Ask for a thyroid test if you are also cold, tired or constipated.', 'G', 'fat']],
 [['Sprouts, dal, paneer, eggs', 'protein keeps you full', r'dal|sprout|paneer|egg|moong|tofu'], ['Soup or salad first', 'fills you on few calories', r'soup|salad|palya']], [['Cutting food again and again', 'costs muscle, sleep and hair'], ['Liquid calories', 'do not fill you']], [B('Kitchen scale', 'For one honest week', q='kitchen scale')], A(None, ['Salad or soup first, then the plate', 'fuller on less', 40]), 'BR67V-U72s8 s0HOE97eEzw rUb3nwNSpZg', ['Avoid "fat burner" pills and teas.'])
prob('cramp', 'Leg cramps', '🧊', 'cramp cramps leg calf night muscle spasm', 'main', ['One leg swollen, warm and painful: could be a clot, get care today', 'Weakness that does not go'],
 [['Stretch calves and hamstrings right before bed, every night for 6 weeks: about 1 cramp fewer a night in a trial.', 'S', 'cramp'], ['During a cramp, pull the toes toward you and hold.', 'C', ''], ['Drink more on sweaty days.', 'C', '']],
 [['Banana, curd, greens, nuts', 'potassium, calcium and magnesium', r'banana|curd|palak|spinach|peanut|greens']], [['Quinine or high dose pills', 'not safe for cramps']], [B('Foam roller', 'Loosens tight calves', q='foam roller')], A(None, None, ['1 cup plain curd or buttermilk', 'calcium and potassium', 60]), 'gTxaLsI6Nzs')
prob('wake', 'Waking up with a heavy head', '🌅', 'heavy head headed heaviness headache morning mornings waking wake wakes woke wakeup groggy foggy fog dull hangover', 'main',
 ['The worst headache of your life, or it peaks within a minute: call 911', 'With weakness, numbness, slurred speech, confusion, a stiff neck and fever, or after a blow to the head: emergency care', 'It wakes you at night, gets worse week by week, or comes with vomiting or blurred vision', 'Someone hears you snore hard, choke or stop breathing in sleep: ask for a sleep test'],
 [['It is common: about 1 in 13 people wake up this way often. In 18,980 people it went most often with poor sleep, worry or low mood. Neck and muscle pain, high blood pressure, heavy drinking and breathing pauses in sleep were linked too.', 'S', 'mhead'],
  ['Measure your blood pressure sitting, before coffee and exercise, for 7 mornings. Write it down. A top number above 180 or a lower number above 120: get medical care right away.', 'G', 'bphome'],
  ['Loud snoring, choking sounds in sleep and sleepy days point to sleep apnea. Ask a doctor about a sleep test.', 'G', 'apnea'],
  ['Same bedtime and same wake time for 2 weeks, weekends too. Both too little and too much sleep can bring it on.', 'C', ''],
  ['One pillow that keeps your neck level. If your neck is stiff too, look at the neck page.', 'C', ''],
  ['Drink a glass of water on waking. After a long fast, or a day with less coffee than usual, thirst or missing coffee can be the whole reason.', 'C', ''],
  ['Taking pain pills on more than 3 days a week can itself cause headaches that keep coming back. Tell your doctor.', 'G', 'rebound']],
 [['Water through the day', 'going to bed dry can end in a heavy head', r'$^'], ['Dinner with protein, not too late', 'steadier sleep', r'dal|paneer|egg|sprout|chana']],
 [['Alcohol in the evening', 'poor sleep and thirst'], ['Coffee after 2 PM', 'lighter sleep'], ['Screens in bed', 'less sleep']], [],
 A(b=['A glass of water before your coffee', 'you wake up thirsty after 7 hours', 0]),
 top='Most often it is sleep, thirst, neck or worry. Two causes are worth ruling out: high blood pressure and sleep apnea.')
prob('temper', 'Sudden temper or outburst', '🌋', 'temper anger angry outburst outbursts rage furious irritated irritable irritability snap snapping snapped shout shouting yell yelling explode exploding aggressive aggression mood short tempered losing control calm', 'mind',
 ['You hit someone, break things, or fear you might: call or text 988 now, or 911 if anyone is in danger', 'It is new, or came after a blow to the head, or with confusion, a bad headache, weakness or slurred speech: emergency care', 'It started after a new medicine (steroids are one example): call the doctor who gave it', 'It keeps hurting your family life or work, or comes with low mood or drinking'],
 [['In the first minute: stop talking. Breathe in for 4, out for 6, ten times. Drop your shoulders and open your hands. Calming the body lowered anger in 154 studies.', 'S', 'angm'],
  ['Walk away before you answer. Say one line: \u201cI need ten minutes, then I will come back.\u201d Then do come back.', 'G', 'angn'],
  ['Do not shout it out, hit a pillow or go for an angry run. In the same studies, that did not lower anger.', 'S', 'angm'],
  ['When calm, say it with \u201cI\u201d: \u201cI felt ignored when the call ran over.\u201d Not \u201cYou always\u2026\u201d', 'G', 'angn'],
  ['Every day, 10 minutes of slow breathing, yoga or meditation, also on good days. It works better when the body already knows it.', 'S', 'angm'],
  ['Write down each outburst for 2 weeks: the time, what happened just before, your sleep and your last meal. The pattern shows what to change.', 'G', 'angn'],
  ['Check the simple causes first: short sleep, a long gap since food, too much coffee, pain.', 'C', '']],
 [['Regular meals with protein in your eating window', 'a long gap can make you short', r'dal|egg|paneer|sprout|chana'], ['Water through the day', 'thirst can feel like irritation', r'$^']],
 [['A third or fourth coffee', 'a faster heart feels like anger'], ['Alcohol', 'less control, poorer sleep'], ['Hard talks when hungry or late at night', 'both make a short fuse shorter']], [],
 A(b=['Swap the second coffee for tulsi tea', 'less caffeine', 0]), warn=['Eight minutes of remembered anger was enough to make blood vessels relax less for up to 40 minutes. If your blood pressure is high, this is worth working on [angv].'],
 top='Anger is normal. The aim is a gap between the trigger and what you do.')
prob('stress', 'Stress or worry', '🧘', 'stress anxiety anxious worry tension panic mood depressed sad', 'mind', ['Thoughts of harming yourself: call or text 988 now', 'It stops you working, sleeping or eating for 2 weeks'],
 [['10 minutes of slow breathing: in for 4, out for 6. Breathing practice lowered stress in 12 trials.', 'S', 'brth'], ['Exercise you enjoy, most days, and daylight in the morning.', 'C', ''], ['Talk to someone: a counselor, a doctor or a friend. Many offices do video visits.', 'C', ''], ['Ashwagandha lowered stress and anxiety scores in 12 trials, but the proof is rated low. Read the warning first.', 'W', 'asan']],
 [['Regular meals with protein', 'steady energy', r'dal|egg|paneer|sprout']], [['Extra coffee', 'feels like worry in the body'], ['Alcohol to relax', 'poorer sleep and mood']], [], A(['Swap the second coffee for tulsi tea', 'less caffeine', 0]), '', ['Ashwagandha has caused liver injury in some people [ashl]. Not with thyroid or liver problems, in pregnancy, or with sedatives.'])
prob('ulcer', 'Mouth ulcer', '👄', 'mouth ulcer ulcers sore canker tongue lips', 'dent', ['Not healed in 2 weeks', 'Large, bleeding, or with fever'],
 [['Dab honey on the spot 4 times a day for 5 days. It beat a steroid paste in a trial of 94 people.', 'S', 'ulc'], ['Soft brush. No sharp or very spicy food for a few days.', 'C', ''], ['If they keep coming back, ask for iron, B12 and folate tests.', 'C', '']],
 [['Curd rice, idli, khichdi', 'soft and cool', r'idli|khichdi|curd'], ['Milk, eggs, greens', 'B12, iron and folate', r'egg|palak|spinach|greens']], [['Chips, chilli, citrus', 'sting and slow healing']], [B('Honey', 'Used in the trial', 'Costco', q='honey')], A(None, ['1 cup plain curd', 'soft, with B12', 60]), 'qFEAQkfi-cI')
prob('sight', 'Blurry sight or a rising glasses number', '👁️', 'blurry blur blurred vision sight eyesight far distance number power glasses spectacles prescription myopia nearsighted read board reading feet waning weak weaker worse eye eyes see seeing flashes floaters floater', 'eyes',
 ['Go the same day, to an eye doctor or the emergency room: sudden blur or loss of sight, flashes, new floaters, a dark curtain, double vision, strong pain, or rings around lights with pain', 'Blur in one eye only, or blur that the new glasses do not clear', 'Blur with more thirst, more urine or weight loss: ask for a blood sugar test this week'],
 [['Go back for a recheck soon if the number moved fast or the new glasses do not feel right. Ask for a full exam with drops (dilated), not only a glasses test.', 'C', ''],
  ['Ask for an HbA1c blood test. High sugar can shift the glasses number either way, and it can be the first sign of diabetes.', 'S', 'sugr'],
  ['Ask four things: Is this myopia, cataract, dry eye or something else? How much did each eye change? Is my retina healthy? When do you want me back?', 'C', ''],
  ['Wear the right glasses. No exercise, herb or vitamin has been shown to bring a glasses number down, the eye doctors\u2019 academy says.', 'G', 'aaomy'],
  ['Eye exercises did little or nothing to stop myopia when the trials were put together. They were mostly in children.', 'S', 'exmy'],
  ['If the blur clears when you blink, dryness may be part of it. Artificial tears without redness remover, up to 4 times a day.', 'G', 'eye'],
  ['Every 20 minutes look 20 feet away for 20 seconds. It eased strain and dryness in a small study. It did not change eyesight.', 'W', 'r202'],
  ['Write down once a week, same place and light, how far away you can read the same page. Take the list to the doctor.', 'C', ''],
  ['Closed eyes, cool cucumber slices or a clean damp cotton pad for 10 minutes. Restful for tired eyes. It does not change the number.', 'A', 'vika'],
  ['Moringa (drumstick) leaves cooked in a little ghee, as food for the eyes in tradition.', 'A', 'vika']],
 [['Moringa, spinach, methi', 'lutein and vitamin A', r'moringa|drumstick|palak|spinach|methi|greens|soppu'], ['Carrot, papaya, pumpkin', 'vitamin A', r'carrot|papaya|pumpkin'], ['Eggs, if you eat them', 'lutein', r'\begg']], [['Reading in dim light', 'tires the eyes'], ['Rose water, honey, ghee or herbal washes inside the eye', 'not sterile, they can infect'], ['Ordering stronger glasses online without an exam', 'hides a problem that needs care'], ['Pills sold to \u201creverse\u201d eyesight', 'no proof']],
 [B('Preservative-free artificial tears', 'Only if your eyes are dry. No "redness relief"', 'Costco', q='artificial tears')], A(None, ['½ cup carrot or greens', 'vitamin A and lutein', 25]), 'gUnBNMLYiXU rUb3nwNSpZg', (), 'Some home care can ease dryness and strain. It cannot undo a real change in the glasses number, so the first step is finding out why it changed.')
prob('eye', 'Eye strain or dry eyes', '👓', 'eye eyes strain dry dryness gritty screen blurry burning itchy watery red computer tired', 'eyes', ['Sudden loss of sight, flashes, new floaters or a curtain over your view: emergency room', 'Eye pain with redness', 'Dryness with blur that stays: have the eyes checked'],
 [['Every 20 minutes look 20 feet away for 20 seconds. In a small study it eased strain and dryness while people kept doing it.', 'W', 'r202'], ['Blink fully and often. Use artificial tears without redness remover.', 'G', 'eye'], ['Warm, clean, damp cloth on closed eyelids, 5 to 10 minutes a day. People felt better than with no treatment; the tears themselves did not measure better.', 'W', 'warm'], ['Move fans and car vents away from your face. Put the screen a little below eye level.', 'G', 'eye'], ['Fish oil capsules did no better than olive oil in a year-long trial of 535 people with dry eye. Skip them for this.', 'S', 'dream'], ['Blue light glasses are not recommended by eye doctors for screen strain. Save the money.', 'G', 'eye'], ['Cucumber slices on closed eyes. Cooling and restful.', 'A', 'vika']],
 [['Carrot, greens, eggs', 'vitamin A and lutein', r'carrot|palak|spinach|egg|greens']], [['Fan or car vent at the face', 'dries the eyes'], ['Rose water or honey drops in the eye', 'not sterile, can infect']], [B('Preservative-free artificial tears', 'Check for no "redness relief"', 'Costco', q='artificial tears')], A(None, ['½ cup carrot or spinach', 'vitamin A and lutein', 25]), 'rUb3nwNSpZg B8uJnJZBPAs')
prob('breath', 'Bad breath', '🦷', 'breath bad smell mouth odor tongue gums bleeding', 'dent', ['Bleeding gums, loose tooth or pain', 'It stays after 2 weeks of good cleaning'],
 [['Brush the tongue, all the way back. One study cut bad breath by 70% with this alone.', 'S', 'adab'], ['Brush twice, floss once a day.', 'G', 'adab'], ['Drink water. A dry mouth smells, and so does a long fast.', 'G', 'brea'], ['Chew saunf, clove or cardamom after meals: covers the smell, does not cure it.', 'A', '']],
 [['Raw carrot, cucumber', 'scrub the teeth and wet the mouth', r'carrot|cucumber|salad']], [['Raw onion and garlic before meetings', 'last for hours']], [B('Tongue scraper', 'Cheap and works', q='tongue scraper')], A(None, ['½ tsp saunf after the meal', 'freshens the mouth', 3]), '')
prob('vitd', 'Low vitamin D or B12', '☀️', 'vitamin d b12 deficiency iron low anemia hemoglobin', 'main', ['Numb or tingling feet, trouble walking or memory trouble', 'Hemoglobin under 10, or breathless on stairs'],
 [['Test first, then take the dose the doctor gives. Test again after 3 months.', 'C', ''], ['B12 is not in plants. Milk, curd, eggs or fortified cereal each day.', 'G', 'b12'], ['Vegetarians need about 1.8 times more iron. Pair it with vitamin C.', 'G', 'iron']],
 IRONF, [['Tea or coffee with meals', 'blocks some iron'], ['High doses without a test', 'vitamin D and iron can build up']], [B('Vitamin B12, 500 mcg', 'Only if a test shows it is low', q='vitamin b12'), B('Vitamin D3', 'The dose your doctor gives', 'Costco', q='vitamin d3')], A(['1 cup fortified milk or curd', 'vitamin D and B12', 90], ['Lemon on the dal and greens', 'helps you take in the iron', 5]), 'rUb3nwNSpZg gUnBNMLYiXU PIPOJGdzYiY')

lists = {x['id']: x for x in json.load(open(os.path.join(H, 'docs/lists.json'), encoding='utf-8'))['L']}
NAMES = {'rUb3nwNSpZg': 'Palak soup', 'gUnBNMLYiXU': 'Moringa (drumstick leaf) soup', 'FffkSfNorh0': 'Sprouted green gram', 'gTxaLsI6Nzs': 'Beetroot rice bath', 'VdZUw7dTMMw': 'Jowar roti with brinjal curry', 't1lZ1BQoiZg': 'Jowar dosa', 'pCqtCdiLKzA': 'Jowar idli', '8MZC1zbK9hs': 'Protein salad', 'BR67V-U72s8': 'Dal soup', 'PIPOJGdzYiY': 'Ragi mudde', 'qFEAQkfi-cI': 'Dal khichdi', 'EtbGv4WtQkk': 'Navane (foxtail millet) khichdi', 'hWgEwKIBtEI': 'Rasam, six kinds for a cold', 'UckN-zcIzgU': 'Beetroot rasam', 'GVnNZgPTsio': 'Oats breakfast, two kinds', 'dZt6BatT4mI': 'Jowar upma', 'Fy2Iiu19HE0': 'Foxtail millet dosa', 's0HOE97eEzw': 'Jowar soup', 'HPP6XrFfFzM': 'Barley with vegetables', 'B8uJnJZBPAs': 'Beetroot soup'}
SLOT = {'t1lZ1BQoiZg': 'b', 'pCqtCdiLKzA': 'b', 'GVnNZgPTsio': 'b', 'dZt6BatT4mI': 'b', 'Fy2Iiu19HE0': 'b', 'FffkSfNorh0': 'b'}
dish = {}
for p in P:
    for i in p['dish']:
        x = lists[i]; g = ' '.join(x['g'])
        assert not re.search(r'noodle|chicken|mutton|fish|prawn|\begg', x['t'] + ' ' + g, re.I), i
        dish[i] = dict(n=NAMES[i], ch=x['ch'], m=round(x['s'] / 60), sl=SLOT.get(i, 'l'))
for p in P:
    assert p['red'] and p['tips'] and p['spec'] in DOCS and all((t['s'] in SRC or (t['k'] in 'CA' and not t['s'])) and t['k'] in 'SWGAC' for t in p['tips']), p['id']
    assert sum(v[2] for v in p['add'].values()) <= 110, p['id']
    for e in p['eat']: re.compile(e[2])
used = {t['s'] for p in P for t in p['tips'] if t['s']} | {'lead', 'ayu'} | {m for p in P for w in p['warn'] for m in re.findall(r'\[(\w+)\]', w)}
out = dict(v=1, read='2026-12-23', src={k: v for k, v in SRC.items() if k in used}, zip=ZIP, docs=DOCS, dish=dish, probs=P)
json.dump(out, open(os.path.join(H, 'docs/help.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(P), 'problems', sum(len(p['tips']) for p in P), 'tips', os.path.getsize(os.path.join(H, 'docs/help.json')), 'bytes; unused sources:', set(SRC) - used)
