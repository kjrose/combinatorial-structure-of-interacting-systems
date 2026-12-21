"""EXP-002: global production depth and the location of stages in the Long-run WIOD world tables.

Usage:
  python3 convert.py lr_wiod_wiot_wide.xlsx wiot_cur.parquet         # one-off, ~20 s each
  python3 convert.py lr_wiod_wiot_pyp_wide.xlsx wiot_pyp.parquet
  python3 exp002.py wiot_cur.parquet wiot_pyp.parquet ../EXP-001-lrwiod-national-depth/out/country_year_measures.csv out

Definitions (memo section 6). A = Z / x over all 26 regions x 23 sectors (598 x 598), x = gross output.
For a country C and its industry j:
  global depth      T^g_j = (L^T 1)_j,  L = (I - A)^-1
  domestic-only     T^d_j = ((I - A_CC^T)^-1 1)_j      (bilateral A_CC block, no import-proportionality step here)
  stages located in country K:  S_K,j = sum_{i in K} L_ij   (sum over K equals T^g_j)
  round-trip stages R_j = S_C,j - T^d_j >= 0  (domestic stages reached only via a foreign supplier)
Aggregates are output-weighted means over the country's 23 industries.
"""
import sys, os, numpy as np, pandas as pd

SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
FOCUS = ['CAN', 'USA', 'MEX', 'AUS', 'JPN', 'KOR', 'GBR', 'DEU', 'FRA']


def load(path):
    d = pd.read_parquet(path)
    inter = [c for c in d.columns if '_' in c and c.split('_', 1)[1] in SEC]
    fin = [c for c in d.columns if c.split('_', 1)[-1] in ('xCONS_h', 'xCONS_g', 'xGFCF', 'xINV') and not c.startswith('xTOT')]
    regions = list(dict.fromkeys(c.split('_', 1)[0] for c in inter))
    out = {}
    for y, g in d.groupby('year'):
        body = g[g.row_country != 'xTOT']
        assert list(body.row_country + '_' + body.row_isic3) == inter
        tot = g[g.row_country == 'xTOT'].set_index('row_isic3')
        x = tot.loc['xGO', inter].to_numpy(float)
        out[int(y)] = dict(Z=body[inter].to_numpy(float), F=body[fin].to_numpy(float), x=x)
    return out, regions


def analyse(t, regions):
    Z, x, F = t['Z'], t['x'], t['F']
    A = Z / x[None, :]
    n = len(x); L = np.linalg.inv(np.eye(n) - A); T = L.T @ np.ones(n)
    reg = np.repeat(regions, 23)
    res = dict(world_GO_over_final=x.sum() / F.sum(), world_T_xmean=(x * T).sum() / x.sum())
    per = {}
    for c in regions:
        idx = np.where(reg == c)[0]; w = x[idx] / x[idx].sum()
        Acc = A[np.ix_(idx, idx)]; Td = np.linalg.inv(np.eye(23) - Acc.T) @ np.ones(23)
        S = {k: L[np.ix_(np.where(reg == k)[0], idx)].sum(0) for k in regions}
        dom = S[c]; usa = S['USA'] if c != 'USA' else np.zeros(23)
        per[c] = dict(Tg=float(w @ T[idx]), Td=float(w @ Td), dom_stages=float(w @ dom), roundtrip=float(w @ (dom - Td)),
                      foreign_stages=float(w @ (T[idx] - dom)), usa_stages=float(w @ usa),
                      foreign_share_of_upstream=float(w @ (T[idx] - dom)) / float(w @ (T[idx] - 1)),
                      usa_share_of_foreign=float(w @ usa) / max(float(w @ (T[idx] - dom)), 1e-12),
                      Tg_sector=T[idx], Td_sector=Td, x=x[idx])
    return res, per, T, A, reg


