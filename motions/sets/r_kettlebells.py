"""Let the handle turn in the fist in the exercise films (Grizzly Grit #123)."""
from math import cos, pi, sin

import numpy as np

from body import X, Y, Z, around, pitch, unit
from flow import skin_part
from lib import ALL, HANG
from sets.h_press import KBO


# gym-held-kettlebell is centred on the handle, with the ball along local -Y.
# Its dimensions are in metres, even on a shorter body.
REACH, RADIUS = .1835, .104


def swing(g, hand, i):
    """Follow the arc of the arms. Lag depends on speed, so it dies at both ends."""
    def arm(j):
        if hand:
            return unit(g.grip(hand, j) - g.at('shoulder' + hand, j))
        shoulders = (g.at('shoulderL', j) + g.at('shoulderR', j)) / 2
        return unit(g.mid(j) - shoulders)

    n = g.n - 1  # the last pose repeats the first
    travel = arm((i + 1) % n) - arm((i - 1) % n)
    return unit(arm(i) - .4 * travel)


def supported(g, hand, i, motion):
    """Swing down under gravity until the ball meets the outside of the forearm."""
    grip = g.grip(hand, i)
    height = (grip - g.at('shoulder' + hand, i))[1] / g.S
    outside = -X if hand == 'L' else X

    # Height gives the same return path even after a dip or a long hold.
    # The snatch travels forward before the thumb slips through at eye level.
    turn = 1.
    back = np.clip((height - .06) / .52, 0, 1)
    if motion == 'press':
        back = 1.  # lying down, the fist is already above the elbow
    azimuth = 1.4 * back
    if motion == 'snatch':
        t = np.clip((height + .41) / .54, 0, 1)
        turn = t * t * (3 - 2 * t)
        azimuth = np.clip((height - .15) * 3.25, -1.2, 1.4)
    if not turn:
        return -Y
    away = outside * cos(azimuth) - Z * sin(azimuth)

    # The player blends joints around their pivots, but interpolates the
    # bell's position and quaternion separately. Allow a few more mm when
    # the forearm turns quickly under a high grip, tapering off at rest.
    def arm(j):
        return g.grip(hand, j) - g.at('elbow' + hand, j)

    n = g.n - 1
    travel = np.linalg.norm(arm((i + 1) % n) - arm((i - 1) % n))
    margin = .003 + min(.008, .045 * travel) * np.clip((height + .11) / .17, 0, 1)

    # In the vertical plane through 'away' the centre traces a circle about
    # the grip. Each skin point excludes an arc of it (cosine rule). Settle
    # just past the last contact.
    forearm = skin_part(g.b, ('fore0' + hand, 'fore1' + hand, 'fore2' + hand), 1)
    points = forearm.pose(g.M[i]) - grip
    x, down = points @ away, -points[:, 1]
    distance = np.maximum(np.hypot(x, down), 1e-6)
    cosine = (REACH**2 + (points * points).sum(1) - (RADIUS + margin)**2) / (2 * REACH * distance)
    centre = np.arctan2(x, down)
    half = np.arccos(np.clip(cosine, -1, 1))
    contact = (cosine < 1) & (centre - half < pi / 2)
    tilt = 0. if motion == 'clean' else turn * (1.2 - .6 * back)
    if contact.any():
        tilt = max(tilt, (centre + half)[contact].max())
    return away * sin(tilt) - Y * cos(tilt)


def clean_out(g, hand, i):
    """Hike along the arms, pass under the hand, then settle against the forearm."""
    angle = g.W[i]['p']['sw' + hand]
    if angle <= 0:
        return pitch(-angle) @ -Y
    if angle >= 95:
        return supported(g, hand, i, 'clean')

    outside = -X if hand == 'L' else X
    axis = g.across(hand, i)
    # Turn around the handle while the elbow folds. The thumb leads the
    # insertion, so the bell rolls outside the wrist before reaching the rack.
    if angle < 38:
        goal = pitch(-1.8 * angle) @ -Y + outside * (.24 * angle / 38)
    else:
        u = min(1., (angle - 38) / 36)
        goal = (1 - u) * (.93 * Z - .37 * Y + .24 * outside) + u * outside
    seat = max(0., (angle - 68) / 27)
    if seat:
        goal = (1 - seat) * goal + seat * supported(g, hand, i, 'clean')
    return unit(goal - (1 - seat**6) * axis * (goal @ axis))


