"""EXP-010: supplier-origin clutters under an explicit feasibility model (R-003, R-005; C-003).

Usage: python3 exp010.py path/to/wiot_cur.parquet out

MODEL (an assumption, not something realised flows identify; NR-004): industry j can produce at its target iff every
ESSENTIAL product p (share of j's intermediate inputs >= THETA_E, summed over origins) is still available from at least
one QUALIFYING origin country (share of j's purchases of p >= EPS_O). Products are complements; qualifying origins of a
product are perfect substitutes. Under this model:
  minimal feasible origin sets (the clutter) = choose one qualifying origin per essential product (minimal transversals);
  minimal failure sets (the blocker)          = minimal sets among {origins(p)}: losing every origin of one product;
  minimum failure size k_j                    = min_p |origins(p)|.
A country c is a SINGLE POINT OF FAILURE for j if some essential product has origins(p) = {c}.
Independent origin failure with probability q gives reliability prod_p (1 - q^{|origins(p)|}) (R-003 reliability under
the stated law).
"""
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
THETA_E, EPS_O, Q = 0.05, 0.10, 0.05


def analyse_year(Z, x, reg, sec, regions, theta_e=THETA_E, eps_o=EPS_O):
    nR, nS = len(regions), len(SEC)
    Z3 = Z.reshape(nR, nS, nR * nS)                                  # origin region, product, buyer
    u = Z3.sum(0); U = u.sum(0)                                      # product use by buyer; total intermediate use
    rows = []
    for j in range(nR * nS):
        if U[j] <= 0 or x[j] <= 0: continue
        ess = np.where(u[:, j] / U[j] >= theta_e)[0]
        if len(ess) == 0: continue
        sizes, spof = [], set()
        for p in ess:
            sh = Z3[:, p, j] / u[p, j]; orig = np.where(sh >= eps_o)[0]
            sizes.append(len(orig))
            if len(orig) == 1: spof.add(regions[orig[0]])
        sizes = np.array(sizes); own = reg[j]
        rows.append(dict(buyer_country=own, buyer_sector=sec[j], x=x[j], n_essential=len(ess), min_failure_size=int(sizes.min()),
                         n_single_origin_products=int((sizes == 1).sum()), spof_domestic=own in spof,
                         spof_foreign=any(c != own for c in spof), spof_usa=('USA' in spof and own != 'USA'),
                         reliability=float(np.prod(1 - Q ** sizes))))
    return pd.DataFrame(rows)


if __name__ == '__main__':
    path, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    w = pd.read_parquet(path); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]
    reg = np.array([c.split('_', 1)[0] for c in inter]); sec = np.array([c.split('_', 1)[1] for c in inter])
    regions = list(dict.fromkeys(reg)); allrows = []
    for y, g in w.groupby('year'):
        Z = g[g.row_country != 'xTOT'][inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
        D = analyse_year(Z, x, reg, sec, regions); D['year'] = int(y); allrows.append(D)
    R = pd.concat(allrows, ignore_index=True); R.to_csv(f'{out}/industry_year.csv', index=False)
    def summ(g):
        wx = g.x / g.x.sum()
        return pd.Series(dict(mean_min_failure=float(wx @ g.min_failure_size), share_k1=float(wx @ (g.min_failure_size == 1)),
                              share_spof_domestic_only=float(wx @ (g.spof_domestic & ~g.spof_foreign)), share_spof_foreign=float(wx @ g.spof_foreign),
                              share_spof_usa=float(wx @ g.spof_usa), reliability=float(wx @ g.reliability)))
    S = R.groupby(['buyer_country', 'year']).apply(summ).reset_index(); S.to_csv(f'{out}/country_year.csv', index=False)
    say(f'Model parameters: essential product share >= {THETA_E}, qualifying origin share >= {EPS_O}, origin failure probability {Q}')
    say('Output-weighted summaries (share of output in industries with the property):')
    for c in ['CAN', 'MEX', 'USA']:
        g = S[(S.buyer_country == c) & S.year.isin([1965, 1971, 1976, 1981, 1986, 1990, 1995, 2000])]
        say(c); say(g.drop(columns='buyer_country').round(3).to_string(index=False))
    W = R.groupby('year').apply(summ).reset_index(); W.to_csv(f'{out}/world_year.csv', index=False)
    say('World:'); say(W[W.year % 5 == 0].round(3).to_string(index=False))
    # sensitivity of the Canadian 1990 -> 1995 change to the two thresholds
    sens = []
    for te in (0.02, 0.05, 0.10):
        for eo in (0.05, 0.10, 0.20):
            vals = {}
            for y in (1990, 1995):
                g = w[w.year == y]; Z = g[g.row_country != 'xTOT'][inter].to_numpy(float)
                x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
                D = analyse_year(Z, x, reg, sec, regions, te, eo); D = D[D.buyer_country == 'CAN']; vals[y] = summ(D)
            sens.append(dict(theta_e=te, eps_o=eo, share_spof_usa_1990=vals[1990].share_spof_usa, share_spof_usa_1995=vals[1995].share_spof_usa,
                             share_k1_1990=vals[1990].share_k1, share_k1_1995=vals[1995].share_k1,
                             mean_min_failure_1990=vals[1990].mean_min_failure, mean_min_failure_1995=vals[1995].mean_min_failure))
    SN = pd.DataFrame(sens); say('\nCanada 1990 vs 1995 under nine threshold choices:'); say(SN.round(3).to_string(index=False))
    SN.to_csv(f'{out}/canada_sensitivity.csv', index=False)
    open(f'{out}/exp010_log.txt', 'w').write('\n'.join(log))
