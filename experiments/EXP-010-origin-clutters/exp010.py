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
FAILURE LAW: each origin COUNTRY fails independently with probability q (one event per country, shared by every product
it supplies). j survives iff no minimal failure set has all its countries failed. With C the inclusion-minimal family,
    R = sum_{J subset of C} (-1)^{|J|} q^{|union of J|},
computed exactly here by memoized deletion/contraction on countries (exact_reliability). The earlier version multiplied
(1 - q^{|origins(p)|}) over products, which treats product availabilities as independent; that is wrong whenever origin
sets overlap (two products both sourced only from the US survive with 1 - q, not (1 - q)^2). It is kept only as
`reliability_product_formula` for comparison.
EMPTY QUALIFYING SETS: an essential product whose purchases are so diffuse that no origin reaches EPS_O has no qualifying
origin. Under the model as stated it could never be supplied, so j would be infeasible even with no failures. That is an
artefact of the threshold, not a finding, so such buyers are flagged (n_products_no_qualifying_origin > 0) and excluded
from the failure-size and reliability summaries; their count and output share are reported.
"""
from functools import lru_cache
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
THETA_E, EPS_O, Q = 0.05, 0.10, 0.05


def minimal_family(sets):
    """Inclusion-minimal members of a family of origin sets (bitmasks); duplicates and supersets removed."""
    uniq = sorted(set(sets), key=lambda m: bin(m).count('1'))
    keep = []
    for m in uniq:
        if not any((k & m) == k for k in keep): keep.append(m)
    return tuple(sorted(keep))


def exact_reliability(sets, q=Q):
    """P(no set in the family has every member failed), members failing independently with probability q.
    `sets` are bitmasks of countries. Memoized deletion/contraction on the most frequent country."""
    q = float(q)

    @lru_cache(maxsize=None)
    def R(fam):
        if not fam: return 1.0
        if 0 in fam: return 0.0
        counts = {}
        for m in fam:
            b = m
            while b:
                low = b & -b; counts[low] = counts.get(low, 0) + 1; b ^= low
        c = max(counts, key=counts.get)
        survive = minimal_family([m for m in fam if not m & c])     # c survives: sets containing c can no longer fail
        fail = minimal_family([m & ~c for m in fam])                 # c fails: remove c from every set
        return (1 - q) * R(survive) + q * R(fail)
    return R(minimal_family(sets))


def inclusion_exclusion_reliability(sets, q=Q):
    """The closed form sum over subfamilies J of the minimal family (exponential; for tests)."""
    C = minimal_family(sets); tot = 0.0
    for J in range(1 << len(C)):
        u = 0; k = 0
        for i, m in enumerate(C):
            if J >> i & 1: u |= m; k += 1
        tot += (-1) ** k * q ** bin(u).count('1')
    return tot


def enumeration_reliability(sets, q=Q):
    """Exhaustive enumeration over failure patterns of the countries involved (for tests)."""
    U = 0
    for m in sets: U |= m
    bits = [1 << i for i in range(U.bit_length()) if U >> i & 1]; tot = 0.0
    for pat in range(1 << len(bits)):
        failed = 0
        for i, b in enumerate(bits):
            if pat >> i & 1: failed |= b
        if not any((m & failed) == m for m in sets):
            k = bin(pat).count('1'); tot += q ** k * (1 - q) ** (len(bits) - k)
    return tot


def analyse_year(Z, x, reg, sec, regions, theta_e=THETA_E, eps_o=EPS_O, q=Q):
    nR, nS = len(regions), len(SEC)
    Z3 = Z.reshape(nR, nS, nR * nS)                                  # origin region, product, buyer
    u = Z3.sum(0); U = u.sum(0)                                      # product use by buyer; total intermediate use
    rows = []
    for j in range(nR * nS):
        if U[j] <= 0 or x[j] <= 0: continue
        ess = np.where(u[:, j] / U[j] >= theta_e)[0]
        if len(ess) == 0: continue
        sizes, spof, masks = [], set(), []
        for p in ess:
            sh = Z3[:, p, j] / u[p, j]; orig = np.where(sh >= eps_o)[0]
            sizes.append(len(orig)); masks.append(int(sum(1 << int(o) for o in orig)))
            if len(orig) == 1: spof.add(regions[orig[0]])
        sizes = np.array(sizes); own = reg[j]; n_empty = int((sizes == 0).sum()); valid = n_empty == 0
        fam = minimal_family(masks) if valid else ()
        rows.append(dict(buyer_country=own, buyer_sector=sec[j], x=x[j], n_essential=len(ess),
                         n_products_no_qualifying_origin=n_empty,
                         min_failure_size=int(sizes.min()) if valid else np.nan,
                         n_minimal_failure_sets=len(fam) if valid else np.nan,
                         n_single_origin_products=int((sizes == 1).sum()), spof_domestic=own in spof,
                         spof_foreign=any(c != own for c in spof), spof_usa=('USA' in spof and own != 'USA'),
                         reliability=exact_reliability(fam, q) if valid else np.nan,
                         reliability_product_formula=float(np.prod(1 - q ** sizes)) if valid else np.nan))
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
        wx = g.x / g.x.sum(); ok = g.n_products_no_qualifying_origin == 0; gv = g[ok]; wv = gv.x / gv.x.sum()
        return pd.Series(dict(share_output_no_qualifying_origin=float(wx @ (~ok)), mean_min_failure=float(wv @ gv.min_failure_size),
                              share_k1=float(wv @ (gv.min_failure_size == 1)),
                              share_spof_domestic_only=float(wx @ (g.spof_domestic & ~g.spof_foreign)), share_spof_foreign=float(wx @ g.spof_foreign),
                              share_spof_usa=float(wx @ g.spof_usa), reliability=float(wv @ gv.reliability),
                              reliability_product_formula=float(wv @ gv.reliability_product_formula)))
    S = R.groupby(['buyer_country', 'year']).apply(summ).reset_index(); S.to_csv(f'{out}/country_year.csv', index=False)
    say(f'Model parameters: essential product share >= {THETA_E}, qualifying origin share >= {EPS_O}, origin failure probability {Q}')
    say('Reliability is exact under independent COUNTRY failures (memoized deletion/contraction on the minimal failure sets);')
    say('reliability_product_formula is the earlier, incorrect product over essential products, kept for comparison only.')
    say(f'Buyer-years with an essential product that has no qualifying origin (excluded from failure-size and reliability summaries): '
        f'{int((R.n_products_no_qualifying_origin > 0).sum())} of {len(R)}')
    d = (R.reliability - R.reliability_product_formula).dropna()
    say(f'Exact minus product formula over {len(d)} buyer-years: mean {d.mean():.5f}, max {d.max():.5f}, share with a difference > 1e-12: {(d.abs() > 1e-12).mean():.3f}')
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
                             mean_min_failure_1990=vals[1990].mean_min_failure, mean_min_failure_1995=vals[1995].mean_min_failure,
                             reliability_1990=vals[1990].reliability, reliability_1995=vals[1995].reliability,
                             share_no_qualifying_1990=vals[1990].share_output_no_qualifying_origin, share_no_qualifying_1995=vals[1995].share_output_no_qualifying_origin))
    SN = pd.DataFrame(sens); say('\nCanada 1990 vs 1995 under nine threshold choices:'); say(SN.round(3).to_string(index=False))
    SN.to_csv(f'{out}/canada_sensitivity.csv', index=False)
    open(f'{out}/exp010_log.txt', 'w').write('\n'.join(log))
