"""Exercises that Grizzly Grit needs and the collection lacks."""
from sets.d_hinge import *
from sets.a_squat import FEET
from sets.h_press import push, OHP
from sets.n_power import soh, IN

dumb('Dumbbell Romanian Deadlift', HM, 66, .055, low=NEAR(.20))
push('Push Press', [OHP[0], {**OHP[0], 'drop': .075, 'lean': 4}, OHP[1]], 'bar', arm='bar', barf='front2', base=dict(gw=.152))
ex('Overhead Squat', 'q g.9 ad.5 fd.5 ub.5 co.5 lb.4', [soh(), soh(.275, 20, -.12)], 4.4, LOWER, {**FEET, 'fw': .105, 'gw': .285, 'th': IN}, prop='bar', arm='bar', barf='sh', rig='grip', load=.4)

def wheel(g):
    m = lambda i: (g.grip('L', i) + g.grip('R', i)) / 2
    g.bar(.05, .014, RUBBER); g.rod(lambda i: m(i) - X * .022, lambda i: m(i) + X * .022, .085, RUBBER); g.mat(-.75, .25)
# the hands roll along the floor: arm='bar' with barf='w' is a place in the room, the axle is one radius up
ex('Ab Wheel Rollout', 'co la.6 tr.4 fd.4', [dict(lean=62, bend=16, hf=8, kb=98, bar=(.087, .50)), dict(lean=78, bend=4, hf=-48, kb=42, bar=(.087, 1.32), nod=-8)], 4.2, LOWER,
   {'ha': 2, 'ap': 75, 'gw': .075, 'th': IN, 'el': (.7, .2, -.7), 'pin': (0, .056, 0)}, root='pin', at='kneeR', axes=(0, 1, 1), leg='fk', lf='w', arm='bar', barf='w', rig='grip', gear=wheel, camera=(1, .25, .45))

# --- legs and hips
from sets.a_squat import smith, WIDE, UP, touch_box
from sets.d_hinge import SUMO, thrust, GM, HB, on_hips, ONEL, SL
from sets.e_glutes import calf
rdl('Smith Machine Romanian Deadlift', HM, 60, .06, gear=smith)
ex('Smith Machine Deadlift', 'g h.9 q.6 lb.7 ub.4 tp.4 fa.4', [TOP, dict(drop=.130, lean=60, nod=-6)], 4.0, LOWER, FT, prop='bar-heavy', arm='hang', load=.6, gear=smith, camera=(1, .22, .85))
ex('Barbell Single-Leg Romanian Deadlift', HM + ' ab.4', [dict(drop=.006, lean=2, hf=6, kb=62, ap=6), dict(drop=.045, lean=72, hf=-70, kb=10, ap=20, pside=0)], 4.4, LOWER, {**ONEL, 'gw': .150}, prop='bar-light', arm='hang', load=.25, camera=(1, .22, .75), **SL)
thrust('Smith Machine Hip Thrust', GM, HB, prop='bar-heavy', arm='bar', barf='hips', gear=lambda g: (on_hips(g), smith(g), g.rod(lambda i: V(0, 2.1, -.3), lambda i: V(0, 2.11, -.3), .0005)), camera=(.45, .22, 1))      # the thin rod makes room for the machine in the picture
calf('Barbell Standing Calf Raise', base=back_bar(), prop='bar', arm='bar', barf='back', root='high')
ex('Sumo Squat', 'q g.95 ad.9 h.4', [{**UP, **LOOSE}, {'drop': .205, 'lean': 20, **CHEST}], 4.0, LOWER, {**WIDE, 'fw': .19})

