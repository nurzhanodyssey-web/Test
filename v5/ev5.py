"""Sounds of the action in every 3D shot of video 5 (same language as v3/events3.py):
  "frame|@word[:k][+-frames] sound [dB] [pan=] [dur=] [p=] [seed=]; ..."
The flat inserts get their sounds from project5/cues.json (function `flat`)."""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v4"))
import sfx4  # noqa: E402,F401  (registers the sounds of video 4)
from ev4 import feet, rep, step  # noqa: E402

stone = lambda a, b, d=13, db=-10, pan=0.0: feet(a, b, d, db, pan, "knock1", 1.25)  # noqa: E731
sand = lambda a, b, d=13, db=-9, pan=0.0: feet(a, b, d, db, pan, "crunch", 0.95)  # noqa: E731


def lad(a, up=None, k=1.0):
    """walk on the white floor / a new step of the ladder comes up at frame `up`"""
    return step(4, a, 13, -9) + (f"; {up} stone -5 dur=.9 p={k}; {up}+16 impact-heavy-soft -5" if up else "")


MAN = {
    # ------------------------------------------------ hook: hard cuts, every picture lands with a hit
    "h1": "0 cinematic-drum-big -4; 0 birds -5 dur=2.3; 0 whoosh-fast-medium -5; 34 riser-1s-soft -7;" + stone(6, 46, 13, -11, .3),
    "h2": "1 swish-hard -3; 7 impact-heavy-hard +1; 7 cinematic-slam-big -3; 7 clunk -3; 9 groan -9 p=1.3 dur=.5",
    "h4": "0 whoosh-fast-hard -5; 0 waves -3 dur=1.8; 3 gulls -5 pan=.4; @sold+3 impact-heavy-hard -1; @sold+3 rubble -13 dur=.5; @country shimmer-short-soft -8",
    "h5": "0 waves -5 dur=1.3; 7 appear-poof +1; 8 burst -9 dur=.8; 14 whoosh-fast-medium -4; 20 props-splash -2; 24 bubbles_ -7",
    "h6": "0 whoosh-fast-hard -6; 0 murmur -7 dur=3.2; 0 mechanical-ratchet-heavy -8 p=1.2; @chess foley-wood-touch -1; @chess+8 foley-wood-touch -2 p=1.1; @more celebration-applause-small -9; @more tick -4",
    "h7": "6 doorcreak -2 p=1.2; 14 clunk -4; 16 bass-808-short -5; 16 pop-large-in -4; 24 whoosh-medium-soft -7",
    "h9": "0 cinematic-drum-big -4; 0 bass-rumble-short -8; @every impact-medium-firm -3; @every+1 foley-wood-touch -2",
    "h10": "0 waves +1 dur=1.4; 0 wind -5 dur=1.4; @already bass-sub-drop-short -4",
    "h11": "@none-1 mechanical-switch-heavy -2 pan=-.5; @none+7 mechanical-switch-heavy -2 pan=-.25 p=.95; @them mechanical-switch-heavy -2 p=.9; @told mechanical-switch-heavy -2 pan=.25 p=.86; @biggest mechanical-switch-heavy -1 pan=.5 p=.8; @biggest bass-rumble-long -7 dur=1.4; 20 riser-2s-soft -8",
    "h12": "0 cinematic-drum-massive -4; 0 bass-rumble-long -9 dur=3; @somebody-2 pop-large-in -3; @somebody-2 bass-808-short -6; @very+3 foley-fabric-slide -8; 52 riser-1s-strong -8",
    "h13": "0 cinematic-slam-big -4;" + ";".join(f"{2 + i * 4.2:.0f} thunk {-8 + i * .3:+.1f} p={.80 + .055 * i:.2f} pan={-.4 + .09 * i:.2f} seed={i + 1};{3 + i * 4.2:.0f} tone-step-1 -10 p={.8 + .06 * i:.2f}" for i in range(10)) + "; 40 whoosh-slow-soft -7",
    "h14": "0 whoosh-slow-medium -4; 28 riser-1s-soft -9; @higher shimmer-medium-soft -7; 50 impact-deep-soft -4",
    "h15": step(4, 44, 13, -7) + "; @right foley-fabric-slide -9; @one pop-medium-in -7",
    # ------------------------------------------------ Lustig
    "l1": "0 birds -2 dur=3.8; 0 whoosh-slow-soft -6; @rusty groan -7 p=.7; @rusty+6 rubble -14 dur=.6",
    "l4": "0 birds -5 dur=3.5; 8 foley-paper-touch -4; @newspaper-3 foley-paper-slide -3; 50 foley-glass-touch -9",
    "l5": "3 foley-paper-slide -1; @idea-2 mechanical-switch-light -1; @idea-1 tone-ding-high -3; @idea shimmer-short-bright -6",
    "l7": "0 murmur -5 dur=2.6; 4 foley-glass-touch -9; 30 foley-wood-slide -10; @tells murmur -14 dur=1; @secret bass-808-short -9",
    "l8": "3 riser-1s-soft -8; @down-10 rubble +1 dur=1.6; @down-8 groan +0 p=.7; @down cinematic-metal-big -5; @down+4 metal -4",
    "l9": "0 murmur -8 dur=3.4; 1 whoosh-fast-medium -7; 5 thunk -3; 5 bass-808-short -7; 7 metal -9; @sold-2 foley-fabric-slide -6 pan=-.2; @sold+7 foley-fabric-slide -6 pan=-.4 p=1.1; @sold+13 foley-fabric-slide -6 pan=.4 p=.95; @sold+19 foley-fabric-slide -6 pan=.2 p=1.15; @bidder foley-wood-touch +0; @bidder+1 thunk -6 p=1.3",
    "l12": "0 murmur -13 dur=4; @bribe-10 foley-fabric-slide -6; @bribe-4 foley-paper-slide -2; @bribe pop-small-in -7; @sure-6 foley-paper-touch -1; @sure+2 money-notes -6; @win foley-fabric-slide -4; @win+6 tone-ding-high -8",
    "l15": "0 bass-rumble-short -9; 4 foley-fabric-slide -10; @borrowed foley-wood-slide -3 dur=.6; @borrowed+4 money-notes -4; @fifty-3 pop-large-in -5; @fifty-2 money-register -4; @al impact-deep-soft -4",
    "l10": "2 foley-fabric-slide -9; @word-6 foley-fabric-slide -7; @anyone time-clock -9 dur=.7",
    "l11": "0 foley-wood-slide -2 dur=.5; 9 mechanical-latch-heavy -3; 12 props-box-open -3; 14 money-notes -2; 15 money-register -5",
    "l13": "0 birds -5 dur=4.2; 3 foley-paper-touch -3; @bought bass-808-short -5; @bought+1 groan -9 p=1.8 dur=.6; @embarrassed foley-fabric-slide -6;" + stone(66, 100, 13, -10, .5) + "; @police whistle -9 p=1 pan=.5",
    "l14": "0 birds -5 dur=3;" + stone(3, 34, 12, -10, -.3) + "; @sell-3 swish-medium -4; @sell+4 thunk -2; @again+1 pop-medium-in -3; @again+1 tone-ding-high -7",
    "l16": "3 foley-paper-slide -5; @safe mechanical-latch-heavy -1; @safe+3 mechanical-lock-heavy -2;" + ";".join(f"@waited+{q * 3} foley-paper-touch -4 p={.9 + .04 * q:.2f}" for q in range(8)) + "; @waited time-clock-fast -9 dur=1.2; @gave mechanical-lock-heavy -3; @gave+4 doorcreak -5 p=.8",
    "l17": "0 bass-rumble-long -12 dur=2.4; 0 time-clock -9 dur=2.4; @deal foley-fabric-slide -7; 12 foley-paper-slide -6",
    "l18": "0 time-clock -12 dur=1.4; @touched pop-medium-in -4; @touched heart -4; @touched+14 heart -5; @touched+28 heart -6; @five-5 foley-paper-slide -3; @five money-notes -3; @thousand money-register -3",
    "l19": "0 birds -6 dur=2; 2 money-notes -1; @plan shimmer-short-sparkle -4; @plan+2 money-coin-stack -5",
    "l20": lad(56, 34) + "; @scalpel tone-ding-high -4 p=1.4; @scalpel swish-soft -4 p=1.3",
    # ------------------------------------------------ Demara
    "d2": "0 waves +1 dur=3.8; 0 idle -9 dur=3.8 p=.6; 10 shiphorn -5; 40 foley-wood-touch -6; 60 props-splash -9; 74 groan -11 p=1.6",
    "d3": "0 hum -6 dur=2.5; 0 groan -10 p=1.5 pan=-.5; 20 groan -11 p=1.7 pan=.5; 22 squeak -12 p=.6; @right time-clock-fast -8 dur=.8",
    "d4": "0 hum -8 dur=3; @everybody foley-fabric-slide -6; @looks foley-fabric-slide -5; 26 whoosh-slow-soft -6; @doctor bass-808-short -8",
    "d6": "0 hum -8 dur=1.6; 6 foley-fabric-slide -6; @doctor notification-failure-wobble -4",
    "d8": "0 hum -9 dur=3; 2 mechanical-switch-light -4; @opens-2 foley-wood-touch -3 p=.8; @opens+2 page +1; @opens+10 page -3; 50 page -4",
    "d9": rep("{0} page {1} p=1.1 seed={i}".replace("{1}", "-1"), (4, 10, 15, 20, 24, 28, 32, 36, 40)) + "; 0 time-clock-fast -7 dur=1.8",
    "d10": "0 bass-rumble-short -8; 8 mechanical-switch-heavy -5; 8 doorcreak -5 p=.8; 10 whoosh-medium-medium -5;" + step(12, 46, 12, -7),
    "d11": "0 beep -7; 13 beep -7; 26 beep -7; 5 foley-glass-touch -5 p=1.3; 18 foley-glass-touch -5 p=1.5; 30 foley-glass-touch -6 p=1.2",
    "d12": "0 heart -3; 14 heart -3; 28 heart -3; 42 heart -4; 56 heart -5; @bullet foley-glass-touch -1 p=1.4; @bullet+3 money-coin-drop -1; @bullet+3 tone-ding-high -8",
    "d13": "0 beep -8; 13 beep -8; 6 celebration-applause-small -4; 10 whoop -6",
    "d15": "0 fan -13 dur=3.8; 4 foley-glass-touch -8; 10 foley-paper-touch -4; @found foley-paper-slide -1; @found+6 bass-808-short -5; @doing foley-glass-touch -4 p=.8; 88 props-drip -8",
    "d18": "0 time-clock -10 dur=2.6; 10 writing-pen-write -8 dur=1; @said foley-fabric-slide -8; @rascality:0 foley-wood-slide -12 p=.7",
    "d19": lad(30, 14, 1.05),
    # ------------------------------------------------ MacGregor
    "m2": "0 murmur -5 dur=5; 0 cart -9 dur=3 pan=.5; 10 march -14 dur=2.6;" + stone(8, 120, 14, -12) + "; 46 crow -15 pan=.6",
    "m3": "0 murmur -8 dur=2; @prince-2 pop-medium-in -4; @prince shimmer-medium-sparkle -3; @prince+4 foley-fabric-slide -7",
    "m5": "0 waves -9 dur=1.6; 7 pop-medium-in -3 pan=-.4; 7 crunch -4 pan=-.4; 16 pop-medium-in -3 p=1.1; 16 crunch -4 p=1.1; 26 pop-medium-in -3 p=1.2 pan=.4; 26 crunch -4 p=1.2 pan=.4",
    "m6": "0 flood -12 dur=1.4 p=1.3; 2 shimmer-short-sparkle -3; 12 shimmer-short-sparkle -4 p=1.1; 22 shimmer-short-sparkle -5 p=1.2; 8 jewels -7",
    "m7": "0 waves -9 dur=4; @cathedral-3 impact-heavy-soft -1 pan=-.4; @cathedral perc_bell -8 p=.8 pan=-.4; @royal impact-heavy-soft -1; @royal+3 pop-medium-in -5; @opera impact-heavy-soft -1 pan=.4; @opera+3 choir -13 dur=1.2",
    "m11": "0 murmur +0 dur=2.3; 4 pop-medium-bubble -7 pan=-.5; 14 pop-medium-bubble -7 pan=.5 p=1.1; @bought money-register -4; @land foley-paper-slide -4",
    "m12": "0 foley-paper-slide -5; @swapped foley-paper-slide -1; @swapped+2 money-coin-stack -2; @swapped+8 money-coin-stack -4 p=1.1; @poyais bass-808-short -8",
    "m13": "0 waves -2 dur=1.8; 0 murmur -4 dur=1.8; 4 gulls -5 pan=.4; 20 groan -11 p=.6",
    "m14": "0 waves -1 dur=2.5; 4 gulls -5 pan=-.4; @sailed shiphorn -9 p=1.2; 10 groan -10 p=.6; 30 murmur -7 dur=1",
    "m15": "0 waves -1 dur=1.9; 0 crickets -4 dur=1.9; @empty wind -5 dur=1",
    "m16": "0 waves -6 dur=4.2; 0 crickets -4 dur=4.2; @palace appear-poof -2; @opera appear-poof -2 p=1.08 pan=.4; @poyais appear-poof -2 p=.95 pan=-.4; @jungle crow -7 pan=.5; 80 wind -8 dur=1",
    "m17": "0 rain +1 dur=2.2; @rain thunder -8 dur=2",
    "m18": "0 wind -1 dur=2.2; 0 waves -5 dur=2.2",
    "m19": "0 murmur -7 dur=3.6; 0 wind -11 dur=3; @defended-4 foley-wood-slide -6; @defended+4 swish-medium -7; @defended+10 foley-wood-touch -4",
    "m22": lad(48, 30, 1.1) + "; @wood foley-wood-touch +0; @wood+4 knock1 -1; @wood+9 knock1 -2 p=1.05",
    # ------------------------------------------------ the Turk
    "t1": "0 murmur -8 dur=5; @rolls cart -1 dur=3.2; @rolls foley-wood-slide -7; @empress shimmer-short-soft -9; 96 foley-fabric-slide -8",
    "t2": "0 murmur -9 dur=3.5; 4 whoosh-slow-soft -6; 30 mechanical-ratchet-heavy -8 p=1.3; @chessboard foley-wood-touch -2; @chessboard+5 foley-wood-touch -4 p=1.15",
    "t3": "@opens-3 doorcreak -2; @opens+4 clunk -6; @nothing tick -2; " + rep("{0} dialclick -3 p=1.1 seed={i}", range(34, 74, 5)) + "; 34 hum -10 dur=1.6",
    "t4": rep("{0} mechanical-ratchet-heavy -4 p=1.15 seed={i}", (4, 14, 24)) + "; 32 mechanical-latch-light -3",
    "t5": "0 murmur -9 dur=3; 0 dialclick -5; 12 mechanical-ratchet-heavy -8 p=1.4; 20 foley-wood-touch +0; @winning-2 foley-wood-touch +1 p=.8; @winning tone-ding-high -5; @winning+4 celebration-applause-small -6",
    "t9": "4 foley-wood-slide -8; @machine-3 mechanical-ratchet-heavy -5 p=1.3; @put foley-wood-touch +0",
    "t10": "4 foley-wood-slide -8; @took-4 mechanical-ratchet-heavy -4 p=1.2; @took+4 swish-soft -4; @away foley-wood-touch -3",
    "t11": "2 mechanical-ratchet-heavy -4 p=1.1; @swept-2 whoosh-fast-hard -2; @swept+3 crash -8 dur=.6; @swept+4 jewels -4 p=.6; @floor foley-wood-touch +0; @floor+4 foley-wood-touch -1 p=1.2; @floor+9 foley-wood-touch -3 p=.9; @floor+15 foley-wood-touch -5 p=1.3",
    "t13": "2 foley-wood-slide -6; @one-6 doorcreak -3 p=1.2; @slid-2 pull -4 dur=.7; @slid+6 clunk -6; 88 foley-wood-touch -7",
    "t14": "0 digital-power-up -5; 6 digital-process-subtle -7; @intelligence digital-blip-clear -5; @just-4 digital-blip-subtle -4; @guy pop-large-in -5; @box foley-wood-touch -2",
    "t15": lad(20) + "; @room pop-medium-out -9; @thirty stone -5 dur=.9 p=1.15; @thirty+16 impact-heavy-soft -5;" + step(64, 100, 13, -9) + "; @smile shimmer-short-sparkle -3",
    # ------------------------------------------------ Ponzi
    "p1": "0 murmur -5 dur=4.3; 0 truck -13 dur=3 p=1.3 pan=-.6; 20 whoop -12; @same foley-fabric-slide -7; @offer pop-medium-bubble -8",
    "p2": "2 foley-paper-slide -4; @money money-notes -4;" + ";".join(f"@forty+{q * 2} foley-paper-touch -6 p={.9 + .03 * q:.2f}" for q in range(9)) + "; @plus-4 money-notes -2; @fifty money-register -1; @fifty shimmer-short-bright -6",
    "p5": "0 murmur -7 dur=2.2; @really-4 money-notes -1; @paid money-register -2; @paid+4 whoop -8",
    "p6": "0 murmur +1 dur=4;" + stone(6, 90, 7, -13) + "; @friends pop-medium-bubble -6 pan=-.4; @friends+5 pop-medium-bubble -7 pan=.4 p=1.1; @line whoosh-slow-medium -5",
    "p8": "2 riser-1s-soft -8; @hundred-6 foley-paper-slide -1 dur=1; @hundred impact-deep-hard -3; @million cinematic-drum-big -4; @million+4 foley-paper-slide -3 dur=1",
    "p9": "0 bass-rumble-short -10; @twenty-6 pop-small-in -1; @twenty foley-paper-touch -2; @twenty+8 notification-failure-pluck -4",
    "p11": "0 murmur -5 dur=1.7; 3 money-notes -2 pan=-.4; 14 money-notes -3 p=1.05; 25 money-notes -4 p=1.1 pan=.4",
    "p14": lad(30, 40, 1.2) + "; @newspaper:1 foley-paper-slide -3",
    # ------------------------------------------------ the Moon hoax
    "o1": "0 murmur -4 dur=2.5; 0 cart -9 dur=2.5; 4 props-shop-bell -8; 16 foley-paper-touch -4;" + stone(8, 56, 14, -13),
    "o2": rep("{0} foley-paper-slide -5 p=1.2 seed={i}", range(3, 48, 7)) + "; 0 idle -9 dur=2.2 p=1.1; @incredible impact-medium-firm -5",
    "o3": "0 crickets -5 dur=3.2; 0 wind -11 dur=3; @gigantic-5 whoosh-slow-medium -4; @gigantic groan -8 p=.6; @telescope shimmer-medium-soft -8",
    "o4": "0 whoosh-fast-medium -5; @life-2 pop-small-in -3; @life+3 pop-small-in -4 p=1.1; @life+7 pop-small-in -5 p=1.2; @moon shimmer-medium-sparkle -4",
    "o5": "0 choir -14 dur=2.6; 4 transform-grow -4; 14 transform-grow -6 p=1.1; @animals-5 pop-medium-in -4; @animals+2 pop-medium-in -5 p=1.15",
    "o6": "0 choir -15 dur=1.7; 6 crunch -7; 18 crunch -7 p=1.1; @horn tone-ding-high -4; 30 crunch -8",
    "o7": "0 choir -15 dur=3.8; 6 crunch -7 pan=-.3; 18 crunch -7; 30 crunch -8 pan=.3; @huts pop-medium-in -5; @chimneys fire -10 dur=1; 60 knock1 -9",
    "o8": "0 choir -13 dur=4; @people-3 riser-1s-soft -10; @wings-3 whoosh-medium-medium -3; @wings+8 whoosh-medium-soft -4 pan=-.4; @bats whoosh-medium-soft -4 pan=.4; @bats+8 whoosh-medium-soft -6; @people impact-deep-soft -5",
    "o9": "0 murmur +2 dur=1.8; 4 whoop -6; 12 props-shop-bell -7; 20 whoop -8 p=1.2 pan=.4; 0 foley-paper-slide -4",
    "o11": "0 crickets -7 dur=2.4; @pointing-6 foley-wood-slide -5; @pointing groan -9 p=.7; @sun shimmer-medium-bright -5; @burned-4 fire +0 dur=2.4; @burned-3 whoosh-medium-hard -5; @observatory rubble -7 dur=.8",
    "o14": "0 birds -4 dur=2.4; 12 foley-paper-slide -5; @laughed laugh -4 p=.85; @laughed+16 laugh -7 p=.8 seed=3",
    "o15": lad(20, 52, 1.3) + "; @television mechanical-switch-light -1; @television+2 zapp -11",
    # ------------------------------------------------ spaghetti
    "s1": "0 mechanical-switch-heavy -2; 1 zapp -11; 4 hum -9 dur=4; @april foley-paper-touch -5; @serious sting-playful-short -14",
    "s2": "0 birds -2 dur=1.8; 0 whoosh-medium-soft -5; 8 perc_bell -13 p=1.3",
    "s3": "0 birds -4 dur=2.4; 0 fire -12 dur=2.4; 12 foley-glass-touch -7; @happy laugh -9 p=1.1",
    "s4": "0 birds -3 dur=3.1; 10 foley-fabric-slide -7; 26 foley-fabric-slide -7 p=1.1; @picking pop-small-out -2; @picking+7 pop-small-out -3 p=1.1; @picking+14 pop-small-out -4 p=1.2",
    "s5": "0 whoosh-slow-soft -4; 3 bass-808-short -5; 8 foley-fabric-slide -7",
    "s8": "@phones-5 phone-ring-classic +0; @phones+3 phone-ring-classic -4 p=1.12 pan=-.5; @phones+9 phone-ring-classic -4 p=.92 pan=.5",
    "s9": "0 mechanical-latch-light -5; 6 murmur -14 dur=1.4; @spaghetti-6 pop-large-bubble -4; @tree transform-grow -6",
    "s10": "0 phone-ring-classic -8 dur=.4; 8 mechanical-latch-light -3; @helpful foley-fabric-slide -7; @answer tone-ding-high -7",
    "s11": "0 typing -9 dur=1.8; @tin props-splash -4 p=1.4; @tin+3 foley-glass-touch -5 p=.8; @hope transform-grow -6; @best shimmer-short-sparkle -4",
    "s12": step(4, 22, 13, -9) + "; @television foley-fabric-slide -8; @fool stone -5 dur=.9 p=1.3; @fool+16 impact-heavy-soft -5; @scientists pop-medium-in -8",
    # ------------------------------------------------ Piltdown
    "k1": "0 birds -5 dur=6.8; 5 shovel -3; 32 shovel -4 seed=2; @digs shovel -3 seed=3; @pieces rubble -11 dur=.6; @pieces+2 foley-wood-touch -3; 128 whoosh-slow-soft -8",
    "k2": "0 bass-rumble-long -9 dur=2.2; @human pop-medium-in -3; @jaw-4 whoosh-medium-soft -5; @ape pop-medium-in -3 p=.9; @ape+5 clunk -2; @ape+5 bone -20",
    "k7": "0 hum -11 dur=4.3; 0 time-clock -11 dur=3; @close-7 foley-glass-touch -4; @close whoosh-slow-soft -5; @teeth bass-808-short -6",
    "k8": "1 knife -3 dur=.5; 10 knife -3 dur=.5 seed=2 p=.95; 19 knife -4 dur=.5 seed=3; 28 knife -5 dur=.5 seed=4 p=.92",
    "k13": lad(18) + "; 14 mechanical-switch-heavy -4; 16 bass-rumble-long -8 dur=3; 30 stone -5 dur=.9 p=.8; 46 impact-heavy-soft -4",
    # ------------------------------------------------ Mincemeat (quiet, nothing funny)
    "c2": "0 time-clock -10 dur=3; 0 bass-rumble-long -11 dur=3; @look-3 whoosh-slow-medium -4; @other impact-medium-soft -4",
    "c3": "0 time-clock -12 dur=2.4; @dress foley-fabric-slide -4; @officer foley-fabric-touch -4; @invent foley-paper-slide -4; @invent+9 foley-paper-slide -5 p=1.05; @invent+18 foley-paper-slide -5 p=.95; @invent+27 foley-paper-touch -4; @invent+36 money-coin-drop -9; @invent+45 foley-metal -30",
    "c8": "4 mechanical-latch-heavy -3; 9 mechanical-latch-heavy -4 p=1.05; 14 foley-wood-slide -6; @top-3 foley-paper-slide -2; @secret impact-heavy-soft -4; @greece-3 whoosh-fast-soft -4; @greece+5 impact-medium-firm -4",
    "c9": "0 waves +0 dur=2.5; 4 flood -11 dur=1.6; 6 groan -9 p=.5; 0 wind -9 dur=2.5",
    "c10": "0 waves -2 dur=1.5; 3 gulls -8 pan=.5; 8 foley-wood-touch -8",
    "c11": "4 foley-paper-slide -3 pan=-.4; @german-8 foley-paper-slide -3 pan=-.3; @german-6 whoosh-fast-medium -8; @german+2 foley-paper-touch -2 pan=-.1; @spies+4 foley-paper-slide -3; @spies+6 whoosh-fast-medium -8 p=1.1; @spies+14 foley-paper-touch -2 pan=.1; @hitler-7 foley-paper-slide -3 pan=.2; @hitler-5 whoosh-fast-medium -8 p=1.2; @hitler+3 foley-paper-touch -1 pan=.3; @hitler+4 impact-deep-soft -4",
    "c12": "0 truck +0 dur=2.7 p=.7; 0 idle -4 dur=2.7 p=.6; 4 clunk -12 p=.6; 18 clunk -13 p=.6; 32 clunk -13 p=.6; 46 clunk -13 p=.6",
    "c14": "0 waves +0 dur=4.5; 0 idle -9 dur=4.4 p=.8; 6 shiphorn -8 p=.8; @hundred cinematic-drum-big -5; @landed cinematic-drum-big -6",
    "c16": "0 waves -1 dur=2.9; 0 wind -8 dur=2.9",
    "c17": "0 birds -6 dur=5.6; 0 wind -8 dur=5.6; @glyndwr:0 writing-chalk-write -12 dur=1",
    "c18": lad(20, 44, 1.45) + "; @paper foley-paper-slide -4",
    # ------------------------------------------------ the Donation
    "n1": "0 choir -8 dur=3.3; 0 perc_bell -10 p=.6; @special shimmer-medium-soft -5; 40 foley-fabric-slide -10",
    "n4": "0 choir -12 dur=5.2; 20 whoosh-slow-soft -6; @rome impact-heavy-soft -3; @rome pop-medium-in -6; @italy transform-fill -4; @whole transform-fill -3 p=.85; @half shimmer-medium-bright -7",
    "n6": "0 choir -13 dur=3.2; @waved foley-paper-slide -2; @waved+8 foley-paper-slide -3 p=1.1; @waved+16 foley-paper-slide -4 p=.95; @kings murmur -8 dur=1",
    "n7": "0 fire -13 dur=4.6; 0 time-clock -12 dur=3; 10 foley-paper-slide -6; @lorenzo foley-fabric-slide -8; @terrible writing-pen-write -3 dur=.9; @terrible bass-808-short -7",
    "n12": "0 whoosh-slow-soft -6; 18 foley-fabric-slide -7",
    "n13": "0 whoosh-slow-medium -5; @country impact-deep-soft -4 pan=-.3; @hitler impact-deep-soft -3; @europe impact-deep-soft -2 pan=.3; 78 riser-1s-strong -6",
    # ------------------------------------------------ you
    "z1": "0 drum_roll -9 dur=2.1; 6 foley-fabric-slide -7",
    "z2": "0 drum_roll -8 dur=1.7; @ready riser-1s-strong -8; 38 whoosh-fast-hard -3",
    "z3": "0 cinematic-slam-big -5; 3 swipe-slow-firm -5; 12 swipe-medium-soft -6; 24 swipe-medium-soft -7 p=1.1; @agree click-button-firm +0; @agree+2 notification-success-soft -1; @conditions pop-medium-in -9",
    "z4": "0 murmur -8 dur=6.4; @invented digital-power-up -5; @network digital-blip-clear -6; 60 typing -9 dur=2.4;" + ";".join(f"@sign{-4 + q * 3:+d} pop-small-in -8 p={1 + .05 * q:.2f} pan={(-1) ** q * .07 * q:.2f}" for q in range(8)),
    "z8": "@clicked+2 click-button-firm +1; @clicked+4 notification-success-soft -3",
    "z9": "0 time-clock -11 dur=1.6; 2 foley-paper-slide -4; @fake impact-heavy-hard -3; @fake foley-wood-touch -2",
    "z10": "0 waves -4 dur=2; @fake pop-large-in -4; @fake+4 thunk -4; 3 gulls -9",
    "z11": "0 waves -1 dur=1.8; 2 groan -8 p=.5; 4 digital-blip-subtle -5 p=.7; 26 digital-blip-subtle -6 p=.7",
    "z12": "2 whoosh-medium-soft -5; @one+3 click-button-firm +2; @one+5 impact-deep-soft -3; @thumb notification-success-soft -4",
    "z13": rep("{0} click-button-firm -7 p={x} seed={i}".replace("{x}", "1.1"), range(4, 90, 6)) + "; 0 bass-rumble-long -11 dur=3.8; 0 whoosh-slow-medium -6; " + rep("{0} pop-small-in -9 seed={i}", range(7, 90, 6)),
    "z14": "0 whoosh-slow-soft -6; @ever celebration-confetti -6; @close celebration-applause-small -5",
    "z15": "0 vscratch -6; @one:0 foley-fabric-slide -7; @thing tone-ding-high -8",
    "z16": "0 foley-fabric-slide -8; @agreed-3 foley-paper-slide -4; @subscribe-1 swish-medium -5; @subscribe+1 click-button-firm +0; @subscribe+7 tone-ding-high -2",
    "z17": "0 foley-fabric-slide -8; @terms-5 foley-paper-slide -2; @terms sting-playful-short -6; 36 foley-paper-touch -7",
    # ------------------------------------------------ extra sounds in some flat inserts
    "h3": "0 vscratch -5", "h8": "0 cinematic-drum-big -6", "d1": "0 cinematic-drum-big -7; 6 thunder -14 dur=1.6", "t7": "0 mechanical-shutter-light -5", "t8": "0 mechanical-shutter-light -5",
    "p12": "0 mechanical-shutter-heavy -3", "k3": "0 cinematic-drum-big -5", "s13": "@forty cinematic-slam-big -4", "z7": "0 cinematic-drum-massive -4; @notice crickets -5 dur=.9", "m20": "0 bass-rumble-long -9 dur=3; @big impact-deep-hard -3",
    "c1": "0 bass-rumble-long -11 dur=5", 
    # ------------------------------------------------ story shots that were flat before
    "n2": "0 choir -12 dur=3.3; 6 foley-paper-slide -4; @constantine foley-fabric-slide -7; @constantine shimmer-medium-soft -9",
    "n9": "0 fire -13 dur=3.4; @wrong-2 writing-marker-tick -1; @wrong+3 writing-marker-tick -2 p=1.05; @wrong+8 writing-marker-tick -2 p=.95; @wrong+13 writing-marker-tick -2 p=1.1; @words+4 writing-marker-draw -3 dur=.4; @words+10 pop-small-in -5; @wrong:1 bass-808-short -8",
    "n11": "0 choir -14 dur=4; 0 whoosh-slow-soft -9; @four-4 clunk -7 pan=-.2; @hundred-4 clunk -7 p=1.06; @years-4 clunk -7 p=1.12; @after-4 clunk -6 p=1.18; 62 writing-pen-write -3 dur=1.4",
    "k4": "0 birds -6 dur=3; @english-4 whoosh-medium-soft -4; @english-3 pop-medium-in -4; @english+5 foley-fabric-slide -5; @english foley-glass-touch -7 p=1.3; @english+3 tone-ding-high -9",
    "k6": "0 whoosh-medium-medium -6;" + ";".join(f"@hundreds+{2 + round(2.6 * q)} foley-paper-touch -4 p={1 + .03 * (q % 5):.2f} pan={(-1) ** q * .06 * (q % 6):.2f} seed={q}" for q in range(15)) + "; @hundreds+4 foley-paper-slide -4; @hundreds+20 foley-paper-slide -5 p=1.1",
    "k11": "0 hum -13 dur=5.4; 0 mechanical-switch-heavy -5; @scientists+8 swish-soft -5; @scientists+22 swish-soft -5 pan=.3; @dawson-16 swish-soft -5 pan=-.2; @dawson-4 mechanical-switch-heavy -2; @dawson-3 impact-heavy-soft -3; @dawson bass-808-short -6; @himself-2 impact-medium-firm -3",
    "c13": "0 beep -11 p=1.2 dur=.2; 5 beep -11 p=1.2 dur=.2; 10 beep -11 p=1.2 dur=.35; 17 beep -12 p=1.2 dur=.2; @gets foley-paper-slide -3; @mincemeat-10 whoosh-medium-soft -6; @mincemeat-2 keyboard-typing-steady-short -8 dur=.8; @rod-2 keyboard-typing-steady-short -8 dur=.8; @rod props-splash -4; @rod+22 bubbles_ -10",
    "c6": "@love+6 foley-paper-touch -1; @love+9 shimmer-short-soft -7; @love+14 pop-small-bubble -7; @love+19 pop-small-bubble -8 p=1.1; @theatre+2 foley-paper-touch -1 p=1.2; @theatre+8 foley-paper-touch -1 p=1.3",
    "s7": "0 birds -9 dur=2.5; 0 time-clock -12 dur=4.4; @spaghetti foley-glass-touch -7 p=1.3; @exotic pop-small-bubble -7; @can+2 impact-medium-firm -2; @can+2 clunk -4 p=1.3",
    "t6": "0 wind -11 dur=3.6; 0 mechanical-ratchet-heavy -10 p=1.2; @toured-4 move-spin -5; @toured+6 clunk -10 p=1.2; @toured+13 clunk -10 p=1.3; @toured+21 clunk -10 p=1.2; @toured+28 clunk -10 p=1.3; @eighty-6 pop-large-in -4",
    "p4": "0 whoosh-medium-soft -6; @europe-4 pop-medium-in -4;" + ";".join(f"@europe+{2 * q + 3} foley-paper-touch -6 seed={q}" for q in range(0, 9, 2)) + ";" + ";".join(f"@swap{3 * q - 2:+d} swish-soft -5 p={1 + .03 * q:.2f} pan={.3 - .08 * q:.2f}" for q in range(9)) + "; @america-6 pop-medium-in -4; @america money-coin-drop -4",
    "p13": "0 murmur -4 dur=1.6; 0 whoop -9; @ponzi+1 impact-heavy-hard +0; @ponzi+1 cinematic-slam-big -5; @scheme+3 impact-heavy-hard -1; @scheme+3 rubble -14 dur=.5; 12 money-notes -5",
    "m10": "0 whoosh-medium-soft -7; @guidebook-3 swish-soft -5; @guidebook+2 impact-heavy-hard -1; @guidebook+2 foley-wood-touch -1; @three-2 doorcreak -14 p=1.6 dur=.5; @three+6 foley-paper-slide -2; @three+14 foley-paper-slide -3 p=1.1; @three+22 foley-paper-slide -3 p=1.2; @three+8 pop-medium-in -5",
    "m21": "0 whoosh-medium-soft -5; 0 murmur -8 dur=3.4; 0 cart -13 dur=3.4; @moved pop-medium-in -5; @moved+3 foley-fabric-slide -5; @tried money-coin-drop -4; @tried+9 whoop -10",
    "z6": "0 mechanical-ratchet-light -10 dur=.8; 0 foley-wood-slide -8; @first pop-medium-in -4; @first+3 tone-ding-high -7",
    "d16": "@monk choir -9 dur=1.6; @monk perc_bell -14 p=.7; @college-8 whoosh-slow-medium -4; @college-8 groan -12 p=.8 dur=.7; @college+5 pop-medium-in -5; @college+10 writing-chalk-write -5 dur=.5",
    "o13": "0 birds -5 dur=3.6; 0 wind -12 dur=3.6; 8 foley-glass-touch -8 p=1.3; @idea pop-medium-in -4; @idea+2 vscratch -13",
}
MAN["k2"] = MAN["k2"].replace("; @ape+5 bone -20", "")
MAN["c3"] = MAN["c3"].replace("; @invent+45 foley-metal -30", "")
MAN = {k: v.replace(";;", ";") for k, v in MAN.items()}

