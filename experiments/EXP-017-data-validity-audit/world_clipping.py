"""EXP-017: count the world-table boundary cells that EXP-003, EXP-006 T6, EXP-007 V5, EXP-011 and EXP-012 clip to zero.
python3 world_clipping.py wiot_cur.parquet wiot_pyp.parquet out"""
import sys, numpy as np, pandas as pd
SEC = ['AtB', 'C', 'D15t16', 'D17t19', 'D21t22', 'D23', 'D24', 'D25', 'D26', 'D27t28', 'D29', 'D30t33', 'D34t35',
       'Dnec', 'E', 'F', 'G', 'H', 'I60t63', 'I64', 'J', 'K', 'LtQ']
rows = []
for label, path in (('current prices', sys.argv[1]), ('previous-year prices', sys.argv[2])):
    w = pd.read_parquet(path); inter = [c for c in w.columns if '_' in c and c.split('_', 1)[1] in SEC]
    for y, g in w.groupby('year'):
        Z = g[g.row_country != 'xTOT'][inter].to_numpy(float); x = g[g.row_country == 'xTOT'].set_index('row_isic3').loc['xGO', inter].to_numpy(float)
        fin, inp = x - Z.sum(1), x - Z.sum(0); tot = Z.sum() + np.abs(fin).sum() + np.abs(inp).sum()
        neg = np.concatenate([fin[fin < 0], inp[inp < 0]])
        rows.append(dict(prices=label, year=int(y), n_negative_boundary_cells=int(neg.size), n_final_use=int((fin < 0).sum()),
                         n_primary_inputs=int((inp < 0).sum()), clipped_share_of_total_flow=float(-neg.sum() / tot)))
R = pd.DataFrame(rows); R.to_csv(f'{sys.argv[3]}/world_clipping.csv', index=False)
print(R.groupby('prices').agg(years=('year', 'size'), max_cells=('n_negative_boundary_cells', 'max'),
                              max_share=('clipped_share_of_total_flow', 'max')).to_string())
print('years with clipped share above 0.1%:', int((R.clipped_share_of_total_flow > 0.001).sum()))
