"""Make the open-hand overhead and relaxed fist rigs from the current bodies.

Run python motions/raised.py after updating the palm, overhead and grip rigs.
Always start from those sources, never the previous output.
"""
import json

import numpy as np

from body import V, unit
from chest import frame, interpolate, support
from rest import ALONG, FINGERS, LAST, MIDDLE, chain, ease, smooth, thumb, zones
from rig import ROOT, Rig


def edges(t):
    return np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]).T


def overhead(r):
    """Use the overhead shoulder with palm hands. Only transfer weight
    between the chest and the adjacent upper arm, keeping the skin in place.
    """
    base = Rig('body-overhead-' + r.sex)
    assert np.array_equal(base.tri, r.tri) and base.joints == r.joints
    x, y, _ = (r.rest / r.h).T
    w = r.weight.copy()
    chest = r.joints.index('chest')
    for k, sign in [('L', -1), ('R', 1)]:
        arm = r.joints.index('upper' + k)
        a = sign * x
        patch = (a > .025) & (a < .164) & (y > .60) & (y < .85)
        total = w[:, arm] + w[:, chest]
        upper = base.weight[:, arm]
        target = upper / (base.weight[:, chest] + upper + 1e-10)

        # Diffuse along the skin, never across the gap under the arm.
        u, v = edges(r.tri[patch[r.tri].any(1)])
        u, v = np.r_[u, v], np.r_[v, u]
        u, v = u[patch[u]], v[patch[u]]
        d = 1 / np.maximum(.003, np.linalg.norm(r.rest[u] - r.rest[v], axis=1))
        degree = np.bincount(u, d, len(y)).clip(1)
        def diffuse(values, steps):
            for _ in range(steps):
                avg = np.bincount(u, d * values[v], len(y)) / degree
                values[patch] += .65 * (avg - values)[patch]
            return values

        # Preserve the cap of the shoulder and the arm. Feather the
        # transition a second time before anchoring the flank.
        share = diffuse(target.copy(), 11)
        value = share * (.12 + .88 * smooth((share - .08) / .65))
        value += smooth((share - .58) / .32) * (target - value)
        value += smooth((y - .737) / .068) * (share - value)
        diffuse(value, 34)
        value *= .20 + .80 * smooth((y - .68) / .10 + .37 * value)
        blend = smooth((a - .025) / .027) * smooth((.164 - a) / .021)
        blend *= smooth((.85 - y) / .046) * smooth((y - .615) / .025)
        blend *= smooth((total - .26) / .26)
        # The inside of the biceps is close to the ribs in the rest pose.
        blend *= 1 - smooth((share - .55) / .43) * smooth((.751 - y) / .08)
        w[:, arm] += blend * (total * value - w[:, arm])
        w[:, chest] = total - w[:, arm]

        if r.sex == 'male':
            # Keep the chest repair continuous with the new weights.
            q = frame(r, sign)[0]
            area = support(q)
            w[area, arm] = interpolate(q[:, :2], w[:, arm], r.tri, area)
            w[area, chest] = 1 - w[area, arm]

    # Repack only the affected rows. Some vertices gain an influence.
    changed = np.any(abs(r.weight - w) > 1e-7, axis=1)
    joints = [chest, r.joints.index('upperL'), r.joints.index('upperR')]
    replace = changed[r.owner] & np.isin(r.bones, joints)
    keep = ~replace
    pair = np.zeros((len(x), 4))
    np.add.at(pair, r.owner[replace], r.bind[replace])
    i, col = np.nonzero((w[:, joints] > 0) & changed[:, None])
    j = np.array(joints)[col]
    bind = pair[i] * (w[i, j] / pair[i, 3])[:, None]
    owners = np.r_[r.owner[keep], i]
    order = np.argsort(owners, kind='stable')
    r.spans = np.bincount(owners, minlength=len(x))
    r.bones = np.r_[r.bones[keep], j][order]
    r.bind = np.concatenate([r.bind[keep], bind])[order]


