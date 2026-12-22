import pr
from pr import *


def _sheet(N, fns, sp=2.2, cam_y=-7.5, z=0.8, lens=50):
    ladder(N)
    k = len(fns)
    for i, f in enumerate(fns):
        f((i - (k - 1) / 2) * sp)
    cam([(1, (0, cam_y, z + 1.4), (0, 0, z))], lens, drift=0)


def p1(N):
    _sheet(N, [lambda x: toilet((x, 0, 0), 25, 1.8), lambda x: sandwich((x, 0, 0), 20, 11), lambda x: chocolate((x, 0, 0.1), 60, 9), lambda x: heel((x, 0, 0), -50, 7),
               lambda x: diamond((x, 0, 0.9), 0.75), lambda x: coin((x, 0, 0.8), 0.75, 0.16, (90, 0, 25))], 2.0, z=0.7)


def p2(N):
    _sheet(N, [lambda x: dump_truck((x, 0, 0), -40), lambda x: semi((x, 3, 0), -40, open_back=False), lambda x: car((x, 0, 0), -40), lambda x: car((x, 0, 0), 40, col=(0.05, 0.07, 0.2), police=True)], 6.5, -20, 1.2, 40)


def p3(N):
    _sheet(N, [lambda x: vault_door((x, 0, 1.5), 15), lambda x: deposit_wall((x, 0, 0.1), 6, 8, opened={(2, 3): 100, (4, 5): 70}), lambda x: frame(1.4, 1.1, (x, 0, 1.4), 15), lambda x: cash_block((1.2, 1.0, 1.1), (x, 0, 0), 25),
               lambda x: drill_rig((x, 0, 0), 60), lambda x: keyboard((x, 0, 0.2), 0, 4)], 2.6, -11, 1.1, 50)


def p4(N):
    _sheet(N, [lambda x: palm((x, 0, 0), 0.8), lambda x: pine((x, 0, 0), 0.4), lambda x: grass_roll((x, 0, 0), 30), lambda x: shovel((x, 0, 0)), lambda x: bag((x, 0, 0), 2.0), lambda x: missile((x, 0, 0.3), 0.4),
               lambda x: house((x, 0, 0), 0, 3, 3, 2.7), lambda x: printer((x, 0, 0), 25, 2.5), lambda x: key_long((x, -0.5, 0.8), (0, 0, 0), 5), lambda x: cone((x, 0, 0), 1.5)], 2.3, -15, 1.3, 40)


SCENES = {"props1": p1, "props2": p2, "props3": p3, "props4": p4}


import pr2
from pr2 import *


def p5(N):
    _sheet(N, [lambda x: crane((x, 4, 0), 0, 1.0), lambda x: truss_bridge(9, loc=(x + 3, 6, 4)), lambda x: iron_gate((x, 0, 0)), lambda x: bank((x + 4, 4, 0))], 8, -28, 3.5, 40)


def p6(N):
    _sheet(N, [lambda x: palace_door((x, 0, 0), 10), lambda x: panel_wall(2.6, 3.2, (x, 0, 0), 8, n=2), lambda x: chandelier((x, 0, 2.0), 1.3), lambda x: pedestal((x, 0, 0), 2.4, 1.0, plaque=""),
               lambda x: roulette((x, 0, 0.6), 2.4), lambda x: tree_round((x, 0, 0), 0.8)], 2.9, -15, 1.6, 45)


def p7(N):
    def shelf(x):
        shelf_shoes(8, 6, (x, 0, 0))
    _sheet(N, [lambda x: dna((x, 0, 0)), lambda x: police_hat((x, 0, 0.9), 20, 5), lambda x: handcuffs((x, 0, 1.0), 7, (70, 0, 0)), shelf, lambda x: tag_yellow("3", (x, -0.6, 0), 6, 15), lambda x: cash_bag((x, 0, 0), 2.0),
               lambda x: chips((x, 0, 0.0), 9, s=22), lambda x: relief(["India"], 82, 22, 0.06, 0.2, G(), None, (x, 0, 0.5))], 2.0, -13, 1.1, 45)


def p8(N):
    ladder(N)
    cell()
    cam([(1, (0.6, -4.6, 1.7), (0, 1, 1.3))], 28, drift=0)


SCENES.update({"props5": p5, "props6": p6, "props7": p7, "props8": p8})
