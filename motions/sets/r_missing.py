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
    # The belt follows the pelvis. Only the chain and plate follow gravity.
    waist = skin_part(g.b, ('pelvis', 'chest', 'thigh'), 1)
    angles = np.arange(20) * np.pi / 10
    normals = np.stack([np.sin(angles), np.cos(angles)], 1)
    # Intersect adjacent tangents to the waist. Stack three narrow bands so
    # the edges stay flush when the player rotates each segment.
    corners = np.linalg.inv(np.stack([normals, np.roll(normals, -1, 0)], 1))
    def contour(i):
        P = g.M[i][g.J.index('pelvis')][:, :3]
        centre = g.at('hips', i) + .035 * P[:, 1]
        q = (waist.pose(g.M[i]) - centre) @ P
        d = (q[abs(q[:, 1]) < .043][:, [0, 2]] @ normals.T).max(0) + .013
        xz = np.einsum('ijk,ik->ij', corners, np.stack([d, np.roll(d, -1)], 1))
        return centre + xz @ P[:, [0, 2]].T, P[:, 1], centre + (d[0] + .009) * P[:, 2]
    belt = g.over(contour)
    def edge(j, h): return lambda i: belt[i][0][j] + h * belt[i][1]
    for j in range(len(normals)):
        for h in (-.02, 0, .02): g.rod(edge(j - 1, h), edge(j, h), .011, STRAP)
    buckle = lambda i: belt[i][2]
    plate = lambda i: buckle(i) - Y * .51
    # The plate hangs edge on between the thighs. The chain runs through the bore.
    def link(i, s): return plate(i) + V(s * .026, .017, 0)
    for s in (-1, 1):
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
from sets.l_pulls import PD, pd_seat, UN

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

# Finish just below the chin with the elbows beside the ribs.
ex('Reverse Grip Lat Pulldown', 'la bi.8 ub.7 rd.4 fa.4',
   [dict(bar=(.62, .22), lean=-6, sh=(0, .012, 0)),
    dict(bar=(.016, .208), lean=-9, sh=(0, -.01, 0), el=(.25, -1, .65))], 3.4, REP,
   {**PD, 'th': UN, 'el': (.14, -1, .35)}, own=lambda S: dict(gw=.117 if S > .97 else .108),
   root='fix', rig='grip',
   gear=pd_seat(underhand_bar, y=2.24, dz=.225), camera=(1, .16, -.55), **LONG_ARMS)

# --- floor to standing
# Swing the arms through as the heels draw in. Take the weight on both feet
# before extending the legs, then absorb the landing on the way back down.
FLAT_UP = dict(lean=-88, fz=.499, fp=-77, fo=4, kn=(.08, 1, 0),
               u=(.14, -.04, -1), el=(.65, 1, 0), nod=5)
ROLL_UP = dict(hip=(0, .133, -.455), lean=-70, bend=29, fz=.399, fp=-55, fo=6, fy=.045,
               kn=(.18, 1, .2), u=(.25, 1, .37), el=(1, .14, -.3), nod=14)
SIT_UP = dict(hip=(0, .062, -.445), lean=-15, bend=22, fz=.166, fp=-24, fy=.03,
              kn=(.45, 1, .5), u=(.34, .02, 1), nod=6)
ROCK_UP = dict(hip=(0, .067, -.392), lean=23, bend=19, kn=(.54, 1, .58),
               u=(.35, .02, 1), nod=-6)
DEEP_UP = dict(hip=(0, .346, -.262), lean=41, bend=4, u=(.26, .08, 1), nod=-12)
EARS = dict(u=(1, .14, .12), el=(.65, -1, .45), eb=144)
seq('Stand-Ups', 'co q g.9 hf.6 ca.5',
    [(0, FLAT_UP), (.09, ROLL_UP), (.18, SIT_UP), (.23, ROCK_UP), (.29, DEEP_UP),
     (.38, dict(hip=(0, .69, -.154), lean=24, u=(.62, .12, 1), eb=65)),
     (.44, dict(hip=(0, 1.024, -.016), fp=22, **EARS)),
     (.48, dict(hip=(0, 1.144, -.012), fy=.103, fp=27, **EARS)),
     (.52, dict(hip=(0, 1.012, -.018), fp=18, **EARS)),
     (.60, dict(hip=(0, .768, -.125), lean=22, u=(.62, .12, 1), eb=65)),
     (.71, DEEP_UP), (.77, ROCK_UP), (.83, SIT_UP), (.92, ROLL_UP)],
    4.6, dict(fw=.103, fo=17, kn=(.44, .42, 1), el=(.65, -.8, -.3), eb=9, tw=85),
    own=lambda S: dict(hip=(0, .145, -.469 if S > .97 else -.455)),
    root='fix', fast=True, camera=(1, .19, .46))

# --- single cable
def reverse_fly(g):
    p = g.side_tower(.48, g.at('shoulderL')[1], .83)
    g.cable(p, g.d_handle('L', p))

ex('Cable Single Arm Reverse Fly', 'rd ub.7 tp.4 sd.4',
   [dict(uL=(-.46, 0, 1), elL=(1, -.4, 0)), dict(uL=(1, -.02, .10), elL=(0, -.6, -1))],
   3.4, REP, {**one_arm, 'lean': 4, 'ebL': 14, 'twL': 27},
   rig='grip-rest', gear=reverse_fly, camera=(-.36, .29, -1))