def curled(h, sex, n, angles):
    a, b = FINGERS[sex][n]
    length = np.linalg.norm(V(*a) - b)
    axis = unit(V(*ALONG[sex]))
    p = chain(h, a, b, [(0, .035, axis * angles[0]),
                        (MIDDLE * length, .042, axis * angles[1]),
                        (LAST * length, .032, axis * angles[2])])
    # Bring the spread fingers together as they flex.
    p[:, 0] += (-.005, -.002, .002, .009)[n] * smooth((h[:, 1] - .02) / .05)
    return p


def fists(r):
    """Curl the palm mesh in grip coordinates. Leave the wrist blend intact."""
    palm = Rig('body-palm-' + r.sex)
    if r.sex == 'male':
        angles = [(52, 96, 63), (58, 86, 54), (68, 95, 60), (70, 93, 61)]
        close = [.008, .010, .007, .006]
        opposition = (15, -26, 3, 31, 34)
        offset = V(.014, -.009, -.010)
    else:
        angles = [(58, 97, 62), (61, 92, 60), (67, 97, 62), (67, 91, 59)]
        close = [.007, .009, .007, .012]
        opposition = (21, -26, 3, 28, 30)
        offset = V(.014, -.009, -.005)
    for k, side in [('R', V(-1, 1, 1)), ('L', V(1, 1, 1))]:
        j = r.joints.index('grip' + k)
        ids = np.flatnonzero(r.weight[:, j] > 0)
        h = (palm.rest[ids] - r.at['grip' + k]) @ r.at['gripR' + k] * side
        index = np.full(len(r.rest), -1)
        index[ids] = np.arange(len(ids))
        t = index[r.tri]
        u, v = edges(t[(t >= 0).all(1)])
        f, th = zones(h, r.sex)
        p = sum(f[:, n:n+1] * curled(h, r.sex, n, a) for n, a in enumerate(angles))
        outside = thumb(h, r.sex, opposition) + smooth((h[:, 1:2] + .03) / .05) * offset
        p = ease(h, p + th[:, None] * (outside - p), th, np.column_stack([u, v]))

        # Soften the knuckle creases and bring the fingertips towards the palm.
        degree = np.bincount(u, minlength=len(h)).clip(1)
        for _ in range(4):
            avg = np.stack([np.bincount(u, d[v], minlength=len(h)) / degree for d in p.T], 1)
            p += .5 * smooth((h[:, 1:2] + .01) / .04) * (avg - p)
        p[:, 2] -= smooth((h[:, 1] - .072) / .045) * (1 - th) * (f @ close)
        mask = r.bones == j
        hand = index[r.owner[mask]]
        amount = smooth((h[hand, 1:2] + .05) / .04)
        r.bind[mask, :3] += amount * (p[hand] * side * r.bind[mask, 3:] - r.bind[mask, :3])


def make(sex, source, name, pose):
    r = Rig(f'body-{source}-{sex}')
    pose(r)
    layout = r.header['layout']
    raw = r.raw[:layout['spans'][0]]
    for key, a in [('spans', r.spans.astype('u1')), ('bones', r.bones.astype('u1')),
                   ('bind', r.bind.astype('<f4'))]:
        layout[key] = [len(raw), a.nbytes]
        raw += a.tobytes() + bytes(-a.nbytes % 4)
    path = ROOT / 'data/rigs' / f'body-{name}-{sex}.bin'
    header = json.dumps(r.header, separators=(',', ':')).encode()
    for dest, data in [(path, raw), (path.with_suffix('.json'), header)]:
        if not dest.exists() or dest.read_bytes() != data:
            dest.write_bytes(data)
            print('Wrote', dest.name)


if __name__ == '__main__':
    for sex in ('male', 'female'):
        make(sex, 'palm', 'palm-overhead', overhead)
        make(sex, 'grip', 'fist', fists)
