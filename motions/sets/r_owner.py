"""Owner review. Edit the registered entries and keep their original sets and mistake rules."""
import numpy as np

import shapes
from body import X, Y, Z, V, around, pitch, roll, unit
from flow import skin_part
from gear import FRAME, PAD, ROPE
from gym import Piece
from lib import ALL, CHEST, mirror


def sit_up(e):
    # One continuous curl and its reverse. The head leads the ribs and the
    # pelvis follows as the lumbar spine leaves the mat or the decline pad.
    if e['id'] == 'decline-sit-up':
        decline_bench(e['spec'])
        up = [{}, dict(lean=-111, bend=37, nod=12), dict(lean=-95, bend=40, nod=10),
              dict(lean=-76, bend=47, nod=7), dict(lean=-69, bend=53, nod=6)]
    else:
        e['spec']['base'] = dict(e['spec']['base'], floor=.016, fy=.012)
        up = [dict(lean=-87), dict(lean=-85, bend=11, nod=10), dict(lean=-72, bend=27, nod=8),
              dict(lean=-43, bend=25, nod=5), dict(lean=-22, bend=16, nod=4)]
    e['spec'].update(keys=up + up[-2:0:-1], times=None, flow=True)


def decline_bench(s):
    bench = Piece('ab-bench', (0, 0, -.43))
    c, n = bench.face(bench.spot('seat-pad', 'uphol'), Y)

    def bottom(S):
        # Rest the lumbar spine on the seat and the shoulder blades on
        # the steeper pad. The two bodies have different lumbar curves.
        return dict(lean=-115, bend=30.89) if S > .97 else dict(lean=-132, bend=49.57)

    def seated(f, w, m, pose):
        # As the pelvis rolls, follow the lowest point on the skin vertically.
        q = skin_part(f.b, ('pelvis', 'thigh'), 1).pose(m)
        return Y * (((q - c) @ n).min() / n[1])

    def hooked(k, sw, p):
        b, F = p['b'], pitch(49)
        ankle = V(.14 if k == 'R' else -.14, .701, .106 if p['S'] > .97 else .1095)
        sole = ankle - F @ (b.p['ankle' + k] * V(0, 1, 1) - V(0, .003, .5 * (b.toe + b.heel)))
        return sole, F @ Y, F @ Z

    s['base'] = dict(hip=(0, .69, -.276), kn=(.046, 1, .3), nod=6, hd=s['base']['hd'], el=s['base']['el'])
    s['modes'] = dict(root='sit', still=False, piece=bench, leg='on', step=hooked, af='c', own=bottom,
                      sit=[('hips', lambda sw, p: Z * (-.276 if p['S'] > .97 else -.273), Z),
                           (seated, lambda sw, p: Y * .00036, Y)])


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
    # Match the heel-to-ball slope, then put the front face just behind
    # the closest point of either sole over the entire rep.
    normal = pitch(-1.95 if g.S > .97 else -.67) @ Z
    sole = g.skin(('footL', 'footR'), every=1, step=1)
    centre = V(0, ankle[1] - .07, 0)
    centre += Z * (((sole - centre) @ normal).min() - .0007) / normal[2]
    g.slab(centre, normal, (.46, .39, .03), FRAME, .008)
    end = centre[2] - .05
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