# --- walk out and back on opposite hands and feet
def crab(left, right, shift=0):
    # Each distance belongs to one hand and the opposite foot.
    l, r = max(shift, 0) * .67, max(-shift, 0) * .67
    return dict(hip=(shift, .22, (left + right) / 2),
                hL=(.222, l, left - .25), hR=(.222, r, right - .25),
                fzR=.62 + left, fyR=l, fzL=.62 + right, fyL=r)

CRAB = [crab(0, .07), crab(.07, .07, .08), crab(.14, .07), crab(.14, .14, -.08), crab(.14, .21),
        crab(.21, .21, .08), crab(.28, .21), crab(.28, .28, -.08), crab(.28, .35)]
ex('Crab Walk', 'co g.8 tr.8 fd.6 h.5', CRAB, 5.6,
   [(j / 16, min(j, 16 - j)) for j in range(17)],
   dict(lean=-45, nod=20, fw=.096, fo=8, kn=(.15, 1, .44), hy=-12, el=(-.05, .1, -1)),
   root='fix', arm='flat', lift=0, camera=(1, .36, .68))

# --- independent plate-loaded levers
from sets.h_press import sit_machine
from sets.k_rows import MR, row_machine
from sets.g_push import plank

def lever_grip(pivot, radius, angles, width, thumb):
    """Both fists follow the circular paths of the horizontal handles."""
    def hold(k, sw, p):
        s = 1 if k == 'R' else -1
        lo, hi = angles[0 if p['S'] > .97 else 1]
        angle = np.radians(lo + sw * (hi - lo))
        hand = V(s * width, pivot[0] - radius * np.cos(angle), pivot[1] + radius * np.sin(angle))
        return hand * p['S'], s * thumb * X
    return hold

# Press one lever while the other stays at chest height.
ex('Iso-Lateral Chest Press', 'ch fd.6 tr.6', alt({}, dict(swL=1, elL=(1, -.62, -.2))),
   5.4, ALT, {**SITTING, 'el': (.86, -.72, -.65)}, arm='on', root='fix', rig='grip',
   hold=lever_grip((1.565, -.224), .67, ((14, 40), (11, 38)), .29, -1),
   gear=sit_machine((.55, .18), x=.50, plates=True), camera=(.68, .21, 1))

def low_row(g):
    row_machine((.32, .53), x=.46, plates=True)(g)
    # A full-length rubber sleeve over the steel axle, exposed on both sides of the fist.
    for k in 'LR':
        g.handle(k, .091, RUBBER, .019)

# Start below the chest pad. The plates rise as the handles sweep back to the waist.
ex('Iso-Lateral Low Row', 'la ub.9 bi.7 rd.5 tp.4', [dict(sw=0), dict(sw=1)], 3.5, REP,
   {**MR, 'fz': -.02, 'el': (.12, -.56, -1)}, arm='on', root='fix', rig='grip',
   hold=lever_grip((1.345, .245), .648, ((-4, -33), (-7, -33)), .274, 1),
   gear=low_row, camera=(1, .26, -.62))

# Flat-ended rubber blocks give the supporting hand a stable base.
def row_dumbbells(g):
    for k in 'LR':
        def end(z, k=k): return lambda i: g.grip(k, i) + Z * z
        g.rod(end(-.083), end(.083), .014)
        for s in (-1, 1):
            g.move(1, .14, .14, RUBBER, end(s * .072), end(s * .13))
            g.rod(end(s * .13), end(s * .135), .031, STEEL)

def row_plank(S):
    angle, _, length = plank(.07 / S, arm=.596 if S > .97 else .60, share=0)
    return dict(lean=90 - angle, ap=angle - 24, pin=(0, -.004, .075 - length), h=(.155, .07 / S, 0))

# Transfer weight to the planted hand before the other block leaves the floor.
ex('Dumbbell Renegade Row', 'ub la.9 co.9 tr.4 bi.5 rd.5',
   alt({}, dict(hL=(.264, .445, -.245), twist=-3, side=-9)) + [dict(side=-8), dict(side=8)], 5.6,
   [(0, 0), (.08, 3), (.24, 1), (.28, 1), (.44, 3), (.5, 0),
    (.58, 4), (.74, 2), (.78, 2), (.94, 4), (1, 0)],
   dict(th=(0, 0, 1), el=(.24, .38, -1), kb=3, ha=19, nod=-10), own=row_plank,
   root='pin', at='tips', leg='fk', arm='ik', hand='w', rig='grip',
   gear=row_dumbbells, camera=(-.85, .36, .86))

# --- standing squat machine. The yoke slides vertically, without a back board.
from gear import FRAME
from sets.a_squat import FEET as SQUAT_FEET, WIDE