def bell(g, hand, motion):
    """One rigid bell per grip, or one centred between both hands on a swing."""
    def pose(i):
        grip = g.grip(hand, i) if hand else g.mid(i)
        across = g.across(hand, i) if hand else g.grip('R', i) - g.grip('L', i)
        if motion == 'swing':
            out = swing(g, hand, i)
        elif motion == 'clean':
            out = clean_out(g, hand, i)
        elif motion == 'hang':
            out = -Y
        else:
            out = supported(g, hand, i, motion)
        return grip, out, unit(across - out * (across @ out))

    poses = g.over(pose)
    n = len(poses) - 1

    def place(i):
        grip, out, across = poses[i]
        # Ease the roll of the handle as the thumb crosses the turning bell.
        if motion in ('clean', 'snatch'):
            across = sum((3 - abs(j)) * poses[(i + j) % n][2] for j in range(-2, 3))
        x = unit(across - out * (across @ out))
        return np.stack([x, -out, np.cross(x, -out)], 1), grip

    g.carry('gym-held-kettlebell', place)
    if motion in ('hang', 'swing'):
        # build.hung and the camera bounds see moving parts, but not the path
        # of a rigid mesh. An inscribed volume lets the solver clear the legs
        # and keeps the American swing in frame. It stays inside the iron.
        def point(i, d):
            grip, out, _ = poses[i]
            return grip + d * out
        g.move(2, .19, .19, 0x3A3F45, lambda i: point(i, .085), lambda i: point(i, .26))


def equipment(e, hands, motion):
    previous = e['gear']

    def draw(g):
        if previous:
            previous(g)
        for hand in hands:
            bell(g, hand, motion)

    # s_machines.on_bench looks for a direct call to bench in the gear function.
    def on_bench(g):
        g.bench(False)
        for hand in hands:
            bell(g, hand, motion)

    if e['id'].endswith('bench-press'):
        return on_bench
    return draw


def clean_arm(f, k, s, sh, p, axes):
    # The separation of two bells is set by the iron, independent of shoulder width.
    x, y, z = p['h' + k]
    target = np.array([s * x, sh[1] + y * f.S, sh[2] + z * f.S])
    d = target - sh
    reach = .985 * (f.b.arm + np.linalg.norm(f.b.grip[k]))
    if np.linalg.norm(d) > reach:
        target[1:] = sh[1:] + d[1:] / np.linalg.norm(d[1:]) * np.sqrt(reach**2 - d[0]**2)
    thumb = p['th' + k] * np.array([s, 1, 1])
    pole = p['el' + k] * np.array([s, 1, 1])
    return target, around(k, thumb, f.b), unit(pole)


def clean_path(spec, double):
    # Start at the end of the hike. Reverse the hip drive after the rack.
    lane = .117 if double else 0

    def key(lean, drop, hand, angle=0, thumb=(-1, 0, 0), elbow=(.7, 0, -1), lift=0):
        return dict(lean=lean, drop=drop, nod=-.32 * lean, h=hand, sw=angle, th=thumb, el=elbow, sh=(0, lift, 0))

    if double:
        # Keep the elbows in front of the thighs until the bells have cleared them.
        hike = key(74, .12, (lane, -.51, -.445), -68, elbow=(.05, -1, .4))
        drive = key(52, .118, (lane, -.595, -.18), -32, elbow=(.85, -.45, .2))
    else:
        spec['base']['uR'] = (.5, -1, .1)
        hike = key(74, .12, (lane, -.53, -.42), -68, elbow=(.4, 0, -1))
        drive = key(52, .118, (lane, -.595, -.18), -32)
    swing = key(19, .070, (lane, -.58, .195), 0)
    float_ = key(0, .004, (.157, -.465, .285), 37, (-.72, .6, .41), (.22, -.4, -1))
    turn = key(0, .004, (.20, -.165, .28), 69, (-.08, .95, -.38), (.24, -1, .25))
    rack = key(0, .004, (.18, .045, .211), 95, (-.02, .08, -1), (.22, -1, .72))
    if double:
        middle = key(0, .004, (.255, .32, .14), 110, (-.735, 0, -1), (1, -.65, .05), .02)
        press = key(0, .004, (.185, .625, .04), 110, (-1, 0, -.175), (1, -.4, .3), .03)
        peak = [rack, middle, press, press, middle, rack]
        times = [0, .06, .12, .18, .252, .31, .346, .413, .48, .523, .59, .653, .71, .78, .855, .925]
    else:
        peak = [rack]
        times = [0, .079, .163, .25, .36, .445, .555, .64, .75, .837, .921]
    up = [hike, drive, swing, float_, turn, rack]
    keys = up + peak + up[-2:0:-1]
    if not double:
        keys = [{n + 'L' if n in ('h', 'el', 'th', 'sh', 'sw') else n: v for n, v in key.items()} for key in keys]
    spec.update(keys=keys, times=times, flow=True)
    spec['base'].update(fw=.242 if double else .17, fo=32, kn=(1.95 if double else 1.25, 0, 1))
    spec['modes']['arm' if double else 'armL'] = 'own'
    spec['modes'].update(own_arm=clean_arm)


