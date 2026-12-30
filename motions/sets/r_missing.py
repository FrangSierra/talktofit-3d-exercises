"""Additional movements for the exercise library."""
from lib import *
from gear import DARK, RUBBER, STEEL
from sets.e_glutes import STANDR, FK1
from sets.h_press import seat_back
from sets.i_raise import SW, R1, one_arm, PRONEI, PIK
from sets.j_arms import curl, c, two_
from sets.m_core import floor, FEET
from sets.n_power import (seq, jump, BU, BK, STAND, sq, AIR, PL, LOWP, LAND, UPJ,
                          CB, CM, FLOOR_, KNEE, POWER, EXT, HIGH, TALL, LOWR)

# --- hips
def adductor(g):
    p = g.side_tower(-.97, .23, .23)
    ankle = g.cuff('L')
    g.cable(p, lambda i: ankle(i) - X * .062)
    h = g.grip('L', 0)
    g.tube(h - Y * .11, h + Y * .11, .016, RUBBER)
    for y in (-.11, .11): g.beam(h + Y * y, V(-1.15, h[1] + y, .23), .03)

# The ankle nearest the stack travels in front of the planted leg.
ex('Cable Hip Adduction', 'ad ab.4 co.3', [dict(haL=20, hfL=14, apL=9), dict(haL=-5, hfL=24, apL=19)], 3.2, REP,
   {**STANDR, **one_arm, 'drop': 0, 'side': 3, 'knR': (.25, 0, 1), 'hL': (.56, 1.26, .20), 'thL': (0, 1, 0), 'elL': (.3, -1, -.4)},
   armL='ik', hand='w', rig='grip-rest', gear=adductor, camera=(.4, .18, 1), **FK1)

# --- burpees. Times in seconds, up to the two different takeoffs.
BURPEE = 'q g.9 ch.8 fd.7 co.7 tr.6 ca.6'
STANCE = {**BU, 'fw': .098, 'fo': 15, 'kn': (.32, 0, 1), 'hw': (.19, 0, .33)}
REACH = dict(hip=(0, .65, -.21), lean=51, h=(-.02, -.48, .33), th=(-1, 0, 0), kn=(.58, 0, 1), nod=-10, el=(0, 0, -1))
DOWN = {**sq(.33), 'hip': (0, .42, -.22), 'lean': 81, 'fp': 0, 'kn': (.82, 0, 1),
        'el': (.12, .12, -1), 'h': (0, -.26, .30), 'th': (-1, 0, 0)}
PUSH_OFF = {**DOWN, 'fp': 20}
TUCK = {**DOWN, 'hip': (0, .46, -.19), 'fp': 38, 'fy': .05, 'fz': -.08, 'kn': (1.25, -.5, 1)}
HOP = {**AIR, 'hip': (0, .48, -.175), 'kn': (.4, -.7, 1), 'nod': -8, 'el': (.06, 0, -1)}
PRESS = {**PL, 'el': (.38, 0, -1)}
EXTEND = {**PRESS, 'hip': (0, .44, -.18), 'fz': -.98, 'fy': .045, 'kn': (.12, -.45, 1)}
BOTTOM = {**LOWP, 'hip': (0, .185, -.15), 'el': (.55, 0, -.85)}
SQUAT = dict(hip=(0, .51, -.225), lean=36, kn=(.4, 0, 1), h=(.02, -.23, .43), th=(-1, 0, 0), el=(.15, -.5, -1), nod=-8)
FLOOR_WORK = [(0, STAND), (.38, REACH), (.71, DOWN), (.84, PUSH_OFF), (.90, TUCK), (1.0, HOP), (1.11, EXTEND),
              (1.17, PRESS), (1.30, PRESS), (1.72, BOTTOM), (2.12, PRESS), (2.23, PRESS),
              (2.29, EXTEND), (2.39, HOP), (2.49, TUCK), (2.55, PUSH_OFF), (2.67, DOWN),
              (2.80, {**REACH, 'hip': (0, .49, -.21), 'lean': 62, 'kn': (.75, 0, 1), 'fl': .28})]

def burpee(name, finish, sec):
    seq(name, BURPEE, [(t / sec, k) for t, k in FLOOR_WORK + finish], sec, STANCE, **BK)

# A two-foot landing, then three short steps back to the start. Lift each
# foot before moving it back so the spline keeps the planted foot still.
def back_step(x, z, left, right, y=.92, **lift):
    return {**STAND, 'hip': (x, y, z), 'fzL': left, 'fzR': right, **lift}

