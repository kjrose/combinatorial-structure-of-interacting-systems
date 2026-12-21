"""EXP-017 post-review verification.
By default all archived data checks are required. --synthetic-only runs only the
data-free algebra checks, explicitly omitting the archive checks.
"""
import argparse
from pathlib import Path
import sys
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
KEY = ['country', 'year']
E3 = 'EXP-003-information-indices-real-tables'
E4 = 'EXP-004-ami-and-growth'
E6 = 'EXP-006-return-probability-decomposition'
E7 = 'EXP-007-irreversibility-and-hierarchy'


def synthetic(baseline):
    sys.path[:0] = [str(baseline/E3), str(baseline/'EXP-001-lrwiod-national-depth')]
    from exp003 import augmented
    from build_inputs import boundary_accounting

    def check(Z, d, X, M, margin, x=None):
        Z, d, X, M, margin = map(lambda v: np.asarray(v, dtype=float), (Z,d,X,M,margin))
        x = Z.sum(1)+d+X-M+margin if x is None else np.asarray(x,dtype=float)
        t = dict(Z=Z, x=x, dfin=d, X=X, M=M, MRG=-margin)
        b = boundary_accounting(t, augmented)
        np.testing.assert_allclose(b.corrected_error, 0, atol=1e-10)
        return b

    # Original displayed identity fails when M/absorption is clipped.
    b = check([[1]], [0], [2], [2], [0])
    np.testing.assert_allclose(b.boundary, [1])
    np.testing.assert_allclose(b.clipping_residual, [-1])
    np.testing.assert_allclose(b.simple_error, [-1])
    # Nonpositive absorption forces m=0, with a nonzero import residual.
    b = check([[1]], [-2], [3], [1], [0])
    np.testing.assert_allclose(b.import_share, [0])
    np.testing.assert_allclose(b.clipping_residual, [-1])
    # Removed sector changes retained-row accounting.
    b = check([[1, 2], [0, 0]], [0,0], [0,0], [0,0], [0,0], x=[3,0])
    np.testing.assert_allclose(b.accounting_residual, [2])
    # Unclipped case recovers the simpler formula.
    b = check([[2]], [1], [1], [1], [0])
    np.testing.assert_allclose(b.simple_error, [0], atol=1e-10)
    rng = np.random.default_rng(17)
    tested = 0
    for _ in range(500):
        n = 5
        Z = rng.random((n,n)); d = rng.normal(0.5,1,n)
        X = rng.random(n)*3; M = rng.random(n)*3; margin = rng.normal(0,0.5,n)
        x = Z.sum(1)+d+X-M+margin
        if (x <= 1e-3).any():
            continue
        check(Z,d,X,M,margin); tested += 1
    assert tested >= 100
    print(f'ok boundary identity: 4 explicit edge cases and {tested} random tables')


def require(path):
    if not path.is_file():
        raise FileNotFoundError(f'Required audit archive missing: {path}')
    return pd.read_csv(path)


def indexed(df, keys=KEY):
    return df.set_index(keys, verify_integrity=True).sort_index()


def compare(a,b,cols):
    for c in cols:
        if pd.api.types.is_numeric_dtype(a[c]) and pd.api.types.is_numeric_dtype(b[c]):
            np.testing.assert_allclose(a[c], b[c], rtol=1e-9, atol=1e-10, equal_nan=True, err_msg=c)
        else:
            assert a[c].fillna('<NA>').equals(b[c].fillna('<NA>')), c


def audit_checks(out, baseline, write_diagnostics):
    runs = out/'runs'
    A3 = indexed(require(baseline/E3/'out/history_national.csv'))
    E = indexed(require(out/'eligibility.csv'))
    assert len(E)==900 and E.eligible.sum()==678 and E.index.equals(A3.index)
    assert ((E.n_negative_cells>0)==~E.eligible).all()
    assert (E.loc[E.eligible, 'n_negative_cells']==0).all()
    assert not E.loc[~E.eligible, 'passes_tolerance_1e6'].any()
    assert A3.benchmark.sum()==283 and (A3.benchmark & E.eligible).sum()==213
    if 'benchmark' in E:
        assert E.benchmark.equals(A3.benchmark)
    if 'positive_row_sums' in E:
        assert E.loc[E.eligible,'positive_row_sums'].all()
    B3 = indexed(require(runs/'B'/E3/'history_national_eligible_only.csv'))
    assert B3.index.equals(A3[E.eligible].index)
    compare(A3.loc[B3.index], B3, set(A3.columns)&set(B3.columns))
    for e, filename in ((E6,'components_all_tables.csv'),(E7,'measures_all_tables.csv')):
        A, B = (indexed(require(p)) for p in (baseline/e/'out'/filename, runs/'B'/e/filename))
        assert B.index.equals(A[E.eligible.reindex(A.index)].index)
        compare(A.loc[B.index], B, set(A.columns)&set(B.columns))
    print('ok eligibility, benchmarks and retained per-table values')

    A4 = indexed(require(baseline/E4/'out/analysis_sample.csv'))
    B4 = indexed(require(runs/'B'/E4/'analysis_sample.csv'))
    exp = A4[E.eligible.reindex(A4.index)].reset_index()
    keep = exp.groupby('country').size()
    exp = indexed(exp[exp.country.isin(keep[keep>=3].index)])
    assert len(exp)==193 and exp.index.equals(B4.index)
    Ebench = E[A3.benchmark].copy()
    Ebench['previous_eligible'] = Ebench.groupby(level='country').eligible.shift().fillna(False)
    expect_d = A4.loc[B4.index,'dAMI_per_year'].notna() & Ebench.loc[B4.index,'previous_eligible']
    assert expect_d.equals(B4.dAMI_per_year.notna())
    np.testing.assert_allclose(A4.loc[B4.index,'dAMI_per_year'][expect_d], B4.dAMI_per_year[expect_d])
    print('ok exact retained sample and non-bridged change keys')

    for e,n in ((E3,'N6_change_1990_1995.csv'),(E7,'V4_change_1990_1995.csv')):
        A, B = (indexed(require(p),['country']) for p in (baseline/e/'out'/n, runs/'B'/e/n))
        assert len(A)==16 and len(B)==11 and B.index.isin(A.index).all()
        compare(A.loc[B.index],B,set(A.columns)&set(B.columns))
    print('ok retained fixed-period comparisons')

    D = require(out/'claims_audit.csv')
    counts = {'survives':23, 'qualified':17, 'withdrawn':3, 'survives (null)':2, 'survives the validity check':2}
    assert len(D)==47 and D.claim.is_unique and D.S_repair.notna().all()
    assert D.classification.value_counts().to_dict()==counts
    assert set(D.S_B_disagreement)=={'yes','no'}
    flagged = D.loc[D.S_B_disagreement.eq('yes'),'claim'].tolist()
    assert len(flagged)==3 and all(any(c.startswith(k) for c in flagged) for k in
        ('Four exploratory regressions survive BH','T3: R2 conditional on an industrial start','T3: SELF in the joint model'))
    assert (require(out/'world_clipping.csv').clipped_share_of_total_flow <= 0.001).all()
    print('ok complete claims ledger and world clipping threshold')

    if write_diagnostics:
        diagnostics(out, baseline, A4, B4)
        # New diagnostic files are required for a new run, not for the immutable original archive.
        summary = require(out/'boundary_accounting_summary.csv')
        assert int(summary.loc[summary['sample'].eq('negative boundary cells'),'n'].iloc[0]) == 253
        assert (summary.max_abs_corrected_error <= 1e-7).all()
        require(out/'A_descriptive_by_eligibility.csv')