# --- pulls
from sets.l_pulls import pullup, CHIN, PM, LOW as PL0, UPP as PU0
pullup('Close Grip Chin Up', 'la bi.95 ub.7 fa.5', **{**CHIN, 'gw': .055, 'el': (.05, -1, .8)})
pullup('Negative Pull-Up', keys=[PU0, PL0], sec=5.4, times=(.04, .74, .80, .97)); ALL[-1]['id'] = 'negative-pull-up'
from sets.i_raise import SW, raise_, LA, LB, band_between
def band_front(g): g.wrap(lambda i: g.grip('L', i), lambda i: g.grip('R', i), Z, .026); [g.handle(k, .045, BAND) for k in 'LR']
ex('Band Pull Apart', 'rd ub.9 tp.5', [dict(u=(.10, -.06, 1), el=(1, -.3, 0), eb=9, tw=172), dict(u=(1, -.05, .06), el=(.1, -.3, -1), eb=9, tw=172)], 3.0, REP, SW, rig='grip', gear=band_front, camera=(.9, .34, -.75))
def low_cross(g):      # each hand holds the cable of the other side
    for s, k in ((-1, 'R'), (1, 'L')): p = g.side_tower(s * 1.05, .18, g.at('hips')[2] + (.16 if s > 0 else .24)); g.cable(p, g.d_handle(k, p))
raise_('Cable Lateral Raise', a={**LA, 'u': (.02, -1, .24)}, b=LB, prop=None, gear=low_cross, camera=(.5, .24, 1))

# --- chest with a band
from sets.k_rows import band_post
def band_behind(x):
    """Two bands from a frame behind the back, x to each side."""
    def g_(g):
        z = g.at('hips')[2] - .95; y = g.at('shoulderR')[1] - .04; w = x + .04; g.beam([-w, y, z], [w, y, z], .05); [(g.beam([q, 0, z], [q, 1.9, z], .07), g.box([q, .02, z], [.08, .04, .6])) for q in (-w, w)]
        for s, k in SIDES_: g.stretch(V(s * x, y, z + .04), lambda i, k=k: g.grip(k, i), .026); g.handle(k, .045, BAND)
    return g_
ex('Band Chest Press', 'ch fd.6 tr.6', [dict(h=(.13, -.13, .16)), dict(h=(.0, -.05, .62))], 3.2, REP, {**SW, 'fzR': .14, 'fzL': -.14, 'lean': 4, 'th': (-1, 0, 0), 'el': (.35, -1, -.3)}, root='high', arm='ik', rig='grip', gear=band_behind(.40), camera=(.9, .24, .9))
ex('Band Chest Fly', 'ch fd.5', [dict(u=(1, -.02, .10), el=(0, -.8, -.9), eb=26, tw=20), dict(u=(.06, -.08, 1), el=(1, -.3, -.3), eb=14, tw=20)], 3.4, REP, {**SW, 'fzR': .20, 'fzL': -.20, 'fpL': 22, 'drop': .02, 'lean': 8}, root='high', rig='grip', gear=band_behind(.80), camera=(.7, .25, 1))

# --- arms
from sets.j_arms import pre, curl, c, over, BI, U, two_
pre('Barbell Preacher Curl', tw=2, prop='bar-light')
curl('Dumbbell Reverse Curl', 'fa bi.7', c((.10, -1, .02), (.10, -1, .12), tw=(172, 172), eb=(9, 122)), **two_)
over('Barbell Overhead Tricep Extension', None, tw=172, base=dict(lean=2, u=(.02, 1, .10), drop=.01), prop='bar-light')