burpee('Burpee Broad Jump', [
    (2.94, {**SQUAT, 'hip': (0, .57, -.20), 'lean': 46, 'h': (.19, -.24, .39)}),
    (3.06, dict(hip=(0, .67, -.145), lean=40, h=(.24, -.47, -.16), nod=-8)),
    (3.16, dict(hip=(0, .88, .04), lean=25, h=(.16, -.43, .25))),
    (3.21, dict(hip=(0, .975, .12), lean=18, fp=32, h=(.09, -.12, .55), th=(-1, 0, 0))),
    (3.27, dict(hip=(0, 1.055, .22), lean=15, fz=.08, fy=.105, fp=27, h=(.06, .13, .53), th=(-1, 0, 0))),
    (3.39, dict(hip=(0, 1.115, .425), lean=12, fz=.39, fy=.21, fp=14, h=(.06, .29, .46), th=(-1, 0, 0))),
    (3.52, dict(hip=(0, 1.02, .59), lean=15, fz=.71, fy=.09, h=(.08, .11, .52), th=(-1, 0, 0))),
    (3.59, {**LAND, 'hip': (0, .89, .64), 'fz': .78, 'th': (-1, 0, 0)}),
    (3.81, {**SQUAT, 'hip': (0, .65, .60), 'fz': .78}),
    (4.17, back_step(0, .76, .78, .78, .95)), (4.34, back_step(.13, .76, .78, .78)),
    (4.40, back_step(.16, .75, .75, .78, fyL=.04)), (4.51, back_step(.17, .73, .585, .78, fyL=.095)),
    (4.63, back_step(.13, .66, .42, .78, .90, fyL=.04)), (4.69, back_step(.05, .60, .39, .78, .89)),
    (4.85, back_step(-.12, .47, .39, .78, .88)), (4.92, back_step(-.16, .43, .39, .73, .90, fyR=.04)),
    (5.06, back_step(-.17, .38, .39, .39, fyR=.095)), (5.20, back_step(-.13, .26, .39, .05, .90, fyR=.04)),
    (5.27, back_step(-.05, .19, .39, 0, .89)), (5.43, back_step(.12, .06, .39, 0, .88)),
    (5.49, back_step(.16, .03, .36, 0, .90, fyL=.04)), (5.60, back_step(.17, .01, .195, 0, fyL=.095)),
    (5.72, back_step(.14, 0, .03, 0, fyL=.04)), (5.78, back_step(.09, 0, 0, 0))], 6.05)

burpee('Burpee Squat Jump', [
    (2.96, SQUAT), (3.13, SQUAT),
    (3.31, dict(hip=(0, .77, -.09), lean=19, h=(.04, -.03, .53), th=(-1, 0, 0))),
    (3.45, {**UPJ, 'hip': (0, 1.02, -.01), 'fy': 0, 'fp': 26, 'h': (.06, .39, .36)}),
    (3.66, UPJ), (3.87, {**LAND, 'hip': (0, .94, -.03), 'lean': 7, 'fp': 15, 'th': (-1, 0, 0)}),
    (4.09, {**SQUAT, 'hip': (0, .64, -.18), 'lean': 31}), (4.48, STAND)], 4.66)

# --- Olympic lifting
def clean_arm(f, k, s, sh, p, chest):
    """Pull in room axes, then turn the elbows through to the front squat rack."""
    b = f.b
    side = V(s, 1, 1)
    elbow = unit(side * p['el' + k])
    hand = around(k, side * p['th' + k], b)
    x = s * p['gw'] * b.h
    y, z = p['bar'] * f.S
    length = .991 * (b.arm + np.linalg.norm(b.grip[k]))
    reach = np.sqrt(length ** 2 - (x - sh[0]) ** 2 - z ** 2)
    pull = V(x, sh[1] + max(y, -reach), sh[2] + z)
    t = np.clip(p['fl' + k], 0, 1)
    if not t: return pull, hand, elbow
    if t == 1: elbow = Z

    # The shoulders come forward under the bar. Keep the upper arms level as
    # the torso inclines, and give the shaft a small arc over the deltoids.
    shoulder = b.p['shoulder' + k] - b.p['waist'] + f.shift(s, Z, chest, p['sh' + k])
    rise = .015 + .0023 * p['lean'] if b.sex == 'male' else .020 + .0018 * p['lean']
    rack = f.rack(1) + V(0, rise, .031 - .0006 * p['lean']) * f.S
    at = sh + chest @ (rack - shoulder)
    grip = (1 - t) * pull + t * V(x, *at[1:]) + Y * (.115 * f.S * t * (1 - t))
    folded = unit(grip - sh - b.upper * elbow)
    return grip, lambda axis: hand(unit((1 - t) * axis + t * folded)), elbow

