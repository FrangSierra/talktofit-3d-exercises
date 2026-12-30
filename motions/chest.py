"""python3 motions/chest.py   Smooth the two mannequin chests and continue the fibres (numpy, Pillow).
--check measures the current files without writing. --smaller makes a separate female
set in out/female-smaller-chest/data/rigs from the neutral bodies. It shares their picture.
No clip is touched. Regenerate stale muscle faces and counts before shipping,
and refresh rigHash for every clip that uses a changed rig.
"""
import argparse, json, struct
from functools import lru_cache
import numpy as np
from PIL import Image
import muscles
from rig import ROOT, Rig
from skin import ease, pixels

# Centre as a share of height, and the outward direction of the surrounding muscle.
CHEST = {'female': ((.060, .7355, .078), (.45, .19, .87)),
         'male': ((.0745, .723, .075), (.56, -.19, .81))}
HEIGHT, ANGLE, SPOT, FIBRE = .5, 15, 12, 12  # mm, degrees, grey levels (spot maximum and fibre minimum)
DATA = ROOT / 'data'
SMALL = ROOT / 'out/female-smaller-chest/data/rigs'

def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)

def frame(r, side, smaller=False):
    """Millimetres in the tangent plane. Across runs from sternum to arm on either side."""
    centre, outward = CHEST[r.sex]
    if smaller:
        # The optional compression moves the patch back about 11 mm and
        # scales depth locally by .61. Measure in its new tangent plane.
        centre = np.array(centre) - [0, 0, .011/r.h]
        outward = np.array(outward) * [.61, .61, 1]
    z = unit(outward); x = unit(np.cross([0, 1, 0], z))
    axes = np.stack([x, np.cross(z, x), z], 1)
    return (r.rest * [side, 1, 1] - np.array(centre) * r.h) @ axes * 1000, axes * [[side], [1], [1]]

def normals(p, t):
    # The players rebuild these on every pose. No normal array in a body file.
    a, b, c = p[t].transpose(1, 0, 2)
    face = np.cross(b - a, c - a); n = np.zeros_like(p)
    for i in t.T: np.add.at(n, i, face)
    return unit(n)

def interpolate(q, values, t, core):
    """Mean value coordinates. Pin the ring and use positive weights on the
    irregular triangles, so an interpolated joint weight stays in range."""
    ids, faces = np.unique(t[core[t].any(1)], return_inverse=True)
    W = np.zeros((len(ids), len(ids)))
    for k in range(3):
        i, j, l = np.roll(faces.reshape(-1, 3), k, axis=1).T
        u, v = q[ids[j]] - q[ids[i]], q[ids[l]] - q[ids[i]]
        angle = np.arccos(np.clip((unit(u) * unit(v)).sum(1), -1, 1))
        for other, edge in ((j, u), (l, v)):
            np.add.at(W, (i, other), np.tan(angle / 2) / np.linalg.norm(edge, axis=1))
    m = core[ids]; L = (np.diag(W.sum(1)) - W)[m]
    return np.linalg.solve(L[:, m], -L[:, ~m] @ values[ids[~m]])

def terms(x, y):
    return np.stack([x*0+1, x, y, x*x, x*y, y*y], 1)

def quadratic(q):
    x, y, z = q.T; d = np.hypot(x, y)
    ring = (d >= 15) & (d < 32) & (abs(z) < 30)
    return np.linalg.lstsq(terms(x[ring], y[ring]), z[ring], rcond=None)[0]

def surface(r, side, q, fix=True):
    """Peak height and largest normal error in the central 10 mm relative to
    a quadratic fitted to the untouched annulus. Return the blended repair too."""
    x, y, z = q.T; d = np.hypot(x, y)
    area = (d < 15) & (abs(z) < 20); core = area & (d < 10)
    b = quadratic(q)
    _, u, v, k, l, j = b
    a, h = x[core], y[core]
    expected = unit(np.stack([-u - 2*k*a - l*h, -v - 2*j*h - l*a, np.ones_like(a)], 1))
    t = r.tri[area[r.tri].any(1)]
    cos = (normals(q, t)[core] * side * expected).sum(1)
    angle = np.degrees(np.arccos(np.clip(cos.min(), -1, 1)))
    height = (z[core] - terms(a, h) @ b).max()
    p = q.copy()
    if fix and (height > HEIGHT or angle > ANGLE):
        if r.sex == 'male': p[core, :2] = interpolate(p, p[:, :2], t, core)
        # At the change in triangle density even an exact quadratic can show
        # a ring in grazing light. Space its samples by their rendered normals.
        blend = ease((15 - d[area]) / 3)
        for step in range(3):
            a, h = p[area, :2].T
            if step:
                n = normals(p, t)[area]
                slope = np.stack([u + 2*k*a + l*h, v + 2*j*h + l*a], 1)
                p[area, :2] += 10 * blend[:, None] * (n[:, :2]/n[:, 2:] + slope)
            target = terms(*p[area, :2].T) @ b
            p[area, 2] = z[area] + (target - z[area]) * blend
        a, h, c = p[t].transpose(1, 0, 2)
        if (side * np.cross(h-a, c-a)[:, 2] <= 0).any():
            raise ValueError(f'{r.name} folded triangle')
    return height, angle, p

