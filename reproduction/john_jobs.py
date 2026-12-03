"""Independent checks of the q = 81 material that need no compiler and no nauty.

Part 1 - the 25 deposited representatives of the C41-invariant family:
   * every one is invariant under the order-41 multiplier of GF(3^8)^*, hence 41 divides
     its stabiliser in AGammaL(2,81);
   * every one has line-intersection numbers {36,45} on AG(2,81).
Part 2 - the two published Feng-Momihara-Xiang sets K_S (S two adjacent quartic classes),
built in the GF(3^12) model exactly as ks81.py builds them: |K| and intersection numbers.
Prints a table and an overall PASS/FAIL.
"""
import os
import sys
import glob
import json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, 'affine'), os.path.join(HERE, 'affine', 'q81'),
          os.path.join(HERE, 'affine', 'cameron_liebler')):
    sys.path.insert(0, p)

fails = 0

# ---------------- Part 1: GF(3^8) model, AG(2,81) = GF(3^8) ---------------
import agqg
G = agqg.build(3, 4)
q = 81
Q = q * q
L = G['lines']
cos = G['coset']
exp, log = G['exp'], G['log']
m41 = int(exp[160])           # 160 * 41 = 6560, so this has order 41


def mul(a, b):
    out = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
    a = np.broadcast_to(a, out.shape)
    b = np.broadcast_to(b, out.shape)
    nz = (a != 0) & (b != 0)
    out[nz] = exp[(log[a[nz]] + log[b[nz]]) % (Q - 1)]
    return out


assert int(exp[(160 * 41) % (Q - 1)]) == 1
Ktest = np.arange(Q, dtype=np.int64)
img = mul(Ktest, np.int64(m41))
assert set(img.tolist()) == set(Ktest.tolist()), 'm41 is not order 41'
print('order-41 multiplier m = %d verified (m acts on all 6561 points)' % m41)


def intersections(K, lines):
    Ks = np.zeros(int(max(lines.max(), max(K))) + 1, bool)
    Ks[np.asarray(K, dtype=np.int64)] = True
    return sorted(set(int(Ks[l].sum()) for l in lines))


for fn in sorted(glob.glob(os.path.join(HERE, 'out', 'q81', 'AG2_81_rep*.json'))):
    I = set(json.load(open(fn))['I'])
    K = np.array([0] + [z for z in range(1, Q) if int(cos[z]) in I], dtype=np.int64)
    inv = set(mul(K, np.int64(m41)).tolist()) == set(K.tolist())
    vals = intersections(K, L)
    ok = inv and vals == [36, 45]
    fails += 0 if ok else 1
    print('%s |K| = %d  m41-invariant = %s  intersections = %s  %s'
          % (os.path.basename(fn), len(K), inv, vals, 'OK' if ok else 'FAIL'), flush=True)

# ---------------- Part 2: published FMX sets in the GF(3^12) model ---------
from klein import setup
S = setup(3, 4)
N, exp12, log12, V, W, TR, NORM = S['N'], S['exp'], S['log'], S['V'], S['W'], S['TR'], S['NORM']
Qb = S['Q']
p = 3
plane = np.nonzero(TR == 1)[0]
F = np.array([0] + [int(exp12[N * k]) for k in range(q - 1)])
T0 = np.nonzero((TR == 0) & (np.arange(Qb) != 0))[0]
dirs, seen = [], set()
for d in T0:
    if int(d) in seen:
        continue
    seen |= {int(exp12[(log12[d] + N * k) % (Qb - 1)]) for k in range(q - 1)}
    dirs.append(int(d))


def add12(a, b):
    return ((V[a] + V[b]) % p) @ W


def mul12(a, b):
    out = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
    a = np.broadcast_to(a, out.shape)
    b = np.broadcast_to(b, out.shape)
    nz = (a != 0) & (b != 0)
    out[nz] = exp12[(log12[a[nz]] + log12[b[nz]]) % (Qb - 1)]
    return out


idx = np.full(Qb, -1, dtype=np.int64)
idx[plane] = np.arange(len(plane))
lines = []
for d in dirs:
    tD = mul12(F, np.int64(d))
    done = np.zeros(len(plane), bool)
    for i, v in enumerate(plane):
        if done[i]:
            continue
        pts = idx[add12(np.full(q, v), tD)]
        assert np.all(pts >= 0)
        done[pts] = True
        lines.append(pts)
lines = np.array(lines)
assert lines.shape == (q * q + q, q), lines.shape
normcls = log12[NORM[plane]] // N
for name, cls in (('C0uC1', (0, 1)), ('C1uC2', (1, 2))):
    Kmask = np.isin(normcls % 4, cls)
    Kp = np.nonzero(Kmask)[0]
    vals = sorted(set(int(Kmask[l].sum()) for l in lines))
    ok = vals == [36, 45]
    fails += 0 if ok else 1
    print('K_S %s |K| = %d  intersections = %s  %s'
          % (name, len(Kp), vals, 'OK' if ok else 'FAIL'), flush=True)

print('PASS' if fails == 0 else 'FAIL (%d)' % fails)
