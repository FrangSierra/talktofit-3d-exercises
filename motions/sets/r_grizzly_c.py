"""The movements of the Grizzly workouts that the collection lacks."""
from lib import *
from sets.d_hinge import SUMO
from sets.e_glutes import EDGE, ST_, HIPS
from sets.g_push import pushup
from sets.l_pulls import pullup, rack, OV, LOW as PL0, UPP as PU0

ex('Bodyweight Calf Raise', 'ca', [{**ST_, 'fp': 0}, {**ST_, 'fp': 38}], 2.8, (.05, .40, .52, .93), {**EDGE, 'fy': .0225, 'hip': (0, 0, .055), **HIPS}, ball=True, root='high', camera=(1, .2, .55))
ex('Straight Bar Dips', 'ch tr.9 fd.6 co.4', [dict(brace=1, pin=(0, 1.926, -.125), lean=17, hf=34, kb=4, el=(.35, .3, -1)), dict(brace=0, pin=(0, 1.672, -.052), lean=40, hf=54, kb=8, el=(.35, .5, -1))], 3.2, LOWER,
   {'sh': (0, -.016, 0), 'bar': (1.36, 0), 'gw': .165, 'th': OV, 'ha': 2, 'ap': 30, 'nod': -6}, arm='bar', root='pin', at='shoulders', leg='fk', rig='grip', gear=rack, camera=(1, .12, .6))
HOLDM = 'la bi.8 ub.7 fa.5'
def held(k, **kw): return [k, {**k, 'lean': k['lean'] + 1.2, **kw}]
pullup('Pull-Up Top Hold', HOLDM, keys=held(PU0, bar=(.055, .188)), sec=4.0, times=HOLD)
MID = dict(bar=(.36, .20), lean=-11, sh=(0, -.018, -.006), nod=-8)
pullup('Pull-Up Middle Hold', HOLDM, keys=held(MID, bar=(.37, .198)), sec=4.0, times=HOLD)
pushup('Push-Up Middle Hold', 'ch tr.8 fd.7 co.6', low=.33, sec=4.0, times=HOLD, keys=lambda k: [k[1], {**k[1], 'bend': 1}])

# one hand holds the kettlebell, the other arm swings along
def one(k): return {(n + 'L' if n in ('h', 'el', 'th', 'sh') else n): v for n, v in k.items()}
SWK = dict(fw=.125, fo=18, kn=(.4, 0, 1)); BACK, PASS, FRONT_ = dict(drop=.075, lean=66, h=(-.145, -.40, -.46), nod=-16), dict(drop=.010, lean=10, h=(-.145, -.58, .22)), dict(drop=.002, lean=-3, h=(-.145, -.06, .62))
ex('Kettlebell Single-Arm Swing', 'g h.95 lb.6 co.5 ob.5 fd.4 fa.4', [one({**BACK, 'h': (-.170, -.40, -.46), 'uR': (.40, -1, -.75)}), one({**PASS, 'h': (-.170, -.57, .24), 'uR': (.30, -1, .05)}), one({**FRONT_, 'uR': (.45, -1, .55)}), one({**PASS, 'h': (-.170, -.57, .24), 'uR': (.30, -1, .05)})], 2.0, [0, .24, .5, .76],
   {**SWK, 'thL': (-1, 0, 0), 'elL': (.8, -.6, -.2), 'elR': (.4, 0, -1), 'ebR': 16, 'twR': 80}, prop='kettlebell', held='L', armL='ik', rig='grip', load=.2, flow=True, root='bal', camera=(-1, .2, .6))
ex('Kettlebell American Swing', 'g h.95 fd.7 lb.6 co.5 fa.4', [BACK, PASS, FRONT_, dict(drop=.002, lean=-2, h=(-.145, .56, .12), el=(1, .1, .3), sh=(0, .03, 0), nod=-4), FRONT_, PASS], 2.6, [0, .17, .32, .50, .68, .83],
   {**SWK, 'th': (-1, 0, 0), 'el': (.8, -.6, -.2)}, prop='swing-bell-R', held='R', arm='ik', load=.2, flow=True, root='bal', camera=(1, .2, .6))
ex('Kettlebell Single-Arm Deadlift', 'g h.8 q.6 lb.6 ob.4 fa.5', [one(dict(drop=.235, lean=50, h=(-.150, -.62, .06), nod=-8, uR=(.35, -1, .15))), one(dict(drop=.004, lean=0, h=(-.120, -.60, .10), uR=(.30, -1, .02)))], 3.8, REP,
   {**SUMO, 'fw': .16, 'fo': 30, 'thL': (-1, 0, 0), 'elL': (.7, 0, -1), 'elR': (.4, 0, -1), 'ebR': 14, 'twR': 80}, prop='kettlebell', held='L', armL='ik', rig='grip', load=.4, camera=(-.8, .22, 1))