# --- trunk
from sets.m_core import floor, LEGF, PALMS as FPALMS, plank, PLEG, matf, mat_height
def side_arms(d): return dict(u=(.28, -d, 1), el=(1, 0, -.1), eb=8, tw=80, wr=0)      # in the axes of the room: along the floor to the feet
LEGW = {**LEGF, 'af': 'w', 'rig': 'palm-flat'}
def kicks(name, m, a, b, base={}, sec=1.3): floor(name, m, [a, b], sec, [0, .5], {'kb': 5, 'ha': 1, 'ap': 34, 'lean': -87, 'bend': 14, 'nod': 14, **side_arms(.17), **base}, flow=True, **LEGW)
kicks('Flutter Kicks', 'co hf.9 q.4', dict(hfL=121, hfR=102), dict(hfL=102, hfR=121))
kicks('Scissor Kicks', 'co hf.8 ob.4 ad.4', dict(hfL=116, hfR=107, haL=-9, haR=-9), dict(hfL=111, hfR=111, haL=24, haR=24), sec=1.9); e = ALL[-1]; k0, k1 = e['spec']['keys']; e['spec']['keys'] = [k0, k1, mirror(k0), k1]; e['spec']['times'] = [0, .25, .5, .75]; e['seconds'] = 3.0
floor('Lying Knee Raise', 'co hf.7', [dict(hf=103, kb=8, lean=-88), dict(hf=200, kb=122, lean=-90)], 3.2, LOWER, {'ha': 1, 'ap': 14, **side_arms(.123)}, **LEGW)
floor('Heel Taps', 'ob co.7', [dict(side=0), dict(side=17), dict(side=-17)], 3.4, [(0, 1), (.08, 1), (.42, 2), (.58, 2), (.92, 1), (1, 1)], {**dict(fw=.075, fo=5, kn=(.08, 1, 0), hip=(0, 0, -.56)), 'lean': -84, 'bend': 26, 'nod': 12, **side_arms(.17)}, af='w', rig='palm')

# hands on the floor. The free hand of the taps goes to the other shoulder
a_, back_, Lp = plank(0)
def tap(k): o = 'L' if k == 'R' else 'R'; return {f'fl{k}': 0, f'h{k}': (-.30, -.09, .08), f'el{k}': (.7, -.8, -.1), 'side': 0, 'twist': 5 if k == 'L' else -5}
ex('Plank Shoulder Taps', 'co ob.8 fd.5 g.3', alt({}, tap('L')), 4.4, ALT, {'lean': 90 - a_, 'ap': a_ - 24, 'fl': 1, 'hw': (.17, 0, .02), 'h': (-.30, -.09, .08), 'th': (.2, 1, 0), 'el': (.6, .1, -.8), 'brace': 1, 'pin': (0, 0, -back_ - Lp), **PLEG, 'ha': 8}, root='pin', at='tips', leg='fk', arm='mix', palm=True, rig='palm-bend', raised=mat_height, gear=matf(-1.7, .35), camera=(.9, .24, .7))
ex('Reverse Plank', 'g lb.8 h.7 rd.4 co.4', [dict(lean=-66), dict(lean=-65.5, bend=-1, ap=33.5)], 4.0, HOLD, {'brace': 1, 'hf': 0, 'kb': 2, 'ha': 2, 'ap': 34, 'nod': 8, 'h': (.20, 0, .04), 'hy': 0, 'el': (.5, 0, -1), 'pin': (0, 0, 1.27)}, root='pin', at='feet', leg='fk', arm='flat', rig='palm-bend', raised=mat_height, gear=matf(-.45, 1.45), camera=(1, .22, .45))

# --- mobility
from sets.q_mobility import QW, QB, SLOW
ex('Downward Dog', 'h ca.8 fd.5 ub.4', [dict(lean=128, hip=(0, .80, -.52), fp=20), dict(lean=132, hip=(0, .82, -.56), fp=6)], 5.0, SLOW, {'h': (.20, 0, .22), 'el': (.7, .1, -.6), 'fw': .06, 'fo': 2, 'fz': -.98, 'kn': (.05, 0, 1), 'nod': 8}, root='fix', arm='flat', gear=matf(-1.35, .65), camera=(1, .25, .4))
ex("Child's Pose", 'lb la.8 g.4', [dict(hf=60, lean=84, bend=10, kb=150, u=(.16, -.37, 1)), dict(hf=62, lean=86, bend=14, kb=152, u=(.16, -.285, 1))], 5.0, SLOW, {'ha': 14, 'nod': -14, 'ap': 74, 'el': (1, 0, 0), 'eb': 8, 'tw': 85, 'pin': (0, .056, 0)}, root='pin', at='knees', leg='fk', lf='w', rig='palm', gear=matf(-.75, 1.1), camera=(1, .25, .5), id='childs-pose')

