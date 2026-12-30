"""Owner review. Edit the registered entries and keep their original sets and mistake rules."""
import numpy as np

import shapes
from body import X, Y, Z, V, around, pitch, roll, unit
from gear import FRAME, PAD, ROPE
from gym import Piece
from lib import ALL, CHEST, mirror


def sit_up(e):
    # One continuous curl and its reverse. The head leads the ribs and the
    # pelvis follows as the lumbar spine leaves the mat or the decline pad.
    if e['id'] == 'decline-sit-up':
        up = [dict(bend=2), dict(lean=-102, bend=13, nod=12), dict(lean=-88, bend=28, nod=10),
              dict(lean=-57, bend=28, nod=7), dict(lean=-34, bend=18, nod=6)]
    else:
        e['spec']['base'] = dict(e['spec']['base'], floor=.016, fy=.012)
        up = [dict(lean=-87), dict(lean=-85, bend=11, nod=10), dict(lean=-72, bend=27, nod=8),
              dict(lean=-43, bend=25, nod=5), dict(lean=-22, bend=16, nod=4)]
    e['spec'].update(keys=up + up[-2:0:-1], times=None, flow=True)


def temple(f, k, s, sh, p, C):
    # Follow the head, including when a mistake changes the spine angle.
    i = round(p['t'] * f.n)
    H = f.trunk(p, i)[2]
    shift = f.shift(s, f.last[i, k], C, p['sh' + k]) if (i, k) in f.last else 0
    neck = sh + C @ (f.b.p['neck'] - f.b.p['shoulder' + k] - shift)
    mid = neck + H @ V(0, .177, .06) * f.S
    grip = mid + X * s * .182 * f.S
    t = (p['lean'] + p['bend'] - 12) / 72
    thumb = H @ unit(V(s * .84, -.52 + .42 * t, -.53 + .85 * t))
    return grip, around(k, thumb, f.b), H @ unit(V(-s * .06, -.85, 1))


def crunch_rope(g):
    g.mat(-.78, .45)
    pulley = g.tower(.85, 2., back=1)
    # The rope can bend at the fist. Keep its tail straight through all four fingers.
    def end(k, d):
        sign = 1 if k == 'R' else -1
        return lambda i: g.grip(k, i) + sign * d * g.across(k, i)

    def clip(i):
        a, b = end('L', .055)(i), end('R', .055)(i)
        mid = (a + b) / 2
        return mid + unit(pulley - mid) * np.sqrt(.38**2 - .25 * np.sum((a - b)**2))

    g.cable(pulley, clip)
    for k in 'LR':
        g.rod(clip, end(k, .055), .0135, ROPE)
        g.rod(end(k, .055), end(k, -.078), .0135, ROPE)
        g.move(2, .044, .044, ROPE, end(k, -.056), end(k, -.10))


def crunch(e):
    e['gear'] = crunch_rope
    s = e['spec']
    s['base'] = dict(s['base'], ha=0)
    s['modes'] = dict(s['modes'], arm='own', own_arm=temple,
                      own=lambda S: dict(pin=(0, .060, 0), ap=62) if S > .97 else dict(pin=(0, .053, 0), ap=58.5))


def ghd(g):
    # Fixed machine. Fit the round knee pad and ankle rollers to the two rigs.
    knee = g.at('kneeR')
    y, z = knee[1] - (.188 if g.S > .97 else .179), knee[2] + .043
    g.fix(0, .30, .30, PAD, [-.25, y, z], [.25, y, z])
    g.beam([0, .03, z], [0, y - .13, z], .08)
    g.box([0, .03, z], [.70, .06, .10])

    ankle = g.at('ankleR')
    plate = g.skin(('footL', 'footR'), step=1)[:, 2].min()
    g.slab([0, ankle[1] - .07, plate], Z, (.46, .39, .03), FRAME, .008)
    end = plate - .05
    g.beam([0, .03, end], [0, ankle[1], end], .07)
    g.box([0, .03, end], [.70, .06, .10])
    for h in (.06, .42):
        g.beam([0, h, end], [0, h, z], .06)
    for sign in (-1, 1):
        centre = g.lay(lambda i: ankle + .065 * Z, sign * Y, ('shin', 'foot'), .22, .045, press=.002)(0)
        g.fix(0, .09, .09, PAD, [-.23, *centre[1:]], [.23, *centre[1:]])
        for s in (-1, 1):
            g.beam([s * .23, *centre[1:]], [s * .23, ankle[1] - .02, end], .03)