def clean_fit(S):
    # The left and right deltoid surfaces are slightly asymmetric on both rigs.
    if S > .97: return dict(gw=.203, kn=(.44, 0, 1), shR=(-.008, .008, .072), shL=(0, .004, .077))
    return dict(gw=.19, kn=(.30, 0, 1), shR=(0, .005, .062), shL=(0, .001, .059))

TURN = dict(drop=.085, lean=6, bar=(-.07, .25), el=(.34, -.78, -.19), sh=(0, 0, 0))
def front_rack(drop, lean):
    return dict(drop=drop, lean=lean, bar=TURN['bar'], fl=1, el=(0, 0, 1), nod=-lean * .5)

RACKED = front_rack(.004, 0)
CLEAN_KNEE = {**KNEE, 'lean': 44, 'bar': (-.65, .092), 'sh': (.046, -.032, .04)}
seq('Barbell Clean', CM, [
    (0, {**FLOOR_, 'lean': 40, 'bar': (-.65, .065), 'sh': (.056, -.056, .069)}), (.13, CLEAN_KNEE),
    (.205, {**POWER, 'bar': (-.65, .192), 'sh': (.04, 0, 0)}),
    (.26, {**EXT, 'bar': (-.535, .212), 'lean': -2}), (.31, {**HIGH, 'bar': (-.24, .243)}), (.345, TURN),
    (.388, front_rack(.167, 13)), (.40, front_rack(.21, 16)),
    (.47, front_rack(.301, 19)), (.56, front_rack(.17, 14)), (.64, RACKED), (.69, RACKED),
    (.712, front_rack(.006, 1)), (.74, {**TURN, 'drop': .016}),
    (.79, {**LOWR, 'bar': (-.30, .225), 'sh': (0, 0, 0)}),
    (.85, {**TALL, 'bar': (-.65, .191), 'sh': (.04, 0, 0)}), (.93, CLEAN_KNEE)],
    6.48, {**front_bar(), 'el': CB['el'], 'fw': CB['fw'], 'fo': 20}, quick=[(.205, .47)], fit={0: ('hands', .226)},
    own=clean_fit, arm='own', own_arm=clean_arm, af='c', stiff=True, prop='bar', load=.4, fast=170)

# --- skipping. At the top of the jump the rope is overhead between passes.
def speed_rope(g):
    n = 16
    for k in 'LR': g.handle(k, .075, 0xC2553F, .014)
    def point(i, j):
        a = 4 * np.pi * i / (g.n - 1)
        t = j / n
        l = g.grip('L', i) + .075 * g.across('L', i)
        r = g.grip('R', i) - .075 * g.across('R', i)
        mid = l + (r - l) * t - X * .11 * np.sin(2 * np.pi * t)
        radius = 1.10 * g.S
        return mid + V(0, max(.012 - mid[1], radius * np.cos(a)), radius * np.sin(a)) * np.sin(np.pi * t) ** .55
    for j in range(n):
        g.rod(lambda i, j=j: point(i, j), lambda i, j=j: point(i, j + 1), .006, 0xED8835)

def skip(t, height, heel, drop):
    a = 4 * np.pi * t
    return t, dict(fy=height, fp=heel, drop=drop, tw=22 + 10 * np.cos(a), wr=9 * np.sin(a))

jump('Double Unders', [skip(0, 0, 4, .024), skip(.14, 0, 24, -.031), skip(.25, .115, 30, -.108),
                       skip(.38, .185, 32, -.148), skip(.5, .21, 32, -.162), skip(.62, .185, 32, -.148),
                       skip(.75, .115, 30, -.108), skip(.86, 0, 24, -.031)],
     .80, 'ca q.5 fa.5 co.3', dict(u=(.27, -1, -.38), el=(-.03, 0, -1), eb=47, fw=.038, fo=3),
     rig='grip', gear=speed_rope, camera=(.85, .14, 1))

# --- trunk
PLATE_TILT = pitch(-30)
def chest_plate(g):
    """A small plate with two open handholds. Its flat face follows the chest."""
    g.mat(-1.5, .25)
    def face(d): return lambda i: g.mid(i) + g.W[i]['pose']['chest'] @ PLATE_TILT @ Z * d
    g.move(0, .26 * g.S, .26 * g.S, RUBBER, face(-.016), face(.016))
    g.rod(face(.016), face(.021), .036, STEEL)
    g.rod(face(.021), face(.025), .022, DARK)
    for k in 'LR':
        g.handle(k, .072, RUBBER)
        for side in (-1, 1):
            def rim(i, k=k, side=side):
                return g.grip(k, i) + g.across(k, i) * side * .07
            g.rod(rim, lambda i, rim=rim: g.mid(i) + .54 * (rim(i) - g.mid(i)), .014, RUBBER)