def diagnostics(out, baseline, A4, B4):
    """Post-review outputs: same archived estimates, reference distributions,
    common scales, and axis alignment. No new hypotheses or replacement verdicts.
    """
    from scipy import stats
    import statsmodels.formula.api as smf
    from itertools import product
    sources = {'A':baseline/E4/'out','B':out/'runs/B'/E4,'S':out/'runs/S'/E4}
    frames = {'A':A4.reset_index(),'B':B4.reset_index(),
              'S':require(sources['S']/'analysis_sample.csv')}
    cluster, effects, pooled, loadings = [], [], [], {}
    for v,s in frames.items():
        R = require(sources[v]/'exploratory_family.csv')
        G = s.country.nunique()
        for r in R.itertuples():
            d = s.dropna(subset=['z_'+r.predictor,r.outcome])
            assert len(d)==r.n
            g = d.country.nunique()
            cluster.append(dict(version=v,outcome=r.outcome,predictor=r.predictor,
                fixed_effects=r.fixed_effects,n=len(d),G=g,original_G=G,
                archived_p=r.p_cluster, per_specification_t_p=2*stats.t.sf(abs(r.t),g-1)))
        for x,y in [('return_k2','g_next3'),('dAMI_per_year','g_next')]:
            r=R[(R.predictor==x)&(R.outcome==y)&(R.fixed_effects=='twoway')].iloc[0]
            sd=s[x].std(); ref=frames['A'][x].std()
            effects.append(dict(version=v,predictor=x,sd=sd,A_sd=ref,
                beta_per_sample_sd=r.beta_pp_per_sd,beta_per_A_sd=r.beta_pp_per_sd*ref/sd))
        m=smf.ols('g_next ~ z_aug_I',data=s).fit(cov_type='cluster',cov_kwds={'groups':s.country})
        z=m.tvalues['z_aug_I']
        pooled.append(dict(version=v,G=G,use_t=m.use_t,p_reported=m.pvalues['z_aug_I'],
                           p_normal=2*stats.norm.sf(abs(z)),p_t=2*stats.t.sf(abs(z),G-1)))
        loadings[v]=pd.read_csv(sources[v]/'pca_loadings.csv',index_col=0)
    C=pd.DataFrame(cluster)
    for v,g in C.groupby('version'):
        p=g.per_specification_t_p.to_numpy(); order=np.argsort(p)
        q=np.empty(len(p)); q[order]=np.minimum.accumulate((p[order]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1]
        C.loc[g.index,'per_specification_q_BH']=np.minimum(q,1)
    C.to_csv(out/'post_review_cluster_inference.csv',index=False)
    pd.DataFrame(effects).to_csv(out/'post_review_common_scale.csv',index=False)
    pd.DataFrame(pooled).to_csv(out/'post_review_pooled_inference.csv',index=False)
    rows=[]
    for v in ['B','S']:
        for c,e in product(loadings['A'].columns,loadings[v].columns):
            a,b = loadings['A'][c].align(loadings[v][e],join='inner')
            cosine=float(a@b/(np.linalg.norm(a)*np.linalg.norm(b)))
            rows.append(dict(version=v,original=c,refitted=e,cosine=cosine))
    pd.DataFrame(rows).to_csv(out/'post_review_pca_alignment.csv',index=False)
    print('ok post-review diagnostics written without changing archived results')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=HERE/'out')
    p.add_argument('--baseline',type=Path,default=EXP)
    p.add_argument('--synthetic-only',action='store_true')
    p.add_argument('--diagnostics',action='store_true')
    a=p.parse_args()
    synthetic(a.baseline.resolve())
    if a.synthetic_only:
        print('SKIP archival data checks (--synthetic-only)')
    else:
        audit_checks(a.out.resolve(),a.baseline.resolve(),a.diagnostics)
