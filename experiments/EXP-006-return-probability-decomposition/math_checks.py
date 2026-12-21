"""EXP-006 mathematical checks: exact identities, the NR-001-based reciprocity construction, and aggregation counterexamples.
python3 math_checks.py   (no data needed)"""
import numpy as np
from exp006 import components, block_return, aggregate_F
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
    gm = [i if i < b else i - 1 for i in range(n)]; gm[b] = gm[a] if a < b else a
    gm = list(np.unique(gm, return_inverse=True)[1]); r_b = block_return(F, gm)
    print(f'Aggregation CAN lower the FITTED-QUOTIENT return: found after {trials} trials (merge {a},{b}): fine {r_f:.4f} -> quotient {r_c:.4f}; '
          f'return to the same block in the original walk {r_b:.4f} (>= fine, as it must be)')
    assert np.isclose(components(aggregate_F(F, gm))['R2'], r_c) and r_b >= r_f - 1e-15
    np.savetxt('out/aggregation_lowers_R2_counterexample.csv', F, delimiter=',', fmt='%.6f')
else:
    print(f'No case of a two-industry merge lowering R2 in {trials} random balanced tables (conjecture, not proof)')
# 5. Block return in the original walk is >= the fine return for every partition; the quotient return is not
bad = 0; lower = 0
for _ in range(2000):
    n = int(rng.integers(3, 8)); F = balanced(n, density=rng.uniform(0.3, 1)); gm = list(np.unique(rng.integers(0, max(2, n - 1), n), return_inverse=True)[1])
    rb, rf, rq = block_return(F, gm), components(F)['R2'], components(aggregate_F(F, gm))['R2']
    bad += rb < rf - 1e-14; lower += rq < rf - 1e-14
ok &= bad == 0
print(f'block return >= fine R2 in all 2000 random partitions: {bad == 0}; fitted quotient below fine R2 in {lower} of 2000')

# 6. Lumpable partition: quotient return equals the original-walk block return
def lumpable_example(n_blocks=3, size=2):
    # build a balanced flow table whose walk is strongly lumpable for the blocks (every row of a block has the same block sums)
    k = n_blocks; n = k * size; Qb = rng.random((k + 1, k + 1)); Qb /= Qb.sum(1, keepdims=True)
    gm = np.repeat(np.arange(k), size); g_all = np.append(gm, k); Q = np.zeros((n + 1, n + 1))
    for i in range(n + 1):
        for B in range(k + 1):
            idx = np.where(g_all == B)[0]; w = rng.random(len(idx)); Q[i, idx] = Qb[g_all[i], B] * w / w.sum()
    evals, evecs = np.linalg.eig(Q.T); pi = np.real(evecs[:, np.argmin(abs(evals - 1))]); pi /= pi.sum()
    return pi[:, None] * Q, list(gm)
eq = True
for _ in range(200):
    F, gm = lumpable_example(); eq &= np.isclose(components(aggregate_F(F, gm))['R2'], block_return(F, gm))
ok &= eq
print('lumpable partitions (200 random): fitted-quotient return = original-walk block return:', eq)
assert ok