def squat_carriage(g):
    g.box([0, .03, -.06], [1.04, .06, .74], DARK)
    span = .192 if g.S > .97 else .156
    for s, k in ((-1, 'L'), (1, 'R')):
        rail = V(s * .446, 0, -.205)
        g.tube(rail + .06 * Y, rail + 1.82 * Y, .023)
        g.box(rail + .095 * Y, [.095, .07, .095])
        g.box(rail + .89 * Y, [.081, .06, .081], RUBBER)
        def centre(i, s=s):
            return V(s * span, g.at('shoulderR', i)[1], 0)
        pad = g.lay(centre, Y, ('chest', 'upper', 'head'), .133, .045, axis=Z, press=.001)
        def at(x, z, s=s, pad=pad): return lambda i: V(s * x, pad(i)[1], z)
        slide = at(.446, -.205)
        g.rod(lambda i: slide(i) - .07 * Y, lambda i: slide(i) + .07 * Y, .043, DARK)
        g.move(1, .06, .06, FRAME, at(0, -.205), slide)
        g.rod(at(span, -.205), at(span, .14), .022)
        g.rod(at(span, -.13), at(span, .13), .045, PAD)
        g.rod(slide, at(.69, -.205), .022)
        g.rod(at(.50, -.205), at(.57, -.205), .19, RUBBER)
        # Each short horizontal grip is joined to the outside of its pad.
        def outer(i, k=k, s=s): return g.grip(k, i) + .075 * s * X
        g.rod(at(span, .14), outer, .016, FRAME)
        g.handle(k, .075)

ex('Machine Squat', 'q g.8 ad.4', [dict(drop=-.04, lean=2), dict(drop=.21, lean=24)], 4.0, LOWER,
   {**SQUAT_FEET, 'fz': .078, 'pin': (0, 0, 0),
    'bar': (.014, .294), 'gw': .112, 'th': (-1, 0, 0), 'el': (.25, -1, 0)},
   own=lambda S: dict(fy=.06 / S), root='high', zpin='shoulders', arm='bar', barf='sh', gear=squat_carriage,
   camera=(.82, .22, 1))

# --- landmine. Follow one radius through the squat and the press.
from sets.i_raise import landmine
from sets.r_kettlebells import bell

def landmine_arm(f, k, s, sh, p, axes):
    # A close parallel handle on the sleeve lets both hands wrap fully around it.
    a = np.radians(p['sw' + k])
    axis = V(0, np.sin(a), -np.cos(a))
    centre = V(0, .06, 2 * f.S) + 2.10 * f.S * axis
    return centre + s * .102 * X, around(k, axis, f.b), unit(V(s * .22, -1, -.22))

def squat_press(g):
    pivot = V(0, .06, 2 * g.S)
    landmine(z=pivot[2])(g)
    # The camera caps the depth it allows beyond the lifter. Reserve lateral
    # space for the far two corners of the base, without adding any faces.
    g.mesh.add([[-.7, .15, 0], [.7, .15, 0]], [Y, Y], [], DARK)
    def base(k): return lambda i: g.grip(k, i) - .08 * unit(g.mid(i) - pivot)
    g.rod(base('L'), base('R'), .018, FRAME)
    for k in 'LR': g.handle(k, .08)

LM_TOP = dict(lean=10, hip=(0, 0, -.024), sw=36.4)
ex('Landmine Squat Press', 'q g.9 fd.9 tr.7 ad.5 ch.5 co.5',
   [LM_TOP, dict(drop=.232, lean=18, hip=(0, 0, -.27), sw=24),
    dict(drop=.061, lean=14, hip=(0, 0, -.076), sw=34),
    dict(lean=21, hip=(0, 0, .025), sw=52.30), LM_TOP],
   4.4, [(0, 0), (.34, 1), (.4, 1), (.53, 2), (.67, 3), (.72, 3), (.95, 4), (1, 0)],
   {**SQUAT_FEET, 'fw': .115}, root='high', arm='own', own_arm=landmine_arm, rig='grip',
   gear=squat_press, camera=(1, .10, 1.30))

# The sumo deadlift's bell translates upright. Its horns are 163 mm apart
# on both rigs. Let the thumbs follow the curve into the top of the handle.
ex('Kettlebell Sumo Squat', 'ad g.95 q.85 h.4',
   [dict(drop=.0225, lean=6, sh=(0, 0, .054), bar=(-.38, .29)),
    dict(drop=.216, lean=24, bar=(-.38, .255))], 4.0, LOWER,
   dict(WIDE, fw=.19, kn=(.8, .05, 1), gw=.0815, th=(-.10, 1, 0), el=(.7, 0, -1)),
   arm='bar', barf='sh', real=('gw',), rig='grip', load=.3,
   prop='goblet-kettlebell', camera=(.62, .21, 1))


# --- wall and floor
from flow import blend
from sets.e_glutes import SIDE, sidemat
from sets.l_pulls import H, OV

def wall_z(S):
    return (.855 if S > .97 else .824) * S

def wall_hand(f, k, s, sh, p, axes):
    # Rotate the floor contact to the wall, fingers up.
    q = around(k, -s * X, f.b)(Z)
    depth = f.b.lay(k, q, 0, 0)[1] + .0025
    span = .21 if f.S > .97 else .17
    at = V(s * span * f.S, 1.45 * f.S, wall_z(f.S) - depth)
    x, y, z = p['el' + k]
    return at, lambda axis: pitch(-90) @ q, unit(V(s * x, y, z))