floor('Weighted Crunch', 'co ob.3', [dict(bend=0, lean=-87), dict(bend=35, lean=-86, nod=7)], 3.2, REP,
      {**FEET, 'floor': .017, 'fy': .013, 'gw': .109, 'th': tuple(PLATE_TILT @ Y), 'el': (1, -.42, .12)},
      own=lambda S: dict(bar=(.286, .1705 if S > .97 else .153)),
      arm='bar', barf='c', gear=chest_plate, camera=(1, .32, .42))

# --- curls
def single_cable(g):
    p = g.tower(.83, .23, x=g.grip('L', 0)[0], back=1)
    g.cable(p, g.d_handle('L', p))

curl('Cable Single Arm Curl', keys=[R1(k) for k in c((.13, -1, .06), (.13, -1, .06), tw=(5, 5), eb=(12, 125))],
     base=one_arm, prop=None, rig='grip-rest', gear=single_cable, camera=(-1, .22, .58))

curl('Dumbbell Spider Curl', keys=[dict(eb=9), dict(eb=123)],
     base={**PRONEI, 'lean': 46, 'fp': 8, 'fz': -.85, 'u': (.12, -1, .02), 'el': (0, 0, -1), 'tw': 5},
     **two_, **{**PIK, 'af': 'w', 'camera': (.85, .29, 1)})

def curl_machine(g):
    """Back-supported curl with separate elbow pads and independent levers."""
    back, _ = seat_back(g)
    g.beam(back, back - Z * .22)
    for s, k in ((-1, 'L'), (1, 'R')):
        e = g.at('elbow' + k)
        u = unit(e - g.at('shoulder' + k))
        normal = unit(np.cross(u, X))
        pad = g.pad(('upper' + k,), normal, (.11, .20, .06), centre=e - u * .085, press=.003)
        axle = V(s * .46, e[1], e[2])
        post = V(axle[0], e[1], back[2])
        g.beam(axle, post)
        g.beam(back, post)
        g.beam(pad - normal * .045, post)
        g.handle(k)
        g.lever(e, lambda i, k=k, s=s: g.grip(k, i) - s * .06 * g.across(k, i), axle[0])
    g.tower(back[2] - .20, .5)

curl('Machine Biceps Curl', keys=[dict(eb=12, tw=16), dict(eb=125, tw=4)],
     base={**SITTING, 'fw': .071, 'fo': 7, 'fz': .27, 'kn': (.1, .4, 1),
           'sh': (.035, 0, 0), 'u': (.105, -.70, .72), 'el': (0, -.72, -.70)},
     prop=None, root='fix', gear=curl_machine, camera=(.65, .25, 1))

def high_cables(g):
    for s, k in ((-1, 'L'), (1, 'R')):
        x = g.grip(k, 0)[0] + s * .11
        p = g.side_tower(x, g.at('shoulder' + k)[1] + .36, .12)
        g.cable(p, g.d_handle(k, p))

curl('Cable Overhead Curl', keys=[dict(eb=10), dict(eb=127)],
     base={**SW, 'lean': 0, 'u': (1, .01, .12), 'el': (0, -1, -.04), 'tw': 4},
     prop=None, gear=high_cables, camera=(.10, .08, 1))

# --- band curls and vertical pulls
from body import around
from gear import PAD, STRAP
from sets.i_raise import front, raise_
from sets.j_arms import HM, wrist
from sets.l_pulls import PM, CHIN, pullup, rack, assisted
from sets.m_core import DIP, DK

ON_BAND = {**SW, 'fy': .008, 'drop': 0}
def standing_band(g, hammer=False):
    """One band under both feet, with a handle at each end."""
    def edge(k, s):
        return lambda i: g.sole(k, i, .004, .01) + s * X * (.093 if g.S > .97 else .081)
    g.stretch(edge('L', -1), edge('R', 1), .03)
    for s, k in ((-1, 'L'), (1, 'R')):
        anchor = edge(k, s)
        if hammer:  # Let the band leave the little-finger end of the neutral grip.
            g.handle(k)
            end = lambda i, s=s, k=k: g.grip(k, i) + s * .062 * g.across(k, i)
        else:
            end = g.d_handle(k, anchor)
        g.stretch(anchor, end, .016)