if __name__ == '__main__':
    cur_path, pyp_path, bm_path, out = sys.argv[1:5]
    os.makedirs(out, exist_ok=True)
    pd.set_option('display.width', 250)
    log = []
    def say(s=''): print(s); log.append(str(s))
    cur, regions = load(cur_path); pyp, _ = load(pyp_path)
    bm = pd.read_csv(bm_path)[['country', 'year', 'benchmark', 'main_source', 'Td_xmean']]
    rows, world, keep = [], [], {}
    for y in sorted(cur):
        w, per, T, A, reg = analyse(cur[y], regions)
        world.append(dict(year=y, **w)); keep[y] = (per, T, A, reg)
        for c in FOCUS:
            rows.append(dict(country=c, year=y, **{k: v for k, v in per[c].items() if not isinstance(v, np.ndarray)}))
    R = pd.DataFrame(rows).merge(bm, on=['country', 'year'], how='left').rename(columns={'Td_xmean': 'Td_niot_proportional'})
    R.to_csv(f'{out}/country_year_global.csv', index=False)
    W = pd.DataFrame(world); W.to_csv(f'{out}/world.csv', index=False)

    say('X1. Canada, Mexico and the US at benchmark years (output-weighted means over 23 industries; current prices)')
    cols = ['year', 'main_source', 'Tg', 'Td', 'Td_niot_proportional', 'dom_stages', 'roundtrip', 'foreign_stages', 'usa_stages',
            'foreign_share_of_upstream', 'usa_share_of_foreign']
    for c in ['CAN', 'MEX', 'USA']:
        g = R[(R.country == c) & R.benchmark]
        if c == 'USA': g = g[g.year.isin([1971, 1976, 1981, 1986, 1990, 1995, 2000])]
        say(c); say(g[cols].round(3).to_string(index=False))

    say('\nX2. Per-year change from 1990 (or last earlier benchmark) to 1995, and 1995 -> 2000')
    rr = []
    for c in FOCUS:
        g = R[(R.country == c) & R.benchmark].set_index('year')
        pre = [y for y in g.index if y < 1995]
        if not pre or 1995 not in g.index: continue
        y0 = 1990 if 1990 in g.index else max(pre); k = 1995 - y0
        rr.append(dict(country=c, from_year=y0, dTg=(g.loc[1995, 'Tg'] - g.loc[y0, 'Tg']) / k, dTd=(g.loc[1995, 'Td'] - g.loc[y0, 'Td']) / k,
                       d_foreign_share=(g.loc[1995, 'foreign_share_of_upstream'] - g.loc[y0, 'foreign_share_of_upstream']) / k,
                       post_dTg=(g.loc[2000, 'Tg'] - g.loc[1995, 'Tg']) / 5, post_dTd=(g.loc[2000, 'Td'] - g.loc[1995, 'Td']) / 5))
    X2 = pd.DataFrame(rr); say(X2.round(4).to_string(index=False)); X2.to_csv(f'{out}/X2_switch_comparison.csv', index=False)

    say('\nX3. Corollary 6.4 condition, Canada 1990: are US suppliers globally deeper than the Canadian suppliers of the same product?')
    per, T, A, reg = keep[1990]
    can = np.where(reg == 'CAN')[0]; usa = np.where(reg == 'USA')[0]
    diff = T[usa] - T[can]
    say(f'  products where US supplier is deeper: {(diff > 0).sum()} of 23; median T_US - T_CAN = {np.median(diff):+.3f}')
    # actual relocation 1990 -> 1995 inside Canadian buyer columns, depth-weighted with 1990 global depths (Theorem 6.3)
    A90, A95 = keep[1990][2], keep[1995][2]
    dA = A95[:, can] - A90[:, can]
    w_all = T @ dA                                     # sum_i T_i dA_il for each Canadian column l
    mask_can = (reg == 'CAN'); mask_usa = (reg == 'USA')
    w_can = T[mask_can] @ dA[mask_can]; w_usa = T[mask_usa] @ dA[mask_usa]; w_oth = T[~mask_can & ~mask_usa] @ dA[~mask_can & ~mask_usa]
    say(f'  Canadian columns with nonnegative depth-weighted change T^T dA (all origins): {(w_all >= 0).sum()} of 23')
    xw = keep[1990][0]['CAN']['x'] / keep[1990][0]['CAN']['x'].sum()
    say(f'  output-weighted contributions to sum_i T_i dA_il: Canadian suppliers {xw @ w_can:+.4f}, US {xw @ w_usa:+.4f}, other {xw @ w_oth:+.4f}')
    say('  (changes in coefficients mix technology and sourcing; between benchmarks only)')

    say('\nX3b. Round-trip stages by Canadian industry (S_CAN,j - T^d_j), 1990 and 1995; identity checks')
    for y in (1990, 1995):
        per, T, A, reg = keep[y]; can = np.where(reg == 'CAN')[0]
        L = np.linalg.inv(np.eye(len(T)) - A); dom = L[np.ix_(can, can)].sum(0); rt = dom - per['CAN']['Td_sector']
        Ssum = sum(L[np.ix_(np.where(reg == k)[0], can)].sum(0) for k in dict.fromkeys(reg))
        say(f'  {y}: max round-trip {rt.max():.4f} ({SEC[int(rt.argmax())]}), autos D34t35 {rt[SEC.index("D34t35")]:.4f}, '
            f'min round-trip {rt.min():.2e}; max |sum_K S_K - T^g| = {np.abs(Ssum - T[can]).max():.1e}')
        say(f'        autos: T^g {T[can][12]:.3f}, T^d {per["CAN"]["Td_sector"][12]:.3f}, US stages {L[np.ix_(np.where(reg=="USA")[0], can)].sum(0)[12]:.3f}')

    say('\nX4. World gross output over final demand (memo H4)')
    say(W[W.year.isin([1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000])].round(3).to_string(index=False))

    say('\nX5. Price robustness: change split into chained volume (previous-year prices) and price effects')
    def xmeans(t, c, regions):
        _, per, *_ = analyse(t, regions); return per[c]['Tg'], per[c]['Td']
    pr = []
    cache = {}
    def get(kind, y, c):
        key = (kind, y)
        if key not in cache: cache[key] = analyse((cur if kind == 'cur' else pyp)[y], regions)[1]
        return cache[key][c]['Tg'], cache[key][c]['Td']
    for c, (y0, y1) in [('CAN', (1986, 1990)), ('CAN', (1990, 1995)), ('CAN', (1995, 2000)), ('USA', (1990, 1995)), ('MEX', (1980, 1995))]:
        tot_g = get('cur', y1, c)[0] - get('cur', y0, c)[0]; tot_d = get('cur', y1, c)[1] - get('cur', y0, c)[1]
        vol_g = sum(get('pyp', y, c)[0] - get('cur', y - 1, c)[0] for y in range(y0 + 1, y1 + 1))
        vol_d = sum(get('pyp', y, c)[1] - get('cur', y - 1, c)[1] for y in range(y0 + 1, y1 + 1))
        pr.append(dict(country=c, period=f'{y0}-{y1}', dTg_current=tot_g, dTg_volume=vol_g, dTg_price=tot_g - vol_g,
                       dTd_current=tot_d, dTd_volume=vol_d, dTd_price=tot_d - vol_d))
    P = pd.DataFrame(pr); say(P.round(4).to_string(index=False)); P.to_csv(f'{out}/X5_price_robustness.csv', index=False)
    open(f'{out}/exp002_log.txt', 'w').write('\n'.join(log))
