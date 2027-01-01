"""The rest of the exercises that Grizzly Grit needs and the collection lacks."""
from lib import *
import numpy as np
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP, BLUE
from sets.a_squat import FEET, UP_, SIDES_
from sets.m_core import matf, mat_height, floor, LEGF, FEET as FEETF
IN, NEU = (-1, 0, 0), (0, 0, -1)
HORN = 0xC9A67B

def placed(room=False, fixed=False):
    """An arm whose hand is given: `h` is its place from the shoulder, or in the room, and `hw` where the palm looks.
    The fingers follow the forearm as far as the palm lets them, or point at `th` when fixed."""
    def arm(F, k, sd, sh, p, A):
        b = F.b; g = lambda n: V(*p[n + k]) * V(sd, 1, 1); q = np.eye(3) if room else A; x = (0 if room else sh) + q @ (g('h') * F.S); n = unit(q @ g('hw')); f = unit(q @ g('th'))
        a0 = b.p['gripR' + k][:, 1]; n0 = unit(Z - a0 * (Z @ a0)); rest = np.stack([np.cross(a0, n0), a0, n0], 1)
        def Q(axis): a = f if fixed else np.asarray(axis); y = unit(a - n * (a @ n)); return np.stack([np.cross(y, n), y, n], 1) @ rest.T
        if 'brace' in p: return x, Q, unit(A @ g('el'))
        d = x - sh; far = (b.arm + np.linalg.norm(b.grip[k])) * .985; return sh + d * min(1, far / np.linalg.norm(d)), Q, unit(A @ g('el'))
    return arm

# --- legs
from sets.b_lunge import COS, lunge, fwd, M as LUNGEM
from sets.i_raise import SW, landmine
side_ = {'drop': .215, 'lean': 34, 'hip': (-.30, 0, 0), 'foL': 24, 'knL': (.55, 0, 1), 'foR': 10}
ex('Lateral Squat', 'q g.9 ad.9 h.4', alt(dict(drop=.045, lean=8), side_), 6.0, ALT, {**COS, 'fw': .235, 'fo': 16, **CHEST}, root='bal')
ex('Landmine Squat', 'q g.9 ad.5 co.4', [dict(drop=.004, lean=10, h=(-.14, -.20, .42)), dict(drop=.235, lean=12, h=(-.14, -.14, .24))], 4.0, LOWER, {**FEET, 'th': (.2, 1, .3), 'el': (.6, -1, -.1)}, arm='ik', rig='grip', gear=landmine(z=1.95), camera=(1, .22, .8))
lunge('Dumbbell Overhead Lunge', 'q g.9 h.45 ad.4 fd.5 co.4', {}, fwd(lean=2), dict(uL=(.10, 1, .02), elL=(1, 0, .3), ebL=5, twL=170, uR=(.55, -1, .05), elR=(.4, 0, -1), ebR=22, twR=80, sh=(0, .01, 0)), prop='dumbbell', held='L', rig='overhead', camera=(-.9, .2, .9))
def ghd(g):
    """The knees rest behind a round pad, the feet are held between rollers."""
    y = g.at('kneeR')[1]; z = g.at('kneeR')[2]; g.fix(0, .30, .30, PAD, [-.25, y - .235, z + .13], [.25, y - .235, z + .13]); g.beam([0, .03, z + .12], [0, y - .37, z + .12], .08); g.box([0, .03, z + .12], [.70, .06, .10])
    r = g.roller(.90, -.09, 'LR')(0); q = g.roller(.86, .09, 'LR')(0); s = (g.sole('L', 0) + g.sole('R', 0)) / 2; g.slab([0, s[1] - .02, s[2] - .015], Z, (.46, .34, .03), FRAME, .008); e = s[2] - .05
    g.beam([0, .03, e], [0, s[1] + .02, e], .07); g.box([0, .03, e], [.70, .06, .10]); g.beam([0, .06, e], [0, .06, z + .12], .07); g.beam([0, .42, e], [0, .42, z + .12], .055)
    for x in (-1, 1): [g.beam([x * .24, *p[1:]], [x * .24, s[1] - .02, e], .03) for p in (r, q)]
def gh(L): return dict(lean=L, kb=max(4, 90 - L))
ex('Glute Ham Raise', 'h g.6 ca.5 lb.4', [{**gh(4), **CHEST}, {**gh(88), **CHEST}], 4.6, (.05, .46, .52, .93), dict(pin=(0, .86, 0), hf=2, ha=3, ap=2), root='pin', at='knees', leg='fk', af='c', gear=ghd, camera=(1, .2, .55))

