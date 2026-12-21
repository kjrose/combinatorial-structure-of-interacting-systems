"""EXP-006 mathematical checks: exact identities, the NR-001-based reciprocity construction, and aggregation counterexamples.
python3 math_checks.py   (no data needed)"""
import numpy as np
from exp006 import components
rng = np.random.default_rng(20261221); ok = True

def balanced(n, density=0.7):
    """Random balanced (n+1)x(n+1) flow table with boundary last: row sums equal column sums."""
    Z = rng.random((n, n)) * (rng.random((n, n)) < density)
    x = Z.sum(1).max() * (1.2 + rng.random(n))                    # outputs exceed both row and column use
    x = np.maximum(x, Z.sum(0) * 1.1); x = np.maximum(x, Z.sum(1) * 1.1)
    F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = x - Z.sum(1); F[n, :n] = x - Z.sum(0); return F

# 1. BOUND depends only on boundary margins: pi_i Q_iB Q_Bi = P_iB P_Bi / pi_B
for _ in range(500):
    F = balanced(rng.integers(3, 9)); P = F / F.sum(); n = len(F) - 1; piB = P[n].sum()
    ok &= np.isclose(components(F)['BOUND'], (P[:n, n] * P[n, :n]).sum() / piB)
print('BOUND = sum_i P_iB P_Bi / pi_B on 500 random balanced tables:', ok)

# 2. NR-001 construction: identical AMI, margins and self-supply; reciprocal returns differ by exactly q^2
def recip_dense(U, q):
    n = len(U); M = q * U + (1 - q) / n; pi = np.full(n, 1 / n); R = M * M.T; np.fill_diagonal(R, 0); return float((pi[:, None] * R).sum())
for n in (4, 6, 12):
    pairs = np.zeros((n, n)); ring = np.zeros((n, n))
    for i in range(0, n, 2): pairs[i, i + 1] = pairs[i + 1, i] = 1
    for i in range(n): ring[i, (i + 1) % n] = 1
    for q in (0.2, 0.5, 0.9):
        d = recip_dense(pairs, q) - recip_dense(ring, q); ok &= np.isclose(d, q * q)
print('reciprocal-return difference = q^2 (pairs vs ring, n = 4, 6, 12; q = 0.2, 0.5, 0.9):', ok)

# 3. Aggregation can create returns from none: directed 4-cycle with boundary
F = np.zeros((5, 5)); 
for i in range(4): F[i, (i + 1) % 4] = 1.0
F[:4, 4] = 1.0; F[4, :4] = 1.0
fine = components(F); S = np.zeros((3, 5)); S[0, [0, 1]] = 1; S[1, [2, 3]] = 1; S[2, 4] = 1
coarse = components(S @ F @ S.T)
print(f'4-cycle: fine SELF+RECIP = {fine["SELF"]+fine["RECIP"]:.3f}, coarse SELF+RECIP = {coarse["SELF"]+coarse["RECIP"]:.3f} (aggregation creates internal returns)')

# 4. Does aggregation ever LOWER R2? Random search over merges of two industries
found = None; trials = 0
for _ in range(200000):
    n = rng.integers(3, 7); F = balanced(n, density=rng.uniform(0.3, 1)); a, b = sorted(rng.choice(n, 2, replace=False))
    keep = [i for i in range(n + 1) if i != b]; S = np.zeros((n, n + 1))
    for r, i in enumerate(keep): S[r, i] = 1
    S[keep.index(a), b] = 1; trials += 1
    r_f, r_c = components(F)['R2'], components(S @ F @ S.T)['R2']
    if r_c < r_f - 1e-12: found = (F, a, b, r_f, r_c); break
if found:
    F, a, b, r_f, r_c = found
    print(f'Aggregation CAN lower R2: found after {trials} trials (merge {a},{b}): fine {r_f:.4f} -> coarse {r_c:.4f}')
    np.savetxt('out/aggregation_lowers_R2_counterexample.csv', F, delimiter=',', fmt='%.6f')
else:
    print(f'No case of a two-industry merge lowering R2 in {trials} random balanced tables (conjecture, not proof)')
assert ok