def fit_bells(e):
    name, prop, hands = e['id'], e['prop'], e['held']
    if prop not in ('kettlebell', 'kettlebell-rack', 'swing-bell-R'):
        return  # the goblet weights already translate without rotating
    spec = e['spec']
    # Some poses are shared with the dumbbell versions.
    base = spec['base'] = spec['base'].copy()
    keys = spec['keys'] = [key.copy() for key in spec['keys']]
    motion = 'hang'
    if name.endswith('-swing'):
        motion = 'swing'
        if prop == 'swing-bell-R':
            hands = (None,)
            base.update(fw=.15, kn=(.65, 0, 1))
        else:
            base.update(fw=.165, kn=(.85, 0, 1))
    elif name in ('kettlebell-clean', 'double-kettlebell-clean-and-press'):
        motion = 'clean'
        clean_path(spec, hands == 'LR')
    elif name == 'kettlebell-snatch':
        motion = 'snatch'
        base.update(fw=.165, fo=32, kn=(.95, 0, 1))
        for key in keys:
            _, y, z = key['hL']
            if y < -.48:
                key['hL'] = (-.17, y, z if z < 0 else max(z, .23))
        keys[2].update(thL=(-.85, 0, -.5), elL=(.65, -.4, -.4))
        for j in (3, 7):
            keys[j].update(elL=(.4, -1, .3), thL=(-.6, 0, -.8))
    elif prop == 'kettlebell-rack':
        motion = 'press' if name.endswith(('bench-press', 'floor-press')) else 'rack'
        if name == 'kettlebell-thruster':
            # The old straight-arm interpolation rolls the wrist underneath
            # the bell. Use the military press grips throughout the squat.
            spec['modes']['arm'] = 'ik'
            spec['keys'] = [dict(drop=q['drop'], lean=q['lean'], **arm)
                            for q, arm in zip(keys, (KBO[0], KBO[0], KBO[1]))]
    elif name == 'kettlebell-curl':
        # Supinate before the handle would go vertical. Stop the curl where
        # the hanging ball still clears the forearm.
        keys[0].update(u=(.24, -1, .02), tw=55)
        keys[1].update(tw=8, eb=116)
    elif name == 'kettlebell-single-arm-deadlift':
        keys[1]['hL'] = (-.17, -.60, .215)
    # The vertical bell passes the knees on a row. Pull outside them on
    # the bilateral row and in front of them on the narrower grips.
    elif name == 'kettlebell-row':
        for key in keys:
            x, y, z = key['h']
            key['h'] = (x + .065, y, z)
    elif name == 'kettlebell-gorilla-row':
        base.update(fw=.20, kn=(.85, 0, 1))
        keys[1]['hL'] = keys[2]['hR'] = (.01, -.04, .16)
    elif name in ('kettlebell-row-single', 'kettlebell-single-arm-row'):
        x, y, z = keys[1]['hL']
        keys[1]['hL'] = (x + .02, y, z + .09)
    else:
        # The old splay of the weights used to keep them off the thighs.
        for pose in [base] + keys:
            for joint in ('u', 'uL', 'uR'):
                if pose.get(joint) == HANG['u']:
                    pose[joint] = (.26, -1, .02)

    e.update(prop=None, held=None, gear=equipment(e, hands, motion))


for exercise in ALL:
    fit_bells(exercise)