curl('Band Hammer Curl', HM, keys=[dict(eb=10), dict(eb=122)],
     base={**ON_BAND, 'u': (.16, -1, .04), 'el': (0, 0, -1), 'tw': 90},
     prop=None, gear=lambda g: standing_band(g, hammer=True), camera=(.85, .19, 1))

def reach_bar(f, k, s, sh, p, axes):
    """Allow a long arm at the bottom without sliding the hand along the bar."""
    side = V(s, 1, 1)
    hand = around(k, side * p['th' + k], f.b)
    x = s * p['gw'] * f.b.h
    d = V(0, *p['bar']) * f.S
    grip = hand(unit(d)) @ f.b.grip[k]
    reach = np.sqrt((.996 * f.b.arm) ** 2 - (x - sh[0] - grip[0]) ** 2) + grip @ unit(d)
    at = V(x, *sh[1:]) + unit(d) * min(np.linalg.norm(d), reach)
    return at, hand, unit(side * p['el' + k])

LONG_ARMS = dict(arm='own', own_arm=reach_bar)

# Drive off the floor, then take longer coming down. The hands stay on the bar.
JUMP_START = dict(bar=(.61, .03), lean=-2, sh=(0, .012, 0))
TOES = dict(bar=(.503, .115), lean=-12, fp=15)
RISING = dict(bar=(.285, .18), lean=-18, sh=(0, -.01, 0), fp=23, fy=.255, fz=.10)
OVER_BAR = dict(bar=(.052, .224), lean=-21, sh=(0, -.017, 0), nod=-2)
pullup('Jumping Pull-Up', PM + ' q.7 g.5 ca.5', **LONG_ARMS, gw=.142, el=(.23, -1, .18),
       keys=[JUMP_START, TOES, RISING, {**OVER_BAR, 'fp': 23, 'fy': .515, 'fz': .13}, RISING, TOES],
       base=dict(pin=(0, 1.98, 0), fw=.06, fo=6, fz=.05, kn=(.10, .2, 1)),
       leg='plant', sec=2.2, times=[0, .13, .22, .35, .63, .85], flow=True, camera=(1, .06, .72))

def chin_machine(g):
    assisted(g)
    g.towers[-1]['up'] = True  # The counterweight descends as the knees rise.
    # The cushion fills the space between the moving platform and the shins.
    def pad(i): return (g.at('kneeL', i) + g.at('kneeR', i)) / 2 + V(0, -.075, -.10)
    g.move(1, .40, .30, PAD, pad, lambda i: pad(i) + Y * (.026 if g.S > .97 else .036))

CHIN_M = 'la bi.9 ub.8 fa.5 ch.2'
CHIN_START = dict(bar=(.62, .052), lean=-3)
pullup('Machine Assisted Chin-Up', CHIN_M, **CHIN, **LONG_ARMS, gear=chin_machine, lf='w',
       base=dict(hf=0, kb=90, ha=1, ap=17), low=CHIN_START, top={**OVER_BAR, 'hf': 5, 'kb': 95})

def chin_belt(g):
    rack(g)
    buckle = lambda i: g.at('hips', i) + V(0, .035, .155 if g.S > .97 else .125)
    back = lambda i: g.at('hips', i) + V(0, .035, -.15)
    plate = lambda i: buckle(i) - Y * .51
    # The plate hangs edge on between the thighs. The chain runs through the bore.
    def link(i, s): return plate(i) + V(s * .026, .017, 0)
    for s in (-1, 1):
        g.wrap(back, buckle, s * X, .07, STRAP, n=16)
        g.rod(lambda i, s=s: buckle(i) + X * s * .026, lambda i, s=s: link(i, s), .007)
    g.rod(lambda i: buckle(i) - X * .026, lambda i: buckle(i) + X * .026, .009)
    g.rod(lambda i: link(i, -1), lambda i: link(i, 1), .007)
    g.carry('plate-front', lambda i: (yaw(90), plate(i)))

# The belt moves with the hips. Its contact with the waist must never push a
# hand off a fixed bar. reach_bar already fixes both hands' lateral positions.
pullup('Weighted Chin-Up', CHIN_M, **CHIN, **LONG_ARMS, gear=chin_belt, lf='w', sec=3.8,
       touch=True, axes=(0, 1, 1),
       base=dict(hf=3, kb=14, ha=5, ap=27), low=CHIN_START, top={**OVER_BAR, 'lean': -24, 'hf': 17})