def wall(g):
    g.box([0, .97 * g.S, wall_z(g.S) + .025], [.92, 1.94 * g.S, .05], STEEL)

# Start past the toes, then tip the whole plank about the ankles.
ex('Wall Push-Up', PU, [dict(lean=16, hip=(0, 0, .16)), dict(lean=29, hip=(0, 0, .351))],
   3.2, LOWER, dict(fw=.076, fo=4, drop=-.02, nod=3, el=(.75, -1, -.06)),
   root='high', arm='own', own_arm=wall_hand, stiff=True,
   rig='palm-bend', gear=wall, camera=(1, .16, -.52))

# Press up, shift onto the left palm and roll the knees with the pelvis.
T_HIGH = dict(lean=77.1, sh=(.008, 0, 0))
T_LOW = dict(lean=91.5, sh=(.008, 0, 0))
T_SHIFT = dict(lean=78.1, pside=-3.4, sh=(.008, 0, 0), knL=(-.17, -1, .16), knR=(.17, -1, .16))
T_OPEN = dict(lean=70.25, pturn=44, turn=.6, shL=(0, 0, -.007), shR=(.008, 0, 0),
              knL=(-1, -1, .1), knR=(1, -1, .1),
              flR=0, uR=(1, .02, .08), elR=(.08, -1, -.22))
# Stack the shoulders across the sloping plank. The small outward angle
# of the upper arm cancels the last four degrees of elbow bend at the wrist.
T_SIDE = dict(lean=58.6, pturn=90, turn=7.6, side=7, shL=(-.018, -.054, 0),
              knL=(-1, 0, 0), knR=(1, 0, 0), flR=0, uR=(.033, 1, 0), elR=(1, 0, 0))

def t_arm(f, k, s, sh, p, axes):
    # Unfold the wrist as the free hand lifts and sweep a straight arm up.
    flat = around(k, -s * X, f.b)(Z)
    pin = f.b.lay(k, flat, s * .19 * f.S, 0)
    side = V(s, 1, 1)
    pole = unit(side * p['el' + k])
    t = p['fl' + k]
    if t >= 1: return pin, lambda axis: flat, pole
    hand, q, _ = f.fk(k, s, sh, unit(side * p['u' + k]), pole, 4, 171, 0)
    at = (1 - t) * hand + t * pin + .11 * t * (1 - t) * Y
    turn = blend(q(Z), flat, t)
    return at, lambda axis: turn, pole

def t_sole(a):
    return roll(a) @ pitch(68 + abs(a) / 4)

def t_foot(k, sw, p):
    b, a = p['b'], p['pturn']
    sd = -1 if k == 'L' else 1
    angles = np.arange(-90, 91)
    # Roll from the toes to either edge. Cancel the displacement of the
    # current contact point at each degree, once per foot and body.
    paths = b.__dict__.setdefault('t_roll', {})
    if k not in paths:
        b.stand(k, t_sole(0), 0, 0)
        frames = np.array([t_sole(i) for i in angles])
        heights = b.soles[k] @ frames[:, 1].T
        contact = b.soles[k][heights.argmin(0)]
        step = np.einsum('ijk,ik->ij', -np.diff(frames, axis=0), (contact[:-1] + contact[1:]) / 2)
        path = np.vstack((V(0, 0, 0), step.cumsum(0)))
        path -= path[90]
        path[:, 1] = -heights.min(0)
        paths[k] = path.T
    F = t_sole(a)
    ankle = V(sd * .13, 0, -1.373) * p['S']
    ankle += [np.interp(a, angles, row) for row in paths[k]]
    # The skin over the inside ankle follows the shin as well as the foot.
    ankle[1] += (.009 if p['S'] > .97 else .007) * np.clip((sd * a - 84) / 6, 0, 1)
    sole = V(0, .003, .5 * (b.toe + b.heel)) - b.p['ankle' + k] * V(0, 1, 1)
    return ankle + F @ sole, F @ Y, F @ Z

def foot_edges(f, w, M, pose):
    # Both legs stay long. The pelvis lies on the perpendicular bisector
    # of the two ankle targets after subtracting the hip offsets.
    b, P = f.b, pose['pelvis']
    left, right = [pose['feet'][k][0] - P @ (b.p['hip' + k] - b.p['hips']) for k in 'LR']
    d = (right - left) / 2
    axis = P @ Y
    if f.S > .97: axis += .11 * P[1, 0] ** 2 * Y   # space for the broader supporting shoulder
    line = unit(axis - X * ((axis @ d) / d[0]))
    hips = (left + right) / 2 + line * np.sqrt((.999 * (b.thigh + b.shin)) ** 2 - d @ d)
    return w['hips'] - hips

T_REP = [(0, 0), (.085, 1), (.17, 0), (.205, 2), (.256, 3), (.315, 4), (.37, 4),
         (.423, 3), (.465, 2), (.493, 0)]