# --- power
from sets.n_power import (seq, OL, CB, SN, FLOOR_, KNEE, POWER, EXT, HIGH, TALL, CM as CLEANM, jump, JB, SD, MID_, onearm, DS, OA, KR)
seq('Clean Pull', 'g q.9 tp.9 h.7 lb.7 ub.6 ca.5', [(0, FLOOR_), (.20, KNEE), (.34, POWER), (.42, EXT), (.50, {**EXT, 'bar': (-.55, .12)}), (.62, TALL), (.80, KNEE)], 3.8, CB, **OL, quick=[(.34, .50)])
K0 = dict(drop=.055, lean=58, h=(-.18, -.52, -.24), nod=-14)
seq('Kettlebell Clean', 'g h.9 tp.6 fa.6 bi.4 lb.5 co.4', onearm([(0, K0), (.16, dict(drop=.01, lean=8, h=(-.06, -.58, .18))), (.27, dict(drop=.0, lean=-2, h=(.0, -.28, .26), el=(.7, -.6, -.5))), (.38, dict(drop=.025, lean=0, **KR)), (.52, dict(drop=.004, **KR)), (.64, dict(drop=.004, **KR)), (.82, dict(drop=.02, lean=14, h=(-.05, -.56, .20)))]), 3.0, {**DS, 'th': (-.8, 0, .5), 'el': (.8, -.4, -.4)}, **{**OA, 'prop': 'kettlebell-rack'})
def split(k, d, **m): o = 'L' if k == 'R' else 'R'; return {'drop': d, 'lean': 6, f'fz{k}': .34, f'fz{o}': -.34, f'fp{k}': 0, f'fp{o}': 50, f'kn{o}': (.06, -.35, 1), f'u{k}': (.18, -1, -.45), f'u{o}': (.18, -1, .55), 'eb': 70, **m}
def air(k, z): o = 'L' if k == 'R' else 'R'; return {'drop': -.16, 'lean': 3, 'fy': .17, f'fz{k}': z, f'fz{o}': -z, f'fp{k}': 26, f'fp{o}': 44, 'u': (.20, -1, .1), 'eb': 60}
seq('Jumping Lunge', 'q g.95 ca.7 h.5 ad.4', [(0, split('R', .20)), (.12, split('R', .06, fpR=14)), (.24, air('R', .10)), (.36, split('L', .08)), (.5, split('L', .20)), (.62, split('L', .06, fpL=14)), (.74, air('L', .10)), (.86, split('R', .08))], 2.4, dict(fw=.058, fo=5, kn=(.10, 0, 1), el=(.3, 0, -1), tw=86), root='high', fast=True, camera=(1, .18, .5))

# The same muscles as in the catalogue of the app: 0.8 or more is a main muscle there
for name, text in {
    'Dumbbell Romanian Deadlift': 'h g.9 lb.65 ad.4 fa.35', 'Smith Machine Romanian Deadlift': 'h g.9 lb.65 ad.4 fa.35', 'Barbell Single-Leg Romanian Deadlift': 'h g.9 lb.6 ad.4 hf.3',
    'Push Press': 'fd tr.8 sd.7 q.6 g.5 tp.4', 'Smith Machine Hip Thrust': 'g h.7 q.3', 'Negative Pull-Up': 'la ub.8 bi.7 fa.5', 'Dumbbell Reverse Curl': 'fa bi.8',
    'Flutter Kicks': 'co hf.7 q.4', 'Scissor Kicks': 'co hf.7 ob.4', 'Plank Shoulder Taps': 'co ob.8 fd.5', 'Clean Pull': 'g q.9 tp.9 h.7 lb.7 ub.6 ca.5 fa.4',
    'Kettlebell Clean': 'g h.9 tp.6 fa.6 bi.4 lb.5', 'Jumping Lunge': 'q g.95 ca.8 h.5 ad.4'}.items(): next(e for e in ALL if e['name'] == name)['muscles'] = muscles(text)