# --- straight-arm support and shoulder raises
# Keep the shoulders supported above the rails. Shrugging lets the torso sink
# between the arms while both hands stay on the rails.
ex('Parallel Bar Leg Raise', 'co hf q.4 tr.3',
   [dict(pin=(0, 1.765, -.032), lean=1, hf=2), dict(pin=(0, 1.748, -.132), lean=-5, hf=88, bend=8)], 3.2, REP,
   {**DIP, 'kb': 3, 'ha': .5, 'ap': 26, 'sh': (0, -.016, 0)},
   own=lambda S: dict(h=(.275, 1.162 if S > .97 else 1.175, 0)),
   **{**DK, 'root': 'pin', 'at': 'shoulders', 'camera': (1, .15, .55)})

def y_cables(g):
    # The hands are widest midway up. Stagger the low pulleys in depth at the crossing.
    x = max(g.grip('R', i)[0] for i in range(g.n)) + .075
    for s, k in ((-1, 'R'), (1, 'L')):
        p = g.side_tower(s * x, .23, .58 + s * .07)
        g.cable(p, g.d_handle(k, p))

raise_('Cable Y Raise', 'sd fd.8 tp.8 ub.5 rd.4',
       a=dict(u=(.03, -1, .36), el=(.55, 0, -1), eb=8, tw=90),
       b=dict(u=(.72, .87, .42), el=(.75, -.6, -.55), eb=8, tw=90),
       prop=None, gear=y_cables, camera=(.045, .065, 1))

front('Band Front Raise', a=dict(u=(.06, -1, .22), el=(0, 0, -1), eb=8, tw=175),
      b=dict(u=(.04, -.08, 1), el=(0, -1, 0), eb=8, tw=175),
      base=ON_BAND, prop=None, gear=standing_band, camera=(1, .22, .78))

# --- forearms
def forearms_on_thighs(S):
    # Keep the elbows supported with the wrists just beyond the kneecaps.
    if S > .97: return dict(lean=25, bend=3, u=(0, -1, .26), eb=62)
    return dict(lean=39, bend=5, u=(0, -1, -.105), eb=90)

wrist('Seated Barbell Wrist Extension', 'fa', 180, 'bar-empty', None,
      keys=[dict(wr=34), dict(wr=-32)], own=forearms_on_thighs)

# --- floor presses
from sets.g_push import pushup, PU, bars
from flow import skin_part

# Let the body travel forward over the wrists as the elbows fold back.
def roll_forward(keys):
    return [keys[0], {**keys[1], 'ap': -6}]

pushup('Close Grip Push-Up', 'tr ch.8 fd.6 co.4', wide=.195, fz=-.05, el=(.255, .08, -1),
       arm=.54, low=.188, keys=roll_forward, own=lambda S: {} if S > .97 else dict(h=(.163, 0, -.015)),
       camera=(1, .40, .78))

# Allow for the different arm lengths in the straight-arm plank.
def plank_reach(S):
    return dict(sh=(0, 0, -.008 if S > .97 else .004))

# Roll onto the toes as the hands walk forward. Only one hand moves per step.
def walk(y, z, lean, heel, left, right, lift=''):
    shift = .08 if lift == 'L' else -.08 if lift == 'R' else 0
    bend = max(0, (lean - 110) * .6)
    return dict(hip=(shift, y, z), lean=lean - .67 * bend, bend=bend, fp=heel, fl=1, nod=-8,
                hwL=(.205, .045 if lift == 'L' else 0, left),
                hwR=(.205, .045 if lift == 'R' else 0, right))

def inchworm():
    return [STAND,
            dict(hip=(0, .891, -.19), lean=66, h=(.025, -.55, .14), th=(-.75, 0, .55), nod=-8),
            walk(.928, -.157, 137, 0, .34, .34),
            walk(.93, -.095, 139, 0, .43, .34, 'L'),
            walk(.932, -.01, 142, 0, .52, .34),
            walk(.927, .10, 142, 1, .52, .54, 'R'),
            walk(.905, .201, 140, 3, .52, .74),
            walk(.90, .31, 139, 12, .74, .74, 'L'),
            walk(.86, .395, 135, 17, .96, .74),
            walk(.827, .50, 128, 24, .96, .96, 'R'),
            walk(.772, .56, 124, 24, .96, 1.18),
            walk(.694, .65, 111, 32, 1.18, 1.18, 'L'),
            walk(.562, .74, 99, 36, 1.425, 1.18),
            walk(.493, .805, 86, 44, 1.425, 1.295, 'R'),
            walk(.44, .87, 76.5, 62, 1.425, 1.425),
            walk(.20, .904, 89.5, 68, 1.425, 1.425)]

WALK = {**BU, 'fw': .084, 'fo': 5, 'kn': (.46, -.5, 1), 'el': (.55, .08, -1),
        'hw': (.205, 0, .34)}