ex('T Push-Up', 'ch tr.8 ob.8 fd.7 co.7',
   [T_HIGH, T_LOW, T_SHIFT, T_OPEN, T_SIDE, mirror(T_SHIFT), mirror(T_OPEN), mirror(T_SIDE)],
   8.4, T_REP + [(t + .5, j + 3 if j >= 2 else j) for t, j in T_REP] + [(1, 0)],
   dict(fo=0, kn=(0, -1, .16), u=(.45, -1, .17), fl=1, el=(.62, .08, -1), nod=-8),
   root='pin', at=foot_edges, leg='on', step=t_foot,
   own=lambda S: dict(sh=(-.024, .075 if S > .97 else .03, 0)),  # raised shoulder in T_SIDE
   arm='own', own_arm=t_arm, stiff=True, rig='palm-bend', camera=(.42, .38, 1))

def march_support(S):
    if S > .97: return dict(pin=(0, .056, -1.03), u=(.30, -.115, 1))
    return dict(pin=(0, .065, -1.03), u=(.30, -.092, 1))

ex('Glute Bridge March', 'g h.7 co.7 hf.5 q.3',
   alt(up_(25), up_(25, fyL=.66, fzL=-.153, fpL=-72)), 4.8, ALT,
   {**BRIDGE, **PALMS, 'fz': -.15}, own=march_support,
   rig='palm-flat', gear=lambda g: g.mat(-1.45, -.36, .82), lift=0, **ONBACK)

# Cross the top foot in front of the lower knee. Only the straight leg lifts.
def adduction_mat(g):
    g.box([-.05, .006, .10], [1.9, .012, .86], BLUE, .005)

ex('Side-Lying Hip Adduction', 'ad co.3', [dict(haL=2.65), dict(haL=-13.6)], 3.2, REP,
   dict(SIDELIE, floor=.019, hfL=2, kbL=3, uL=(.11, 1, .25), ebL=85, tilt=16,
        fwR=.19, fzR=.325, fyR=.012, foR=-40, knR=(.4, 1, .5),
        hR=(-.32, .013, .344), elR=(.25, -1, .85)),
   own=lambda S: dict(side=-6 if S > .97 else -.6),
   **{**SIDE, 'gear': adduction_mat, 'on': ('upperL', 'chest', 'fore0L')},
   legL='fk', legR='plant', armR='flat')

# Turn the pelvis with the knees, keeping the chest square to the bar.
ex('Hanging Oblique Knee Raise', 'ob co.9 hf.8 fa.3',
   alt(dict(hf=-2, kb=8, bar=(.75, 0), lean=-1),
       dict(hf=104, kb=110, bar=(.74, .06), lean=-8, bend=12, pturn=30, twist=-30)),
   5.6, ALT, dict(pin=(0, H, 0), gw=.165, th=OV, el=(1, -.7, -.1), ha=1, ap=26),
   **LONG_ARMS, root='pin', at='hands', axes=(0, 1, 1), leg='fk', rig='grip',
   gear=rack, camera=(.42, .1, 1))


# --- jump and lifts
from sets.d_hinge import stride

# The feet come together in the air, before the knees soften on landing.
STAR_DIP = dict(drop=.105, lean=29, nod=-8, u=(.11, -1, .02))
STAR_OFF = dict(drop=-.035, fp=28, lean=4, u=(.44, -1, .03))
STAR_RISE = dict(drop=-.083, fy=.068, fp=35, fw=.065, u=(.9, -.68, .04))
STAR_OUT = dict(drop=-.155, fy=.19, fp=34, fw=.165, u=(1, .1, .04))
STAR_TOP = dict(drop=-.19, fy=.32, fp=38, fw=.272, u=(1, .92, .04))
jump('Star Jump', [(0, STAR_DIP), (.16, STAR_OFF), (.19, STAR_RISE), (.235, STAR_OUT), (.32, STAR_TOP),
                   (.405, STAR_OUT), (.45, STAR_RISE), (.48, STAR_OFF), (.65, STAR_DIP),
                   (.82, dict(drop=.012, u=(.16, -1, .05)))],
     1.65, 'q g.9 ca.8 ab.7 sd.7 ad.5 h.5', dict(fw=.042, fo=5, kn=(.08, 0, 1), eb=8),
     camera=(.32, .14, 1))

# Both bells start outside the shoes. Pull close, turn the elbows through,
# receive in a front squat and finish standing before lowering the weights.
DB_FLOOR = dict(drop=.29, lean=61, nod=-12, h=(.186, -.64, -.07))
DB_KNEES = dict(drop=.12, lean=50, nod=-10, h=(.185, -.64, -.075))
DB_DRIVE = dict(drop=.045, lean=14, h=(.178, -.64, .02))
DB_EXTEND = dict(drop=-.026, lean=-3, fp=21, h=(.136, -.61, .095), sh=(0, .04, 0))
DB_PULL = dict(drop=.018, lean=0, h=(.116, -.28, .23), el=(1, .4, -.35),
               th=(-.75, .5, .45), sh=(0, .042, 0))