OFF_AUTO = {}
ALIAS = {"tick": "digital-blip-subtle", "whoosh": "whoosh-fast-soft", "pop": "pop-small-in", "scribble": "writing-scribble", "type": "keyboard-typing-steady-short", "sneak": "foley-wood-slide",
         "chalk": "writing-chalk-write", "bills": "money-notes", "spin": "move-spin", "monkey": "laugh", "sparkle": "shimmer-short-sparkle", "scroll": "swipe-medium-soft", "marker": "writing-marker-write",
         "ding": "tone-ding-high", "print": "foley-paper-slide"}


def flat(s, C, add):
    """sounds of what is drawn in a flat insert; C = its rows [what, time, text, x, options]"""
    last = {}
    for w, t0, tx, x, o in C:
        t0 = max(0.0, t0)
        if last.get(w, -9) > t0 - 0.05:
            continue
        last[w] = t0
        pan = 0.0 if x is None or w == "sfx" else max(-0.5, min(0.5, (x - 960) / 1920))
        sz = o.get("size") or 60
        if w == "sfx":
            add(t0, ALIAS.get(tx, tx), (o.get("db") or 0) - (2 if tx == "tick" else 0), (x or 0) / 100, o.get("dur"), o.get("p") or 1.0, pr=2)
        elif w in ("text", "labt"):
            if t0 < 0.01 and sz < 150:
                continue
            add(t0, "pop-small-in" if sz < 80 else "pop-medium-in" if sz < 150 else "pop-large-in", -2, pan)
            if sz >= 200:
                add(t0, "impact-medium-soft", -3, pan)
        elif w == "slam":
            add(t0, "impact-heavy-hard", 0, pan, pr=3)
            add(t0, "impact-deep-soft", -5, pan, pr=3)
        elif w == "stamp":
            add(t0, "impact-heavy-hard", -1, pan, pr=3)
            add(t0, "foley-paper-touch", 0, pan, pr=2)
        elif w == "arrow":
            add(t0, "swish-soft", 0, pan)
            add(t0 + 0.16, "impact-light-firm", 0, pan)
        elif w == "marker":
            d = o.get("d") or 0.3
            add(t0, "writing-marker-draw", 0, pan, max(0.22, d), 1.0 if d > 0.3 else 1.25)
        elif w == "cross":
            add(t0, "writing-marker-tick", 1, pan)
        elif w == "note":
            add(t0, "writing-marker-write", 1, pan, max(0.35, min(1.2, o.get("d") or 0.6)), pr=2)
        elif w == "cap":
            add(t0, "swipe-fast-soft", -3, 0, pr=0.6)
        elif w in ("lab", "tag"):
            add(t0, "pop-small-bubble", -2, pan, pr=0.8)
        elif w == "count":
            d = o.get("d") or 0.8
            add(t0, "data-countup-short" if d < 0.75 else "data-countup-medium" if d < 1.4 else "data-countup-long", 0, pan, d, pr=2)
        elif w == "bubble":
            add(t0, "pop-large-bubble", -1, pan, pr=2)
        elif w in ("sheet", "print"):
            add(t0, "foley-paper-slide", -1, pan, pr=2)
            add(t0 + 0.12, "foley-paper-touch", -1, pan)
        elif w == "prop":
            how = tx.split(":")[-1]
            add(t0, "impact-light-firm" if how == "drop" else "swish-soft" if how == "slide" else "pop-medium-in", -1, pan)
        elif w == "msg":
            add(t0, "notification-message-out-soft", 0, pan, pr=2)
        elif w == "tr":
            add(t0, {"flash": "mechanical-shutter-heavy", "red": "impact-deep-hard", "punch": "whoosh-fast-hard"}.get(tx, "whoosh-fast-medium"), -4, 0, pr=2)