def wall_sit(e):
    from body import yaw
    from flow import Flow

    def face(S):
        return -.604 if S > .97 else -.556

    def seated(S):
        # Level thighs and vertical shins. Counter the pelvic tilt with
        # lumbar flexion to line up the glutes and shoulder blades.
        if S > .97:
            return dict(hip=(0, .532, -.479), kn=(.267, 1, 1), lean=-22, bend=40.3, nod=-13, fy=.0011)
        return dict(hip=(0, .53864, -.456), kn=(.2835, 1, 1), lean=-34, bend=49.88, nod=-10, fy=.0007)

    def back(f, w, m, pose):
        return Z * skin_part(f.b, ('pelvis', 'thigh', 'chest'), 1).pose(m)[:, 2].min()

    def seated_frames(f):
        # The shoulder blades share skin weights with the arms. Solve the
        # original wall contact first so moving a hand cannot shift the hips.
        frames, joints, _ = Flow(f.b, dict(f.spec, modes=wall), f.n).clear_run()
        for p, m, w in zip(f.P, frames, joints):
            p['seat'] = w['hips']
            # Bring the shoulders forward enough to clear the wall and ribs.
            p['shL'] = p['shR'] = V(.023, 0, .080) if f.S > .97 else V(0, 0, .021)
            for k in 'LR':
                along = unit(w['knee' + k] - w['hip' + k])
                across = unit(np.cross(m[f.b.index['thigh' + k], :, 2], along))
                p['lap' + k] = w['hip' + k], np.stack([across, np.cross(along, across), along], 1)

    def palms(f, k, sign, sh, p, C):
        if 'seat' not in p:
            seated_frames(f)
        hip, thigh = p['lap' + k]
        # Fit the heel of the open palm and the finger pads to the two
        # thigh profiles. Allow for the change in slope above the kneecap.
        slope = max(0, -thigh[1, 2])
        inward = max(0, .26 - sign * thigh[0, 2])
        if f.S > .97:
            centre = V(sign * .051, .1626 + .0013 * slope, .272)
            tilt = yaw(-sign * 15) @ pitch(22 - 2.7 * slope) @ roll(-sign * 33)
            elbow = .19 + 1.65 * inward + .10 * slope
        else:
            centre = V(sign * .037, .1292 + .00085 * slope, .230)
            tilt = yaw(-sign * 16) @ pitch(13.9 - .37 * slope) @ roll(-sign * 30)
            elbow = .19 + 1.35 * inward
        hand = thigh @ tilt @ around(k, -sign * X, f.b)(Z)
        return hip + thigh @ centre, hand, V(sign * elbow, 0, -1)

    e['gear'] = lambda g: g.box([0, 1, face(g.S) - .03], [1.3, 2, .06], 0xDDE3E6, .01)
    s = e['spec']
    s['base'] = dict(s['base'], fw=.111, fz=0)
    wall = dict(root='sit', still=False, sit=[
        ('hips', lambda sw, p: p['hip'] * p['S'], Y),
        (back, lambda sw, p: Z * (face(p['S']) + .0001), Z)])
    s.update(keys=[{}, {}], modes=dict(root='sit', own=seated, still=False, arm='own', own_arm=palms,
                                      asis=True, touch=True, stiff=True,
                                      sit=[('hips', lambda sw, p: p['seat'], a) for a in (Y, Z)]))


def seal_row(e):
    height, length, width, centre = .76, 1.47, .30, .042

    def high_bench(g):
        # Centre the library bench under the chest and shins. Set the pad,
        # rail and tops of the uprights together, leaving the feet on the floor.
        c = g.flat_bench(length, wide=width)
        for v in g.mesh.v:
            v[:, 0] -= c[0]
            v[:, 2] += centre - c[2]
            v[v[:, 1] > .2, 1] += height - c[1]

    def prone(f, w, m, pose):
        q = skin_part(f.b, ('chest', 'pelvis', 'thigh', 'shin'), 1).pose(m)
        over = (abs(q[:, 0]) < width / 2 - .024) & (q[:, 2] > centre - length / 2 + .008)
        return Y * q[over, 1].min()

    def legs(S):
        if S > .97:
            return dict(lean=93.85, hf=18.85, kb=5.94)
        return dict(lean=90, hf=14.7, kb=8.22)

    def row(f, k, sign, sh, p, C):
        # At full extension allow for the width of the grip and the offset
        # from wrist to shaft. Pull towards the ribs, short of the centre rail.
        b, t = f.b, p['sw' + k]
        x = sign * b.h * p['gw']
        hand = around(k, -sign * X, b)
        offset = hand(-Y) @ b.grip[k]
        low = np.sqrt(b.arm**2 - (x - sh[0] - offset[0])**2) - offset[1]
        grip = V(x, sh[1] - low + t * (low - .352), sh[2] - t * .16)
        return grip, hand, C @ V(sign * .48, -.4, -1)

    e['gear'] = high_bench
    s = e['spec']
    s['base'] = dict(hip=(0, .96, 0), bend=-.3, ha=0, ap=18, gw=.185, nod=-14)
    s.update(keys=[dict(sw=0), dict(sw=1)], modes=dict(
        root='sit', still=False, sit=[(prone, lambda sw, p: Y * (height + .00075), Y)],
        own=legs, leg='fk', af='c', arm='own', own_arm=row))


