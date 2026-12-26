"""Overlays on the 3D shots of video 5: who / where captions low in the frame, a few spoken quotes and numbers."""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v4"))
from ov3 import OV, W, WHT, ov  # noqa: E402,F401
from ov4 import Ov, quote  # noqa: E402,F401

OV.clear()                                                                   # (importing the module of video 4 has put its own shots there)

# shot: [(when, text, pin on a map?, until when)]    when = word[:k][+-seconds] or seconds from the start of the shot
CAPS = {
    "h1": [("0.1", "Paris, 1925", 1, None)],
    "h4": [("0.1", "Gregor MacGregor, 1822", 0, None)],
    "h6": [("0.1", "Vienna, 1770", 1, None)],
    "h9": [("0.1", "Berlin, 1943", 1, None)],
    "h10": [("0.1", "Huelva, Spain", 1, None)],
    "l1": [("0.1", "Paris, France", 1, None)],
    "l4": [("Victor-0.05", "Victor Lustig, con man", 0, None)],
    "l7": [("luxury-0.05", "Hôtel de Crillon, Paris", 1, None)],
    "l13": [("0.15", "André Poisson, new owner", 0, None)],
    "l15": [("0.1", "America, a few years later", 1, "Al-0.15"), ("Al-0.05", "Al Capone, gangster", 0, None)],
    "l16": [("0.15", "Chicago", 1, None)],
    "d2": [("0.15", "HMCS Cayuga, Royal Canadian Navy", 0, None)],
    "d4": [("Joseph-0.05", "Dr. Joseph Cyr, ship's doctor", 0, None)],
    "d15": [("real-0.05", "the real Dr. Cyr, New Brunswick", 1, None)],
    "m2": [("0.1", "London, 1822", 1, "MacGregor-0.1"), ("MacGregor", "Gregor MacGregor, soldier", 0, None)],
    "m3": [("prince-0.05", "“the Prince of Poyais”", 0, None)],
    "m7": [("capital-0.05", "St. Joseph, capital of Poyais", 1, None)],
    "m15": [("0.15", "Black River, Honduras, 1823", 1, None)],
    "t1": [("0.1", "Vienna, 1770", 1, "An-0.05"), ("inventor", "Wolfgang von Kempelen, inventor", 0, "in:0-0.05"), ("in:0+0.05", "Empress Maria Theresa", 0, None)],
    "p1": [("0.1", "Boston, 1920", 1, "Charles-0.1"), ("Charles", "Charles Ponzi, businessman", 0, None)],
    "o1": [("0.1", "New York, 1835", 1, None)],
    "o3": [("astronomer-0.05", "Sir John Herschel, astronomer", 0, None)],
    "o8": [("people-0.05", "“Vespertilio-homo, or man-bat”", 0, None)],
    "o13": [("0.15", "Sir John Herschel, Cape Town", 1, None)],
    "n2": [("Constantine-0.05", "Emperor Constantine, 4th century", 0, None)],
    "k11": [("Dawson-0.05", "Charles Dawson, lawyer", 0, None)],
    "m21": [("Paris-0.4", "Paris, 1825", 1, None)],
    "c13": [("Churchill", "Winston Churchill, prime minister", 0, None)],
    "s1": [("0.1", "Panorama, BBC", 0, None)],
    "s2": [("Switzerland-0.3", "Ticino, Switzerland", 1, None)],
    "k1": [("0.1", "England, 1912", 1, "Charles-0.1"), ("Charles", "Charles Dawson, lawyer", 0, "near-0.05"), ("near+0.1", "Piltdown, Sussex", 1, None)],
    "k7": [("0.2", "London, 1953", 1, None)],
    "c2": [("0.1", "British intelligence, London", 1, None)],
    "c3": [("0.15", "Operation Mincemeat", 0, None)],
    "c9": [("0.15", "HMS Seraph", 0, "near-0.05"), ("near+0.1", "Huelva, Spain", 1, None)],
    "c12": [("Greece-0.2", "Greece", 1, None)],
    "c14": [("0.15", "Sicily, 10 July 1943", 1, None)],
    "c17": [("0.15", "Huelva, Spain", 1, "Glyndwr-0.15"), ("Glyndwr", "Glyndwr Michael, 1909–1943", 0, None)],
    "n1": [("0.15", "Rome, the Middle Ages", 1, None)],
    "n7": [("Lorenzo-0.05", "Lorenzo Valla, 1440", 0, None)],
    "z4": [("0.15", "United States, 2016", 1, "five-0.2")],
}


def when(c, s):
    """'word:k+0.1' or '0.15' -> seconds"""
    import re
    if s is None:
        return None
    m = re.match(r"^([\d.]+)$", s)
    if m:
        return float(m[1])
    m = re.match(r"^([^:+\-]+)(?::(\d+))?([+-][\d.]+)?$", s)
    return c.w(m[1], int(m[2] or 0)) + float(m[3] or 0)


def first(c, word):
    """index of the first spoken word that begins like this"""
    return next(i for i, x in enumerate(c.words) if x[0].lower().lstrip('"“').startswith(word.lower()))


def caps(c):
    for t0, s, pin, t1 in CAPS.get(c.sh["id"], ()):
        c.cap(s, when(c, t0), bool(pin), t1=when(c, t1))


for _i in CAPS:
    ov(_i)(caps)


@ov("d18")
def _(c):
    quote(c, ["“Rascality.", "Pure rascality.”"], "Ferdinand Demara", 84, k0=first(c, "Rascality"))


@ov("l17")
def _(c):
    quote(c, ["“The deal fell through.”"], None, 80, k0=3)


@ov("p2")
def _(c):
    t = c.w("plus") - 0.05
    if c.t > t:
        c.base(0.5 * c.k(t, 0.2), 380)
        c.text("+50%", W / 2, 920, 210, (70, 235, 100), "B", t, shadow=0.85)


@ov("c14")
def _(c):
    caps(c)
    t = c.w("hundred") - 0.1
    if c.t > t:
        c.base(0.5 * c.k(t, 0.2), 400)
        c.text(c.count(0, 160000, t, 0.7, lambda v: f"{int(v) // 1000 * 1000:,}") + " soldiers", W / 2, 880, 130, WHT, "B", None, c.k(t, 0.15), shadow=0.85)


@ov("s11")
def _(c):
    quote(c, ["“Place a sprig of spaghetti", "in a tin of tomato sauce,", "and hope for the best.”"], None, 72)


@ov("z4")
def _(c):
    caps(c)
    t = c.w("five") - 0.05
    c.base(0.5 * c.k(t, 0.2), 380) if c.t > t else None
    c.text("543 students", W / 2, 930, 140, WHT, "B", t, shadow=0.85)
