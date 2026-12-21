"""EXP-017: the claims table (protocol section 7). Values are transcribed from the A, B and S logs and CSVs saved in out/runs/;
each row names its source. python3 claims.py out"""
import sys, pandas as pd
C = [
 # experiment, claim, kind, A, B, S, class, note, source
 ('EXP-003', 'alpha = eta/(2 - eta) on balanced tables (max error)', 'identity', '5.6e-17', '5.6e-17', '1.9e-4', 'survives', 'Identity on balanced probability tables; values on signed inputs are historical computations, not probability identities. The S repair breaks balance, so the identity fails slightly there; this is expected.', 'exp003_log N5'),
 ('EXP-003', 'Extensive indices measure size: Spearman(ascendency, T)', 'correlation', 0.994, 0.997, 0.994, 'survives', '', 'exp003_log N0'),
 ('EXP-003', 'Spearman(alpha, AMI)', 'correlation', 0.942, 0.918, 0.944, 'survives', '', 'exp003_log N0'),
 ('EXP-003', 'Convention matters: Spearman(AMI internal, AMI augmented)', 'correlation', 0.838, 0.788, 0.839, 'survives', '', 'exp003_log N0'),
 ('EXP-003', 'Median one-step AMI over benchmarks', 'level', 0.4927, 0.4823, 0.4927, 'survives', '', 'exp003_log N1'),
 ('EXP-003', 'Median second eigenvalue (walks mix quickly)', 'level', 0.596, 0.619, 0.5961, 'survives', '', 'exp003_log N1'),
 ('EXP-003', 'Return probability nearly unrelated to AMI: Spearman(AMI_k1, return_k2)', 'correlation', 0.230, 0.028, 0.230, 'qualified', 'Outside the 0.10 tolerance. Same direction; the "nearly unrelated" reading becomes stronger.', 'exp003_log N1'),
 ('EXP-003', 'Mean depth predicts linear extraction loss out of sample (LOCO R2, HEM)', 'R2', 0.933, 0.951, 0.933, 'survives', '', 'N3_loco_r2.csv'),
 ('EXP-003', 'No information index predicts either loss rule (largest LOCO R2 of any information index)', 'R2', 0.038, 0.092, 0.039, 'survives', 'Overhead on HEM falls from -0.32 to -2.27; still no predictive value.', 'N3_loco_r2.csv'),
 ('EXP-003', 'Nothing predicts the threshold cascade, including depth and spectral measures (largest LOCO R2, CASC(0.3))', 'R2', 0.081, 0.179, 0.084, 'survives', 'Within tolerance (+0.098), but the spectral radius reaches 0.18 on the eligible sample: weak, not zero.', 'N3_loco_r2.csv'),
 ('EXP-003', 'Within-country Spearman of AMI with CASC(0.2)', 'correlation', 0.57, 0.52, 0.58, 'survives', 'Relative ascendency 0.55 -> 0.50; overhead -0.59 -> -0.54.', 'exp003_log N2'),
 ('EXP-003', 'Canada: largest fall in domestic stage share 1990-95', 'rank', '1 of 16', '1 of 11', '1 of 16', 'qualified', 'Still the largest, but among 11 countries: JPN, KOR, ITA, TWN and BEL leave.', 'N6_change_1990_1995.csv'),
 ('EXP-003', 'Canada ranks mid-table on AMI change 1990-95', 'rank', '8 of 16', '6 of 11', '8 of 16', 'qualified', 'Still mid-table; scope changes.', 'exp003_log N6'),
 ('EXP-003', 'Spearman(change in AMI, change in domestic share) across countries 1990-95', 'correlation', -0.52, -0.60, -0.52, 'qualified', 'Direction and tolerance unchanged; the comparison now covers 11 rather than 16 countries.', 'exp003_log N6'),
 ('EXP-003', 'World relative ascendency falls 1965-2000', 'level', '0.175 -> 0.163', 'unchanged', 'unchanged', 'survives', 'World tables unchanged under the prespecified clipping classification: clipped mass <= 0.013% of flow in every year (world_clipping.csv).', 'world_clipping.csv'),
 ('EXP-004', 'Primary test: AMI level -> next-year growth is null (beta, wild p)', 'regression', '+0.217 (0.642)', '+0.741 (0.317)', '+0.271 (0.552)', 'survives (null)', 'Remains null under the pre-specified wild bootstrap. The within-country permutation p falls to 0.001 on the eligible sample: reported, not a finding (protocol section 7). See deviation 1.', 'exp004_log PRIMARY'),
 ('EXP-004', 'Naive pooled AMI level -> next-year growth (beta, p)', 'regression', '+1.009 (0.043)', '+0.911 (0.031)', '+1.005 (0.045)', 'survives', 'Between-country association; it was never a within-country claim. Log p uses statsmodels clustered covariance with asymptotic normal inference; the CR1 t-reference p in the original README was 0.055. No wild p was reported for this descriptive pooled fit.', 'exp004_log'),
 ('EXP-004', 'Exploratory family: tests with p < 0.05', 'count', '16 of 72', '7 of 72', '16 of 72', 'qualified', 'About 3.6 expected by chance.', 'exploratory_family.csv'),
 ('EXP-004', 'Four exploratory regressions survive BH at q < 0.05 (smallest q)', 'count', '4 (q 0.044)', '0 (q 0.509)', '4 (q 0.045)', 'withdrawn', 'No regression survives multiplicity correction on the eligible sample: the BH survivors depended on country-years with signed tables.', 'exploratory_family.csv'),
 ('EXP-004', 'Discovery H2: change in AMI -> next-year growth (beta, wild p)', 'regression', '+0.445 (0.028)', '+0.192 (0.307)', '+0.437 (0.024)', 'qualified', 'Same sign, not significant, 57% smaller (n 234 -> 173). Eligibility through unchanged analysis pipeline attenuates the estimate; the specific zero-clipping sensitivity nearly reproduces A. EXP-005 verdict unchanged (failed).', 'robustness.csv'),
 ('EXP-004', 'Discovery H1: two-step return -> mean growth over 3 years (beta, wild p)', 'regression', '+0.825 (0.008)', '+0.063 (0.768)', '+0.821 (0.007)', 'qualified', 'Same sign but 92% smaller and far from significant (n 210 -> 155). Eligibility through unchanged analysis pipeline attenuates the estimate; zero-clipping sensitivity nearly reproduces A. EXP-005 verdict unchanged (failed).', 'robustness.csv'),
 ('EXP-004', 'PC4 -> mean growth over 3 years (beta, wild p)', 'regression', '-0.995 (0.040)', '-0.156 (0.594)', '-1.001 (0.040)', 'qualified', 'Refitted PC4 is not identical across samples. Archived loading-vector cosine with A PC4 is +0.951 (B) and +1.000 (S, rounded); PC4 matches most closely among the first four components, with the same orientation. Still an exploratory non-finding.', 'robustness.csv'),
 ('EXP-004', 'PCA: participation ratio of 14 indices; components for 90%', 'level', '3.28; 4', '3.54; 4', '3.27; 4', 'survives', '', 'exp004_log PCA'),
 ('EXP-004', 'No per-country correlation survives BH', 'count', 'none (q >= 0.32)', 'none (q >= 0.76)', 'none (q >= 0.292)', 'qualified', 'The null conclusion persists, but JPN and DNK leave the per-country multiple-testing family.', 'per_country.csv'),
 ('EXP-006', 'Median R2 over benchmarks', 'level', 0.0524, 0.0513, 0.0524, 'survives', '', 'exp006_log T2'),
 ('EXP-006', 'Median SELF share of R2', 'share', 0.21, 0.19, 0.21, 'survives', '', 'exp006_log T2'),
 ('EXP-006', 'Median RECIP share of R2', 'share', 0.09, 0.09, 0.09, 'survives', '', 'exp006_log T2'),
 ('EXP-006', 'Most of R2 is boundary-mediated: median BOUND share', 'share', 0.69, 0.72, 0.69, 'qualified', 'Outside the 2-point tolerance by 1 point; the claim becomes stronger.', 'exp006_log T2'),
 ('EXP-006', 'BOUND falls with manufacturing share: Spearman', 'correlation', -0.63, -0.46, -0.63, 'qualified', 'Same direction, weaker.', 'exp006_log T2'),
 ('EXP-006', 'Reciprocity exceeds a strength-preserving null (share of tables)', 'share', 0.95, 0.94, 0.95, 'survives', '', 'exp006_log T2'),
 ('EXP-006', 'Block return in the original walk >= fine R2; quotient return can differ (3-block median gap)', 'identity', '-0.0021', '-0.0020', '-0.0021', 'survives', '', 'exp006_log T4'),
 ('EXP-006', 'Simple-cycle medians C3 and C4', 'level', '0.00102; 0.00028', '0.00098; 0.00025', '0.00102; 0.00027', 'qualified', 'C3 within tolerance (-4%); C4 -11%.', 'exp006_log T5'),
 ('EXP-006', 'T3: R2 -> 3-year growth (beta, wild p)', 'regression', '+0.825 (0.008)', '+0.063 (0.776)', '+0.821 (0.008)', 'qualified', 'As EXP-004 H1.', 'T3_component_regressions.csv'),
 ('EXP-006', 'T3: R2 conditional on an industrial start (beta, wild p)', 'regression', '+0.556 (0.007)', '-0.020 (0.899)', '+0.551 (0.007)', 'withdrawn', 'Sign reverses on the eligible sample.', 'T3_component_regressions.csv'),
 ('EXP-006', 'T3: SELF in the joint model (beta, p)', 'regression', '+1.410 (0.001)', '-0.280 (0.530)', '+1.412 (0.001)', 'withdrawn', 'Sign reverses. Also with controls: +2.26 (0.004) -> -0.40 (0.42).', 'exp006_log T3'),
 ('EXP-006', 'T3: R3 (beta, wild p)', 'regression', '+0.989 (0.016)', '+0.339 (0.281)', '+0.988 (0.016)', 'qualified', 'With controls: +1.44 (0.002) -> +0.63 (0.43).', 'T3_component_regressions.csv'),
 ('EXP-006', 'T3: simple 3-cycles (beta, wild p)', 'regression', '+2.089 (0.015)', '+1.804 (0.022)', '+2.053 (0.018)', 'survives the validity check', 'Did not depend on signed tables. This does NOT revive it: in the replication data (EXP-005) its sign reversed (-0.88). Not a finding.', 'T3_component_regressions.csv'),
 ('EXP-006', 'T3: simple 4-cycles (beta, wild p)', 'regression', '+1.576 (0.025)', '+1.653 (0.038)', '+1.538 (0.027)', 'survives the validity check', 'Same caveat as simple 3-cycles; replication gave -0.69 (n.s.). Not a finding.', 'T3_component_regressions.csv'),
 ('EXP-007', 'Irreversibility is non-increasing under coarse-graining', 'identity', 'all tables', 'all 678 eligible', 'all', 'survives', 'A theorem for non-negative tables. The log text "900 tables" is a hard-coded label; B used 678.', 'exp007_log V1'),
 ('EXP-007', 'Median irreversibility at 23 sectors', 'level', 0.1327, 0.1210, 0.1327, 'survives', '-8.8%.', 'exp007_log V1'),
 ('EXP-007', 'Irreversibility is redundant: R2 on 11 existing indices', 'R2', 0.95, 0.95, 0.95, 'survives', '', 'exp007_log V3'),
 ('EXP-007', 'Internal gradient share is a new dimension: R2 on 11 existing indices', 'R2', 0.27, 0.40, 0.26, 'qualified', 'Still the least-explained measure, but less separate on eligible tables.', 'exp007_log V3'),
 ('EXP-007', 'MacKay incoherence mostly redundant: R2', 'R2', 0.78, 0.85, 0.78, 'survives', '', 'exp007_log V3'),
 ('EXP-007', 'Participation ratio, 11 indices -> plus 3 new', 'level', '2.75 -> 3.38', '2.90 -> 3.54', '2.75 -> 3.38', 'survives', '', 'exp007_log V3'),
 ('EXP-007', 'Canada: largest rise in internal gradient share 1990-95', 'rank', '1 of 16', '1 of 11', '1 of 16', 'qualified', 'Still the largest, among 11 countries. Canadian values are unchanged (all Canadian tables are eligible).', 'exp007_log V4'),
 ('EXP-007', 'Canada: irreversibility fall 1990-95', 'rank', '3 of 16', '2 of 11', '3 of 16', 'qualified', 'Scope changes.', 'exp007_log V4'),
 ('EXP-007', 'No growth signal (smallest BH q)', 'regression', '0.578', '0.188', '0.578', 'survives (null)', 'Irreversibility -> 3-year growth has cluster p 0.031 on the eligible sample: reported, not a finding.', 'V6_growth_exploratory.csv'),
]
out = sys.argv[1]
D = pd.DataFrame(C, columns=['experiment', 'claim', 'kind', 'A_original', 'B_eligible', 'S_repair', 'classification', 'note', 'source'])
# The frozen protocol flags disagreement in sign or direction between S and B.
# This is distinct from the A/S measurement comparison and does not replace B/A classification.
D['S_B_disagreement'] = 'no'
for key in ('Four exploratory regressions survive BH',
            'T3: R2 conditional on an industrial start',
            'T3: SELF in the joint model'):
    D.loc[D.claim.str.startswith(key), 'S_B_disagreement'] = 'yes'
# BH goes from no survivors in B to four in S (direction of claim reverses).
# For the two regressions, the S/B coefficient signs reverse. Rank scope changes
# alone do not reverse the direction of the rank claims.
assert len(D) == 47 and D.claim.is_unique and D.S_repair.notna().all()
D.to_csv(f'{out}/claims_audit.csv', index=False)
print(D.classification.value_counts().to_string())