def bench_dips(e):
    def on_edge(f, k, sign, sh, p, C):
        Q = pitch(13) @ roll(-sign * (5 if f.S > .97 else 3)) @ around(k, -sign * X, f.b)(Z)
        grip = V(sign * .25 * f.S, .46 * f.S + (.0589 if f.S > .97 else .0541), 0)
        x, y, z = p['el' + k]
        return grip, lambda axis: Q, V(sign * x, y, z)

    s = e['spec']
    e['rig'] = 'palm-bend'
    s['base'] = dict(s['base'], sh=(0, -.016, 0), fz=.94, fy=.00055)
    s['keys'] = [dict(brace=1, hip=(0, .553, .194), lean=-6), dict(brace=0, hip=(0, .386, .207), lean=-4)]

    # Keep the palms planted even when the shoulders shrug.
    def hips(sw, p):
        return (p['hip'] - Y * (p['shR'][1] + (0 if p['S'] > .97 else .012))) * p['S']

    s['modes'] = dict(root='sit', still=False, sit=[('hips', hips, a) for a in (Y, Z)], arm='own',
                      own_arm=on_edge, asis=True, touch=True)


def jump_arms(e):
    # Sweep forward of the frontal plane. Turn the elbow crease out as
    # the arm rises, keeping the wrist in line with the open hand.
    plane = np.radians(38)
    radial = V(np.cos(plane), 0, np.sin(plane))
    front = V(-np.sin(plane), 0, np.cos(plane))

    def lift(angle, turn):
        t, a = np.radians([angle, turn])
        upper = radial * np.sin(t) - Y * np.cos(t)
        tangent = radial * np.cos(t) + Y * np.sin(t)
        return dict(u=upper, el=-front * np.cos(a) - tangent * np.sin(a), eb=8, tw=85)

    e['rig'] = 'palm-overhead'
    s = e['spec']
    s['modes'] = dict(s['modes'], af='c')
    keys = s['keys'] = [dict(k) for k in s['keys']]
    if e['id'] == 'jumping-jack':
        up = [(12, 15), (86, 38), (141, 38)]
    else:
        # Express the original hanging arms in chest axes for the crouch.
        for i in (0, 8):
            local = pitch(-keys[i]['lean'])
            keys[i].update(u=local @ keys[i]['u'], el=local @ s['base']['el'])
        up = [None, (26, 15), (53, 25), (93, 35), (142, 38)]
    top = len(up) - 1
    for i, angles in enumerate(up):
        if angles:
            for j in {i, (2 * top - i) % len(keys)}:
                keys[j].update(lift(*angles))
    keys[top]['sh'] = (.018, .008, 0)


def prone_raises(e):
    # Thumbs up. Finish the Y diagonally above the shoulders and the T
    # level with them, both in the plane of the inclined torso.
    e['rig'] = 'palm-overhead'
    keys = e['spec']['keys'] = [dict(k) for k in e['spec']['keys']]
    keys[1].update(u=(1, 1, 0), el=(.66, -.66, -.34), tw=12, sh=(.01, 0, -.013))
    keys[3].update(u=(1, 0, 0), el=(0, -.94, -.34), tw=12, sh=(0, 0, -.015))


def seated_calf(e):
    def bench(g):
        c = V(0, .42 * g.S, -.68 * g.S)
        g.slab(c, Y, (.34, .94, .08))
        g.feet(c, c[2] - .36, c[2] + .36)
        g.box([0, .03 * g.S, .24 * g.S], [.5, .06 * g.S, .26 * g.S], FRAME, .012)

    def step(k, sw, p):
        # Rock over the balls of the feet, allowing the toes to take the load at the top.
        b, S = p['b'], p['S']
        F = pitch(-16 + 36 * sw)
        pivot = V(0, .003, b.ball[2])
        b.stand(k, F, 0, 0)
        ankle = V((1 if k == 'R' else -1) * .145, 0, .14) * S + F @ (b.p['ankle' + k] * V(0, 1, 1) - pivot)
        q = b.soles[k] @ F.T + ankle
        d = np.maximum(.11 * S + .012 - q[:, 2], 0)
        on = d < .012
        ankle[1] += .06 * S - .012 + (np.sqrt(.012**2 - d[on]**2) - q[on, 1]).max() + .0007
        sole = ankle - F @ (b.p['ankle' + k] * V(0, 1, 1) - V(0, .003, .5 * (b.toe + b.heel)))
        return sole, F @ Y, F @ Z

    # Each solve places the next grip from the current thigh skin. Follow
    # the flat end of the library dumbbell and its rounded outer bevel.
    def thigh(f, w, m, pose):
        f.weights = {}
        for k in 'LR':
            at = w['knee' + k] - Z * .067
            q = skin_part(f.b, ('thigh' + k,), 1).pose(m)
            r = np.linalg.norm((q - at)[:, [0, 2]], axis=1)
            near = r < .0765
            at[1] = (q[near, 1] + np.interp(r[near], [.069, .0735, .076], [.1225, .1195, .115])).max() + .0015
            f.weights[k] = at
        seat = skin_part(f.b, ('pelvis', 'thigh'), 1).pose(m)
        return Y * seat[(abs(seat[:, 0]) < .16) & (seat[:, 2] < -.21 * f.S), 1].min()

    def hold(f, k, sign, sh, p, C):
        at = getattr(f, 'weights', {}).get(k, V(.12 * sign, .78, -.07))

        def hand(axis):
            x = -sign * Y
            y = unit(axis * V(1, 0, 1))
            return np.stack([x, y, np.cross(x, y)], 1) @ f.b.p['gripR' + k].T

        return at, hand, V(.08 * sign, -1, -.65)

    s = e['spec']
    e['gear'] = bench
    s['base'] = dict(s['base'], fo=0, kn=(.14, 1, .3), lean=0, sh=(0, .03, .074))
    s['keys'] = [dict(sw=0), dict(sw=1)]
    s['modes'] = dict(root='sit', still=False, leg='on', step=step, arm='own', own_arm=hold, asis=True, touch=True,
                      own=lambda S: dict(hip=(0, .53 * S, -.40 * S)), sit=[(thigh, lambda sw, p: Y * (.42 * p['S'] + .0007), Y)])