# Retrace the steps after one push-up. Each supporting palm stays planted.
OUT = [(0, 0), (.073, 1)] + [(.14 + .023 * i, i + 2) for i in range(13)]
ex('Inchworm Push-Up', 'ch tr.8 co.8 fd.6 h.4', inchworm(), 8.6,
   OUT + [(.50, 15)] + [(1 - t, j) for t, j in reversed(OUT)], WALK, own=plank_reach, **BK)

# With the hands farther forward, both forearms settle level on the floor.
pushup('Sphinx Push-Up', 'tr co.6 fd.5 ch.4', wide=.19, fz=.26, el=(0, 0, -1),
       arm=.457, low=.297, top=dict(sh=(0, 0, 0)),
       own=lambda S: {} if S > .97 else dict(h=(.18, 0, .267), sh=(0, 0, .013)),
       camera=(1, .24, .45))

def back_plate(g):
    # Rest the flat face on the shoulder blades as they move with the press.
    back = skin_part(g.b, ('chest', 'upper'), 1)
    def place(i):
        chest = g.W[i]['pose']['chest']
        centre = g.at('waist', i) + chest @ Y * .225
        q = (back.pose(g.M[i]) - centre) @ chest
        depth = q[np.hypot(q[:, 0], q[:, 1]) < .195, 2].min()
        return chest, centre + chest @ Z * (depth - .015)
    g.carry('plate-front', place)

pushup('Weighted Push-Up', PU, wide=.24, fz=-.03, el=(.7, .1, -1), arm=.532, low=.19,
       keys=roll_forward, gear=back_plate, sec=3.5, camera=(1, .49, .43))

# The outside knee comes up during the descent. The opposite foot stays on its toes.
HIGH_PLANK = {**PL, 'hip': (0, .44, -.212), 'lean': 77.4, 'fz': -1.09, 'el': (.63, 0, -1)}
KNEE_OUT = {**LOWP, 'hip': (0, .20, -.175), 'lean': 89.5, 'fz': -1.09, 'fp': 68,
            'fwR': .206, 'fzR': -.436, 'fyR': .04, 'foR': 3, 'fpR': 65, 'knR': (1, -.28, 1)}
ex('Spiderman Push-Up', 'ch tr.8 co.8 ob.8 fd.7 hf.5', alt(HIGH_PLANK, KNEE_OUT), 5.6, ALT,
   dict(h=(.24, 0, .335), fw=.063, fo=6), root='fix', arm='flat', own=plank_reach, camera=(1, .62, .68))

# --- dips and jumps
def dip_belt(g):
    chin_belt(g)
    # Keep the moving belt, chain and plate. Replace the fixed pull-up rack with rails.
    g.mesh = shapes.Mesh()
    bars(g)

ex('Weighted Dips', 'ch tr.9 fd.6',
   [dict(hip=(0, 1.295, -.004), lean=4), dict(hip=(0, 1.055, -.065), lean=34, hf=25, nod=-9)],
   3.6, LOWER, {**DIP, 'ha': 6, 'kb': 78}, own=lambda S: dict(h=(.275, 1.162 if S > .97 else 1.196, 0)),
   touch=True, **{**DK, 'gear': dip_belt, 'camera': (1, .17, .72)})

# Keep the palms down. The feet pass outside the arms and land either side of the hands.
FROG_OFF = dict(hip=(0, .487, -.20), lean=84, fw=.085, fo=6, fp=70, fz=-.997, fy=.042, kn=(.42, -.6, 1), nod=-9)
FROG_AIR = dict(hip=(0, .56, -.14), lean=96, fw=.205, fo=21, fp=53, fz=-.47, fy=.09, kn=(1.6, -.65, 1), nod=-9)
FROG_LOW = dict(hip=(0, .35, -.07), lean=75, fw=.192, fo=24, fp=0, fz=.22, kn=(1.32, .4, 1.15), nod=-14)
FROG_IN = {**FROG_LOW, 'hip': (0, .406, -.07), 'lean': 82, 'fy': .025, 'fz': .15, 'fp': 28, 'kn': (1.6, .15, 1)}
seq('Froggers', 'q co.8 g.7 fd.6 ca.5',
    [(0, HIGH_PLANK), (.12, HIGH_PLANK), (.20, FROG_OFF), (.31, FROG_AIR), (.41, FROG_IN), (.5, FROG_LOW),
     (.59, FROG_IN), (.69, FROG_AIR), (.80, FROG_OFF), (.88, HIGH_PLANK)], 2.2,
    dict(h=(.18, 0, .37), fw=.063, fo=6, el=(.25, .04, -1)),
    arm='flat', root='fix', own=plank_reach, fast=True, camera=(.9, .55, 1))

