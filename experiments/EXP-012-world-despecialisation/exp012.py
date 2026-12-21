"""EXP-012: why did world flows become less specialised from 1965 to 2000 (EXP-003, section W)?

Usage: python3 exp012.py path/to/wiot_cur.parquet path/to/wiot_pyp.parquet out

World balanced augmented table P_t = diag(pi_t) Q_t (598 region-sectors plus boundary). AMI and relative ascendency are
functions of (pi, Q). Counterfactuals: I(pi_s, Q_t) and I(pi_t, Q_s). The change from s to t is split into a margin
(composition) part and a conditional-structure (routing) part, averaged over the two orderings (Shapley). The same is done
for the 23-sector world aggregate (countries summed) to separate composition across sectors from composition across
countries, and with the previous-year-price tables to separate volume from price.
"""
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
SERVICES = ['G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']


def ami_alpha(P):
    P = P / P.sum(); r = P.sum(1); c = P.sum(0); m = P > 0
    I = float((P[m] * np.log(P[m] / np.outer(r, c)[m])).sum()); Hj = float(-(P[m] * np.log(P[m])).sum()); return I, I / Hj


def build(path):
    d = pd.read_parquet(path); inter = [c for c in d.columns if '_' in c and c.split('_', 1)[1] in SEC]
    sec = np.array([c.split('_', 1)[1] for c in inter]); out = {}
    for y, g in d.groupby('year'):
        Z = g[g.row_country != 'xTOT'][inter].to_numpy(float)
        x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float); n = len(x)
        F = np.zeros((n + 1, n + 1)); F[:n, :n] = Z; F[:n, n] = np.clip(x - Z.sum(1), 0, None); F[n, :n] = np.clip(x - Z.sum(0), 0, None)
        out[int(y)] = F
    S = np.zeros((24, len(sec) + 1)); S[[SEC.index(s) for s in sec], range(len(sec))] = 1; S[23, -1] = 1
    return out, S, sec


def split(F0, F1):
    P0, P1 = F0 / F0.sum(), F1 / F1.sum(); pi0, pi1 = P0.sum(1), P1.sum(1)
    Q0 = P0 / np.maximum(pi0[:, None], 1e-300); Q1 = P1 / np.maximum(pi1[:, None], 1e-300)
    f = lambda pi, Q: ami_alpha(pi[:, None] * Q)
    a00, a11, a10, a01 = f(pi0, Q0), f(pi1, Q1), f(pi1, Q0), f(pi0, Q1)
    out = {}
    for k, lab in ((0, 'AMI'), (1, 'alpha')):
        tot = a11[k] - a00[k]; marg = 0.5 * ((a10[k] - a00[k]) + (a11[k] - a01[k])); out[lab] = (tot, marg, tot - marg)
    return out


if __name__ == '__main__':
    cur_p, pyp_p, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); pd.set_option('display.width', 250); log = []
    def say(s=''): print(s); log.append(str(s))
    cur, S, sec = build(cur_p); pyp, _, _ = build(pyp_p)
    rows = []
    for y, F in cur.items():
        I, a = ami_alpha(F); Fs = S @ F @ S.T; Is, as_ = ami_alpha(Fs)
        x = F[:-1].sum(1); serv = float(x[np.isin(sec, SERVICES)].sum() / x.sum())
        rows.append(dict(year=y, AMI=I, alpha=a, AMI_23sector=Is, alpha_23sector=as_, services_output_share=serv))
    Y = pd.DataFrame(rows); Y.to_csv(f'{out}/world_series.csv', index=False)
    say('Z1. World series'); say(Y[Y.year % 5 == 0].round(4).to_string(index=False))
    sp = lambda a, b: float(pd.Series(a).rank().corr(pd.Series(b).rank()))
    say(f'  Spearman over 36 years: alpha vs services share {sp(Y.alpha, Y.services_output_share):+.2f}; '
        f'598-node alpha vs 23-sector alpha {sp(Y.alpha, Y.alpha_23sector):+.2f}')
    say('\nZ2. Shapley split of the change into margins (composition) and conditional routing')
    rows = []
    for lab, T, sel in (('598 region-sectors', cur, lambda F: F), ('23 world sectors', cur, lambda F: S @ F @ S.T)):
        for s, t in ((1965, 2000), (1965, 1980), (1980, 1990), (1990, 2000)):
            r = split(sel(T[s]), sel(T[t]))
            for k, (tot, marg, rout) in r.items():
                rows.append(dict(table=lab, period=f'{s}-{t}', measure=k, total=tot, margins=marg, routing=rout))
    Z2 = pd.DataFrame(rows); say(Z2.round(4).to_string(index=False)); Z2.to_csv(f'{out}/Z2_shapley.csv', index=False)
    say('\nZ3. Volume versus price for the 598-node alpha: chained sum of annual volume and price parts, 1966-2000')
    vol = sum(ami_alpha(pyp[y])[1] - ami_alpha(cur[y - 1])[1] for y in range(1966, 2001) if y in pyp)
    tot = ami_alpha(cur[2000])[1] - ami_alpha(cur[1965])[1]
    say(f'  total change {tot:+.4f}: volume {vol:+.4f}, price {tot - vol:+.4f}')
    open(f'{out}/exp012_log.txt', 'w').write('\n'.join(log))
