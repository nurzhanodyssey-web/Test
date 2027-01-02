"""the ten shorts: which shots of the long videos, how the 9:16 window moves, what is written on top.
shot = (source, window, labels).  source: shot id | "card:<id>" | "photo:<path>|frames" ; "id@a:b" = frames a..b only
window = [(q, cx, cw), ...]   q = 0..1 of the shot, cx = centre, cw = part of the picture width (0.3164 = the whole frame is filled)
label = (kind, text, start, end, x, y, size, colour, turn) ; start / end = seconds or "word[#n][+-s]" """
FULL = 0.3164
C = 540


def k(*a):
    """k(cx) | k(cx, cw) | k((q, cx, cw?), ...)"""
    if not isinstance(a[0], tuple):
        return [(0, a[0], a[1] if len(a) > 1 else FULL)]
    return [(q[0], q[1], q[2] if len(q) > 2 else FULL) for q in a]


SHORTS = {
    # ------------------------------------------------------------ video 4
    "01_lightning_man": dict(
        v=4, hook=["STRUCK BY LIGHTNING", "7 TIMES"], full="The Luckiest People Who Ever Lived",
        shots=[
            ("in_rng", k(0.50), []),
            ("rs_meet", k((0, 0.585, 0.48), (0.38, 0.56, 0.46), (0.62, 0.41), (1, 0.42)), [
                ("txt", "1942", "1942-0.05", None, C, 330, 150, "w", 0), ("bolt", 1, "struck-0.02", None, C, 480, 150, "y", 0)]),
            ("rs_seven", k((0, 0.49), (1, 0.495)), [("bolts", [6, "again-0.08", "again#2-0.08", "e4"], 0.0, None, C, 330, 210, "y", 0)]),
            ("rs_hair", k(0.49), [("box", "STRIKE No. 4", 0.1, None, C, 330, 96, "w", 0)]),
            ("rs_cloud", k((0, 0.41, 0.56), (0.5, 0.43, 0.58), (1, 0.49, 0.62)), [("box", "STRIKE No. 5", 0.1, None, C, 270, 96, "w", 0)]),
            ("rs_boss", k((0, 0.37), (0.27, 0.35), (0.5, 0.38), (0.73, 0.33), (1, 0.38)), [("box", "STRIKE No. 6", 0.1, "said-0.1", C, 330, 96, "w", 0)]),
            ("rs_fish", k((0, 0.49, 0.50), (1, 0.51, 0.50)), [("box", "STRIKE No. 7", 0.1, None, C, 270, 96, "w", 0)]),
            ("rs_bear", k((0, 0.45), (0.22, 0.45), (0.5, 0.50, 0.47), (1, 0.50, 0.47)), []),
            ("rs_guin", k((0, 0.48, 0.34), (0.5, 0.485, 0.34), (1, 0.45, 0.36)), [
                ("txt", "7 STRIKES", "record-0.05", "honestly-0.1", C, 330, 170, "k", 0), ("box", "WORLD RECORD", "record+0.3", "honestly-0.1", C, 480, 80, "r", 0),
                ("mark", "good luck?", "good-0.05", None, 330, 300, 104, "g", 6), ("mark", "bad luck?", "bad-0.05", None, 760, 440, 104, "r", -5)]),
        ],
        sub={"seven times": "7 times"}),
    "02_fell_33000_feet": dict(
        v=4, hook=["SHE FELL 33,000 FEET", "WITH NO PARACHUTE"], full="The Luckiest People Who Ever Lived",
        shots=[
            ("hk_sky", k((0, 0.50, 0.46), (0.45, 0.52, 0.42), (0.85, 0.60, 0.36), (1, 0.61, 0.36)), []),
            ("hk_fall", k((0, 0.45), (0.27, 0.46), (0.5, 0.50), (0.73, 0.50), (1, 0.47)), [("box", "FLIGHT ATTENDANT, 22", "twenty", None, C, 330, 88, "w", 0)]),
            ("hk_down", k(0.5), [("alt", (3400, 0), 0.0, None, C, 330, 190, "r", 0)]),
            ("hk_live", k(0.58), []),
            ("vs_list", k((0, 0.36, 0.50), (0.24, 0.36, 0.50), (0.40, 0.79, 0.36), (0.62, 0.79, 0.36), (0.80, 0.37, 0.54), (1, 0.37, 0.54)), []),
            ("vs_map", k((0, 0.55, 0.74), (0.58, 0.55, 0.74), (0.72, 0.52, 0.80), (1, 0.52, 0.80)), []),
            ("vs_cart", k((0, 0.50), (0.27, 0.53), (1, 0.51)), [("box", "FOOD CART", "food-0.05", None, C, 330, 96, "w", 0)]),
            ("vs_slope", k((0, 0.51), (0.5, 0.52), (1, 0.575)), []),
            ("vs_man", k((0, 0.55, 0.50), (0.30, 0.45, 0.58), (0.7, 0.50, 0.44), (1, 0.50, 0.40)), [("txt", "Bruno Honke, war medic", "medic-0.1", None, C, 330, 66, "w", 0)]),
            ("vs_walk", k((0, 0.33), (1, 0.29)), [("txt", "10 months later", 0.1, None, C, 330, 88, "k", 0)]),
            ("vs_high", k((0, 0.33, 0.58), (1, 0.29, 0.58)), [("txt", "10,160 m", "ten+0.9", None, C, 350, 170, "k", 0), ("box", "STILL THE WORLD RECORD", "world-0.05", None, C, 490, 72, "r", 0)]),
        ],
        sub={"ten thousand meters": "10,000 meters", "twenty two year old": "22-year-old", "ten thousand one hundred and sixty meters": "10,160 meters", "ten months": "10 months"}),
    "03_won_it_twice": dict(
        v=4, hook=["DEAD FOR 14 MINUTES.", "THEN HE WON. TWICE."], hook_end=3.0, full="The Luckiest People Who Ever Lived",
        shots=[
            ("in_car", k((0, 0.55, 0.38), (0.45, 0.47, 0.38), (0.68, 0.64, 0.68), (1, 0.63, 0.70)), []),
            ("card:bl_ecg", None, []),
            ("bl_bed", k(0.50, 0.50), [("box", "BILL MORGAN, TRUCK DRIVER", 0.15, None, C, 270, 76, "w", 0)]),
            ("bl_card", k(0.495), []),
            ("bl_car", k((0, 0.50, 0.70), (0.3, 0.57, 0.74), (1, 0.57, 0.74)), []),
            ("bl_tv", k((0, 0.46, 0.48), (0.5, 0.51, 0.50), (1, 0.56, 0.52)), [("rec", "", "act-0.05", None, C, 300, 0, "w", 0)]),
            ("bl_scr", k((0, 0.44, 0.56), (0.27, 0.40, 0.46), (0.5, 0.45, 0.46), (0.73, 0.58, 0.56), (1, 0.52, 0.78)), [("rec", "", -1.0, None, C, 300, 0, "w", 0)]),
            ("bl_250", k((0, 0.50), (0.6, 0.50), (1, 0.53)), [("rec", "", -1.0, "two-0.1", C, 300, 0, "w", 0), ("txt", "$250,000", "two-0.04", None, C, 370, 220, "g2", 0)]),
        ],
        sub={"late nineties": "late '90s", "fourteen minutes": "14 minutes", "two hundred and fifty thousand": "$250,000"}),
    # ------------------------------------------------------------ video 3
    "04_golden_toilet": dict(
        v=3, hook=["SOMEONE STOLE A", "$6,000,000 TOILET"], full="The Most Expensive Things Ever Stolen",
        shots=[
            ("t_ladder", k(0.47), [("txt", "18-carat gold", "eighteen-0.05", None, C, 330, 110, "y2", 0)]),
            ("card:blenheim", None, []), ("card:churchill", None, []),
            ("t_room", k(0.485), [("count", (0, 6e6, "$", 0.65), "six-0.08", None, C, 330, 190, "g2", 0)]),
            ("t_queue", k((0, 0.58, 0.46), (1, 0.55, 0.46)), [("cd", (180, 34), "three-0.08", None, C, 270, 190, "r", 0)]),
            ("t_crash", k((0, 0.48, 0.42), (0.3, 0.48, 0.42), (0.52, 0.60, 0.42), (1, 0.58, 0.46)), [("txt", "September 14, 2019", 0.15, None, C, 300, 72, "w", 0)]),
            ("t_rip", k(0.49, 0.38), [("cu", (0, 300, 0.8), "five-0.3", None, C, 270, 190, "r", 0)]),
            ("t_flood", k((0, 0.46), (1, 0.50)), [("mark", "still plumbed in!", "plumbed-0.1", None, C, 330, 104, "w", 5)]),
            ("t_gone", k(0.50, 0.50), []),
            ("t_bars", k((0, 0.50, 0.36), (0.45, 0.50, 0.44), (0.75, 0.50, 0.48), (1, 0.51, 0.56)), [("txt", "98 kg of gold", "sold-0.05", None, C, 330, 120, "y2", 0)]),
            ("t_ring", k((0, 0.49, 0.38), (1, 0.485, 0.36)), []),
        ],
        sub={"eighteen carat": "18-carat", "six million dollars": "$6 million", "three minutes": "3 minutes", "five minutes": "5 minutes", "two days": "2 days"}),
    "05_fake_grass_company": dict(
        v=3, hook=["THE COMPANY WAS FAKE.", "THE TUNNEL WAS REAL."], hy=300, full="The Most Expensive Things Ever Stolen",
        shots=[
            ("fort_map", k(0.5), []),
            ("fort_shop", k((0, 0.50, 0.50), (1, 0.50, 0.56)), [("mark", "FAKE", "company-0.05", None, C, 1040, 180, "r", 7)]),
            ("fort_truck", k((0, 0.36, 0.52), (0.27, 0.58, 0.54), (0.48, 0.66, 0.54), (0.75, 0.40, 0.52), (1, 0.36, 0.52)), [("txt", "dirt", "drive-0.05", "seemed-0.1", C, 280, 140, "w", 0), ("txt", "more dirt", "seemed", None, C, 280, 140, "w", 0)]),
            ("fort_nograss", k((0, 0.50, 0.42), (1, 0.50, 0.36)), [("mark", "NO GRASS", "no-0.06", None, C, 400, 170, "r", 5)]),
            ("fort_cut", k((0, 0.68), (0.27, 0.52), (0.5, 0.47), (0.73, 0.66), (1, 0.80)), [("box", "80 METERS", "eighty-0.05", "lights-0.2", C, 330, 110, "w", 0), ("box", "ELECTRIC LIGHT", "lights-0.2", "conditioning-0.25", C, 330, 96, "y", 0), ("box", "AIR CONDITIONING", "conditioning-0.25", None, C, 330, 96, "y", 0)]),
            ("fort_vault", k((0, 0.48), (0.73, 0.49), (1, 0.53)), [("pin", "Central Bank of Brazil", "brazil-0.08", None, C, 330, 72, "w", 0)]),
            ("fort_cash", k(0.47), [("txt", "3+ TONS", "three-0.06", None, C, 330, 190, "w", 0)]),
            ("fort_70", k((0, 0.735), (1, 0.715)), [("count", (0, 70e6, "$", 0.85), "seventy-0.06", None, C, 330, 180, "g", 0)], dict(capy=1470)),
            ("card:fort_pol", None, [], dict(tail=3)),
        ],
        sub={"eighty meter": "80-meter", "three tons": "3 tons", "seventy million dollars": "$70 million"}),
    "06_ten_layers_one_sandwich": dict(
        v=3, hook=["10 LAYERS OF SECURITY", "1 SALAMI SANDWICH"], full="The Most Expensive Things Ever Stolen",
        shots=[
            ("aw_layers", k((0, 0.48, 0.42), (0.48, 0.49, 0.42), (0.75, 0.52, 0.76), (1, 0.52, 0.80)), []),
            ("aw_dial", k(0.497, 0.42), [("scrim", 640, "hundred-0.2", None, C, 0, 0, "k", 0), ("count", (0, 1e8, "", 0.9), "hundred-0.08", None, C, 330, 180, "w", 0), ("txt", "possible codes", "possible-0.05", None, C, 470, 72, "w", 0)]),
            ("rot:aw_key", k(0.5), [("txt", "1 foot", "foot-0.1", None, 850, 830, 130, "w", 0)]),
            ("aw_sens", k((0, 0.43, 0.38), (0.04, 0.43, 0.38), (0.12, 0.36, 0.38), (0.21, 0.28, 0.38), (0.30, 0.53, 0.38), (0.37, 0.38, 0.38), (0.43, 0.31, 0.38), (0.50, 0.50, 0.38), (0.55, 0.42, 0.38), (0.62, 0.27, 0.38), (0.71, 0.57, 0.38), (0.79, 0.55, 0.36), (1, 0.52, 0.34)), [("txt", "HEAT", 0.05, "light-0.08", C, 235, 170, "r2", 0), ("txt", "LIGHT", "light-0.06", "motion-0.08", C, 235, 170, "y", 0), ("txt", "MOTION", "motion-0.06", "magnetic-0.3", C, 235, 170, "c", 0), ("txt", "MAGNETIC FIELD", "magnetic-0.06", None, C, 235, 150, "w", 0)], dict(sg=3)),
            ("aw_leo", k((0, 0.53), (0.5, 0.51), (1, 0.475)), [("txt", "Leonardo Notarbartolo", "leonardo-0.05", None, C, 250, 80, "w", 0)]),
            ("aw_office", k((0, 0.48, 0.46), (1, 0.46, 0.50)), [("mark", "2+ years", "years-0.08", None, C, 300, 150, "r", 5)]),
            ("aw_val", k((0, 0.53, 0.64), (0.45, 0.56, 0.50), (1, 0.55, 0.44)), []),
            ("aw_past", k((0, 0.47, 0.48), (0.27, 0.46, 0.54), (0.5, 0.60, 0.58), (1, 0.64, 0.62)), [("prog", 10, "every-0.35", None, C, 300, 200, "k", 0)]),
            ("aw_dia", k((0, 0.50, 0.60), (0.5, 0.58, 0.60), (1, 0.55, 0.62)), [("count", (0, 1e8, "$", 0.9), "hundred-0.08", None, C, 300, 180, "g", 0)]),
            ("aw_perf", k((0, 0.57, 0.46), (1, 0.52, 0.46)), []),
            ("aw_forest", k((0, 0.42, 0.44), (0.42, 0.44, 0.44), (0.70, 0.66, 0.48), (1, 0.70, 0.48)), [("txt", "their garbage", "garbage-0.06", None, C, 330, 110, "w", 0)]),
            ("aw_bag", k(0.50, 0.60), []),
            ("aw_dna", k(0.50, 0.44), [("txt", "DNA", "dna-0.06", None, C, 330, 170, "g2", 0)]),
            ("aw_ten", k((0, 0.49, 0.36), (1, 0.50, 0.36)), [("txt", "10 YEARS", "ten-0.06", "diamonds-0.2", C, 330, 170, "w", 0), ("mark", "never found", "never-0.06", None, C, 400, 140, "r2", 5)]),
        ],
        sub={"ten layers": "10 layers", "a hundred million possible": "100 million possible", "a hundred million dollars": "$100 million", "ten years": "10 years"}),
    # ------------------------------------------------------------ video 2
    "07_two_guesses_left": dict(
        v=2, hook=["2 GUESSES LEFT.", "$880,000,000 INSIDE."], full="The Most Expensive Things Ever Lost",
        shots=[
            ("stefan", k((0, 0.45), (1, 0.48)), [("count", (0, 7002, "", 0.9, " BTC"), "seven-0.06", None, C, 1110, 190, "y2", 0)]),
            ("card:tries", None, []),
            ("paper", k((0, 0.36), (0.4, 0.39, 0.36), (1, 0.40, 0.42)), []),
            ("card:guesses", None, []), ("card:hackers", None, []), ("card:guess880", None, []),
            ("typing", k(0.48, 0.36), [("txt", "1 wrong letter", "wrong-0.05", None, C, 300, 110, "w", 0), ("box", "-$400,000,000", "four-0.05", None, C, 440, 150, "r", 0)]),
            ("safe", k((0, 0.50, 0.46), (1, 0.50, 0.42)), []),
        ],
        sub={"seven thousand and two bitcoin": "7,002 bitcoin", "ten tries": "10 tries", "eight times": "8 times", "two guesses": "2 guesses", "eight hundred and eighty million dollars": "$880 million", "four hundred million dollars": "$400 million"}),
    "08_billion_in_the_trash": dict(
        v=2, hook=["HE THREW AWAY", "$1,000,000,000"], full="The Most Expensive Things Ever Lost",
        shots=[
            ("toss", k((0, 0.47, 0.40), (0.35, 0.47, 0.42), (0.6, 0.53, 0.54), (1, 0.53, 0.54)), [], dict(yc=1010)),
            ("card:btc8000", None, []), ("card:pricechart", None, []),
            ("trashbag", k((0, 0.48, 0.40), (0.45, 0.48, 0.42), (0.75, 0.62, 0.70), (1, 0.63, 0.70)), []),
            ("landfill", k(0.54), [("pin", "Newport landfill, Wales", 0.5, None, C, 330, 72, "w", 0)]),
            ("robodogs", k((0, 0.51, 0.40), (1, 0.44, 0.36)), [("box", "ROBOT DOGS", "robot-0.05", None, C, 235, 74, "w", 0), ("box", "A.I.", "artificial-0.05", None, C, 332, 74, "y", 0), ("box", "TEAM OF EXPERTS", "team-0.05", None, C, 429, 74, "w", 0)]),
            ("card:plan", None, []), ("card:cityno", None, []), ("card:court2", None, []), ("card:buyland", None, []),
        ],
        sub={"eight thousand bitcoin": "8,000 bitcoin", "one billion dollars": "$1 billion", "a hundred thousand tons": "100,000 tons"}),
    # ------------------------------------------------------------ video 1
    "09_ship_that_sank_in_a_mile": dict(
        v=1, hook=["THE STRONGEST WARSHIP", "SANK IN LESS THAN 1 MILE"], full="The Most Expensive Mistakes in History",
        shots=[
            (86, k((0, 0.48, 0.42), (1, 0.45, 0.42)), []),
            (87, k(0.54, 0.62), []),
            (88, k((0, 0.42, 0.36), (1, 0.39, 0.36)), [("tri", "TOO HEAVY ON TOP", "heavy-0.1", None, C, 225, 100, "r", 0)]),
            (89, k(0.49, 0.44), []),
            (92, k((0, 0.38, 0.46), (1, 0.43, 0.46)), [("txt", "August 10, 1628", 0.1, None, C, 300, 84, "w", 0)]),
            (93, k((0, 0.56, 0.54), (1, 0.62, 0.54)), [("txt", "less than 1 mile", "less-0.05", None, C, 300, 96, "w", 0)]),
            (94, k(0.585, 0.60), []),
            (95, k((0, 0.55, 0.54), (1, 0.54, 0.50)), []),
            (96, k((0, 0.54, 0.50), (1, 0.55, 0.60)), []),
            (97, k(0.53, 0.46), []),
            (98, k(0.53, 0.66), []),
            ("99@0:62", k((0, 0.54, 0.68), (1, 0.54, 0.66)), []),
            ("photo:shorts/photos/vasa_museum.jpg|65", [(0, 0.5, 0.42, 1.0), (1, 0.5, 0.5, 1.13)], [("box", "THE REAL SHIP, TODAY", 0.15, None, C, 330, 88, "w", 0), ("txt", "Vasa Museum, Stockholm", 0.3, None, C, 450, 58, "w", 0)]),
        ],
        sub={}),
    "10_327_million_wrong_units": dict(
        v=1, hook=["$327,000,000 GONE.", "WRONG UNITS."], full="The Most Expensive Mistakes in History",
        shots=[
            (48, k(0.50, 0.62), []), (49, k(0.51, 0.66), []), (50, k(0.55, 0.40), []), (51, k((0, 0.50, 0.66), (1, 0.53, 0.72)), []), (52, k(0.51, 0.66), []),
            (53, k(0.60, 0.54), []), (54, k((0, 0.49), (1, 0.46)), []), (55, k(0.47, 0.34), []),
            (56, k((0, 0.42, 0.60), (0.40, 0.42, 0.60), (0.62, 0.655, 0.69), (1, 0.655, 0.69)), []),
            (57, k(0.50, 0.84), []),
        ],
        sub={"nine months": "9 months"}),
}

from plan5 import S5  # noqa: E402

SHORTS.update(S5)
from plan6 import S6  # noqa: E402

SHORTS.update(S6)
