"""Sounds of the action in every shot of video 4. Same language as v3/events3.py:
  "frame|@word[:k][+-frames] sound [dB] [pan=] [dur=] [p=] [seed=]; ..." """
import sfx4  # noqa: F401  (registers the new sounds)


def rep(fmt, xs):
    return ";".join(fmt.format(x, i=i, x=x) for i, x in enumerate(xs))


def feet(a, b, d=13, db=-3, pan=0.0, snd="knock1", p=1.0, dp=0.05):
    """footsteps from frame a to b"""
    o, k = [], 0
    while a <= b:
        o.append(f"{a} {snd} {db:+.1f} pan={pan} p={p + (dp if k % 2 else -dp):.2f} seed={k % 5 + 1}")
        a += d
        k += 1
    return ";".join(o)


step = lambda a, b, d=13, db=-9, pan=0.0: feet(a, b, d, db, pan, "foley-wood-touch", 0.8)  # noqa: E731
grass = lambda a, b, d=13, db=-9, pan=0.0: feet(a, b, d, db, pan, "crunch", 1.1)  # noqa: E731
snow = lambda a, b, d=13, db=-6, pan=0.0: feet(a, b, d, db, pan, "crunch", 0.85)  # noqa: E731

MAN = {
    # ------------------------------------------------ hook: one long fall
    "hk_sky": "0 plane +2 dur=4.0; 56 riser-1s-soft -5; @breaks+3 explode +8; @breaks+3 metal +3; @breaks+4 cinematic-slam-big -4; @breaks+6 rush -2 dur=2.0; @breaks+14 metal -5 p=.7 pan=.4",
    "hk_fall": "0 rush +1 dur=5.4; 8 groan -3 p=.7; 52 groan -5 p=.6 pan=.3; 70 whoosh-slow-soft -4 pan=-.4; 100 whoosh-slow-medium -4 pan=.4; @no bass-808-short -4",
    "hk_down": "0 rush +3 p=1.12 dur=2.9; 6 riser-2s-strong -4; 2 foley-paper-slide -8; 44 whoosh-fast-hard -2; 57 cinematic-drum-massive -2",
    "hk_live": "0 wind +4 dur=2.2; @live heart -5; 14 foley-fabric-slide -10",
    "hk_coin": "0 reverse-whoosh-short-soft -9; 2 coinflip -2; @luckiest-1 shimmer-medium-soft -3; @or-2 coinflip p=.92; @or-1 swish-medium -1; @unluckiest+3 meow -2; @unluckiest+2 bass-808-short -6; 104 meow -9 p=.85 pan=.3",
    "in_lad": ";".join(f"{3 + i * 6.4:.0f} thunk {-9 + i * 0.35:+.1f} p={0.80 + 0.055 * i:.2f} pan={min(.6, -.3 + .09 * i):.2f} seed={i + 1};{5 + i * 6.4:.0f} rubble -17 dur=.6 p={0.9 + 0.03 * i:.2f}" for i in range(11)) + ";84 whoosh-slow-soft -5; 24 shimmer-short-soft -7;" + step(6, 60, 13, -12),
    "in_car": "2 foley-fabric-slide -8; @died flat -6 dur=1.0; @then+9 pull -11 dur=.5; @then+10 impact-heavy-hard -2; @then+10 clunk; @won+4 celebration-popper -3; @won+4 celebration-confetti -6; @car whoop -4; @car+2 jackpot -5",
    "in_fun": "0 birds -4 dur=2.8; 3 foley-wood-slide -6; 8 foley-wood-touch -4; @woke-2 doorcreak -2 p=1.2; @woke-1 whoosh-fast-medium -3; @woke knock1 -3; @up+1 pop-large-bubble -5; @up+8 clunk -4 pan=.4; @up+3 pop-large-out -8 pan=-.5; @up+5 pop-large-out -9 p=1.15 pan=.5; @funeral crow -9 pan=.4",
    "in_rng": "0 crickets -3 dur=3.3; 2 thunder -7 dur=2.0; 32 zapp -3; 53 zapp -2 p=1.08 seed=2; 34 pop-large-out -10; 55 pop-large-out -10 p=1.2; 60 fire -8 dur=.9",
    "in_top": "0 wind -1 dur=3.7; 4 riser-2s-soft -8; 52 shimmer-long-sparkle -5; 30 foley-fabric-slide -9 p=.7; 60 foley-fabric-slide -10 p=.8 pan=.2",
    # ------------------------------------------------ clover, lightning, Bill Morgan
    "cl_start": "0 birds -2 dur=2.8; 9 foley-fabric-slide -8 pan=-.2; @with+2 tone-ding-high -7; @clover shimmer-short-soft -5",
    "cl_field": "0 birds dur=4.5; 4 swish-soft -7; 22 swish-soft -8 pan=.4; @four-1 tone-ding-high -3; @four shimmer-medium-sparkle -4",
    "cl_bolt": "0 wind -1 dur=6.1; 0 thunder -8 dur=2.4; 10 rain -2 dur=5.7; @lightning+2 zapp -1 pan=-.4; @lightning+8 rubble -8 pan=-.4; @one:0 zapp -3 pan=.4 p=1.05 seed=2; 134 thunder -9 dur=2",
    "cl_rem": "1 foley-paper-slide -4; 6 impact-light-soft -3; 40 swish-soft -5",
    "bl_lad": "4 riser-1s-soft -9; 14 truck +2 dur=2.4; 15 pop-large-in -7; 40 truck -3 dur=2.0 p=1.15; 62 idle -4 dur=1.7; 52 shimmer-short-soft -10",
    "bl_ecg": ";".join(f"{f} beep" for f in (4, 15, 26, 37)) + "; @stopped+1 flat -1 dur=3.6; @stopped+1 bass-808-short -4; 66 time-clock -5 dur=1.2; @clinically impact-deep-soft -3; 4 heart -9; 15 heart -9; 26 heart -9",
    "bl_bed": "2 foley-fabric-slide -5; 6 beep -5; 20 beep -6; @woke-2 foley-fabric-slide -4 p=1.2; @woke shimmer-short-bright -6; @woke+10 beep -7 p=1.1; 60 beep -8 p=1.1",
    "bl_card": "0 props-shop-bell -4; 3 foley-paper-slide -2; @scratch-1 money-card-tap -2",
    "bl_car": "1 whoosh-fast-medium -4; 11 impact-heavy-hard -1; 11 clunk -1; 13 celebration-popper -2; 14 celebration-confetti -5; 13 whoop -5; 15 jackpot -4",
    "bl_tv": "0 murmur -2 dur=5.6; 3 mechanical-switch-light -4; 1 beep -7 p=1.5; @asked foley-fabric-slide -8; @act foley-paper-slide -7; @big mechanical-shutter-heavy -5",
    "bl_scr": "@scratched-22 scratch -1; @scratched-2 scratch p=1.06 seed=2; @scratched+18 scratch p=.96 seed=3; 2 foley-paper-touch -4; @went mechanical-latch-light -5; @quiet time-clock -8 dur=.9; 0 murmur -9 dur=3.0",
    "bl_250": "@fifty-6 riser-1s-soft -7; @thousand-6 cinematic-drum-big -5; @thousand celebration-applause-small -5; @thousand money-coins-pour -5; @thousand+3 shimmer-medium-bright -5; @he:0+1 vscratch -8; 80 heart -8; 97 heart -8",
    # ------------------------------------------------ Joan
    "jo_lad": "@four-3 swish-soft -4;" + ";".join(f"@four+{5 + 5 * k} foley-paper-touch p={1 + .08 * k:.2f} pan={-.3 + .2 * k:.1f};@four+{6 + 5 * k} tone-step-{k + 1} -6" for k in range(4)) + "; 40 props-shop-bell -9; 1 birds -8 dur=2.5",
    "jo_tx": "2 foley-paper-slide -4;" + ";".join(f"@four+{8 * k} writing-marker-tick +1 p={1 + .06 * k:.2f};@four+{8 * k} tone-step-{k + 1} -5" for k in range(4)) + "; @twenty celebration-confetti -6; @twenty+2 money-coins-pour -4",
    "jo_zero": ";".join(f"@four{-4 + 4 * k:+d} foley-paper-touch -2 p={1 + .07 * k:.2f}" for k in range(4)) + ";@one-11 thunk -4;" + ";".join(f"{88 + 3.4 * k:.0f} pop-small-in {-9 + .1 * k:+.1f} p={0.85 + 0.028 * k:.2f} pan={-.5 + .04 * k:.2f}" for k in range(24)) + "; @septillion bass-808-medium -4; @zeros impact-medium-soft -5;" + step(110, 196, 13, -10),
    "jo_phd": "0 writing-chalk-write dur=1.6; 40 writing-chalk-write -2 dur=.9 seed=2; @phd-4 whoosh-fast-soft -4; @phd+5 pop-medium-in -2; @phd+8 shimmer-short-soft -7",
    "jo_80k": "@four foley-paper-touch; 2 foley-paper-slide -6; 40 foley-paper-slide -1 dur=1; 52 swipe-slow-soft -4 dur=1.0; 70 foley-paper-slide -2 p=.85; 88 rubble -13 dur=1; 96 riser-1s-soft -7; @eighty impact-heavy-soft -2; @eighty foley-paper-slide p=.8; 126 foley-paper-touch -4 pan=.4; 133 foley-paper-touch -6 pan=-.4",
    "jo_home": "0 writing-pencil-write dur=1.6; 38 writing-pencil-write -2 dur=.9 seed=2; @homework impact-heavy-hard -2; @homework+1 foley-paper-touch",
    # ------------------------------------------------ Timothy Dexter (painted)
    "dx_meet": "0 birds -5 dur=3; @homework foley-paper-touch -4; @meet-2 whoosh-medium-soft -4; @timothy pop-large-in -5; @dexter+3 celebration-popper -8; @america gulls -4 pan=.4; 116 waves -4 dur=2.6;" + step(68, 104, 11, -10),
    "dx_old": "@savings-3 props-box-open -5; @savings+4 foley-paper-slide -2; @dollars foley-paper-slide -1 p=.9; @dollars-6 impact-light-soft -5; 104 foley-paper-touch -4; 112 foley-paper-touch -5 p=1.1; @worthless props-drip -6; @worthless+5 tone-ding-low -7; @laughed-2 laugh +3; @laughed+4 laugh -1 seed=3 p=1.12",
    "dx_rich": "@government-1 march -7 dur=1.0; @exchange-3 money-notes -9; @exchange+4 money-coin-stack -1; 52 money-coins-pour -5; @rich-2 celebration-popper -4; @rich jackpot -3; @rich+2 money-coins-pour",
    "dx_whis": "2 crickets -5 dur=4; 8 foley-fabric-slide -8; @jealous groan -9 p=1.4; @started murmur +2 dur=1.6; 70 murmur +1 dur=1.5 p=1.2 seed=2; @terrible crow -7 pan=.4; @advice laugh -6 p=.9 seed=4",
    "dx_warm": "0 waves -2 dur=7.1; 6 gulls -3 pan=-.4; @bed mechanical-latch-light -3; 44 pop-medium-bubble -4; @so shiphorn -10 p=1.5; @did props-splash -4; @did+6 mechanical-slider-light -5; @ladles-2 mechanical-latch-light; @ladles+6 props-splash -3 p=.8; @ladles+14 bubbles_ -2; @molasses pop-large-bubble -4; @molasses+8 money-coins-pour -3; @molasses+4 shimmer-short-bright -7",
    "dx_coal": "@sell pop-medium-bubble -4; @coal:0 foley-wood-slide -7; @the:0 birds -6 dur=2; @coal:1 rubble -4; 86 rubble -8 p=1.2; @did waves -1 dur=3.4; @his gulls -2 pan=.5; @ship shiphorn -5; @arrived impact-heavy-soft -5; @arrived+3 foley-wood-slide -3 p=.7; @strike-2 murmur +5 dur=1.2; @strike knock1 -2; @strike+4 knock1 -3 p=1.1; @strike+2 money-register -1",
    "dx_cats": "0 waves -5 dur=5.5; 3 pop-medium-in -4; 7 pop-medium-in -4 p=1.1; 11 pop-medium-in -4 p=1.2; @stray meow -1; @cats meow -4 p=1.2 pan=-.3 seed=2; 48 meow -7 p=.85 pan=.2 seed=3; @warehouses+4 squeak pan=.5; 70 squeak -1 pan=.3 seed=2; @rats+1 meow +1 p=1.35 seed=4; @rats+2 whoosh-fast-medium -4 pan=-.2; @rats+6 swish-medium -3; @rats+10 swish-medium -4 p=1.1 pan=.2; 92 squeak pan=.5 p=1.2 seed=3; 96 meow -5 p=1.3 pan=.6; @sold impact-heavy-hard -3; @sold+3 money-coins-pour -2; @out money-register -2",
    "dx_fun": "0 perc_bell -9 p=.6; 14 perc_bell -11 p=.6; @own foley-wood-touch -4; 30 doorcreak -5; @see foley-wood-slide -6; @see+3 squeak -9 p=.7; @three murmur +4 dur=2.6; @three march -6 dur=2.0; 96 murmur +2 dur=1.3 p=.9 seed=3",
    "dx_wife": "0 murmur dur=1.5; @angry-3 doorcreak -2 p=1.3; @angry clunk -2; @because pop-large-in -5; @crying pop-large-bubble -2; @crying+2 groan -9 p=1.7; @enough laugh -4 seed=2",
    # ------------------------------------------------ Maggie Dickson (painted)
    "mg_lad": "2 stone -5 dur=1; @nobody+4 knock1; @nobody+10 knock1 p=1.04; @nobody+16 knock1 p=.98; @maggie+6 knock1 +2 p=.8; @maggie+12 knock1 +2 p=.84; @maggie+18 knock1 +2 p=.78; @maggie+7 pop-large-out -5; 26 foley-wood-touch -6;" + step(30, 60, 12, -10),
    "mg_1724": "0 perc_bell -8 p=.5; 30 perc_bell -11 p=.5; 2 murmur -1 dur=3.0; 30 crow -10 pan=.4; @sentenced+8 knock1 +1 p=.8; @sentenced+13 knock1 p=.8; @death impact-deep-soft -4; @hanged droll -6 dur=1.3; @crowd murmur +4 dur=1.0; 140 cinematic-drum-massive -5",
    "mg_road": "0 cart +1 dur=3.9; 4 crow -9 pan=-.5; 52 crow -11 pan=.5 p=1.1; 0 wind -5 dur=3.9; 30 groan -10 p=2.0 pan=-.4;" + rep("{0} crunch -10 pan=.3 seed={0}", (6, 20, 34, 48, 62, 76, 90)),
    "mg_inn": "0 cart -3 dur=1.0; @an foley-glass-touch -3; @inn murmur +4 dur=2.6; @been foley-glass-touch -4 p=1.1; @long+4 foley-glass-touch -2 p=.9; 48 props-drip -7; @day groan -8 p=1.6",
    "mg_knock": "0 crickets -4 dur=3; 36 wind -6 dur=3; @knock knock1 +0 p=.85; @knock+6 knock1 +0 p=.88; @knock+17 knock1 +1 p=.82; @knock+23 knock1 +1 p=.86; @knock+3 pop-medium-out -5 pan=-.4; @lid+1 doorcreak -1; @lid+2 foley-wood-slide -2 p=.7; 120 heart -4; @sits-4 whoosh-fast-medium -4; @sits-2 clunk; @sits+2 pop-large-bubble -4; @sits+4 sting-playful-short -7; @mourners whoosh-fast-soft -5 pan=-.4; @mourners+4 whoosh-fast-soft -5 pan=.4; @run steps -1 dur=1.0 p=1.5; @run+4 foley-wood-touch -4 pan=.5",
    "mg_law": "@problem foley-paper-slide -3; 2 knock1 -2 p=.85; 8 knock1 -3 p=.85; 34 writing-scribble -9 dur=.6; @sentenced:0+14 writing-marker-tick +1; @hanged writing-marker-tick +1 p=1.06; @hanged+22 writing-marker-tick p=.9; @hanged+23 tone-ding-low -6; @nobody+2 foley-paper-slide -1; @nobody+6 swipe-fast-firm -4; @punish celebration-popper -6; @punish+6 whoop -5; @twice groan -9 p=1.5",
    "mg_home": "0 birds dur=3.4; @lived data-countup-medium -3 dur=1.1; @years tone-ding-high -5;" + grass(4, 80, 11, -9),
    "mg_pub": "0 murmur +1 dur=5; @pub mechanical-latch-light -7 p=.6; @named foley-glass-touch -3; 48 swish-soft -6; @the:1 wind -4 dur=2; @hanged choir -12; @hanged+2 shimmer-short-soft -6; @hanged+8 foley-glass-touch -1 p=1.1",
    # ------------------------------------------------ Violet Jessop
    "jp_lad": "0 birds -8 dur=3; 30 foley-paper-slide -8; @cheated stone -6 dur=.9; 78 shiphorn -8 pan=.3; @violet pop-medium-in -5; 60 riser-1s-soft -10",
    "jp_oly": "0 waves +3 dur=7; 4 gulls pan=-.5; 60 gulls -3 pan=.5 seed=2; 16 shiphorn -6; @crashed-12 shiphorn -8 p=1.3 pan=.5; @crashed+8 metal +2; @crashed+8 cinematic-metal-big -4; @crashed+9 impact-deep-hard -1; @crashed+12 props-splash -2; @warship groan p=.7",
    "jp_tit": "0 waves +2 dur=10.2; 10 gulls -4 pan=.5; 70 shiphorn -8; 96 gulls -6 pan=-.5 seed=3; @titanic-2 cinematic-drum-big -5; 186 wind -5 dur=2.4",
    "jp_ice": "0 waves dur=1.6; 0 wind +1 dur=1.6; @iceberg-3 groan -1 p=.6; @iceberg cinematic-drum-massive -3; @iceberg metal -5 p=.75",
    "jp_baby": "0 waves +2 dur=6.4; 0 wind -4 dur=6.4; 12 foley-wood-touch -5; 46 foley-wood-slide -7 p=.7; @handed foley-fabric-slide -5; 104 shimmer-short-soft -9; 60 groan -9 p=.6 pan=.5",
    "jp_brit": "0 waves +2 dur=7.4; 20 shiphorn -9; 60 gulls -5 pan=-.4; @mine-10 tick -2; @mine-5 tick -1; @mine+6 explode +7; @mine+6 cinematic-slam-big -5; @mine+8 burst -4; @mine+12 metal -4 p=.8",
    "jp_prop": "0 waves +3 dur=8.6; 0 chug -4 dur=4.2 p=.7; 90 chug -5 dur=4 p=.75; @giant riser-2s-soft -6; @jumped whoosh-medium-medium -3; @jumped+17 props-splash +2; @jumped+18 bubbles_ +2; @hit impact-medium-firm -3; @dragged+2 props-splash -1 p=1.1; @alive foley-fabric-slide -4; @alive-4 shimmer-short-bright -7",
    "jp_three": "2 stone -6 dur=.8; 9 stone -6 dur=.8 p=1.05; 16 stone -6 dur=.8 p=1.1; @then swish-soft -4;" + step(76, 126, 11, -5) + "; @work props-doorbell -9; @sea shiphorn -9 p=1.2; @sea waves -3 dur=1.2",
    "jp_train": "0 gulls -3 pan=-.4; 0 waves -3 dur=3.8; @boarding pop-large-out -5;" + rep("{0} knock1 -7 p=1.3 pan=.3 seed={0}", (42, 47, 53, 58, 64, 69, 75)) + "; @take trainwhistle -1; @take+3 chug -1 dur=1.4",
    # ------------------------------------------------ Roy Sullivan
    "rs_rem": "0 foley-paper-slide -4; 4 vrewind -8; @lightning thunder -8 dur=2",
    "rs_meet": "0 birds dur=3; 60 wind -4 dur=3; 90 thunder -6 dur=2.2; @struck zapp; @struck+4 pop-large-out -8; @struck+10 fire -6 dur=1.6; @survived tone-ding-high -5; @survived+1 whoop -8",
    "rs_seven": "0 crickets -5 dur=4;" + ";".join(f"{h} zapp {-5 + .35 * k:+.1f} p={0.94 + 0.045 * k:.2f} seed={k + 1} pan={(-.3, .3)[k % 2]}" for k, h in enumerate((6, 20, 46, 60, 70, 80))) + "; 91 zapp -1 seed=8",
    "rs_hair": "0 zapp -3 seed=3; 2 fire +5 dur=2.1; 14 whoosh-fast-soft -6; 30 swish-medium -6;" + feet(4, 50, 7, -7, 0, "crunch", 1.2),
    "rs_cloud": "0 rev -3 dur=1.6; 16 truck +1 dur=5.6 p=1.35; 0 rain -4 dur=6.8; 26 zapp -6 pan=.3; 8 thunder -8 dur=2; @he:2-34 zapp -5 pan=-.2 seed=4; @he:2+10 drill -11 dur=.6 p=1.5; @the:1+4 pop-medium-out -4; @followed whistle -4; 150 thunder -11 dur=1.6 p=1.3",
    "rs_boss": "0 crickets -4 dur=6.3; @lightning+1 thunder +1 dur=3.5; @lightning+15 thunder -4 seed=2 dur=3; @boss:1+4 swish-soft -5; @see+4 whoosh-fast-soft -4 pan=-.4;" + grass(4, 44, 13, -8) + ";" + feet(130, 152, 6, -6, -.5, "crunch", 1.2),
    "rs_fish": "0 birds -3 dur=2.4; 2 bubbles_ -7; 8 props-drip -6; @hit zapp +1 seed=5; @hit+4 props-splash -4; @hit+10 fire -7 dur=1; 44 props-drip -5",
    "rs_bear": "0 crickets -5 dur=5; @bear-8 growl +2; @met cinematic-drum-big -9; @hit-4 swish-hard -2; @hit+4 knock1 +3 p=.8; @hit+5 pop-large-out -5; @hit+9 growl -5 p=1.5; @stick+2 steps -3 dur=.9 p=1.3 pan=.4; @stick+9 rubble -9 dur=.6 pan=.5;" + grass(4, 40, 12, -9) + ";" + grass(26, 62, 9, -3),
    "rs_guin": "0 foley-card-slide -4; 26 mechanical-latch-light -5; " + "40 celebration-applause-small -7; @honestly+6 foley-wood-touch -6; @honestly+24 foley-wood-touch -6 p=1.1; @luck:0 tone-ding-high -4; @bad tone-ding-low -3; 146 thunder -10 dur=1.4 p=1.2",
    # ------------------------------------------------ Vesna: quiet
    "vs_back": "0 plane dur=4.9; @falling whoosh-slow-soft -5; 60 wind -4 dur=2.4",
    "vs_list": "0 foley-paper-slide -4; 40 foley-paper-touch -6; @vesna:1 writing-pencil-write -2 dur=.7",
    "vs_map": "0 plane -4 dur=2.6; @explosion explode +4; @explosion bass-808-short -3; 62 wind dur=3.6",
    "vs_cart": "0 rush -5 dur=3.6; 10 mechanical-slider-light -3 dur=.9; @pinned+1 clunk; @pinned+2 impact-medium-firm -4; @pinned+4 foley-glass-touch -6; 44 groan -5 p=.7",
    "vs_slope": "0 rush -3 dur=1.8; 2 crash -8 p=.8; 12 crunch +3 p=.6; 18 crunch +2 p=.7 pan=.4; 26 crunch +1 p=.65 pan=-.4; 6 cinematic-drum-big -6; 10 rubble -1 dur=1.4 p=.7; 40 wind +1 dur=1.8; 62 rubble -10 dur=.7 pan=.3",
    "vs_man": "0 wind +2 dur=6.1; 98 mechanical-latch-light -7; @kept foley-fabric-slide -5; 120 heart -7; 135 heart -8;" + snow(4, 88, 14, -3),
    "vs_walk": step(4, 54, 18, -5) + "; 1 foley-fabric-slide -8; @walk shimmer-short-soft -8",
    "vs_desk": "0 plane -9 dur=4.8; 8 swish-soft -8; 26 swish-soft -9 pan=.2; @desk foley-paper-touch -4; @job+4 foley-wood-touch -5",
    "vs_high": "1 riser-4s-soft -5; 6 wind +2 dur=5.6; @sixty+6 impact-medium-soft -4; @record shimmer-long-soft -3; @record+2 celebration-applause-small -9",
    "vs_quote": "0 wind -4 dur=5.4; 6 time-clock -12 dur=4.6",
    # ------------------------------------------------ Yamaguchi: light and silence, no jokes
    "ym_man": "0 birds +1 dur=6; 40 perc_bell -15 p=.8 pan=-.4;" + step(6, 132, 14, -7),
    "ym_map": "@is:0 swish-soft -6; @last foley-paper-slide -6; @hiroshima-3 trainwhistle -12 p=.9; 96 train -5 dur=2.4",
    "ym_flash": "0 birds dur=1.2; 4 plane -11 dur=1.6 p=.8;" + step(3, 27, 13, -8) + "; @less+20 rush -9 dur=2.4 p=.6; @badly wind +2 dur=2; @miles explode +2 p=.7",
    "ym_train": "0 train +3 dur=4.9; 14 trainwhistle -7 pan=.4",
    "ym_boss": "0 fan dur=7; 0 crickets -7 dur=7 p=1.3; 24 foley-paper-touch -8; @room+8 reverse-whoosh-medium-soft -4; @room+10 bass-808-short -4",
    "ym_said": "0 foley-paper-slide -7; @later wind -4 dur=1.4",
    "ym_2009": "0 foley-paper-slide -5; @recognized impact-heavy-soft -4; @recognized+1 foley-paper-touch -2; @ninety choir -13",
    # ------------------------------------------------ Petrov
    "pt_lad": "8 pop-large-in -5; 9 shimmer-medium-soft -6;" + ";".join(f"@everybody+{3 * k} pop-small-in {-7 - .2 * k:+.1f} p={0.9 + .05 * k:.2f} pan={(-.4, .4, 0)[k % 3]}" for k in range(7)),
    "pt_alarm": "0 hum +2 dur=6.8; 60 keyboard-typing-steady-short -10 dur=1.4; 100 keyboard-typing-steady-short -12 dur=1.2; 0 time-clock -10 dur=6; @alarms klaxon +2 dur=1.6; @alarms+1 cinematic-slam-big -7",
    "pt_scr": "0 klaxon -5 dur=2; 48 klaxon -8 dur=2; @a:0 rocket -4 dur=1.6; @another rocket -7 dur=1.4 p=1.1; @five rocket -7 dur=1.2 p=.9 pan=.3; @five+4 rocket -8 dur=1 p=1.15 pan=-.3; 0 hum dur=6",
    "pt_dec": "0 hum +2 dur=4.7; 0 klaxon -15 dur=2; 45 klaxon -16 dur=2; 34 time-clock-fast -4 dur=3; @minutes heart -3; @to+6 heart -2; 113 heart -1",
    "pt_back": "0 hum dur=3.9; 2 klaxon -14 dur=2; 20 mechanical-switch-light -6; @soviet riser-2s-soft -6; @fire rocket -4 dur=1.2; 88 heart -3",
    "pt_five": ";".join(f"@five+{2 * k} thunk {-9 + k:+.0f} p={0.9 + .05 * k:.2f}" for k in range(5)) + "; 4 mechanical-latch-light -6; @war cinematic-drum-massive -5; @war rubble -8; @nuclear riser-1s-strong -6; @missiles tone-ding-low -5",
    "pt_false": "0 hum dur=3.8; 1 clunk -3;" + "@alarm:0 pop-medium-bubble -7; @and mechanical-latch-light -5; @waits-14 time-clock +1 dur=2.4; @waits heart -4; 88 heart -4",
    "pt_sun": "0 wind -4 dur=5; 2 shimmer-long-soft -5; @satellites digital-blip-clear -7; @satellites+8 digital-blip-clear -9; @sunlight shimmer-long-bright -4; 118 birds -5 dur=2",
    "pt_rew": "2 foley-paper-slide -3; @trouble groan -7 p=1.2; @paperwork impact-heavy-hard -4; @paperwork+1 foley-paper-touch",
    "pt_bbc": "0 birds +1 dur=5.3; 20 groan -14 p=2.6 pan=.5; 66 groan -15 p=2.7 pan=.5; @lucky foley-fabric-slide -10",
    # ------------------------------------------------ the top: you
    "tp_who": "0 whoosh-slow-soft -4; 6 wind -3 dur=5; 30 whoosh-slow-medium -4; 60 riser-2s-soft -6; @ever shimmer-long-sparkle -4; 80 foley-fabric-slide -8 p=.8",
    "tp_you": "0 droll -8 dur=.3; 2 whoosh-fast-hard -1; 3 foley-fabric-slide p=.8; 6 pop-large-in -2; 9 celebration-popper -2; 10 celebration-confetti -3; 11 jackpot -4; 6 cinematic-drum-big -6; @think celebration-applause-small -7",
    "tp_tree": "@two pop-large-in -4;" + ";".join(f"@four+{2 * k} pop-medium-in -5 p={1 + .05 * k:.2f}" for k in range(4)) + ";" + ";".join(f"@eight+{2 * k} pop-small-in -5 p={1 + .04 * k:.2f}" for k in range(8)) + "; @go swipe-slow-firm -3 dur=1.6; @far riser-1s-soft -7;" + ";".join(f"{124 + 2 * k} pop-small-in {-12 + .2 * k:+.1f} p={0.9 + .03 * k:.2f} pan={(-.6, .5, -.2, .3)[k % 4]}" for k in range(18)) + "; @thousands impact-deep-soft -4; @thousands shimmer-medium-soft -5; @thousands murmur +1 dur=1.4",
    "tp_surv": "0 birds -4 dur=2.6; @the:0-5 swipe-fast-firm -3; @plague-2 crow -4 pan=.4; @plague perc_bell -6 p=.5; @the:1-5 swipe-fast-firm -3 p=1.05;" + ";".join(f"@wars{-2 + 2.5 * k:+.1f} whoosh-fast-soft {-8:+d} p={1.3 + .06 * (k % 3):.2f} pan={(.5, .2, .6)[k % 3]};@wars+{4 + 3 * k} knock1 -5 p={1.3 + .07 * (k % 4):.2f}" for k in range(5)) + "; @the:2-5 swipe-fast-firm -3 p=1.1; @winters-2 wind +5 dur=1.3; @the:3-5 swipe-fast-firm -3 p=1.15; @bears growl +3; @bears+13 steps -2 dur=.8 p=1.6 pan=-.4; @bears+13 whoosh-fast-soft -4 pan=-.5",
    "tp_meet": "0 birds dur=2.6;" + grass(4, 72, 12, -9, -.3) + ";" + grass(9, 74, 12, -10, .3) + "; @right+4 pop-large-bubble -4; @right+5 shimmer-medium-sparkle -2; @right+14 heart -5; 96 heart -6; 92 pop-small-bubble -8 p=1.2",
    "tp_ice": "0 wind +3 dur=3; 0 fire +2 dur=3; 30 growl -4 p=.65 pan=.3; 8 foley-wood-touch -5; 20 impact-deep-soft -9; 42 impact-deep-soft -9",
    "tp_ast": "0 rush -2 dur=3 p=.7; 0 crickets -5 dur=2.6; 4 rocket -4 dur=2.8 p=.7; 18 growl -7 p=.6 pan=-.4; 60 riser-1s-strong -6",
    "tp_cell": "0 bubbles_ +4; 40 bubbles_ +2 seed=2; 84 bubbles_ +2 seed=3; 0 flood -12 dur=5.2; 77 data-countup-medium -6 dur=1.2; @living+8 pop-medium-bubble -4; 100 pop-large-bubble -4 p=.8",
    "tp_line": "0 riser-4s-soft -8 dur=4; 4 shimmer-long-soft -4; 30 whoosh-slow-soft -6; 66 whoosh-slow-soft -6 p=1.1; @not shimmer-medium-bright -2; @not impact-deep-soft -5",
    "tp_less": "@one lamp -3; @less-8 riser-1s-soft -10;" + ";".join(f"{60 + 2.9 * k:.0f} lamp {-10 + .35 * k:+.1f} p={0.75 + .035 * k:.2f}" for k in range(13)) + "; @here-2 lamp +1; @here pop-large-out -5; @here+12 foley-glass-touch; @here+16 foley-glass-touch -6 p=1.1",
    "tp_all": "0 wind -4 dur=6.6; 4 whoosh-slow-soft -5; @man pop-medium-in -6; @twice truck -10 dur=1.4 p=1.2; @woman whoosh-slow-soft -5 p=.9; 118 shimmer-short-soft -7; 140 whoosh-slow-medium -5",
    "tp_watch": "0 whoosh-medium-soft -4; @one pop-large-in -3; @one+2 shimmer-short-bright -5; @one+1 impact-medium-soft -6",
    "en_clov": "0 birds dur=5.4; 6 foley-fabric-slide -9; 30 swish-soft -9; @worry foley-fabric-slide -7; @rarer shimmer-medium-sparkle -4",
    "en_roy": "0 birds -1 dur=3.4; 60 wind -4 dur=3; @thunder thunder +1 dur=3.2; @thunder zapp -13; @thunder+3 pop-large-out -5; @i'll-4 swish-soft -5; @later:0+30 thunder -5 seed=2 dur=3; 160 birds -3 dur=6.8;" + grass(4, 88, 13, -8) + ";" + feet(124, 160, 5, -5, -.4, "crunch", 1.2),
}
OFF_AUTO = {"hk_down": ("timer",), "in_rng": ("text",), "rs_seven": ("text",), "bl_ecg": ("timer",), "jo_home": ("note",), "vs_quote": ("text",), "ym_2009": ("cross",), "pt_scr": (), "tp_cell": ("text",),
            "pt_rew": ("cross",), "hk_coin": ()}