DB_TURN = dict(drop=.095, lean=6, h=(.08, .01, .28), el=(.8, -.6, -.2), th=(-.85, .3, -.35))
DB_RACK = dict(h=(.068, .151, .105), th=(-.24, -.48, -1), el=(.21, -.4, 1))
DB_SQUAT = dict(**DB_RACK, drop=.316, lean=21)
DB_UNRACK = dict(drop=.012, lean=2, h=(.093, .092, .235), el=(.4, -1, .3), th=(-.67, .06, -.8))
DB_LOWER = dict(drop=.038, lean=8, h=(.098, -.27, .265), el=(.7, -.75, -.5), th=(-.55, .8, .3))
seq('Dumbbell Clean', CM,
    [(0, DB_FLOOR), (.12, DB_KNEES), (.20, DB_DRIVE), (.25, DB_EXTEND), (.30, DB_PULL),
     (.35, DB_TURN), (.405, dict(**DB_RACK, drop=.18, lean=15)), (.46, DB_SQUAT),
     (.54, dict(**DB_RACK, drop=.23, lean=17)), (.65, DB_RACK), (.70, DB_RACK),
     (.745, DB_UNRACK), (.795, DB_LOWER), (.85, DB_DRIVE), (.92, DB_KNEES)],
    5.2, dict(fw=.082, fo=14, kn=(.25, 0, 1), th=(0, 0, 1), el=(.45, 0, -1)),
    quick=[(.20, .46)], arm='ik', far=.997, fit={0: ('hands', .077)}, root='bal',
    fast=True, prop='dumbbell', held='LR', load=.25, camera=(.84, .19, 1))

# Transfer weight over the supporting foot, offset slightly opposite the load.
def overhead_stride():
    steps = stride({}, L=.23, knee=.075)
    for key, x in zip(steps, (.017, .069, .017, -.035)):
        key['hip'] = (x, 0, 0)
    return steps

ex('Dumbbell Overhead Carry', 'ob co.9 sd.8 fd.8 tp.8 tr.6 fa.6', overhead_stride(), 2.8,
   [0, .25, .5, .75], dict(fw=.034, fo=6, kn=(.08, 0, 1), uL=(.035, 1, 0),
                          elL=(1, 0, .2), twL=103, ebL=4, uR=(.21, -1, .04), ebR=14),
   flow=True, root='high', lift=0, rig='grip-rest', prop='dumbbell', held='L', camera=(-.66, .16, 1))


# --- shoulder rotation, forearm support and front rack
from gear import BAND, BLUE
from sets.m_core import CROSS, ep, eplank
from sets.j_arms import over

# The elbow stays at the side. Only the direction of the forearm changes.
ROTATION_SIDE = mirror({**SIDELIE, 'floor': .019, 'hf': 26, 'kb': 48, 'ha': 0,
                        'uL': (.11, 1, .25), 'ebL': 85, 'tilt': 16,
                        'uR': (.075, -1, .09), 'ebR': 90, 'twR': 90})
ex('Dumbbell Side-Lying External Rotation', 'rd ub.5',
   [dict(elL=(.72, 0, -1)), dict(elL=(-1, 0, -.54))], 3.6, REP, ROTATION_SIDE,
   own=lambda S: dict(side=6 if S > .97 else .6), rig='grip-rest', prop='dumbbell-small', held='L',
   root='rest', on=('upperR', 'chest', 'fore0R', 'thighR'), af='c', leg='fk',
   gear=sidemat, camera=(.37, .54, 1))

def plank_plate(g):
    g.mat(-1.7, .45)
    back_plate(g)

eplank('Weighted Plank', 'co fd.5 g.4 q.3 ob.4', [ep(0), ep(1)],
       own=lambda S: dict(pin=(0, .081, 0), hf=1.2, wr=-4) if S > .97 else dict(pin=(0, .059, 0), hf=.35),
       gear=plank_plate, camera=(1, .46, .42))

def front_bells(g):
    for k in 'LR': bell(g, k, 'rack')

ex('Kettlebell Front Squat', 'q g.8 ad.4 co.5 ub.4',
   [dict(drop=.004), dict(drop=.246, lean=21)], 4.0, LOWER,
   {**SQUAT_FEET, 'h': (-.014, .08, .157), 'th': (-.022, 0, -1), 'el': (.36, -1, .3)},
   arm='ik', rig='grip', load=.3, gear=front_bells, camera=(.73, .24, 1))

# From under both shoes up behind the shoulders, outside the elbows.
def overhead_band(g):
    def anchor(k, s):
        return lambda i: g.sole(k, i, .004, .02) + s * .106 * X
    g.stretch(anchor('L', -1), anchor('R', 1), .03)
    for k, s in (('L', -1), ('R', 1)):
        g.handle(k, .08, RUBBER, .018)
        end = lambda i: g.grip(k, i) - s * .08 * g.across(k, i)
        g.stretch(anchor(k, s), end, .025, BAND)

over('Band Triceps Extension', overhead_band, base=dict(fw=.118, fzL=0, fzR=0, fpL=0,
     fy=.008, lean=8, drop=.012, u=(.15, 1, .04)), keys=[dict(eb=110), dict(eb=6)],
     camera=(1, .20, -.54))

# --- stability ball
def swiss_ball(g, radius, z, support):
    # Compress the ball until its upper surface touches the loaded skin.
    r = radius * g.S
    skin = skin_part(g.b, support, 2)
    def top(i):
        x, y, dz = (skin.pose(g.M[i]) - z(i) * Z).T
        d = (x*x + dz*dz) / r**2
        inside = d < 1
        height = 2 * y[inside] / (1 + np.sqrt(1 - d[inside]))
        return V(0, min(height.min(initial=2*r), 2*r), z(i))
    g.move(2, 2*r, 2*r, BLUE, lambda i: z(i) * Z, top)