# --- push-ups and dips on the floor and in rings
from sets.g_push import plank, pushup, gripped, DIP_TOP, PRESSED, DK, PU
from sets.p_straps import frame, YEL
def ring_(g, k, A, r=.095):
    """A wooden ring that hangs from A and lies in the hand."""
    n = 20; c = lambda i: g.grip(k, i) + unit(A - g.grip(k, i)) * r
    def p(i, j): up = unit(A - g.grip(k, i)); x = g.across(k, i); x = unit(x - up * (x @ up)); a = 2 * np.pi * j / n; return c(i) + (x * np.sin(a) - up * np.cos(a)) * r
    for j in range(n): g.rod(lambda i, j=j: p(i, j), lambda i, j=j: p(i, j + 1), .0145, HORN)
    g.move(1, .034, .006, STRAP, lambda i: A, lambda i: p(i, n // 2))
def rings(z=0., wide=.95, x=.24, y=2.55):
    def g_(g):
        A = frame(g, z * g.S, y, wide)
        for s, k in SIDES_: ring_(g, k, A + V(s * x, 0, 0))
    return g_
a, back, L = plank(0, 0, .485); a2, _, L2 = plank(0, 0, .20, share=.3); Z0 = -back - L
OAP = dict(hR=(-.150, -.36, -.040), hwR=(-.5, 0, -1), thR=(-1, .30, .5), elR=(1, -.3, -.6))      # the free hand lies on the lower back
ex('One-Arm Push-Up', 'ch tr.9 fd.7 co.6 ob.5', [dict(lean=90 - a, ap=66 - 90 + a, twist=-4), dict(lean=90 - a2, ap=66 - 90 + a2, twist=-9, pturn=-3)], 3.6, (.05, .48, .54, .93), {'hL': (.12, 0, .03), 'elL': (.6, -1, -.1), 'pin': (0, 0, Z0), 'kb': 3, 'ha': 21, 'nod': -10, **OAP}, root='pin', at='tips', leg='fk', arm='fk', armL='flat', armR='own', own_arm=placed(fixed=True), af='c', camera=(1, .42, .45))
RINGH = dict(hw=(-1, -.75, 0), th=(.75, -1, 0)); RINGA = dict(arm='own', own_arm=placed(room=True, fixed=True))      # the hand presses down on the ring: the palm looks down and in, the fingers close from outside
gripped('Ring Push-Up', 'ch tr.8 fd.7 co.6', .205, .13, (0, 0, 1), (.45, .2, -1), low=.33, prop=None, held=None, gear=rings(x=.235, y=2.3, wide=.80), camera=(.7, .30, 1))
e = ALL[-1]; e['spec']['modes'].update(RINGA); e['spec']['base'].update(RINGH)
ex('Ring Dips', 'ch tr.9 fd.6 co.4', [DIP_TOP, dict(brace=0, hip=(0, 1.044, -.083), lean=26, el=(.15, .1, -1), hf=30, nod=-6)], 3.4, LOWER, {**PRESSED, 'h': (.255, 1.20, 0), **RINGH}, **{**DK, **RINGA, 'gear': rings(x=.68)})
def dip_help(g):
    from flow import skin_part
    shin = skin_part(g.b, ('shin',), 1)
    def k(i):
        # The shins lie level on the pad, which rises with the knees.
        return V(0, shin.pose(g.M[i])[:, 1].min(), g.at('kneeR', i)[2] - .10)
    g.move(1, .36, .30, PAD, lambda i: k(i) + V(0, -.07, 0), k); g.move(1, .06, .06, FRAME, lambda i: k(i) + V(0, -.10, 0), lambda i: V(0, k(i)[1] - .10, -.66)); g.beam([0, 0, -.68], [0, 1.95, -.68], .08); g.box([0, .03, -.30], [.62, .06, 1.0]); g.tower(-.76, .5, height=2.1)
    for s, q in SIDES_: x, y, z = g.grip(q, 0); g.tube([x, y, z - .16], [x, y, z + .10], .019, RUBBER); g.beam([x, y, z - .14], [x, y, -.66], .05); g.beam([x, 0, -.66], [x, y + .03, -.66], .055)
    x = abs(g.grip('L', 0)[0]); g.beam([-x, g.grip('L', 0)[1], -.68], [x, g.grip('L', 0)[1], -.68], .05)
ex('Machine Assisted Dips', 'ch tr.9 fd.6', [DIP_TOP, dict(brace=0, hip=(0, 1.055, -.084), lean=22, hf=26, kb=94, nod=-6)], 3.4, LOWER, {**PRESSED, 'hf': 2, 'kb': 88, 'ap': 40}, **{**DK, 'gear': dip_help, 'camera': (.9, .2, .8)})

# --- chest with a plate and dumbbells
ex('Svend Press', 'ch fd.6 tr.5', [dict(h=(-.150, -.15, .20)), dict(h=(-.150, -.08, .60))], 3.4, REP, {**SW, 'th': (0, 1, .1), 'el': (1, -.5, -.3)}, prop='plate-side', arm='ik', rig='palm-flat', camera=(.8, .22, 1))
from sets.f_bench import db_press, over
db_press('Dumbbell Squeeze Press', 'ch fd.6 tr.6', th=(0, 1, 0), keys=[dict(h=(-.115, *over(0, .02, .62)), el=(1, -.5, -.1)), dict(h=(-.115, -.14, .24), el=(1, -.7, -.3))])
ATW = [dict(u=(.12, -1, .22), el=(.6, 0, -1)), dict(u=(.80, -.62, .16), el=(.4, -.3, -1)), dict(u=(1, .25, .12), el=(.1, -.3, -1)), dict(u=(.55, 1, .16), el=(.4, .3, -1)), dict(u=(.08, 1, .30), el=(1, .2, -.4))]
ex('Dumbbell Around the World', 'ch fd.7 sd.6', ATW, 5.0, [(0, 0), (.03, 0), (.14, 1), (.24, 2), (.34, 3), (.46, 4), (.52, 4), (.64, 3), (.74, 2), (.84, 1), (.97, 0), (1, 0)], {**lying(0), 'eb': 14, 'tw': 4}, prop='dumbbell', held='LR', gear=lambda g: g.bench(False), **{**LIE(), 'camera': (.7, .55, .8)}); e = ALL[-1]; e['spec'].update(flow=True, keys=ATW + ATW[3:0:-1], times=[0, .13, .25, .37, .5, .63, .75, .87])

# --- upside down
def wall_at(z, h=2.3, w=1.5): return lambda g: g.box([0, h / 2, z * g.S + (.03 if z > 0 else -.03)], [w, h, .06], 0xDDE2E6, .01)
UPS = {'h': (.205, 0, 0), 'hf': 0, 'kb': 3, 'ha': 1.5, 'ap': 56, 'el': (.55, .1, -1)}; UPK = dict(root='fix', leg='fk', arm='flat', rig='palm-bend')
ex('Handstand Hold', 'fd tr.7 tp.6 co.6 fa.4', [dict(hip=(0, 1.09, .03), lean=180), dict(hip=(0, 1.09, .02), lean=181, hf=-1)], 4.0, HOLD, {**UPS, 'nod': -24}, camera=(1, .12, .7), **UPK)
ex('Handstand Push-Up', 'fd tr.9 sd.7 tp.5 ch.4', [dict(hip=(0, 1.085, .085), lean=183, hf=-1, nod=-20), dict(hip=(0, .885, .06), lean=181, hf=-3, nod=-6)], 3.8, LOWER, {**UPS, 'fw': .05}, gear=wall_at(.27), camera=(-.75, .12, -1), **UPK)
WALLW = -1.12; TRK = .508; LEGW = lambda q: .805 + .055 * abs(2 * q - 1) ** 5
def wall_walk(p, n=8):
    """Hands and feet take turns: each foot steps up the wall with a bent knee and stays there while the other one follows."""
    q = float(np.clip(np.interp(p, (0, .05, .50, .56, .97, 1), (0, 0, 1, 1, 0, 0)), 0, 1)); up = p < .53
    def step(phase):      # where a limb is on the way (0..1), and how far it is lifted
        if q <= 0 or q >= 1: return q, 0.
        s = q * n + phase; k = np.floor(s); f = float(s - k); e = float(np.clip((f - .25) / .5, 0, 1)); m = e * e * (3 - 2 * e); return float(np.clip((k + m - phase) / n, 0, 1)), float(np.sin(np.pi * e))
    angle = lambda q: -13 + 92 * q; rad = lambda q: np.radians(angle(q)); b = rad(q)
    off = lambda f: .085 * max(0, np.cos(f)) + .175 * np.sin(f) + .012
    fi = lambda q: np.radians(float(np.interp(angle(q), (-13, 5, 45, 79), (4, 8, 34, 122)))); foot = lambda q: (.545 + (TRK + LEGW(q)) * np.sin(rad(q)), WALLW + off(fi(q)))
    zs = lambda q: foot(q)[1] + (TRK + LEGW(q)) * np.cos(rad(q)); hip = V(0, .545 + TRK * np.sin(b), zs(q) - TRK * np.cos(b)); d = dict(hip=tuple(hip), lean=90 + np.degrees(b), nod=-14, kn=(.25, -float(np.cos(b)), -float(np.sin(b))))
    for k, ph in (('L', 0.), ('R', .5)):
        t, l = step(ph); y, z = foot(t); d['ft' + k] = (.10, y - hip[1], z + .075 * l - hip[2]); d['fp' + k] = 90 + np.degrees(fi(t)) + 14 * l
        t, l = step(ph + .5); d['h' + k] = (.215, .055 * l, zs(t) + .02)
    return d
from sets.r_cardio import cycle
cycle('Wall Walk', 'fd co.8 tr.7 ch.4 tp.5', wall_walk, 12.0, N=128, base={'el': (.6, .1, -.8), 'fo': 3, 'kn': (.25, -1, -.3)}, root='fix', leg='ik', arm='flat', rig='palm-bend', gear=lambda g: (wall_at(WALLW)(g), g.mat(-1.05, .75)), camera=(1, .2, .5))
ex('Overhead Plate Raise', 'fd sd.7 tp.6', [dict(h=(-.02, -.52, .28), th=(0, .85, .6)), dict(h=(-.02, .02, .60), th=(0, 1, -.1)), dict(h=(-.02, .58, .10), th=(0, .1, -1), sh=(0, .03, 0))], 3.8, [(0, 0), (.04, 0), (.24, 1), (.46, 2), (.52, 2), (.74, 1), (.96, 0), (1, 0)], {**SW, 'el': (1, -.4, -.2)}, arm='ik', rig='overhead', gear=None)
from sets.i_raise import steer
ALL[-1]['gear'] = steer; ALL[-1]['spec'].update(flow=True, times=[0, .24, .49, .75], keys=ALL[-1]['spec']['keys'] + [ALL[-1]['spec']['keys'][1]])

# --- round the body, pulls and levers
def carried(g):
    """A kettlebell that goes from hand to hand: in front and behind both hold it."""
    n = g.n - 1; two = lambda i: .5 + .5 * np.cos(4 * np.pi * i / n); left = lambda i: 0 < i < n / 2
    def c(i): w = float(np.clip((two(i) - .72) / .28, 0, 1)); m = g.grip('L' if left(i) else 'R', i); return m * (1 - w) + g.mid(i) * w
    o = lambda i: unit(np.where(True, (c(i) - g.at('hips', i)) * V(1, 0, 1), 0)); t = lambda i: np.cross(Y, o(i))
    g.move(2, .19, .19, RUBBER, lambda i: c(i) - V(0, .245, 0), lambda i: c(i) - V(0, .055, 0)); g.rod(lambda i: c(i) - t(i) * .055, lambda i: c(i) + t(i) * .055, .015, STEEL)
    for s in (-1, 1): g.rod(lambda i, s=s: c(i) + t(i) * s * .055, lambda i, s=s: c(i) + t(i) * s * .055 - V(0, .085, 0), .015, STEEL)
def at_(s, xL, zL, xR, zR, **m): return {'hL': (xL, .84, zL), 'hR': (xR, .84, zR), 'side': -3 * s, **m}
RND = [at_(0, .050, .36, .050, .36), at_(1, .40, .22, .30, .30), at_(1, .46, -.02, .36, .10), at_(1, .32, -.24, .32, -.14), at_(0, .050, -.27, .050, -.27), at_(-1, .32, -.14, .32, -.24), at_(-1, .36, .10, .46, -.02), at_(-1, .30, .30, .40, .22)]
ex('Kettlebell Around the World', 'co ob.9 fa.6 fd.3', RND, 2.8, None, {**SW, 'fw': .10, 'th': (-1, 0, 0), 'el': (1, -.1, -.6)}, root='high', arm='ik', hand='w', soft=True, flow=True, rig='grip', gear=carried, camera=(.7, .25, 1))
from sets.l_pulls import pullup, rack, LOW as PL0, UPP as PU0, PM, NEUT, H, OV
PULLM = 'la ub.9 bi.7 fa.5'
pullup('Kipping Pull-Up', 'la ub.9 bi.7 co.6 fa.5', keys=[dict(bar=(.735, -.14), lean=12, hf=-26, kb=30, bend=-8), dict(bar=(.74, .16), lean=-16, hf=26, kb=6, bend=8), dict(bar=(.40, .26), lean=-26, hf=46, kb=26, nod=-8), dict(bar=(.045, .19), lean=-14, hf=16, kb=30, nod=-14), dict(bar=(.45, .20), lean=-8, hf=4, kb=26)], sec=2.0, times=[0, .27, .43, .58, .78], flow=True, fast=True, camera=(1, .08, .6))
pullup('Sternum Pull-Up', 'la ub.9 bi.6 rd.6 fa.4', keys=[dict(bar=(.74, .06), lean=-8, sh=(0, .012, 0)), dict(bar=(.13, .235), lean=-52, sh=(0, -.03, -.012), nod=-26, bend=-8, hf=4)], camera=(1, .08, .6))
pullup('Ring Pull-Up', PULLM, **{**NEUT, 'gear': rings(x=.21, y=2.75, wide=.85)}, base=dict(pin=(0, 2.14, 0)))
LEV = dict(bar=(.60, .42), lean=-89, hf=0, kb=3, nod=6); LVB = dict(hf=0, kb=3, ha=1, ap=32)
pullup('Front Lever Hold', 'la co ub.7 rd.5 tr.4', keys=[LEV, {**LEV, 'lean': -87.5}], sec=4.0, times=HOLD, base=LVB, camera=(1, .06, .5))
pullup('Front Lever Raise', 'la co ub.7 rd.5 tr.4', keys=[dict(bar=(.75, 0), lean=-1), dict(bar=(.71, .24), lean=-44, nod=2), LEV, dict(bar=(.71, .24), lean=-44, nod=2)], sec=4.4, times=[0, .25, .5, .75], flow=True, base=LVB, camera=(1, .06, .5))

# --- arms
from sets.j_arms import curl, c, two_, U, GC, CAM
LOW_, MID_, TOP_ = (c(*U, (0, 0, -1), (0, 0, -1), eb=(9, q), tw=(2, 2)) for q in (72, 74, 128)); k0, k1, k2 = LOW_[0], LOW_[1], TOP_[1]
curl('21s Curl', 'bi fa.6', [k0, k1, k2], sec=9.0, times=[(0, 0), (.10, 1), (.20, 0), (.30, 1), (.40, 2), (.50, 1), (.60, 2), (.78, 0), (.80, 0), (.98, 2), (1, 2)])
ALL[-1]['spec']['times'] = [(0, 0), (.02, 0), (.11, 1), (.20, 0), (.29, 1), (.38, 2), (.47, 1), (.56, 2), (.70, 0), (.84, 2), (.98, 0), (1, 0)]
PC = [dict(h=(.025, -.50, .32), th=(0, .7, .8)), dict(h=(.025, -.34, .42), th=(0, 1, .1)), dict(h=(.025, -.07, .30), th=(0, .9, -.7)), dict(h=(.025, -.34, .42), th=(0, 1, .1))]
ex('Plate Curl', 'bi fa.6', PC, 3.4, [0, .26, .5, .76], {**SW, 'el': (.35, -1, -.5)}, arm='ik', rig='grip', flow=True, gear=steer)
WC = [dict(h=(-.133, -.43, .29)), dict(h=(-.133, -.26, .36)), dict(h=(-.133, -.06, .27)), dict(h=(-.133, -.26, .36))]
ex('Waiter Curl', 'bi fa.5', WC, 3.4, [0, .26, .5, .76], {**SW, 'hw': (0, 1, 0), 'th': (.12, 0, 1), 'el': (.4, -1, -.5)}, prop='goblet-dumbbell', bar=(0, -.004, .015), arm='own', own_arm=placed(fixed=True), rig='palm-flat', flow=True)
curl('Barbell Behind the Back Wrist Curl', 'fa', [dict(wr=-34, sh=(0, 0, 0)), dict(wr=46, sh=(0, 0, 0))], {**SW, 'lean': 4, 'u': (.10, -1, -.26), 'el': (.4, 0, -1), 'eb': 6, 'tw': 178}, prop='bar-light', sec=2.6, camera=(-.8, .22, -.8))

# --- trunk, lying
from sets.m_core import CO, UPS as SITK, eplank, ep, elbows_on, PLEG, hang
floor('Oblique Crunch', 'ob co.7', alt(dict(bend=2, lean=-87), dict(bend=34, lean=-85, twist=26, side=8, nod=10)), 4.8, ALT, {**FEETF, **HEAD})
E2K = dict(hfL=138, kbL=98, apL=-4, haL=4, hfR=150, kbR=106, haR=30, hrR=62, apR=6)
floor('Elbow to Knee Crunch', 'co ob', [dict(bend=2, lean=-87), dict(bend=38, lean=-84, twist=-32, nod=12, hfR=158)], 3.0, REP, {**E2K, **HEAD}, **LEGF)
floor('Toe Touch Crunch', 'co hf.3', [dict(bend=4, lean=-88, u=(.04, 1, .12)), dict(bend=42, lean=-84, nod=10, u=(.0, 1, .52), sh=(0, 0, .02))], 2.8, REP, {'hf': 178, 'kb': 6, 'ha': 1, 'ap': 4, 'el': (1, -.4, 0), 'eb': 5, 'tw': 95}, af='w', **LEGF)
floor('Jackknife Sit-Up', 'co hf.8', [dict(hf=97, kb=6, lean=-88, u=(.12, .10, -1), el=(1, .1, 0)), dict(hf=136, kb=60, lean=-62, bend=22, nod=6, u=(.12, 1, .10)), dict(hf=164, kb=118, lean=-40, bend=26, nod=8, u=(.16, .12, 1), el=(1, -.4, 0)), dict(hf=136, kb=60, lean=-62, bend=22, nod=6, u=(.12, 1, .10))], 3.2, [0, .25, .5, .75], {'ha': 1, 'ap': 24, 'eb': 8, 'tw': 95}, af='w', flow=True, **LEGF)
HOL = {'kb': 4, 'ha': 1, 'ap': 30, 'nod': 10, 'u': (.10, 1, .24), 'el': (1, 0, .2), 'eb': 8, 'tw': 90, 'bend': 20, 'hf': 24}
floor('Hollow Rock', 'co hf.7 ob.5', [dict(lean=-82), dict(lean=-103)], 1.6, [(0, 0), (.5, 1), (1, 0)], HOL, legL='fk', legR='fk', lf='p')
TEE = dict(u=(1, -.045, -.12), el=(0, .1, 1), eb=6, tw=176)
WP = lambda s: dict(pturn=56 * s, twist=-50 * s, look=-4 * s)
floor('Windshield Wipers', 'ob co.9 hf.6', [WP(1), WP(-1)], 4.6, [(0, 0), (.04, 0), (.48, 1), (.54, 1), (.98, 0), (1, 0)], {'hf': 88, 'kb': 8, 'ha': 1, 'ap': 14, 'lean': -88, **TEE}, legL='fk', legR='fk', lf='p', rig='palm-flat', af='w', on=('chest', 'pelvis'), camera=(.8, .45, .8))
HW = lambda s: dict(pturn=52 * s, twist=-44 * s)
hang('Hanging Windshield Wipers', 'ob co.9 la.6 hf.6 fa.4', {}, sec=4.0); e = ALL[-1]; e['spec'].update(keys=[HW(1), {}, HW(-1), {}], times=[0, .25, .5, .75], flow=True); e['spec']['base'].update(bar=(.60, .38), lean=-62, bend=8, hf=88, kb=10, ap=20, ha=1, nod=10); e['camera'] = (.7, .06, 1)
LS = dict(hip=(0, .170, .0), lean=1)
ex('L-Sit Hold', 'co hf q.6 tr.5', [LS, {**LS, 'hip': (0, .172, 0), 'lean': 0}], 4.0, HOLD, {'brace': 1, 'h': (.215, 0, .06), 'el': (.5, 0, -1), 'hf': 91.55, 'kb': 3, 'ha': 1, 'ap': 34, 'sh': (0, -.055, 0), 'nod': 4}, root='fix', leg='fk', lf='w', arm='flat', rig='palm-bend', raised=mat_height, gear=matf(-.45, 1.05), camera=(1, .2, .6))
SPK_ = dict(hfR=38, kbR=112, haR=74, hrR=84, apR=10, side=-9, look=-14)
eplank('Spiderman Plank', 'co ob.9 fd.5 hf.6', alt(ep(0), {**ep(0), **{('L' if False else '') + k: v for k, v in SPK_.items()}}), 5.0, ALT)
def up_down():
    a, back, L = plank(0, 0, .535); e_ = elbows_on(0); lo = dict(lean=90 - e_ - .5, ap=e_ - 24, hw=(.19, 0, .27)); hi = dict(lean=90 - a, ap=a - 24, hw=(.20, 0, .02)); half = {**lo, 'lean': (lo['lean'] + hi['lean']) / 2 + 1, 'ap': (lo['ap'] + hi['ap']) / 2, 'hwL': (.21, 0, .03), 'hwR': (.19, 0, .25), 'side': 0, 'pturn': 5, 'twist': 5}
    half = {k: v for k, v in half.items() if k != 'hw'}
    return [lo, half, hi, mirror(half)], (0, 0, -back - L)
KS, PIN = up_down()
ex('Plank to Push-Up', 'co tr.9 ch.6 fd.6', KS, 4.4, [(0, 0), (.04, 0), (.22, 1), (.27, 1), (.44, 2), (.52, 2), (.70, 3), (.75, 3), (.95, 0), (1, 0)], {'fl': 1, 'el': (.35, -.3, -1), 'pin': PIN, **PLEG, 'ha': 6}, root='pin', at='tips', leg='fk', arm='mix', palm=True, rig='palm-bend', gear=matf(-1.7, .45), camera=(1, .22, .45))
def P_(x, y, z, d=.045): return dict(hL=(-x, y - d * .4, z), hR=(x, y + d * .4, z))
L180 = [dict(**P_(-.52, .98, .30), twist=-24, pturn=-10, drop=.05, lean=8), dict(**P_(-.34, 1.40, .48), twist=-14, drop=.02, lean=4), dict(**P_(0, 1.56, .52), drop=.006, lean=2)]; L180 = L180 + [mirror(L180[1]), mirror(L180[0])] + [mirror(L180[1]), L180[2], L180[1]]
def lm180(g):
    mid = g.mid; landmine(z=1.35)(g)
ex('Landmine 180', 'ob co.9 fd.6', L180, 3.6, None, {'fw': .13, 'fo': 14, 'kn': (.3, 0, 1), 'th': (0, 1, .1), 'el': (.8, -.6, -.2)}, arm='ik', hand='w', soft=True, far=.95, flow=True, root='high', rig='grip', gear=lm180, camera=(.6, .2, 1))

# --- power
from sets.n_power import (seq, OL, CB, SN, CM as CLEANM, HANGK, POWER, EXT, HIGH, TALL, DS, OA, KR, D4, D5, soh, onearm, RACK, BU, BK, BM, STAND, sq, AIR, PL, LOWP, TAKE, UPJ, LAND, jump, SD, LO_, MID_, LN, fly, JB, JM_, box_)
K0 = dict(drop=.055, lean=58, h=(-.18, -.52, -.24), nod=-14)
KOH = dict(h=(.0, .63, .0), el=(1, -.4, .3), th=(-.9, 0, -.45), sh=(-.004, .03, 0))
KSW = [(0, K0), (.13, dict(drop=.01, lean=8, h=(-.06, -.58, .20))), (.22, dict(drop=-.012, lean=-4, fp=12, h=(.0, -.24, .30), el=(1, .5, -.2), sh=(0, .04, 0))), (.30, dict(drop=.01, lean=0, h=(.03, .22, .30), el=(1, .0, .4), th=(-1, 0, .1))), (.38, dict(drop=.02, **KOH)), (.50, dict(drop=.004, **KOH)), (.62, dict(drop=.004, **KOH)), (.74, dict(drop=.008, lean=0, h=(.03, .12, .30), el=(.8, -.7, .1), th=(-.9, 0, -.1))), (.86, dict(drop=.02, lean=16, h=(-.05, -.55, .24)))]
seq('Kettlebell Snatch', 'g h.9 fd.6 tp.7 lb.6 fa.6', onearm(KSW), 3.2, {**DS, 'th': (-.8, 0, .5), 'el': (.8, -.4, -.4)}, **{**OA, 'prop': 'kettlebell-rack'})
SDK = dict(fw=.16, fo=30, kn=(.75, 0, 1), th=(-1, 0, 0)); PU2 = (1, .6, -.1)
seq('Kettlebell High Pull', 'g tp.9 h.7 sd.6 ub.6', [(0, dict(drop=.17, lean=42, h=(-.150, -.63, .06), nod=-8)), (.10, dict(drop=.17, lean=42, h=(-.150, -.63, .06), nod=-8)), (.34, dict(drop=.008, lean=0, h=(-.150, -.58, .16))), (.46, dict(drop=-.006, lean=-2, fp=8, h=(-.150, -.14, .22), el=PU2, sh=(0, .045, 0))), (.56, dict(drop=.004, lean=-1, h=(-.150, -.10, .22), el=PU2, sh=(0, .045, 0))), (.76, dict(drop=.01, lean=2, h=(-.150, -.56, .17)))], 3.2, {**SDK, 'el': (1, -.2, -.2)}, arm='ik', root='bal', rig='grip', prop='goblet-kettlebell', load=.25, fast=True)
JSH = {**EXT, 'drop': -.105, 'fy': .10, 'fp': 34, 'bar': (-.585, .11), 'sh': (0, .065, 0), 'lean': -3, 'el': (1, 0, -.3)}
seq('Barbell Jump Shrug', 'tp q.9 g.7 ca.6 ub.5 fa.5', [(0, TALL), (.10, TALL), (.30, HANGK), (.42, POWER), (.49, {**EXT, 'bar': (-.60, .12), 'el': (1, 0, -.3)}), (.57, JSH), (.66, {**TALL, 'drop': .03, 'lean': 8, 'fp': 8}), (.75, {**TALL, 'drop': .055, 'lean': 16})], 3.0, CB, **OL)
BKB = dict(bar=(.035, -.095), el=(.55, -1, -.35)); BDIP = {**BKB, 'drop': .045, 'lean': 3}
seq('Press Under', 'fd tr.9 q.7 g.6 tp.5', [(0, {**BKB, 'drop': .004, 'lean': 3}), (.14, {**BKB, 'drop': .004, 'lean': 3}), (.26, BDIP), (.32, dict(drop=.01, fp=10, lean=1, bar=(.14, -.09), el=(.9, -.8, -.1))), (.43, soh(.24, 19, -.12)), (.50, soh(.27, 20, -.12)), (.68, soh()), (.80, soh()), (.92, dict(drop=.02, lean=2, bar=(.22, -.085), el=(.9, -.8, -.1)))], 4.6, SN, **{**OL, 'shy': False})

def moved(k, dx):
    """The same pose, dx to the left of the body (positive x) in the room."""
    from flow import spread, SIDED
    k = spread(k); h = k.get('hip', (0, 0, 0)); k['hip'] = (h[0] + dx, h[1], h[2])
    for s, q in ((-1, 'L'), (1, 'R')):
        k['fw' + q] = k.get('fw' + q, BASEF[0]) + s * dx / 1.82; w = k.get('hw' + q, BASEF[1]); k['hw' + q] = (w[0] + s * dx, w[1], w[2])
    return k
BASEF = (BU['fw'], BU['hw']); DX = .46
def over_bar(g):
    from shapes import plate
    g.tube([0, .225, -1.55], [0, .225, .85], .014, STEEL)
    for z, s in ((-1.05, -1), (.42, 1)): plate(g.mesh, V(0, .225, z), Z, .45, .05)
    g.tube([0, .225, -1.55], [0, .225, -1.08], .025, STEEL); g.tube([0, .225, .45], [0, .225, .85], .025, STEEL)
HALF = [(0, STAND), (.11, sq()), (.19, AIR), (.27, PL), (.37, LOWP), (.48, PL), (.57, AIR), (.65, sq()), (.76, TAKE)]
def tuck(dx, u=.34): return moved(dict(hip=(0, 1.21, -.03), lean=14, bend=6, fy=u, fz=.10, fp=16, kn=(.1, .5, 1), h=(.10, -.28, .36), th=(-1, .1, 0)), dx)
OB_ = [(t * .5, moved(k, -DX)) for t, k in HALF] + [(.425, tuck(-.24, .24)), (.45, tuck(0, .34)), (.475, tuck(.26, .20))]
OB_ = OB_ + [(t + .5, mirror(k)) for t, k in OB_]
seq('Burpee over the Bar', 'q ch.8 g.7 tr.6 fd.6 co.6 ca.5', OB_, 7.6, BU, **{**BK, 'gear': over_bar, 'camera': (.9, .32, .8)})
WF = dict(fw=.135, fo=30, kn=(.7, 0, 1)); FRG = dict(drop=.285, lean=46, h=(-.10, -.60, .16), nod=-14, fp=6)
ex('Frog Jump', 'q g.95 ca.8 h.5 ad.6', [FRG, dict(drop=.10, lean=24, h=(-.06, -.55, .24), fp=14), dict(drop=-.27 / 1.82 - .055, fy=.27, fp=34, lean=0, h=(.10, -.35, .34)), dict(drop=.06, lean=16, h=(.0, -.45, .34), fp=16), {**FRG, 'drop': .27, 'fp': 4}], 1.9, [0, .26, .43, .62, .84], {**WF, 'th': (0, 0, 1), 'el': (.6, -.2, -.9)}, root='bal', arm='ik', rig='palm', flow=True, fast=True, camera=(.8, .2, 1))
BASEB = JB['fw']; BXH = .42
def mv(k, dx, y=0.):
    from flow import spread
    k = spread(k); h = k.get('hip', (0, 0, 0)); k['hip'] = (h[0] + dx, h[1], h[2]); k['drop'] = k.get('drop', .004) - y / 1.82
    for s, q in ((-1, 'L'), (1, 'R')): k['fw' + q] = k.get('fw' + q, BASEB) + s * dx / 1.82; k['fy' + q] = k.get('fy' + q, 0) + y
    return k
LX = .62; HOPL = dict(drop=-.27 / 1.82, fy=.42, lean=16, fp=16, kn=(.15, .4, 1), u=(.35, .1, 1), eb=40)
def side_box(g): g.box([.28 * g.S, BXH * g.S / 2, .02], [.56, BXH * g.S, .62], WOOD, .015)
LB1 = [(0, mv(SD, -.34)), (.08, mv(SD, -.34)), (.24, mv({**LO_, 'side': -3}, -.36)), (.32, mv(MID_, -.27)), (.40, mv(HOPL, -.02, .12)), (.48, mv({**LN, 'drop': .13, 'lean': 28}, .28, BXH)), (.60, mv(SD, .28, BXH)), (.68, mv(SD, .28, BXH)), (.78, mv({**MID_, 'drop': .05, 'lean': 16, 'fp': 10}, .24, BXH)), (.85, mv(dict(drop=-.20 / 1.82, fy=.30, lean=10, fp=20, u=(.4, -.5, .6), eb=40), -.08, .10)), (.92, mv({**LN, 'drop': .10}, -.34))]
jump('Lateral Box Jump', LB1, 3.4, JM_, root='high', gear=side_box, camera=(.55, .2, 1))
def slam(g):
    """The ball leaves the hands above the head, hits the floor, bounces a little and is picked up."""
    n = g.n - 1; a, b, c_ = .36, .45, .60; R = .15
    def at(i):
        t = i / n
        if t <= a or t >= c_: return g.mid(i)
        A, C = g.mid(int(a * n)), g.mid(int(np.ceil(c_ * n))); F = V(0, R, C[2])
        if t < b: s = (t - a) / (b - a); return A * (1 - s) + F * s + V(0, .05 * np.sin(np.pi * s), 0)
        s = (t - b) / (c_ - b); return V(0, F[1] + (C[1] - F[1]) * s + .10 * np.sin(np.pi * s), F[2] + (C[2] - F[2]) * s)
    g.move(2, 2 * R, 2 * R, 0x3A4654, lambda i: at(i) - V(0, R, 0), lambda i: at(i) + V(0, R, 0))
BH = dict(th=(-.1, 1, .2), hw=(-1, .15, 0), el=(.8, -.5, -.2)); UPH = dict(th=(-.1, .2, -1)); FWH = dict(th=(-.1, 1, -.5)); SL_ = dict(drop=.21, lean=56, h=(-.030, -.50, .28), nod=-6)
seq('Ball Slam', 'co la.9 tr.6 fd.5 g.5', [(0, dict(drop=.03, lean=8, h=(-.030, -.30, .34))), (.10, dict(drop=-.004, lean=0, fp=8, h=(-.030, .30, .36), el=(1, -.3, .2), **FWH)), (.22, dict(drop=-.024, lean=-6, fp=24, h=(-.030, .52, .08), el=(1, -.2, .5), sh=(0, .03, 0), **UPH)), (.30, dict(drop=.02, lean=16, h=(-.030, .34, .44), **FWH)), (.37, dict(drop=.09, lean=38, h=(-.030, -.10, .56))), (.46, dict(drop=.17, lean=52, h=(-.030, -.42, .32))), (.60, SL_), (.68, {**SL_, 'drop': .215}), (.86, dict(drop=.08, lean=26, h=(-.030, -.48, .30)))], 2.8, dict(fw=.105, fo=16, kn=(.4, 0, 1), **BH), arm='own', own_arm=placed(), root='bal', rig='palm-flat', fast=True, gear=slam, camera=(1, .16, .6))

# --- heart
import sets.r_cardio as rc
from sets.r_cardio import run, WALK, WALKM, cycle, both, bike, SAD, versa, sin, cos, FIGHT, JAB, side as sided
run('Sprint', .50, 'q h.95 g.9 ca.9 hf.6', L=.34, B=.52, duty=.27, lift=.46, kick=.12, heel=58, toe=10, lean=14, arms=56, eb=88, bounce=.026, low=.028, twist=9)
run('Walking', 1.12, 'q g.9 ca.9 h.5', base=dict(fw=.036), **WALK)
def road_bike(g):
    """Wheels and frame of a road bicycle around the cranks of the bikes of the gym."""
    from shapes import torus
    S = g.S; bb = V(0, .335 * S, .13 * S); R = .325; rear, front = V(0, R + .012, bb[2] - .44), V(0, R + .012, bb[2] + .60); saddle = V(0, (SAD[0] - .128) * S, -.26 * S); seat = bb + (saddle - bb) * .86; head = V(0, .90 * S, .40 * S); crown = V(0, .74 * S, .435 * S); red = 0xC2553F
    for w in (rear, front):
        torus(g.mesh, w, X, R - .004, .014, RUBBER); torus(g.mesh, w, X, R - .022, .009, STEEL); g.tube(w - X * .045, w + X * .045, .016, DARK)
        for j in range(12): t = np.pi * j / 6; g.tube(w, w + V(0, np.sin(t), np.cos(t)) * (R - .02), .0016, STEEL)
    tb = lambda a, b, r=.016: g.tube(a, b, r, red); tb(bb, seat, .016); tb(seat, head, .015); tb(bb, crown, .019); tb(head + V(0, .04, -.012), crown - V(0, .02, -.006), .020); g.tube(seat, saddle - V(0, .03, 0), .013, DARK)
    for s in (-1, 1): e = X * s * .045; tb(rear + e, bb + e * .5, .009); tb(rear + e, seat, .008); tb(crown, front + e, .011)
    g.box(saddle + V(0, 0, -.02), [.13, .045, .12], DARK, .02); g.box(saddle + V(0, .002, .09), [.04, .04, .20], DARK, .018)
    h = g.grip('R', 0); y, z = h[1], h[2]; b = V(0, y + .015, z - .10); g.tube(head + V(0, .04, -.012), b, .015, DARK); x = abs(h[0]); g.tube(b - X * x, b + X * x, .014, DARK)
    for s in (-1, 1): g.tube(b + X * s * x, V(s * x, y, z + .05), .016, RUBBER); g.tube([s * x, y, z + .045], [s * x, y - .10, z + .075], .012, RUBBER); g.tube([s * x, y - .10, z + .075], [s * x, y - .15, z + .0], .012, RUBBER)
    g.fix(0, .17, .17, FRAME, bb + X * .030, bb + X * .036); g.fix(0, .07, .07, STEEL, rear + X * .030, rear + X * .040); [g.tube(bb + V(.033, s * .083, 0), rear + V(.035, s * .034, 0), .004, DARK) for s in (-1, 1)]
    for s, k, q in ((-1, 'L', 0.), (1, 'R', .5)):
        pd = lambda i, q=q, s=s: bb + V(s * .055, rc.CR * S * cos(i / g.n + q), rc.CR * S * sin(i / g.n + q)); g.move(1, .026, .016, STEEL, lambda i, s=s: bb + V(s * .055, 0, 0), pd); fo = lambda i, z, k=k: g.sole(k, i, .014, .045 + z); g.rod(pd, lambda i, p=pd, k=k: V(g.at('ankle' + k, i)[0], *p(i)[1:]), .008, STEEL); g.move(1, .08, .018, DARK, lambda i, w=fo: w(i, -.035), lambda i, w=fo: w(i, .035))
bike('Outdoor Cycling', .74, 43, (.20, 1.04, .52), SAD, 'q g.9 h.6 ca.6 hf.4'); ALL[-1]['gear'] = road_bike; ALL[-1]['camera'] = (1, .12, .35)
RCK = np.random.RandomState(7); WZ = .50; PITCH = .62
def climb_pose(p):
    """The wall comes down at a steady speed. Hands and feet stay on their hold for two thirds of the cycle and then go up to the next one."""
    def go(q, top, d=.66):
        q = q % 1
        if q < d: return top - PITCH * q, 0.
        s = (q - d) / (1 - d); e = s * s * (3 - 2 * s); return top - PITCH * d + (PITCH * d) * e, float(np.sin(np.pi * s))
    hl, ol = go(p, 2.02); hr, or_ = go(p + .5, 2.02); fl, ul = go(p + .58, .80); fr, ur = go(p + .08, .80); W_ = sin(p + .1)
    return dict(hL=(.21, hl, WZ - .04 - .10 * ol), hR=(.21, hr, WZ - .04 - .10 * or_), fyL=fl - .10, fyR=fr - .10, fzL=WZ - .20 - .09 * ul, fzR=WZ - .20 - .09 * ur, hip=(.035 * W_, 1.17, .06), lean=9, pside=5 * W_, side=-9 * W_, look=0)
def crag(g):
    S = g.S; z = (WZ + .015) * S; g.box([0, 1.32, z + .05], [1.5, 2.64, .08], 0xB9A58C, .01); n = g.n; cols = (0xC2553F, 0x3E86C4, 0xD9A441, 0x5E9A5B)
    def hold(x, y0, col, r=.050):
        def y(i): return (y0 - PITCH * i / n * S)
        def f(i, d): v = y(i); o = float(np.clip((v - .08) / .06, 0, 1) * np.clip((2.56 - v) / .06, 0, 1)); return V(x, float(np.clip(v, .12, 2.5)), z + .05 * (1 - o))
        z_ = lambda i: float(np.clip((y(i) - .08) / .06, .05, 1) * np.clip((2.56 - y(i)) / .06, .05, 1))
        g.move(2, 2 * r, 2 * r * .8, col, lambda i: f(i, 0) - V(0, r * .7 * z_(i), 0), lambda i: f(i, 0) + V(0, r * .7 * z_(i), 0))
    for j in range(-1, 6):
        d = PITCH * S * j
        for x, t, q in ((-.21, 2.00, 0.), (.21, 2.00, .5)): hold(x * S, (t + PITCH * q) * S - d, cols[0], .042)
        for x, t, q in ((-.085 * 1.82, .73, .58), (.085 * 1.82, .73, .08)): hold(x * S, (t + PITCH * q) * S - d, cols[1], .045)
        hold(-.52, (1.25) * S - d, cols[2]); hold(.55, 1.55 * S - d, cols[3]); hold(.42, 1.0 * S - d, cols[2], .035); hold(-.60, 1.62 * S - d, cols[3], .038)
cycle('Climbing', 'fa la bi.7 ub.7 co.5', climb_pose, 2.4, N=24, base=dict(fw=.085, fo=22, fp=16, kn=(.55, .3, 1), th=(-1, 0, .1), el=(.6, -1, -.35), nod=-16), root='fix', arm='ik', hand='w', soft=True, rig='grip', gear=crag, camera=(.95, .14, -.75))
BAGZ = .69
def bag(g):
    n = g.n; S = g.S; top = V(0, 2.16, BAGZ * S); hit = (.115, .235, .37, .53, .71); swing = lambda i: sum(.050 * np.exp(-u / .05) * np.sin(np.pi * min(1, u / .05)) + .030 * np.exp(-u / .09) * (1 - np.exp(-u / .02)) for h in hit for u in [((i / (n - 1)) - h) % 1])
    d = lambda i: unit(V(0, -1, swing(i))); p = lambda i, l: top + d(i) * l; g.move(0, .34, .34, 0x8E3B2E, lambda i: p(i, .36), lambda i: p(i, 1.50)); g.move(0, .345, .345, DARK, lambda i: p(i, .44), lambda i: p(i, .48)); g.move(0, .345, .345, DARK, lambda i: p(i, 1.38), lambda i: p(i, 1.42))
    for x in (-1, 1): g.rod(lambda i: top, lambda i, x=x: p(i, .36) + V(x * .13, 0, 0), .006, STEEL)
    g.box(top + V(0, .02, 0), [.16, .04, .16], FRAME)
    for k in 'LR': f = lambda i, k=k: unit(g.grip(k, i) - g.at('wrist' + k, i)); g.move(2, .175, .175, 0xC2553F, lambda i, k=k, f=f: g.grip(k, i) - f(i) * .070, lambda i, k=k, f=f: g.grip(k, i) + f(i) * .105)
JB_ = {**JAB, 'h': (-.13, .06, .46)}; jab = {**sided(JB_, 'R'), 'twist': -26, 'pturn': -8, 'hip': (0, 0, .03)}; cross = {**sided(JB_, 'L'), 'twist': 24, 'pturn': 16, 'hip': (0, 0, .05), 'fpL': 34, 'foL': 12}
ex('Boxing', 'fd co.9 tr.7 ob.7 ca.5', [{}, jab, {}, cross, {}, jab, {}, cross, {}, jab, {}], 3.6, [0, .105, .17, .235, .30, .37, .45, .53, .62, .71, .80], {**FIGHT, 'twist': -8, 'lean': 5}, flow=True, root='high', arm='ik', af='c', rig='grip', fast=True, gear=bag, camera=(1, .14, .15))

# --- mind and body
WAR = dict(fw=.05, fo=2, kn=(.1, 0, 1)); ARMSD = dict(u=(.16, -1, .03), el=(.3, 0, -1), eb=8, tw=88)

# The same muscles as in the catalogue of the app: 0.8 or more is a main muscle there
for name, text in {
    'Toe Touch Crunch': 'co',
    'Jackknife Sit-Up': 'co hf.7',
    'Lateral Box Jump': 'q g.9 ca.8 h.5 hf.4',
}.items(): next(e for e in ALL if e['name'] == name)['muscles'] = muscles(text)