def horizontal_press(e):
    single = e['id'] == 'single-leg-press'
    legs = ('footR',) if single else ('footL', 'footR')
    normal, up = pitch(-6) @ Z, pitch(-6) @ Y
    back = pitch(-28) @ Z

    def seat_height(S):
        return (.402 if S > .97 else .378) if single else .417 * S

    def machine(g):
        # The sole-facing surface is 15 mm behind the centre of the moving box.
        feet = skin_part(g.b, legs, 1)

        def plate(i):
            q = feet.pose(g.M[i])
            h = g.at('ankleR', i) @ up + .045
            return normal * ((q @ normal).max() + .0158) + up * h

        g.move(1, .56, .03, FRAME, lambda i: plate(i) - .22 * up, lambda i: plate(i) + .22 * up)

        def axle(i):
            return V(0, .265, plate(i)[2] + .075)

        # The upright arm slides along twin guides. Its lower section takes
        # up the small height change as the feet move up the incline.
        g.move(1, .09, .09, FRAME, axle, lambda i: axle(i) + Y * .16)
        g.move(1, .07, .07, FRAME, lambda i: axle(i) + Y * .10, lambda i: plate(i) + .075 * Z + .13 * Y)
        for h in (-.12, .12):
            g.rod(lambda i: plate(i) + h * up, lambda i: plate(i) + .075 * Z + h * Y, .026, FRAME)
        g.move(1, .46, .07, FRAME, lambda i: axle(i) - Z * .085, lambda i: axle(i) + Z * .085)
        for x in (-.18, .18):
            g.beam([x, .20, .04], [x, .20, .76], .06)
            for z in (.04, .76):
                g.beam([x, .03, z], [x, .20, z], .06)
        for z in (.04, .76, -.72):
            g.box([0, .03, z], [.45, .06, .08])
        g.beam([0, .03, -.72], [0, .03, .76], .08, .06)
        g.rod(axle, lambda i: axle(i) - .60 * X, .018, FRAME)
        g.beam([0, .03, -.72], [-.60, .03, -.72], .06)
        pulley = g.tower(-.52, .265, x=-.60)
        g.cable(pulley, lambda i: axle(i) - .60 * X)

        height = seat_height(g.S)
        centre = V(0, height, -.424 * g.S)
        g.slab(centre, Y, (.308, .42, .07))
        g.beam([0, .03, centre[2]], centre - .055 * Y, .08)
        rear = skin_part(g.b, ('chest', 'pelvis', 'head'), 1)
        base = V(0, height, 0)
        contact = min(((rear.pose(m) - base) @ back).min() for m in g.M)
        base += Z * (contact - .0006) / back[2]
        spine = pitch(-28) @ Y
        g.slab(base + .405 * spine, back, (.36, .81, .07))
        g.beam([0, .03, -.72], base - .04 * back + .17 * spine, .065)
        for k in 'LR':
            hand = g.grip(k, 0)
            axis = g.across(k, 0)
            direction = axis * np.sign(-axis[1]) if single else Z
            end = hand + .105 * direction
            g.tube(hand - .065 * direction, end, .015)
            g.beam(end, [end[0], .12, end[2]], .035)
            g.beam([end[0], .12, end[2]], [0, .12, centre[2]], .035)

    s = e['spec']
    if single:
        # Keep the leg angles and stroke. Ground the idle heel and set the
        # side grips wide enough to clear the outside of the resting thigh.
        s['base'] = dict(s['base'], u=(.36, -1, .12))
        s['modes'] = dict(s['modes'], own=lambda S: dict(hip=(0, .5273 if S > .97 else .5334, -.45)))
    else:
        def seated(f, w, m, pose):
            q = skin_part(f.b, ('pelvis', 'thigh'), 1).pose(m)
            return Y * q[abs(q[:, 0]) < .14, 1].min()

        def rested(f, w, m, pose):
            q = skin_part(f.b, ('chest', 'pelvis', 'head'), 1).pose(m)
            return Z * (q @ back).min() / back[2]

        def hold(k, sw, p):
            return V(.28 if k == 'R' else -.28, .52, -.345) * p['S'], Z

        s['base'] = dict(s['base'], fo=0, el=(.32, -.6, -1))
        s['modes'] = dict(s['modes'], root='sit', still=False, arm='on', hold=hold, sit=[
            (seated, lambda sw, p: Y * (seat_height(p['S']) + .0007), Y),
            (rested, lambda sw, p: Z * (-.34 if p['S'] > .97 else -.31), Z)])
    e.update(gear=machine, camera=(1, .62, -.48))


