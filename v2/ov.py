"""Text overlays drawn on top of the 3D clips at assembly time: fn(img, t, T, wt) -> None (draws on img)."""
import math

from PIL import Image, ImageDraw

from d2lib import (GOLD, RED, W, WHITE, back, big_number, counter, ease, fade, fmt_money, font, label, lower_third,
                   paste, pop, prog)


def chip(img, txt, x, y, k, size=40, col=WHITE, anchor="l"):
    """small dark rounded tag with a gold dot; slides in from the left"""
    if k <= 0:
        return
    e = ease(k)
    f = font(size, "ExtraBold")
    tw = ImageDraw.Draw(img).textlength(txt, font=f)
    w, h = int(tw + 90), int(size * 1.7)
    tag = Image.new("RGBA", (w, h))
    td = ImageDraw.Draw(tag)
    td.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=(10, 10, 14, 185))
    td.ellipse((h * 0.32, h * 0.38, h * 0.32 + h * 0.24, h * 0.62), fill=GOLD)
    td.text((h * 0.75, h / 2), txt, font=f, fill=col, anchor="lm")
    cx = x + w / 2 if anchor == "l" else x
    paste(img, tag, cx - 40 * (1 - e), y, 1.0, e)


def plate(img, cx, cy, w, h, a):
    p = Image.new("RGBA", (w, h))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=(8, 8, 12, 175))
    paste(img, p, cx, cy, 1.0, a)


def toss(img, t, T, wt):
    chip(img, "2013 · wales", 1480, 90, prog(t, 0.2, 0.5))


def trashbag(img, t, T, wt):
    pass


def fleamarket(img, t, T, wt):
    chip(img, "american midwest", 80, 90, prog(t, (wt("Midwest") or 2.0) - 0.4, 0.5))


def eggreveal(img, t, T, wt):
    tf = wt("Imperial") or 1.5
    chip(img, "imperial fabergé egg", 80, 90, prog(t, tf - 0.2, 0.5), col=GOLD)


def bombdrop(img, t, T, wt):
    chip(img, "tybee island, georgia", 80, 90, prog(t, (wt("Tybee") or 2.0) - 0.2, 0.5))


def beach(img, t, T, wt):
    chip(img, "tybee island, georgia", 80, 90, prog(t, 0.3, 0.5))


def cotten(img, t, T, wt):
    lower_third(img, "gerald cotten", "ceo, quadrigacx · canada", prog(t, (wt("Gerald") or 1.5) - 0.1, 0.5))


def vaultlocked(img, t, T, wt):
    chip(img, "offline wallets", 80, 90, prog(t, (wt("offline") or 2.0) - 0.2, 0.5))


def stefan(img, t, T, wt):
    lower_third(img, "stefan thomas", "programmer · san francisco", prog(t, 0.2, 0.5))
    ts = wt("seven") or 3.5
    if t > ts:
        plate(img, 1500, 150, 620, 170, fade(t, ts, 0.3))
        big_number(img, f"{int(counter(t, ts, 1.2, 7002)):,} BTC", 1500, 150, 110, GOLD, pop(t, ts))


def typing(img, t, T, wt):
    to = wt("wrong") or 3.0
    if t > to - 0.4:
        plate(img, W / 2, 900, 1300, 220, fade(t, to - 0.4, 0.3))
        label(img, "1 wrong letter =", W / 2, 850, 56, WHITE, fade(t, to - 0.3), "c", "ExtraBold")
        tf = wt("four") or to + 0.8
        if t > tf:
            big_number(img, fmt_money(counter(t, tf, 1.0, 400_000_000)), W / 2, 940, 110, RED, pop(t, tf))


def landfill(img, t, T, wt):
    chip(img, "newport landfill · wales", 80, 90, prog(t, (wt("Newport") or 1.5) - 0.2, 0.5))
    th = wt("hundred") or 3.5
    if t > th:
        plate(img, W / 2, 940, 1100, 150, fade(t, th, 0.3))
        big_number(img, f"{int(counter(t, th, 1.2, 100000)):,} tons of trash", W / 2, 940, 90, WHITE, 1.0)


def robodogs(img, t, T, wt):
    for k, (w, txt) in enumerate((("robot", "robot dogs"), ("artificial", "a.i."), ("team", "experts"))):
        t0 = wt(w) or 1.5 + k
        chip(img, txt, 80, 90 + k * 90, prog(t, t0 - 0.1, 0.4))


def pizza(img, t, T, wt):
    lower_third(img, "laszlo hanyecz", "early bitcoin fan · florida", prog(t, 0.3, 0.5))


def battle(img, t, T, wt):
    chip(img, "off the coast of colombia · 1708", 80, 90, prog(t, 0.2, 0.5))


def sinking(img, t, T, wt):
    ts = wt("seventeen") or T - 2.5
    if t > ts - 0.8:
        plate(img, W / 2, 900, 1250, 230, fade(t, ts - 0.8, 0.3))
        label(img, "estimated value", W / 2, 840, 48, WHITE, fade(t, ts - 0.7), "c", "ExtraBold")
        big_number(img, fmt_money(counter(t, ts, 1.0, 17_000_000_000)), W / 2, 935, 120, GOLD, 1.0)


def rov(img, t, T, wt):
    d = counter(t, 0.0, 1.6, 600)
    plate(img, 1680, 160, 360, 170, fade(t, 0, 0.3))
    big_number(img, f"{int(d)} m", 1680, 145, 100, WHITE, 1.0)
    label(img, "depth", 1680, 215, 34, (170, 210, 235), 1.0, "c", "Bold")


def oldwallet(img, t, T, wt):
    tt = wt("hundred") or 2.5
    if t > tt - 0.6:
        plate(img, W / 2, 920, 1100, 190, fade(t, tt - 0.6, 0.3))
        big_number(img, f"{int(counter(t, tt - 0.6, 1.2, 200000)):,} BTC", W / 2, 900, 110, GOLD, 1.0)
        label(img, "found in a forgotten wallet", W / 2, 985, 40, WHITE, fade(t, tt), "c", "Bold")


def laddertop(img, t, T, wt):
    th = wt("half") or 1.2
    if t > th - 0.5:
        plate(img, W / 2, 930, 1300, 190, fade(t, th - 0.5, 0.3))
        big_number(img, "≈ " + fmt_money(counter(t, th - 0.5, 1.2, 500_000_000_000)), W / 2, 930, 120, GOLD, 1.0)


def finale(img, t, T, wt):
    # last second: fade to black with the title
    k = prog(t, T - 1.6, 0.8)
    if k > 0:
        blk = Image.new("RGBA", img.size, (0, 0, 0, int(255 * ease(k))))
        img.paste(blk, (0, 0), blk)
        label(img, "the most expensive things ever lost", W / 2, 540, 64, WHITE, fade(t, T - 1.2, 0.4), "c", "ExtraBold")


OV = {k: v for k, v in dict(globals()).items() if callable(v) and k in {
    "toss", "fleamarket", "eggreveal", "bombdrop", "beach", "cotten", "vaultlocked", "stefan", "typing", "landfill",
    "robodogs", "pizza", "battle", "sinking", "rov", "oldwallet", "laddertop", "finale"}}