def texels(r, q):
    """Project through the drawn triangles, including the same padding as skin.py.
    Other islands compete for padding too. Closest triangle owns the texel."""
    o, n = r.header['layout']['indices']
    t = np.frombuffer(r.raw, '<u2', n//2, o).reshape(-1, 3)
    uv = r.uv[t]; x, y, z = q.T
    near = ((np.hypot(x, y) < 38) & (abs(z) < 28))[r.tri].any(1)
    # Include every triangle whose padded UV box intersects one of ours.
    lo = np.floor(uv.min(1)*2048 - 3.5).astype(int).clip(0, 2047)
    hi = np.ceil(uv.max(1)*2048 + 2.5).astype(int).clip(0, 2047)
    touched = np.zeros((128, 128), bool)
    for (a, b), (c, e) in zip(lo[near]//16, hi[near]//16): touched[b:e+1, a:c+1] = True
    S = np.pad(touched.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    a, b = (lo//16).T; c, e = (hi//16 + 1).T
    take = S[e, c] - S[b, c] - S[e, a] + S[b, a] > 0
    P = pixels(uv[take], q[r.tri[take]])
    P = P[((P[:, :2] >= 0) & (P[:, :2] < 2048)).all(1)]
    P = P[np.argsort(P[:, 5])]
    _, first = np.unique(P[:, 0] + 2048*P[:, 1], return_index=True)
    i, j, x, y, z, gap = P[first].T
    keep = (abs(z) < 28) & (np.hypot(x, y) < 38)
    return i[keep].astype(int), j[keep].astype(int), x[keep], y[keep], gap[keep]

# The lines entering the patch are different on the four sides. Continue their
# measured curves y = a + b*x + c*x*x, fading from inner to outer edge (grey levels).
LINES = {
    ('female', -1): [(-17.3,.67,.006,46,22), (.7,.71,.006,43,6), (17.2,.79,.006,32,28)],
    ('female',  1): [(-17.8,.72,.006,49,26), (-.2,.83,.012,25,20),
                     (9,.59,.002,26,1), (19,.61,.002,29,25)],
    ('male', -1): [(-18.9,.26,-.003,29,32), (-11.6,.30,-.002,14,35),
                   (-6.3,.27,-.002,18,31), (4,.30,-.005,36,13),
                   (10,.25,-.004,22,23), (14.5,.20,-.002,25,24)],
    ('male',  1): [(-15.3,.30,-.002,26,20), (-8.6,.20,-.002,16,14),
                   (-1.7,.28,-.005,36,16), (4,.23,-.004,19,14),
                   (9,.24,-.003,24,17), (14,.30,-.002,16,16)]
}

def retouch(sex, side, T, uv):
    i, j, x, y, gap = uv; grey = T[j, i].astype(float)
    # A second offset loop in the male picture extends beyond the geometric bump.
    female = sex == 'female'
    cx, rx, ry = (0, 16, 16) if female else (5, 30, 17) if side < 0 else (1, 29, 15)
    d = np.hypot((x-cx)/rx, y/ry)
    blend = ease((1-d)/.24)
    ring = (d >= 1) & (d < 1.25) & (gap < .01)
    # Fit the light ground between fibres to the ring, without its dark grooves.
    A = np.stack([x*0+1, x, y], 1)
    w = ring
    for _ in range(4):
        base = A @ np.linalg.lstsq(A[w], grey[w], rcond=None)[0]
        w = ring & (grey >= base - 6)
    target = np.minimum(base + (0 if female else 3), 255)
    for a, b, c, left, right in LINES[sex, side]:
        depth = left + (right-left) * ease((x-cx+rx)/(2*rx))
        target -= depth * np.exp(-.5*((y-a-b*x-c*x*x)/(.92 if female else 1.05))**2)
    # Keep a little grain between the lines, like the ground beside them.
    target += np.random.default_rng(42).normal(0, 2, len(target))
    return blend, np.clip(target, 0, 255)

def contrast(sex, T, uv):
    """Spot contrast in grey levels, ignoring padding. Take the larger of the
    mean shift from the ring and the 95th percentile darkening along fibres
    over 3-7 mm. Check the central 5-95% range too, to catch a blank disc."""
    i, j, x, y, gap = uv; real = gap < .01
    x, y, grey = x[real], y[real], T[j[real], i[real]].astype(float)
    mid = np.hypot(x, y) < 10
    v = y - (.7*x + .006*x*x if sex == 'female' else .31*x - .003*x*x)
    u = x[None, :] - x[mid, None]
    near = (abs(u) > 3) & (abs(u) < 7) & (abs(v[None, :] - v[mid, None]) < 1)
    tone = (near @ grey) / near.sum(1).clip(1)
    ring = (np.hypot(x, y) >= 16) & (np.hypot(x, y) < 24)
    spot = max(np.percentile(tone - grey[mid], 95), abs(grey[mid].mean() - grey[ring].mean()))
    return spot, np.ptp(np.percentile(grey[mid], [5, 95]))

def smaller(r):
    """Compress only forward projection above the sternum (95 mm at this height).
    A rounded onset at the rib cage and smooth tapers leave the midline and arms alone."""
    x, y, z = (r.rest*1000).T
    width = ease(abs(x)/48) * ease((145-abs(x))/25)
    height = ease((y-1195)/20) * ease((1320-y)/45)
    # Start ahead of the underside fold. Zero slope at the join, never push out.
    d = np.maximum(0, z-100)
    reduction = width * height * d**2/(d+6)
    peak = z[reduction > 0].max()
    delta = np.zeros_like(r.rest)
    delta[:, 2] = -.30 * (peak-95) * (reduction/reduction.max()) / 1000
    return delta

def write(r, delta, folder):
    # Chest and upper arm bind points are already in body axes, times the weight.
    raw = bytearray(r.raw)
    o, n = r.header['layout']['bind']
    rows = np.frombuffer(raw, '<f4', n//4, o).reshape(-1, 4)
    m = np.any(delta[r.owner] != 0, 1)
    rows[m, :3] += delta[r.owner[m]] * r.bind[m, 3:]
    path = folder / (r.name + '.bin')
    if not path.exists() or path.read_bytes() != raw: path.write_bytes(raw)

def support(q):
    # The uppermost row of abrupt arm weights lies 38 mm above the centre.
    x, y, z = q.T
    return (np.hypot(x, y-4) < 36) & (abs(z) < 24)

def hinges(t, inside):
    """Pairs of triangles sharing an edge with both ends in the patch."""
    edges = np.sort(np.concatenate([t[:, [0,1]], t[:, [1,2]], t[:, [2,0]]]), 1)
    edges, index, count = np.unique(edges, axis=0, return_inverse=True, return_counts=True)
    mask = inside[edges].all(1)
    if np.any(count[mask] != 2): raise ValueError('open or non-manifold chest')
    pairs = np.argsort(index.ravel())[np.repeat(mask, count)].reshape(-1, 2) % len(t)
    return edges[mask], pairs

def turns(p, t, pairs):
    """Dihedral angle in degrees, zero where the faces lie in one plane."""
    a, b, c = p[t].transpose(1, 0, 2)
    normals = unit(np.cross(b-a, c-a))
    u, v = normals[pairs].transpose(1, 0, 2)
    return np.degrees(np.arccos(np.clip((u*v).sum(1), -1, 1)))

def smooth_male(r, p, area):
    # A thin sliver just outside the original core had a 70 degree crease.
    # Space the crowded samples in the plane, then extend the curved fit.
    d = np.hypot(*p[:, :2].T)
    t = r.tri[area[r.tri].any(1)]
    edges, pairs = hinges(t, area)
    if turns(p, t, pairs)[(d[edges] < 22).all(1)].max() <= 20: return
    b = quadratic(p)
    i, j = np.concatenate([edges, edges[:, ::-1]]).T
    middle = area & (d < 16)
    mean = np.stack([np.bincount(i, x[j], len(p)) for x in p[:, :2].T], 1)
    p[middle, :2] += .35 * (mean[middle] / np.bincount(i, minlength=len(p))[middle, None] - p[middle, :2])
    target = terms(*p[area, :2].T) @ b
    p[area, 2] += (target - p[area, 2]) * ease((20-d[area])/4)

@lru_cache(None)
def shoulder_poses(label):
    """Read only the good paths. Transfer the arm relative to the chest by
    joint name, including to rigs with extra wrist joints. Ignore saved paint."""
    from gym import quat
    poses = {}
    for exercise, keys in [('parallel-bar-dips', ['down', 'bent']),
                           ('machine-assisted-dips', ['assisted', 'assisted-bent']),
                           ('barbell-overhead-press', [None, 'raised']),
                           ('dumbbell-front-raise', [None, 'forward'])]:
        raw = (DATA / 'clips' / (exercise + '-male.bin')).read_bytes()
        start = struct.unpack_from('<I', raw, 4)[0]
        h = json.loads(raw[8:start])
        joints = json.loads((DATA / 'rigs' / (h['rig'] + '.json')).read_text())['joints']
        o, n = h['layout']['good']
        path = np.frombuffer(raw, '<f4', n//4, start+o).reshape(-1, len(joints), 3, 4)
        for key, M in zip(keys, (path[0], path[len(path)//2])):
            if not key: continue
            chest, arm = M[[joints.index('chest'), joints.index('upper'+label)]].astype(float)
            R = chest[:, :3].T
            q = quat(R @ arm[:, :3])
            poses[key] = (q if q[3] >= 0 else -q, R @ (arm[:, 3]-chest[:, 3]))
    return poses

def posed(p, w, rotation, shift):
    """Player dual-quaternion blend of identity and the upper arm in chest space."""
    v, a = rotation[:3], rotation[3]
    w = w[:, None]; u = w*v; b = 1-w + w*a
    turn = 2*np.cross(u, b*p + np.cross(u, p))
    move = w*((1-w)*(a*shift + np.cross(shift, v)) + w*shift)
    return p + (turn + move) / (b*b + (u*u).sum(1, keepdims=True))

def chest_faces(r):
    # Test the least favourable order as well: no other muscle may take
    # one of these faces before Chest. build.py uses the same first claim.
    names = [name for name in muscles.areas(r) if name != 'Chest']
    faces = muscles.groups(r, names + ['Chest'])[-1]
    result = np.zeros(len(r.tri), bool)
    result[faces] = True
    return result

def male_check(r, label, q, area, chest):
    """Peak dihedral angle in the central 22 mm and through the weight blend.
    Test coverage on the entire fan, including its boundary triangles."""
    incident = area[r.tri].any(1)
    missing = (incident & ~chest).sum()
    ids, t = np.unique(r.tri[incident], return_inverse=True)
    t = t.reshape(-1, 3); m = area[ids]
    p = r.rest[ids]; w = r.weight[ids, r.joints.index('upper'+label)]
    total = w + r.weight[ids, r.joints.index('chest')]
    expected = interpolate(q[ids, :2], w, t, m)
    err = np.max(abs(w[m]-expected))
    edges, pairs = hinges(t, m)
    centre = (np.hypot(*q[ids, :2].T)[edges] < 22).all(1)
    angles = {'rest': turns(p, t, pairs)}
    for key, transform in shoulder_poses(label).items():
        angles[key] = turns(posed(p, w, *transform), t, pairs)
    peak = np.max(list(angles.values()))
    core = {k:a[centre].max() for k, a in angles.items()}
    # Allow 0.1 percentage point of weight error. The large triangles
    # at the outer edge turn farther than the fine ones in the centre.
    bad = (missing or not np.allclose(total, 1) or err > .001 or
           not np.isfinite(peak) or peak > 45 or max(core.values()) > 20)
    detail = ' '.join(f'{k} {v:.2f}' for k, v in core.items())
    print(f'{r.name} {label}  missing {missing}  weight error {100*err:.4f} pp  degrees {detail}  blend {peak:.2f}', 'FAIL' if bad else '')
    return bool(bad)

def write_male(r, delta, arms, weights):
    """Add the missing upper-arm rows. Copy every other vertex's packed rows
    verbatim, adjusting the two variable-length sections in the rig layout."""
    area = arms >= 0
    if not area.any(): return
    chest = r.joints.index('chest')
    if np.any(area[r.owner] & (r.bones != chest) & (r.bones != arms[r.owner])):
        raise ValueError(f'{r.name}: unexpected joint in chest patch')
    spans = r.spans.astype('u1'); spans[area] = 2
    changed = np.repeat(area, spans)
    bones = np.empty(len(changed), 'u1'); bind = np.empty((len(changed), 4), '<f4')
    keep = ~area[r.owner]
    bones[~changed] = r.bones[keep]; bind[~changed] = r.bind[keep]
    bones[changed] = np.column_stack([np.full(area.sum(), chest), arms[area]]).ravel()
    w = weights[area]
    bind[changed, 3] = np.column_stack([1-w, w]).ravel()
    bind[changed, :3] = np.repeat((r.rest+delta)[area], 2, axis=0) * bind[changed, 3:]
    layout = r.header['layout']
    raw = r.raw[:layout['spans'][0]]
    for key, a in [('spans', spans), ('bones', bones), ('bind', bind)]:
        layout[key] = [len(raw), a.nbytes]
        raw += a.tobytes() + bytes(-a.nbytes % 4)
    path = DATA / 'rigs' / (r.name + '.bin')
    path.write_bytes(raw)
    path.with_suffix('.json').write_text(json.dumps(r.header, separators=(',', ':')))

def run(sex, check, small):
    picture = DATA / 'skins' / (sex + '.jpg')
    T = np.array(Image.open(picture).convert('L'))
    failed = changed = False
    for path in sorted((DATA / 'rigs').glob(f'body-*-{sex}.bin')):
        r = Rig(path.stem, SMALL if check and small else DATA / 'rigs')
        if small and not check:
            SMALL.mkdir(parents=True, exist_ok=True)
            write(r, smaller(r), SMALL)
            header = path.with_suffix('.json')
            dest = SMALL / header.name
            if not dest.exists() or dest.read_bytes() != header.read_bytes(): dest.write_bytes(header.read_bytes())
            continue
        delta = np.zeros_like(r.rest)
        if sex == 'male':
            if check:
                # Match build.py's source for the open hand with the bent wrist.
                chest = chest_faces(r)
                if '-palm-bend-' in r.name: chest &= chest_faces(Rig('body-palm-flat-male'))
            else:
                arms = np.full(len(r.rest), -1)
                weights = np.zeros(len(r.rest))
        for side, label in ((-1, 'L'), (1, 'R')):
            q, axes = frame(r, side, small)
            h, a, p = surface(r, side, q, not check)
            if sex == 'male':
                area = support(p)
                if check:
                    failed |= male_check(r, label, q, area, chest)
                else:
                    smooth_male(r, p, area)
                    arm = r.joints.index('upper'+label)
                    w = interpolate(p[:, :2], r.weight[:, arm], r.tri, area)
                    if np.any(p != q) or np.max(abs(w-r.weight[area, arm])) > .001:
                        arms[area] = arm
                        weights[area] = w
            delta += (p-q) @ axes.T / 1000
            # One picture is shared by the six rigs. Measure each, paint just once.
            if check or r.name == 'body-palm-' + sex:
                uv = texels(r, p)
                c, span = contrast(sex, T, uv)
                if check:
                    bad = h > HEIGHT or a > ANGLE or c > SPOT or span < FIBRE
                    print(f'{r.name} {label}  {h:.3f} mm  {a:.2f} deg  {c:.2f} grey  fibre {span:.2f}', 'FAIL' if bad else '')
                    failed |= bad
                elif c > SPOT or span < FIBRE:
                    i, j = uv[:2]; f, tone = retouch(sex, side, T, uv)
                    T[j, i] = np.rint((1-f)*T[j, i] + f*tone)
                    changed = True
        if not check:
            if sex == 'male': write_male(r, delta, arms, weights)
            else: write(r, delta, path.parent)
    if changed: Image.fromarray(T).convert('RGB').save(picture, quality=100, optimize=True)
    return failed

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='check shape, weights, posed creases, skin and chest coverage without writing')
    parser.add_argument('--smaller', action='store_true', help='make or check the smaller female option under out/')
    args = parser.parse_args()
    bodies = ['female'] if args.smaller else ['female', 'male']
    if any([run(sex, args.check, args.smaller) for sex in bodies]): raise SystemExit(1)