def halo(e):
    def circle(f, k, sign, sh, p, C):
        a = 2 * np.pi * p['t']
        u, v = np.cos(a), np.sin(a)
        # Work in the chest plane so the horns stay together as the spine moves.
        i = round(p['t'] * f.n)
        shift = f.shift(sign, f.last[i, k], C, p['sh' + k]) if (i, k) in f.last else 0
        neck = sh + C @ (f.b.p['neck'] - f.b.p['shoulder' + k] - shift)
        height = .418 - .205 * max(0, -u)**2 - .40 * max(0, u)**2
        forward = .07 + .322 * u + .18 * max(0, u) * v**2
        grip = V(.066 * sign - .11 * v, height, forward)
        axis = C @ unit(V(0, u, -v**2))
        pole = V(.82 * sign, .6 - .8 * u, .9)

        def hand(direction):
            x = -sign * axis
            y = unit(direction - axis * (axis @ direction))
            return np.stack([x, y, np.cross(x, y)], 1) @ f.b.p['gripR' + k].T

        return neck + C @ grip * f.S, hand, C @ pole

    s = e['spec']
    s['base'] = dict(s['base'], sh=(0, .032, 0))
    s['modes'] = dict(arm='own', own_arm=circle, af='c', asis=True, touch=True)


def zercher(e):
    def bar(g):
        # Both upper arms follow the rib cage. The shaft travels with the
        # inside of the elbows, independently of the clenched hands.
        offset = V(0, .1115, .020) if g.S > .97 else V(0, .109, .018)

        def centre(i):
            elbows = (g.at('elbowL', i) + g.at('elbowR', i)) / 2
            return elbows + g.W[i]['pose']['chest'] @ offset

        g.carry('gym-held-bar', lambda i: (np.eye(3), centre(i)))
        # Include the shaft extent in the camera bounds.
        g.rod(lambda i: centre(i) - 1.09 * X, lambda i: centre(i) + 1.09 * X, .006, FRAME)

    s = e['spec']
    s['base'] = dict(s['base'], u=(-.24, -1, 1.02), el=(.03, -1, -.4), eb=89, tw=58,
                     fw=.161, fo=29, kn=(.83, 0, 1))
    s['keys'] = [dict(drop=.005, lean=1), dict(drop=.278, lean=12)]
    s['modes'] = dict(af='c', load=.17, own=lambda S: dict(u=(-.05, -1, 1.02), el=(.16, -1, -.4)) if S < .97 else {},
                      asis=True, touch=True)
    e.update(rig='fist', prop=None, gear=bar, bar=(0, 0, 0), camera=(1, .32, .62))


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
    elif name == 'wall-sit':
        wall_sit(exercise)
    elif name == 'seal-row':
        seal_row(exercise)
    elif name == 'bench-dips':
        bench_dips(exercise)
    elif name in ('jumping-jack', 'star-jump'):
        jump_arms(exercise)
    elif name == 'prone-y-t-raises':
        prone_raises(exercise)
    elif name == 'seated-calf-raise':
        seated_calf(exercise)
    elif name in ('machine-horizontal-leg-press', 'single-leg-press'):
        horizontal_press(exercise)
    elif name == 'kettlebell-halo':
        halo(exercise)
    elif name == 'zercher-squat':
        zercher(exercise)