def lumbar_ball(g):
    swiss_ball(g, .285, lambda i: -.62 * g.S, ('pelvis', 'chest', 'thigh'))

ex('Stability Ball Crunch', 'co ob.5 hf.3', [dict(bend=-15, nod=4), dict(bend=23, nod=11)],
   3.4, REP, {**CROSS, 'uL': (.30, -.47, .83), 'uR': (.30, -.83, .67),
              'hip': (0, .60, -.41), 'fw': .102, 'fo': 9, 'lean': -77,
              'kn': (.16, 1, .35)}, root='fix', af='c', gear=lumbar_ball, camera=(1, .28, .41))

def rolling_ball(g):
    # The ball rolls from below the shins toward the feet.
    swiss_ball(g, .285, lambda i: g.limb('L', .58, i=i)[2], ('thigh', 'shin', 'foot'))

ex('Stability Ball Knee Tuck', 'co hf.7 fd.5', [dict(lean=92, hf=2, kb=4),
   dict(lean=135, hf=135, kb=114, bend=3)], 3.8, REP,
   dict(h=(.193, 0, 0), el=(.65, 0, -1), pin=(0, .574, -.09), ha=1, ap=51, nod=-8),
   own=lambda S: {} if S > .97 else dict(h=(.155, 0, 0), pin=(0, .556, -.09)),
   root='pin', at='shoulders', leg='fk', arm='flat', gear=rolling_ball, camera=(1, .32, .43))


# --- tyre. Two flips return each tread to its starting orientation.
# Track the lifter's steps as in the carries. The far edge takes the load
# until the tyre passes vertical, then the opposite side falls away.
FLIP_TIMES = [0, .08, .18, .27, .33, .39, .46, .52, .57, .61, .65, 1]
FLIP_ANGLES = [0, 0, 14, 33, 48, 65, 86, 107, 126, 149, 180, 180]

def tyre_pose(p):
    t = 2 * p['t']
    a = np.interp(t % 1, FLIP_TIMES, FLIP_ANGLES)
    R = pitch(a)
    up, across = abs(R[1, 1]), abs(R[1, 2])
    # Support the tyre on the bead, tread or rounded sidewall as it tips.
    height = max(.332 * across + .238 * up + .084, .620 * across + .164 * up,
                 .485 * across + .079 * up + .145)
    return V(0, height, p['bar'][1]) * p['S'], R, int(t) % 2, a

def tyre(g):
    frames = g.over(lambda i: tyre_pose(g.W[i]['p']))
    def point(v):
        def at(i):
            c, R, flip, _ = frames[i]
            return c + R @ (v * V(1, -1, -1) if flip else v) * g.S
        return at

    # The continuous bead leaves room for the fingers under the outside edge.
    def radial(j):
        a = np.pi * j / 14
        return np.sin(a) * X + np.cos(a) * Z
    for j in range(28):
        for s in (-1, 1):
            for radius, offset, rubber in ((.485, .079, .145), (.332, .238, .084)):
                a = radius * radial(j - .15) + s * offset * Y
                b = radius * radial(j + 1.15) + s * offset * Y
                g.rod(point(a), point(b), rubber * g.S, RUBBER)
            # Short paired blocks with gaps for the chest and forearms.
            if j % 14 not in (0, 2, 12):
                tread = .60 * radial(j)
                g.move(1, .08 * g.S, .07 * g.S, 0x454D56,
                       point(tread + s * .020 * Y), point(tread + s * .164 * Y))

def tyre_hand(f, k, s, sh, p, axes):
    # Scoop under the tread with long arms. Release the lip before turning
    # the palms forward against the sidewall for the final shove.
    c, R, _, angle = tyre_pose(p)
    if 2 * p['t'] % 1 > .68: R, angle = np.eye(3), 0  # approach the next edge
    side = V(s, 1, 1)
    x, z = (.36, -.434) if f.S > .97 else (.318, -.474)
    lift = c + R @ V(s * x, -.278, z) * f.S
    depth = (.29 if f.S > .97 else .284) + .052 * max(0, R[1, 1])
    push = c + R @ V(s * .248, -depth, -.48) * f.S
    t = np.clip(p['fl' + k], 0, 1)
    hand = (1 - t) * lift + t * push - .38 * t * (1 - t) * f.S * Z
    under = R @ yaw(-s * 17) @ around(k, s * X, f.b)(Z)
    forward = pitch(max(-65, angle - 158)) @ around(k, -s * X, f.b)(Z)
    edge = around(k, Y, f.b)(Z)
    q = blend(under, edge, 2*t) if t < .5 else blend(edge, forward, 2*t - 1)
    free = np.clip(p['sw' + k], 0, 1)
    pole = unit(side * p['el' + k])
    if free:
        at, turn, _ = f.fk(k, s, sh, unit(side * p['u' + k]), pole, 12, 88, 0)
        arc = .33 * Y - .53 * Z if t < .5 else -.38 * Z
        hand = (1 - free) * hand + free * at + free * (1 - free) * arc
        q = blend(q, turn(Z), free)
    return hand, lambda axis: q, pole

