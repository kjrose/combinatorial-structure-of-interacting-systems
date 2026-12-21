"""EXP-017: build the eligibility list and the audited inputs (protocol sections 4-5).
python3 build_inputs.py lr_wiod_niot_final.csv path/to/A/experiments path/to/B/experiments path/to/S/experiments out"""
import sys, os, numpy as np, pandas as pd
niot, A, B, S, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True)
sys.path[:0] = [os.path.join(A, 'EXP-001-lrwiod-national-depth'), os.path.join(A, 'EXP-003-information-indices-real-tables')]
from depth import tables
from exp003 import augmented
d = pd.read_csv(niot); rows = []
for c, y, t in tables(d):
    F, _, _ = augmented(t); neg = F[F < 0]
    rows.append(dict(country=c, year=y, eligible=bool(np.isfinite(F).all() and neg.size == 0 and F.sum() > 0), n_negative_cells=int(neg.size),
                     min_entry_over_total=float(F.min() / F.sum()), passes_tolerance_1e6=bool(neg.size == 0 or abs(neg.min()) < 1e-6 * F[F > 0].sum())))
E = pd.DataFrame(rows); E.to_csv(f'{out}/eligibility.csv', index=False)
H = pd.read_csv(os.path.join(A, 'EXP-003-information-indices-real-tables', 'out', 'history_national.csv'))
E = E.merge(H[['country', 'year', 'benchmark']], on=['country', 'year'])
print(f'eligible {E.eligible.sum()} of {len(E)}; benchmark eligible {(E.eligible & E.benchmark).sum()} of {E.benchmark.sum()}; '
      f'ineligible that would pass a 1e-6 tolerance: {(~E.eligible & E.passes_tolerance_1e6).sum()}')
bad = set(zip(E.country[~E.eligible], E.year[~E.eligible]))
# B: national file without ineligible country-years (for EXP-003, EXP-006, EXP-007 per-table computations)
keep = [(c, y) not in bad for c, y in zip(d.countrycode, d.year)]
os.makedirs(os.path.join(out, 'work'), exist_ok=True); d[keep].to_csv(os.path.join(out, 'work', 'lr_wiod_niot_eligible.csv'), index=False)   # 30 MB, not committed
# B: masked full history for EXP-004 (rows and benchmark flags kept, so changes cannot bridge)
Hm = H.copy(); cols = [c for c in H.columns if c not in ('country', 'year', 'benchmark', 'main_source')]
m = [(c, y) in bad for c, y in zip(Hm.country, Hm.year)]; Hm.loc[m, cols] = np.nan
Hm.to_csv(f'{out}/history_national_masked.csv', index=False)
print('masked rows:', sum(m))
