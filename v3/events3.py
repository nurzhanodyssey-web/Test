"""Places every sound effect of video 3 and mixes them -> renders3/audio/sfx.wav
  python3 v3/events3.py [--list shot ...]
MAN  = sounds of the action in the picture, written by hand. Time = frame of the shot, or @word[:k][+-frames]
       (start of that word); then the sound, then optional dB, pan=-1..1, dur=s, p=pitch, seed=n
auto = sounds for everything that is drawn (times from project3/cues.json)"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import re
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sfx3 import SR, lib, ns  # noqa: E402
if VID == "4":
    import sfx4  # noqa: E402,F401
if VID == "5":
    import ev5  # noqa: E402

TL = json.load(open(f"{R}/{PROJ}/timeline.json"))
BY = {s["id"]: s for s in TL}
FPS = 24


def rep(fmt, xs):
    """one entry per value: rep('{0} knife -2 seed={i}', range(18, 80, 9))"""
    return ";".join(fmt.format(x, i=i, x=x) for i, x in enumerate(xs))


def rows(n, t0, dt, name, db=0.0, ddb=0.0, p0=1.0, dp=0.0, pan=(0, 0), extra=""):
    """n sounds one after another, pitch and pan moving along"""
    o = []
    for i in range(n):
        u = i / max(1, n - 1)
        o.append(f"{t0 + dt * i:.2f} {name} {db + ddb * i:+.1f} p={p0 + dp * i:.3f} pan={pan[0] + (pan[1] - pan[0]) * u:.2f} seed={i + 1} {extra}")
    return ";".join(o)


MAN = {
    # ------------------------------------------------ hook
    "choc": "1 swish-soft -3; 34 foley-plastic-slide +3; 43 foley-fabric-touch +2",
    "push1b": "1 stone +3 dur=3.2; 2 march -6 pan=-.4",
    "tower64": "1 whoosh-slow-medium; 1 wind +3 dur=3.1; 4 riser-2s-soft",
    "statue": "0 impact-heavy-soft; 1 celebration-applause-small +1 dur=1.75",
    "row": "2 whoosh-slow-soft; 26 swish-soft pan=.3; 45 swish-soft pan=.3 p=1.06; 62 swish-soft pan=.3 p=1.12; 79 swish-soft pan=.3 p=1.18",
    "stairs": rows(17, 5, 5.2, "thunk", -12, 0.35, 0.80, 0.045, (-0.35, 0.6)) + ";" + rows(17, 4, 5.2, "tone-step-1", -8, 0.1, 0.75, 0.0625, (-0.35, 0.6)) + "; 58 whoosh-slow-soft; 100 whoosh-slow-medium -2",
    "h_toilet": "1 shimmer-medium-sparkle +1",
    "h_cop": "1 whoop; 9 swipe-fast-soft -3",
    "h_sandw": "0 pop-medium-in; 3 crunch -3",
    "h_nk": "0 whoosh-fast-medium; 3 transform-grow -4; " + rows(11, 38, 2.75, "money-card-tap", -8, 0.2, 0.9, 0.03, (-.4, .4)),
    "h_top": "1 wind +4 dur=3; 8 whoosh-slow-medium; 26 whoosh-slow-soft; 47 shimmer-long-bright +1; 47 boom-drop-soft",
    "h_word": "2 props-page-turn +2; 14 props-page-turn p=1.1",
    # ------------------------------------------------ beach, bridge
    "beach_a": "35 whoosh-medium-medium; 45 impact-heavy-soft +1; 46 burst -11 dur=.8; 46 waves +5 dur=1.8",
    "jam_map": "0 whoosh-medium-soft; 42 swipe-medium-soft -2",
    "beach_b": "0 truck dur=4.2; 0 waves +1 dur=4.2; 8 gulls; 50 reverse-whoosh-medium-soft; 67 appear-poof -2",
    "resort": "0 waves -1 dur=3.2; 0 mechanical-shutter-light -2",
    "hotels": "0 data-bar-grow p=.8; 2 thunk -7; 5 thunk -9 p=1.15 pan=-.5; 8 thunk -9 p=1.25 pan=.5; @hotels notification-failure-knock -1",
    "cz_map": "0 whoosh-medium-soft; 28 transform-grow -5",
    "bridge": "0 birds +2 dur=3; 38 crane dur=3.7; 48 groan; 49 rubble -7; 78 groan -2 seed=2 p=1.15; 104 groan -5 seed=4 p=.9",
    "papers": "0 wail -2 dur=2.2 pan=-.5; 29 foley-paper-slide +2; 38 page +1",
    "carryon": "0 pull +1 dur=2.3 pan=.35; 6 notification-success-soft -4",
    "notbad": "1 whoosh-slow-soft -3; 100 mechanical-switch-heavy +1; 103 shimmer-long-bright; 102 bass-sub-drop-short -3; 113 shimmer-short-sparkle -3; 123 shimmer-short-sparkle -4 p=1.1; 131 shimmer-short-sparkle -5 p=1.2",
    # ------------------------------------------------ golden toilet
    "t_ladder": "24 mechanical-switch-heavy; 25 bass-sub-drop-short -3; 61 shimmer-short-sparkle; 93 shimmer-short-sparkle -1 p=1.1; 119 shimmer-short-sparkle -2 p=1.2; 135 shimmer-medium-sparkle",
    "blenheim": "0 mechanical-shutter-light; 1 birds dur=1.8",
    "churchill": "1 mechanical-shutter-light -1; 1 whoosh-fast-soft",
    "t_room": "0 mechanical-switch-light; 30 shimmer-medium-sparkle -3; 80 shimmer-short-sparkle -2",
    "t_queue": "46 click-latch-firm +2; 49 doorcreak -3; @use flush",
    "t_crash": "38 rev; 38 crash; 58 rubble -7; 66 pull -2 dur=1.3 pan=.3; 0 wind dur=1.6",
    "t_rip": "2 groan -2; 14 groan seed=3 p=1.2; 21 crunch; 26 burst -5 dur=2.4; 33 clunk; 44 steps -2 p=1.35 dur=1.2; 52 steps -2 p=1.4 seed=2 dur=1.3",
    "t_flood": "0 burst -2; 0 flood +1 dur=4.2; 30 bubbles_ -2",
    "t_gone": "22 whoosh-fast-soft",
    "t_bars": "2 idle -8 dur=1.2; 30 clunk +2; 33 cinematic-metal-big -4; 34 whoosh-fast-medium; 54 clunk -4 p=1.2; 57 clunk -6 p=1.3 pan=-.3; 60 clunk -6 p=1.25 pan=.3; 63 clunk -7 p=1.4; 64 shimmer-medium-bright",
    "t_ring": "3 shimmer-short-soft; 40 foley-fabric-slide -3; 58 pop-small-in; 70 mechanical-switch-light +2; 72 shimmer-long-sparkle; @toilet flush -7",
    "zeros": "0 whoosh-fast-medium",
    # ------------------------------------------------ Hatton Garden
    "london": "0 mechanical-shutter-light -1; 28 whoosh-fast-soft -3; 58 whoosh-fast-soft -3",
    "hg_sneak": "0 mechanical-lock-heavy; 4 steps -1 dur=1.8; 40 steps -2 seed=2 dur=1.6; 0 fan dur=3",
    "hg_street": "0 mechanical-shutter-light; 3 swish-soft -3 pan=-.5; 6 swish-soft -3; 9 swish-soft -3 pan=.5; 55 shimmer-medium-sparkle",
    "hg_vault": "18 whoosh-medium-soft; 24 mechanical-switch-heavy; 26 mechanical-switch-light",
    "hg_drill": "4 drill dur=3.25; 40 rubble -13 dur=1.2; 82 rubble -5 dur=.8; 90 thunk -2",
    "hg_crawl": "0 rubble -9 dur=1; 4 foley-fabric-slide +3; 17 foley-fabric-slide +2 p=.9; 30 foley-fabric-slide +3 p=1.1; 24 foley-wood-slide -3 p=.8",
    "hg_boxes": ";".join(f"{4 + (k / 73) ** 0.75 * 34 + 3:.1f} drawer {-1 - 0.13 * k:.1f} p={0.85 + (k * 37 % 11) * 0.035:.2f} pan={((k * 53) % 19 - 9) / 13:.2f} seed={1 + k % 6}" for k in range(0, 73, 2)),
    "hg_gems": "3 jewels -4 dur=1.2; 48 jewels +1; 54 jewels seed=3 p=1.12; 66 thunk -7 p=1.5; 72 thunk -8 p=1.7; 78 clunk -6 p=1.5; 82 money-coins-pour; 90 money-coins-pour -2 p=1.1; 84 money-notes +2; 96 money-notes +1",
    "hg_pens": "@pensioners notification-failure-wobble -1; 1 whoosh-slow-soft -3",
    "hg_76": "14 impact-medium-soft -2",
    "hg_paper": "1 page; 12 page -2 p=1.1",
    "hg_caught": "0 siren dur=1.9; 17 swish-soft; 25 clunk +3; 26 mechanical-ratchet-heavy +2; 28 mechanical-latch-heavy",
    "hg_loot": "0 whoosh-medium-medium -2; 3 stone +1 dur=1.10; 3 transform-grow -4 p=0.84; 27 thunk -1",
    # ------------------------------------------------ Fortaleza
    "dig": "2 birds dur=3; 14 swish-soft; 24 rubble -14 dur=.6; 28 shovel; 48 swish-soft p=.95; 58 rubble -14 dur=.6 seed=2; 62 shovel seed=2 p=1.05; 82 swish-soft; 92 rubble -14 dur=.6 seed=3",
    "fort_map": "0 whoosh-medium-soft; 40 whoosh-slow-medium",
    "fort_shop": "1 props-shop-bell +1; 4 birds dur=2.8",
    "fort_truck": "0 truck dur=3.7; 0 birds -3 dur=4.9; 86 truck -1 dur=2.2 seed=3 pan=-.4",
    "fort_nograss": "26 crickets +5 dur=2.4; @no notification-failure-pluck -1",
    "fort_cut": "0 fan +2 dur=4.9; 0 truck -8 dur=4.8; 6 shovel -3; 30 shovel -4 seed=2; 54 shovel -4 seed=3; 78 shovel -5 seed=4; 102 shovel -5 seed=5; @electric mechanical-switch-heavy; @air:0 whoosh-slow-soft",
    "fort_vault": "6 steps -4; 24 knock -7; 34 thunk +3; 34 crash -11 dur=.6; 34 rubble +2; 55 rubble -7 seed=2; 62 clunk -8",
    "fort_cash": "0 cart +1 dur=4.3; 3 steps -4; 40 steps -5 seed=2; 24 money-notes -2; 62 money-notes -2 p=.95; 80 money-notes -4 p=1.06",
    "fort_70": "0 whoosh-medium-medium -2; 2 stone +1 dur=1.02; 2 transform-grow -4 p=0.88; 24 thunk -1",
    "fort_pol": "1 siren -2 dur=1.6; " + rows(8, 1, 0.8, "money-card-tap", -8, 0, .8, .04, (-.5, .5)) + "; 11 mechanical-ratchet-heavy; 58 notification-failure-low -3",
    # ------------------------------------------------ Antwerp
    "antw_map": "0 whoosh-medium-soft; 2 whoosh-slow-medium -2; 42 impact-light-soft",
    "antw_photo": "0 mechanical-shutter-light; 4 shimmer-medium-sparkle",
    "aw_layers": "57 mechanical-slider-heavy +1; " + rows(10, 60, 3.3, "clunk", -7, 0, 1.35, -0.045, (-.4, .4)),
    "aw_dial": rows(9, 2, 1.7, "dialclick", -1, 0, 1, 0) + ";" + rows(16, 23, 1.0, "dialclick", -1, 0, 1.05, 0) + ";" + rows(10, 45, 1.4, "dialclick", -1, 0, 1, 0) + ";" + rows(15, 64, 1.1, "dialclick", -1, 0, 1.05, 0) + "; 80 mechanical-lock-heavy +1",
    "aw_key": "0 whoosh-fast-medium; 6 cinematic-metal-big -3; 6 clunk +1",
    "aw_sens": "4 digital-blip-clear p=.85; 30 digital-blip-clear p=1; 60 digital-blip-clear p=1.18; 60 digital-scan-subtle -2; 92 digital-power-up; 94 bass-rumble-short -2",
    "aw_leo": "2 cinematic-drum-big -5; 4 steps; 46 steps -1 seed=2; 0 wind dur=3.2",
    "aw_office": rows(6, 9, 7, "foley-paper-touch", 1, 0, .95, .03, (-.5, .5)) + ";" + rows(6, 12, 7, "click-snap-soft", -2, 0, 1, .04, (-.5, .5)),
    "aw_val": "1 page; 24 shimmer-short-soft; 40 whoosh-fast-soft -2",
    "aw_past": rows(10, 9 + 7, 4.3, "impact-heavy-soft", -2, 0.25, 0.85, 0.035, (-.35, .35)) + ";" + rows(10, 9, 4.3, "digital-blip-subtle", 0, 0, 1.3, -0.05, (-.35, .35)) + "; 57 rubble -9",
    "aw_dia": "26 stone +0 dur=1.10; 26 transform-grow -4 p=0.80; 52 thunk -1; 0 steps -3 dur=1.1; 54 steps -5 seed=2 dur=2.2; 0 jewels -6; 50 jewels -6 seed=2; 60 shimmer-short-sparkle -2; 72 shimmer-short-sparkle -2 p=1.1; 98 shimmer-short-sparkle -3 p=1.2",
    "aw_perf": "0 pull -3 dur=2.1; 0 crickets +2 dur=2.1",
    "aw_forest": "0 crickets +1 dur=4.8; 8 owl; 60 foley-plastic-slide; 67 whoosh-fast-medium; 85 impact-heavy-soft +1; 85 foley-plastic-touch +3; 88 foley-plastic-slide -4",
    "aw_bag": "0 crickets dur=2.2; 1 mechanical-switch-light +3; 6 foley-plastic-slide +1; 20 foley-paper-touch +1; 31 cinematic-drum-big -6",
    "aw_dna": "@half crunch; @salami foley-plastic-slide -2; 63 digital-decrypt; 64 shimmer-medium-soft",
    "aw_ten": "@ten celldoor -3; " + rows(12, 74, 2, "pop-small-out", -1, -.2, 1, .04, (-.4, .4)) + "; 73 jewels -7 dur=1",
    # ------------------------------------------------ Boston
    "bo_cut": "14 digital-scan-clear; 25 swish-hard; 26 clunk -6 p=1.6; 28 jewels -3; 28 shimmer-medium-bright; 45 whoosh-medium-medium; @can't notification-failure-knock",
    "bo_weird": "1 whoosh-slow-soft; 4 clunk -8",
    "boston": "0 mechanical-shutter-light; 22 celebration-popper -5; 52 transform-grow -3; 58 murmur +3 dur=1.6",
    "bo_door": "49.6 knock1; 57 knock1 -1 seed=2; 64.4 knock1 seed=3; 0 wind -1 dur=3",
    "gardner": "0 mechanical-shutter-light; 52 swish-medium; 54 steps -6 dur=.8",
    "bo_in": "1 mechanical-lock-heavy; 4 doorcreak; 22 steps -1; @mistake boom-hit-medium",
    "bo_tie": "2 props-tape +2; 19 props-tape +2 p=.92; 34 foley-fabric-slide",
    "bo_81": "0 time-clock-fast dur=2.4; 55 time-clock-fast dur=1.2; " + rep("{0} knife {i} seed={0}".replace("{i}", "-1"), range(18, 80, 9)),
    "bo_13": rows(8, 6.5, 2.0, "impact-light-firm", 0, 0, .9, .04, (-.6, .6)) + "; 48 whoosh-medium-medium; 78 whoosh-medium-soft; 84 wind +4 dur=1.8; 84 waves +2 dur=1.8",
    "bo_500": "0 whoosh-medium-medium -2; 24 stone +1 dur=1.18; 24 transform-grow -4 p=0.80; 50 thunk -1",
    "bo_fbi": rows(5, 0.5, 2.6, "foley-paper-touch", 1, 0, .95, .04, (-.5, .5)) + ";" + rows(6, 14, 3.4, "writing-marker-draw", -5, 0, 1.1, .02, (-.5, .5), "dur=.28"),
    "bo_empty": "0 wind +3 dur=4.1; 6 steps -9; 60 steps -11 seed=2",
    # ------------------------------------------------ hackers
    "bd_sofar": "0 whoosh-medium-soft; 59 thunk -2; 87 thunk -3 p=1.1; 100 thunk -3 p=1.2",
    "bd_key": "28 whoosh-fast-soft; 33 thunk +1; 34 keyboard-space-firm +4; 36 keyboard-letter-firm +2",
    "bd_hack": "0 typing dur=2.2; 53 typing dur=1.7 seed=2; 52 digital-hacker -2",
    "bd_dhaka": "0 mechanical-shutter-light; 18 digital-process-subtle",
    "bd_map": "2 transform-grow -5; 37 appear-flip-quick; 78 whoosh-fast-soft; 84 whoosh-slow-soft; " + rows(17, 98, 4.1, "notification-message-out-soft", -5, 0, 1, .012, (-.6, .6)),
    "bd_951": "0 whoosh-medium-medium -2; 10 stone +1 dur=2.43; 10 transform-grow -4 p=0.56; 66 thunk -1",
    "bd_print": "0 loop_3d_printer dur=1; 21 digital-denied; 35 digital-denied -2; 49 digital-denied -4; " + rows(5, 19, 10.1, "click-button-firm", 1, 0, .95, .02),
    "bd_casino": "0 roulette; 52 roulette -5 seed=2; @casinos jackpot; " + rows(24, 25, 2.0, "money-card-tap", -8, 0, .85, .012, (-.4, .4)),
    "bd_drop": "14 faller-1s-soft; 44 thunk +3; 45 rubble -4; 46 bass-808-short -3",
    "bd_typo": "0 foley-paper-slide; 4 keyboard-typing-steady-medium +2; 60 whoosh-fast-soft",
    "bd_fbi": "0 mechanical-shutter-light; 24 whoosh-medium-soft; " + rows(4, 34, 7.2, "digital-blip-subtle", 2, 0, 1, .08, (-.5, .5)) + "; 57 pop-large-in",
    # ------------------------------------------------ Baghdad
    "iq_ladder": "0 whoosh-slow-soft; 32 whoosh-slow-soft -2; 90 foley-fabric-touch",
    "iq_bagh": "0 mechanical-shutter-light; 0 wind dur=2.5; 8 explode -5 pan=.4; 36 explode -8 seed=2 pan=-.4",
    "iq_map": "1 transform-grow -5; " + rows(6, 30, 2.4, "whoosh-fast-soft", -3, 0, .7, .03, (-.7, .5)) + "; 44 explode -7; 58 explode -9 seed=2; 90 swish-medium",
    "iq_bank": "0 mechanical-shutter-light; 24 steps -4; 47 tone-ding-low -3; 81 foley-paper-slide +2",
    "iq_note": "0 foley-paper-slide +2; 13 foley-paper-touch +2; " + rows(17, 72, 1.0, "foley-paper-touch", -1, -.1, .8, .025, (-.6, .6)) + "; 70 money-notes; 78 money-notes p=1.1",
    "iq_trucks": "0 idle +2 dur=4.7; 4 march -3; 60 march -5 seed=2; 74 clunk -4; 100 pull -3 dur=.6",
    "iq_quarter": rows(4, 1, 2, "thunk", -8, 0, 1.1, .1, (-.5, .5)) + "; 12 whoosh-medium-medium",
    "iq_1b": "0 whoosh-medium-medium -2; 6 stone +1 dur=1.52; 6 transform-grow -4 p=0.70; 40 thunk -1",
    "nk_rem": "1 transform-grow -5; 88 swish-medium; 100 digital-hacker -3; 124 digital-process-clear",
    "bb_ladder": "0 whoosh-medium-medium -2; 8 stone +1 dur=1.52; 8 transform-grow -4 p=0.70; 42 thunk -1; 42 move-spin; 54 money-coin-spin -4 dur=1.0; @minutes time-clock-fast dur=.8",
    "bb_chart": rows(4, 9, 2.2, "data-bar-grow", -3, 0, .8, .06, (-.6, .2)) + "; 41 data-bar-grow p=.7; 25 riser-1s-soft",
    "bb_2b": "21 transform-grow -4; " + rows(20, 40, 2.6, "money-card-tap", -8, 0, .9, .015, (-.5, .5)),
    "bb_miss": "12 money-coin-spin -4 dur=.6; 25 money-coin-drop +2; 31 mechanical-latch-heavy +2; 34 rocket; 38 cinematic-thunder-big -7",
    "bb_job": "0 typing -1 dur=2.4; 57 typing -2 dur=2.4 seed=2; 5 murmur +2 dur=3; 72 phone-ring-classic -8 dur=1.6; 0 fan dur=5.2",
    # ------------------------------------------------ suits
    "su_swap": "92 reverse-whoosh-short-strong; 103 whoosh-medium-hard; 103 appear-poof +1; 109 foley-fabric-touch +4",
    "marcos": "0 whoosh-medium-soft; 32 transform-grow -4; 71 swish-medium; 107 pull -2 dur=2.6 p=1.5; 107 whoosh-slow-medium",
    "palace": "0 mechanical-shutter-light; 4 steps -2 dur=1.4",
    "shoes": "0 whoosh-slow-medium -1; " + rows(16, 20, 1.2, "foley-wood-touch", -1, -.15, .9, .03, (-.7, .7)),
    "ma_ladder": "0 whoosh-medium-medium -2; 74 stone +1 dur=1.93; 74 transform-grow -4 p=0.62; 118 thunk -1; 56 whoosh-slow-soft",
    "suharto": "14 thunk -7; 44 swish-medium; 68 transform-grow -4",
    "sh_ladder": "0 whoosh-medium-medium -2; 36 stone +1 dur=2.43; 36 transform-grow -4 p=0.56; 92 thunk -1",
    "prison": "0 doorcreak -1; 26 groan -6 p=1.3; 0 wind +1 dur=2.7",
    "top": "0 whoosh-slow-medium; 10 wind +2 dur=4; 71 shimmer-medium-sparkle; 80 shimmer-short-sparkle p=1.1; 88 shimmer-short-sparkle p=1.2",
    # ------------------------------------------------ diamond and empire
    "koh": "0 shimmer-long-bright +1",
    "koh_map": "2 shimmer-short-sparkle; 39 swish-soft; 58 swish-soft; 78 swish-soft; 98 swish-soft; 50 shimmer-short-soft -3; 70 shimmer-short-soft -3 p=1.06; 90 shimmer-short-soft -3 p=1.12;"
               "153 knife +5 p=1.2 pan=-.4; 154 cinematic-metal-big -11 p=1.7 pan=-.4; 158 knife +5 p=1.3; 159 cinematic-metal-big -11 p=1.9; 163 knife +5 p=1.25 pan=.4; 164 cinematic-metal-big -11 p=1.8 pan=.4",
    "duleep": "91 whoosh-fast-soft -2; 4 transform-grow -4; 42 transform-fill -2; 42 march -3; 143 foley-paper-slide +2; 151 writing-pen-write +2",
    "treaty": "0 foley-paper-slide; " + rows(4, 18, 8.2, "writing-highlighter", 1, 0, .95, .03) + "; 70 swish-soft",
    "tower": "0 mechanical-shutter-light; 30 shimmer-medium-sparkle",
    "asks": "2 swish-soft; 2 shimmer-short-sparkle -2; 57 transform-grow -7; 80 transform-grow -7 p=1.06; 118 transform-grow -7 p=1.12",
    "no": "5 transform-grow -5; 18 shimmer-short-bright -2; 43 impact-heavy-hard +1; 43 impact-deep-firm -2",
    "souvenir": "0 shimmer-medium-soft; 10 shimmer-short-sparkle -3; 36 shimmer-short-sparkle -4 p=1.1; 62 stone dur=1.3; 64 bass-rumble-short; " + rows(12, 72, 2.0, "impact-light-firm", 1, 0, .8, .03, (-.7, .7)) + "; 92 thunk -2",
    "eic": rows(20, 8, 2.75, "data-tick", 0, 0, .9, .015) + "; 46 whoosh-slow-soft; 88 swish-soft; 100 waves dur=1.4",
    "loop": rows(13, 14, 2.4, "money-coin-drop", -7, 0, .9, .02, (-.5, .5)) + ";" + rows(13, 70, 2.4, "money-coin-drop", -8, 0, 1.0, .02, (.5, -.5))
            + "; 96 foley-fabric-slide; 101 foley-fabric-slide p=1.1; 106 foley-fabric-slide p=1.2; 107 waves +2 dur=2.6; 133 impact-heavy-soft -6; 136 props-splash -5; 134 whoosh-slow-soft",
    "free": rows(4, 2, 1.7, "pop-medium-in", -3, 0, .9, .06, (-.5, .5)),
    "patn": "2 writing-chalk-write; 40 writing-chalk-draw -4",
    "big64": "8 data-countup-long -3 p=.8; 58 riser-4s-strong -4; 60 stone +4 dur=4.7; 60 bass-rumble-long +1; 84 whoosh-slow-medium; 104 whoosh-slow-medium p=.9; 122 whoosh-slow-hard -3 p=.85; 146 whoosh-slow-hard -3 p=.8; 151 cinematic-slam-massive -2",
    "us_gdp": "2 data-bar-grow -2 p=.7; 14 stone dur=1.8; 14 riser-1s-soft; 54 thunk +1",
    "histo": "1 swish-soft pan=-.5; 2 swish-soft pan=.5; 40 murmur +2 dur=.9",
    "chart25": rows(8, 3, 1.8, "pop-medium-in", -4, 0, .86, .05, (-.5, .5)) + "; 64 whoosh-fast-soft pan=-.5; 66 shimmer-short-soft -2; 125 whoosh-medium-medium -3; 126 pop-small-in; 134 data-decrease-long +1; 180 impact-heavy-soft",
    # ------------------------------------------------ finale
    "sowhat": "0 wind dur=3.2; 30 foley-fabric-slide -4",
    "nots": "4 thunk -1; 33 thunk -1 p=.9; 61 thunk p=.8; 26 whoosh-fast-soft; 54 whoosh-fast-soft",
    "country": "0 bass-sub-drop-short -3",
    "prison2": "0 doorcreak -4 p=1.2; 1 birds dur=2.4",
    "clive": "0 whoosh-medium-soft; 93 mechanical-shutter-light; 138 mechanical-shutter-light",
    "loot1": "0 whoosh-medium-soft; 66 whoosh-fast-soft",
    "loot2": "0 swish-soft; 27 page -2; 41 cinematic-drum-big -3; 41 shimmer-short-bright",
    "loot3": "18 foley-fabric-touch; 50 whoosh-slow-soft; 60 wind +2 dur=4; 100 shimmer-long-soft -2",
}
OFF_AUTO = {"zeros": ("text",)}                                          # the score plays these
if VID == "4":
    from ev4 import MAN, OFF_AUTO  # noqa: E402
if VID == "5":
    MAN, OFF_AUTO = ev5.MAN, ev5.OFF_AUTO


def at(s, tok):
    """time token -> seconds from the start of the shot"""
    if tok[0] != "@":
        return sum(float(x) for x in tok.split("+")) / FPS
    m = re.match(r"@([^:+\-]+)(?::(\d+))?([+-][\d.]+)?$", tok)
    q = [w for w in s["words"] if w[0].lower().lstrip('"“‘\'(').startswith(m[1].lower())]
    if not q:
        raise SystemExit(f"{s['id']}: no word {tok}")
    return q[min(int(m[2] or 0), len(q) - 1)][1] + float(m[3] or 0) / FPS


def manual(s):
    o = []
    for e in MAN.get(s["id"], "").split(";"):
        e = e.split()
        if not e:
            continue
        k = {"db": 0.0, "pan": 0.0, "dur": None, "p": 1.0, "seed": 1}
        for a in e[2:]:
            if "=" in a:
                n, v = a.split("=")
                k[n] = int(v) if n == "seed" else float(v)
            else:
                k["db"] = float(a)
        o.append(dict(t=at(s, e[0]), n=e[1], src="man", **k))
    return o


def auto(s, C, r):
    o = []
    T = s["n"] / FPS

    def add(t, n, db=0.0, pan=0.0, dur=None, p=1.0, pr=1.0):
        if -0.02 <= t < T:
            o.append(dict(t=max(0, t), n=n, db=db, pan=pan, dur=dur, p=p * r.uniform(0.95, 1.05), seed=1, src="auto", pr=pr))
    if VID == "5":
        if s["kind"] == "F":
            ev5.flat(s, C.get(s["id"], []), add)
        return o
    seen = set()
    for w, t0, d, tx, x, y, sz, _ in C.get(s["id"], []):
        if w in ("k", "ERR") or w in OFF_AUTO.get(s["id"], ()):
            continue
        t0 = 0.0 if t0 is None else t0
        if w == "text" and t0 < 0.01 and not (tx and sz and sz > 150):   # captions that are simply there
            continue
        if t0 < -0.02 or (w, round(t0, 2)) in seen:
            continue
        seen.add((w, round(t0, 2)))
        pan = 0 if x is None else float(np.clip((x - 960) / 960, -1, 1)) * 0.5
        big = (sz or 60)
        if w == "text":
            if big < 44:
                continue
            n, db = ("pop-small-in", -2) if big < 80 else ("pop-medium-in", -2) if big < 150 else ("pop-large-in", -1)
            add(t0, n, db, pan)
            if big >= 200:
                add(t0, "impact-medium-soft", -3, pan)
        elif w == "price":
            add(t0, "pop-medium-in", 0, pan)
            add(t0 + 0.05, "money-register", 0, pan, pr=2)
        elif w in ("cnt", "count"):
            d = d or 0.8
            add(t0, "data-countup-short" if d < 0.75 else "data-countup-medium" if d < 1.4 else "data-countup-long", 0, pan, d, pr=2)
            add(t0 + d, "money-register", 0, pan, pr=2)
        elif w == "arrow":
            add(t0, "swish-soft", 0, pan)
            add(t0 + 0.16, "impact-light-firm", 0, pan)
        elif w in ("marker", "circle", "strike"):
            add(t0, "writing-marker-draw", 0, pan, max(0.22, d or 0.3), 1.0 if (d or 1) > 0.3 else 1.25)
        elif w == "cross":
            add(t0, "writing-marker-tick", 1, pan)
            add(t0 + 0.14, "writing-marker-tick", 1, pan)
        elif w == "note":
            add(t0, "writing-marker-write", 1, pan, float(np.clip(0.06 * len(tx), 0.35, 1.2)), pr=2)
        elif w == "timer":
            add(t0, "digital-blip-clear", 0, pan)
        elif w == "cap":
            add(t0, "swipe-fast-soft", -1, 0, pr=0.6)
        elif w in ("lab", "tag"):
            add(t0, "pop-small-bubble", -2, pan, pr=0.8)
        elif w == "pin":
            add(t0 + 0.2, "pop-medium-bubble", 0, pan)
        elif w in ("hop", "face"):
            add(t0, "swish-medium" if w == "face" else "swish-soft", 0, pan)
        elif w == "dash":
            continue
        elif w == "fly":
            continue
        elif w == "spell":
            add(t0, "swipe-medium-soft", 0, pan, pr=0.7)
        elif w == "slam":
            add(t0, "impact-heavy-hard", 1, pan, pr=3)
            add(t0, "impact-deep-soft", -5, pan, pr=3)
        elif w == "bubble":
            add(t0, "pop-large-bubble", -1, pan, pr=2)
        elif w == "dim":
            add(t0, "swipe-slow-firm", 0, pan)
        elif w == "reign":
            add(t0, "data-countup-medium", 0, pan)
    return o


def cuts(r):
    """quiet movement on cuts between flat pictures and 3D, so the edit breathes"""
    o, last = [], None
    for q, s in enumerate(TL):
        t = s["f0"] / FPS
        if q and (s["kind"] != TL[q - 1]["kind"] or VID == "5") and not any(e.split()[0] in ("0", "1", "2") and "whoosh" in e for e in MAN.get(s["id"], "").split(";") if e.split()):
            if last is None or t - last > 1.2:
                n = ("whoosh-medium-soft", "whoosh-fast-soft", "swish-soft")[q % 3]
                o.append(dict(t=t, n=n, db=-3, pan=0.0, dur=None, p=r.uniform(.92, 1.08), seed=1, src="cut", pr=0.4))
                last = t
    return o


def thin(E):
    """two drawn things at the same moment make one sound; at most six light sounds in a second"""
    A = sorted((e for e in E if e["src"] != "man"), key=lambda e: e["t"])
    M = [e for e in E if e["src"] == "man"]
    keep = []
    for e in A:
        near = [k for k in keep if abs(k["t"] - e["t"]) < 0.07 and k["n"].split("-")[0] == e["n"].split("-")[0]]
        if near:
            if e.get("pr", 1) > near[-1].get("pr", 1):
                keep.remove(near[-1])
            else:
                continue
        if e.get("pr", 1) < 2 and sum(1 for k in keep if e["t"] - k["t"] < 1.0) >= 6:
            continue
        if e.get("pr", 1) < 1 and any(abs(k["t"] - e["t"]) < 0.12 for k in M + keep):
            continue
        keep.append(e)
    return M + keep


def pitch(x, p):
    if abs(p - 1) < 0.004:
        return x
    n = int(x.shape[1] / p)
    q = np.arange(n) * p
    i = np.minimum(q.astype(int), x.shape[1] - 2)
    f = (q - i).astype(np.float32)
    return x[:, i] * (1 - f) + x[:, i + 1] * f


def events():
    r = np.random.default_rng(5)
    C = json.load(open(f"{R}/{PROJ}/cues.json"))
    E = cuts(r)
    for s in TL:
        for e in manual(s) + auto(s, C, r):
            e["t"] += s["f0"] / FPS
            e["shot"] = s["id"]
            E.append(e)
    return sorted(thin(E), key=lambda e: e["t"])


def mix(E, total):
    buf = np.zeros((2, ns(total) + SR * 6), np.float32)
    for e in E:
        x, sy = lib(e["n"], e["dur"], e["seed"])
        x, sy = pitch(x, e["p"]), sy / e["p"]
        a = (e["pan"] + 1) * np.pi / 4
        g = 10 ** (e["db"] / 20) * np.array([[np.cos(a)], [np.sin(a)]], np.float32) * np.sqrt(2)
        i = ns(e["t"] - sy)
        if i < 0:
            x, i = x[:, -i:], 0
        n = min(x.shape[1], buf.shape[1] - i)
        buf[:, i:i + n] += x[:, :n] * g
    return buf[:, : ns(total)]


if __name__ == "__main__":
    E = events()
    if "--list" in sys.argv:
        ids = sys.argv[sys.argv.index("--list") + 1:]
        for i in ids:
            f0 = BY[i]["f0"]
            print("==", i, BY[i]["n"], " ".join(f"{e['t'] * FPS - f0:.0f}:{e['n']}{'' if e['src'] == 'man' else '*'}{e['db']:+.0f}" for e in E if e.get("shot") == i))
        raise SystemExit
    total = TL[-1]["f1"] / FPS
    b = mix(E, total)
    pk = float(np.abs(b).max())
    os.makedirs(f"{R}/{REN}/audio", exist_ok=True)
    sf.write(f"{R}/{REN}/audio/sfx.wav", np.clip(b.T * 0.5, -1, 1), SR, subtype="PCM_24")        # 6 dB below the real level: loud hits stay whole
    print(f"{len(E)} sounds ({sum(e['src'] == 'man' for e in E)} by hand), {total:.2f}s, peak {pk:.2f}")