def flip_step(y, z, lean, centre, nod=None, **kw):
    return dict(hip=(0, y, z), lean=lean, bar=(0, centre), nod=-.21 * lean if nod is None else nod, **kw)

FLIP_START = flip_step(.317, -.17, 66, .986, nod=-29, fp=19, kn=(.88, 0, 1), sh=(0, .01, .032))
FLIP = [
    (0, FLIP_START), (.04, FLIP_START), (.08, FLIP_START),
    (.12, flip_step(.368, -.154, 62, .969, nod=-27, fp=22, fz=-.032, kn=(.69, 0, 1), sh=(0, .005, .015))),
    (.18, flip_step(.423, -.094, 53, .945, nod=-23, fp=26, fz=-.09, kn=(.49, 0, 1))),
    (.27, flip_step(.643, .002, 42, .920, fl=.015, fpL=31, fzL=-.18,
                    fpR=25, fyR=.045, fzR=-.105, knR=(.84, 0, 1))),
    (.33, flip_step(.775, .01, 32, .872, fl=.45, fpL=29, fzL=-.30, fzR=.082, knR=(.7, 0, 1))),
    (.39, flip_step(.787, .015, 26, .915, fl=.93, fpL=33, fzL=-.44, fzR=.18)),
    (.46, flip_step(.798, .035, 24, .83, fl=1, fpL=35, fzL=-.38, fzR=.135)),
    (.52, flip_step(.82, .055, 24, .902, fl=1, fpL=30, fzL=-.34, fzR=.10)),
    (.57, flip_step(.871, .04, 19, .93, fl=1, sw=1, u=(.14, -.27, 1), fyL=.09, fzL=-.10)),
    (.61, flip_step(.906, 0, 13, 1.13, fl=1, sw=1, u=(.13, -.64, 1), fzL=.11, fzR=-.14)),
    (.65, flip_step(.906, 0, 8, 1.25, fl=1, sw=1, u=(.17, -1, .34), fzL=.15, fzR=-.23)),
    (.73, flip_step(.927, 0, 3, 1.04, sw=1, fyR=.07, fzR=-.06)),
    (.80, flip_step(.905, -.03, 9, .97, sw=1)),
    (.91, flip_step(.49, -.16, 54, .98, sw=1, u=(.4, -1, -.04))),
    # Settle into the stance before taking the weight on the next flip.
    (.96, flip_step(.34, -.174, 65, .99, nod=-28, fp=18, kn=(.85, 0, 1),
                    sh=(0, .01, .03), sw=.42, u=(.37, -1, .09)))]
seq('Tire Flip', 'g q.9 h.8 ca.5 co.7 ub.6 ch.6 fd.5 tr.5',
    [((j + t) / 2, key) for j in range(2) for t, key in FLIP], 11.6,
    dict(fw=.124, fo=18, kn=(.38, 0, 1), el=(.12, -.02, -1)),
    arm='own', own_arm=tyre_hand, root='fix', rig='palm-bend', gear=tyre,
    camera=(1, .35, .43), fast=True)

# --- seated arm cycle. Opposite cranks share one shoulder-height axle.
def crank_grip(k, sw, p):
    s = -1 if k == 'L' else 1
    a = 2 * np.pi * p['t']
    return V(.204 * s, 1.015 + .146 * s * np.cos(a), .137 + .146 * s * np.sin(a)) * p['S'], -s * X

def arm_cycle(g):
    seat = g.pad(('pelvis', 'thigh'), Y, (.41, .40, .085), centre=g.at('hips') + .025 * Z)
    axle = V(0, 1.015, .137) * g.S
    g.beam(seat - .075 * Y, V(0, .04, seat[2]), .075)
    g.box([0, .035, seat[2]], [.59, .07, .10])
    g.box([0, .035, .46], [.68, .07, .10])
    g.beam([0, .04, seat[2]], [0, .04, .46], .075)
    g.beam([0, .04, .46], axle + .16 * Z, .085)
    g.box(axle + .13 * Z, [.17, .24, .36], DARK, .04)
    g.tube(axle - .115 * X, axle + .115 * X, .047)
    g.box(axle + .16 * Y + .17 * Z, [.22, .14, .055], FRAME)
    g.box(axle + .16 * Y + .14 * Z, [.17, .095, .01], 0x3D6169)
    for k, s in (('L', -1), ('R', 1)):
        def hub(i, s=s): return axle + .105 * s * X
        def end(i, k=k, s=s): return V(.105 * s, *g.grip(k, i)[1:])
        g.rod(hub, end, .022, FRAME)
        g.rod(end, lambda i: g.grip(k, i) + .084 * s * X, .017, RUBBER)

ex('Arm Ergometer', 'fd ch.8 tr.8 bi.7 ub.6 la.5 co.4', [{}, {}], 1.65, HOLD,
   {**MR, 'fz': .12, 'lean': 3, 'el': (.44, -1, -.65), 'th': (-1, 0, 0)},
   arm='on', hold=crank_grip, root='fix', rig='grip', gear=arm_cycle, camera=(.95, .25, .6))