# --- dumbbell work
from sets.e_glutes import EDGE
from sets.d_hinge import th, TH, ID, LAPS, bench_across

ex('Dumbbell Standing Calf Raise', 'ca', [dict(fp=0, hip=(0, 0, .035)), dict(fp=35, hip=(0, 0, .076))],
   2.8, (.05, .40, .52, .93), {**EDGE, 'drop': -1., 'el': (0, 0, -1), 'eb': 4, 'tw': 90},
   own=lambda S: dict(u=(.166 if S > .97 else .23, -1, 0)), root='bal',
   prop='dumbbell', held='LR', load=.25, camera=(1, .18, .8))

def shoulder_blades(f, w, M, pose):
    # Keep the usual pivot, with the skin over the front edge of the pad at bench height.
    back = f.point('back', w, M, pose)
    q = skin_part(f.b, ('chest', 'upper'), 1).pose(M)
    return V(0, q[q[:, 2] < back[2] - .01, 1].min(), back[2])

def hip_dumbbell(g):
    bench_across(g)
    # Only the two round ends rest on the thighs. The fists share the handle in between.
    lap = skin_part(g.b, LAPS, 1)
    def centre(i):
        mid = g.mid(i)
        q = lap.pose(g.M[i]) - mid
        x = abs(q[:, 0])
        ends = q[(x > .126) & (x < .202) & (abs(q[:, 2]) < .075)]
        if not len(ends): return mid
        height = ends[:, 1] + np.sqrt(.075 ** 2 - ends[:, 2] ** 2)
        # Keep the handle inside both fists even in the arched-back mistake.
        return mid + Y * np.clip(height.max(), -.006, .006)
    centres = g.over(centre)
    def along(x): return lambda i: centres[i] + X * x
    g.rod(along(-.127), along(.127), .014)
    for s in (-1, 1): g.rod(along(s * .126), along(s * .202), .075, RUBBER)

def hip_grip(S):
    return dict(h=(.061, .262 if S > .97 else .246, -.02))

# Follow the changing slope of the thighs through the middle of the lift.
MID_THRUST = th(-16, h=(.061, .205, -.004))
ex('Dumbbell Hip Thrust', 'g h.8 co.4 q.3',
   [th(-32), MID_THRUST, th(0, h=(.061, .182, .01)), MID_THRUST], 3.4, [0, .23, .46, .73],
   {**TH, 'kn': (.045, 1, 0), 'fz': -.03, 'th': (-1, 0, 0), 'el': (.04, 1, 0)},
   own=hip_grip, gear=hip_dumbbell, flow=True, **{**ONBACK, 'at': shoulder_blades}, **ID)

# --- vertical pulls
from gym import Piece
from sets.l_pulls import pd, pd_seat, UN

def underhand_bar(g, pulley):
    # Route the column's cable over the seat, bypassing its side handle and carriage.
    anchor = g.towers.pop()['p']
    column = Piece('cable-column', Z * (anchor[2] + .10), 180)
    length = lambda i: np.linalg.norm(g.mid(i) - pulley)
    start = length(0)
    travel = column.group(1, pull=1)[1, 3] - column.group(1, pull=0)[1, 3]
    pull = g.over(lambda i: np.clip((length(i) - start) / (2 * travel), 0, 1))
    g.place(column, skip=(2, 3, 4, 5), cables=False, pull=pull)
    # Follow the upper sheave and both sides of the moving weight stack pulley.
    cable = 0x8795A4
    routing = [column.cable(0, pull=t)[15:27] for t in pull]
    def point(j): return lambda i: routing[i][j]
    for j in range(len(routing[0]) - 1): g.rod(point(j), point(j + 1), .005, cable)
    g.tube(routing[0][0], pulley, .006, cable)
    g.tube(pulley - X * .025, pulley + X * .025, .049, RUBBER)
    g.rod(lambda i: pulley, g.mid, .006, cable)
    g.bar(.17, .014)

# Give the forearms room beside the chest for the full pull, elbows at the ribs.
pd('Reverse Grip Lat Pulldown', 'la bi.8 ub.7 rd.4 fa.4', gw=.117, th=UN, el=(.14, -1, .35),
   a=(.62, .22), b=(-.017, .26), own=lambda S: {} if S > .97 else dict(gw=.108),
   gear=pd_seat(underhand_bar, y=2.24, dz=.225), camera=(1, .16, -.55), **LONG_ARMS)
