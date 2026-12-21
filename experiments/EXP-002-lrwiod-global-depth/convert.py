import sys, time, pandas as pd
t=time.time()
src,dst=sys.argv[1],sys.argv[2]
d=pd.read_excel(src,sheet_name='data',engine='calamine')
d.to_parquet(dst); print(dst,d.shape,round(time.time()-t))