def glute_ham(e):
    # Keep both soles against the plate as the knees roll onto the pad.
    e['gear'] = ghd
    s = e['spec']
    s['base'] = dict(pin=(0, .86, -.446), ha=0)
    s['keys'] = [{**CHEST, 'lean': 4, 'kb': 86, 'ap': 0}, {**CHEST, 'lean': 82, 'kb': 4.2, 'ap': 3.8}]
    s['modes'] = dict(s['modes'], at='feet')


def toes(k, sw, p):
    b = p['b']
    F = pitch(66)
    # The ball of each foot stays put while the straight body swings sideways.
    ankle = V(b.p['hip' + k][0], b.stand(k, F, 0, 0)[1], -1.43 * p['S'])
    sole = ankle - F @ (b.p['ankle' + k] * V(0, 1, 1) - V(0, .003, .5 * (b.toe + b.heel)))
    return sole, F @ Y, F @ Z


def archer_hip(sw, p):
    b = p['b']
    foot = V(0, b.stand('R', pitch(66), 0, 0)[1], -1.43 * p['S'])
    return foot + pitch(p['lean'] - min(p['hfR'], 16) + 1.5) @ roll(p['side']) @ Y * (b.shin + b.thigh - .001)


def archer(e):
    s = e['spec']
    s['base'] = dict(hip=(0, .377, -.57), hy=-30, el=(.7, .3, -.7), nod=-10, fo=0, kn=(.1, -1, 0))
    left = dict(lean=90, side=10.4, elL=(.8, .1, -.7), elR=(.4, .6, -.6))
    s['keys'] = [dict(lean=80.1), left, mirror(left)]
    s['modes'] = dict(root='sit', still=False, sit=[('hips', archer_hip, a) for a in (X, Y, Z)],
                      leg='on', step=toes, arm='flat', own=lambda S: dict(h=(.490 if S > .97 else .435, 0, 0)))


RACK_BAR = .545  # centre of the 28 mm shaft, just above the knee


def power_rack(g):
    # The export combines the uprights, cups and safeties into one static mesh.
    # Lower both safety assemblies on a private copy, leaving the feet on the floor.
    rack = Piece('power-rack')
    g.mesh = shapes.load(rack.d['groups'][0]['mesh'])
    v = g.mesh.v[0]
    top = rack.d['marks']['barRests.17.right'][1]
    x, y, z = v.T
    rail = (abs(x) < .57) & (abs(z) < .495) & (y > top - .09) & (y < top + .01)
    # Each material has a contiguous safety section, including the end tabs
    # that extend a few mm past the inside faces of the uprights.
    # Allow 0.3 mm for the raised screw heads and the pose solver's tolerance.
    for indices in g.mesh.i:
        section = indices[rail[indices]]
        if section.size:
            y[section.min():section.max() + 1] += RACK_BAR - .0143 - top
    z += .10
    # The camera caps the height of stationary meshes. Give it a segment
    # entirely inside the rack's existing overhead pull-up bar.
    g.rod(lambda i: V(-.5, 2.184, .773), lambda i: V(.5, 2.184, .773), .004, FRAME)


def rack_pull(e):
    def bar_height(sw, p):
        # The bar rises a little farther if the lifter leans back at lockout.
        high, extra = (.853, .024) if p['S'] > .97 else (.832, .020)
        high += extra * max(0, -p['bend'] / 13)
        return Y * (RACK_BAR + (high - RACK_BAR) * sw * (1 + .27 * (1 - sw)))

    def balance(f, w, m, pose):
        bar = (w['gripL'] + w['gripR']) / 2
        return f.b.com(w, [(f.load, bar)]) - f.foot_mid(pose)

    # Constrain the height of the hanging bar in every form. Let the hips
    # move back to balance the load, as in the original deadlift.
    s = e['spec']
    s['base'] = dict(s['base'], hip=(0, .79, -.30))
    s['keys'] = [dict(key, sw=i) for i, key in enumerate(s['keys'])]
    s['modes'] = dict(s['modes'], root='sit', still=False,
                      sit=[('hands', bar_height, Y), (balance, lambda sw, p: V(0, 0, 0), Z)])
    del s['modes']['fit']
    e.update(gear=power_rack, camera=(1, .45, .36))


for exercise in ALL:
    name = exercise['id']
    if name in ('sit-up', 'dumbbell-situp', 'decline-sit-up'):
        sit_up(exercise)
    elif name == 'kneeling-cable-crunch':
        crunch(exercise)
    elif name == 'glute-ham-raise':
        glute_ham(exercise)
    elif name == 'archer-push-up':
        archer(exercise)
    elif name == 'barbell-rack-pull':
        rack_pull(exercise)
