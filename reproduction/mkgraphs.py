"""Build the three q=81 incidence graphs and write them in the plain text format read by caut.c.

Graph format:
  line 1: n
  line 2: n colour codes (0 = point in K, 1 = point outside K, 2 = line)
  line 3: number of edges
  then one "u v" edge per line (0-indexed).
"""
import os
import sys
import json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, 'affine'), os.path.join(HERE, 'affine', 'q81'),
          os.path.join(HERE, 'affine', 'cameron_liebler')):
    sys.path.insert(0, p)

OUT = os.path.join(HERE, 'graphs')
os.makedirs(OUT, exist_ok=True)


def dump(fn, npoints, lines, K):
    K = set(int(z) for z in K)
    n = npoints + len(lines)
    col = [1] * n
    for z in K:
        col[z] = 0
    for i in range(npoints, n):
        col[i] = 2
    with open(fn, 'w') as f:
        f.write('%d\n' % n)
        f.write(' '.join(map(str, col)) + '\n')
        f.write('%d\n' % (len(lines) * lines.shape[1]))
        for li, l in enumerate(lines):
            base = npoints + li
            for z in l:
                f.write('%d %d\n' % (base, int(z)))
    print('wrote', fn, 'n =', n, '|K| =', len(K), flush=True)


# --- A: the committed C41-invariant example, GF(3^8) model of AG(2,81) (agqg.build(3,4))
import agqg
G = agqg.build(3, 4)
q = 81
Q = q * q
L = G['lines']
cos = G['coset']
I = set(json.load(open(os.path.join(HERE, 'affine', 'q81', 'cpsat81_found_dih_s0.json')))['I'])
K = [0] + [z for z in range(1, Q) if int(cos[z]) in I]
dump(os.path.join(OUT, 'q81_committed.graph'), Q, L, K)

# --- B, C: the published Feng-Momihara-Xiang sets K_S, S two adjacent quartic classes (klein / GF(3^12) model)
from klein import setup
S = setup(3, 4)
N, exp, log, V, W, TR, NORM = S['N'], S['exp'], S['log'], S['V'], S['W'], S['TR'], S['NORM']
Qb = S['Q']
p = 3
plane = np.nonzero(TR == 1)[0]
assert len(plane) == q * q
F = np.array([0] + [int(exp[N * k]) for k in range(q - 1)])
T0 = np.nonzero((TR == 0) & (np.arange(Qb) != 0))[0]
dirs, seen = [], set()
for d in T0:
    if int(d) in seen:
        continue
    seen |= {int(exp[(log[d] + N * k) % (Qb - 1)]) for k in range(q - 1)}
    dirs.append(int(d))


def add(a, b):
    return ((V[a] + V[b]) % p) @ W


def mul(a, b):
    out = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
    a = np.broadcast_to(a, out.shape)
    b = np.broadcast_to(b, out.shape)
    nz = (a != 0) & (b != 0)
    out[nz] = exp[(log[a[nz]] + log[b[nz]]) % (Qb - 1)]
    return out


idx = np.full(Qb, -1, dtype=np.int64)
idx[plane] = np.arange(len(plane))
lines = []
for d in dirs:
    tD = mul(F, np.int64(d))
    done = np.zeros(len(plane), bool)
    for i, v in enumerate(plane):
        if done[i]:
            continue
        pts = idx[add(np.full(q, v), tD)]
        assert np.all(pts >= 0)
        done[pts] = True
        lines.append(pts)
assert len(lines) == q * q + q
lines = np.array(lines)
normcls = log[NORM[plane]] // N
for name, cls in (('C0uC1', (0, 1)), ('C1uC2', (1, 2))):
    Kmask = np.isin(normcls % 4, cls)
    Kp = np.nonzero(Kmask)[0]
    vals = sorted(set(int(Kmask[l].sum()) for l in lines))
    print('K_S', name, '|K| =', len(Kp), 'intersection numbers', vals, flush=True)
    dump(os.path.join(OUT, 'q81_KS_%s.graph' % name), q * q, lines, Kp)
