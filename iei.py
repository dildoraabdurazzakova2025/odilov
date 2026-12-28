"""Integrated Efficiency Index (IEI): assigned and rule-based scores, robustness to weights, anchors and aggregation.
Input values are those reported for the three source cases (inputs.csv). Seed 2026. Usage: python3 iei.py"""
import csv
import numpy as np
P={r['key']:float(r['value']) for r in csv.DictReader(open('inputs.csv'))}
W=np.array([.30,.22,.18,.15,.15]); K=['F','M','T','D','R']; ASSIGNED=np.array([.85,.78,.74,.92,.80])
def scores(s=P['fuel_saving_B'],sref=P['fuel_saving_C'],dt=P['downtime_digital']/P['downtime_conventional'],qf=P['fuel_flat'],qm=P['fuel_mountain'],U=P['U_dynamic'],pb=P['payback_months'],H=P['horizon_months']):
    return np.array([min(1,s/sref),1-dt,qf/qm,1-U/100,max(0,1-pb/H)])
def arith(x,w=W): return x@w
def geom(x,w=W): return float(np.exp(np.log(x)@w))
if __name__=='__main__':
    R=scores(); print('rule-based scores',{k:float(v) for k,v in zip(K,R.round(3))})
    for n,x in(('assigned',ASSIGNED),('rule-based',R)): print('%-10s contributions %s IEI %.3f | geometric %.3f | equal weights %.3f'%(n,(x*W).round(3),arith(x),geom(x),x.mean()))
    print('\none weight +-25 %, others rescaled')
    for i,k in enumerate(K):
        o=[]
        for f in(.75,1.25):
            w=W.copy(); w[i]*=f; m=np.arange(5)!=i; w[m]*=(1-w[i])/w[m].sum(); o+=[arith(ASSIGNED,w),arith(R,w)]
        print(k,'assigned %.3f-%.3f  rule-based %.3f-%.3f'%(min(o[0],o[2]),max(o[0],o[2]),min(o[1],o[3]),max(o[1],o[3])))
    g=np.random.default_rng(2026); n=100000; pct=lambda v:tuple(float(q) for q in np.percentile(v,[5,50,95]).round(3))
    w0=g.dirichlet(50*W,n); w1=g.dirichlet(np.ones(5),n)
    for nm,w in(('weights Dirichlet(50w)',w0),('weights uniform on simplex',w1)): print(nm,'sd of weights',w.std(0).round(3),'assigned',pct(w@ASSIGNED),'rule-based',pct(w@R))
    print('\nanchors, one at a time (rule-based)')
    for nm,a in(('F reference saving 20 / 35 %',({'sref':20.},{'sref':35.})),('R horizon 6 / 24 months',({'H':6.},{'H':24.})),('D static uncertainty 4.1 %',({'U':P['U_static']},)),('F Case A saving 6.43 %',({'s':P['fuel_saving_A']},))): print(nm,[round(float(arith(scores(**k))),3) for k in a])
    X=np.array([scores(sref=a,H=h,U=u) for a,h,u in zip(g.uniform(20,35,n),g.uniform(6,24,n),g.uniform(P['U_static'],P['U_dynamic'],n))])
    v=(X*w0).sum(1); print('all anchors + weights: 5/50/95 %',pct(v),'share above 0.818: %.3f'%(v>.818).mean())
    for i,k in enumerate(K): print(' rank corr with',k,'score' ,round(float(np.corrcoef(X[:,i].argsort().argsort(),v.argsort().argsort())[0,1]),2) if X[:,i].std()>0 else 'fixed',' weight',round(float(np.corrcoef(w0[:,i].argsort().argsort(),v.argsort().argsort())[0,1]),2))
    print('\nconsistency checks: fuel +%.1f %%, interval %.1f %%, uncertainty ratio %.2f, downtime %.0f %%'%(100*(P['fuel_mountain']/P['fuel_flat']-1),100*(P['K0']-1),P['U_dynamic']/P['U_static'],100*(P['downtime_digital']/P['downtime_conventional']-1)))
    t=np.array([P['tco_man'],P['tco_shacman'],P['tco_kamaz']]); print('TCO relative to MAN',(t/t[0]-1).round(3)); print('A and B multiplicative %.1f %%'%(100*(1-(1-P['fuel_saving_A']/100)*(1-P['fuel_saving_B']/100))))
    np.savez('dist.npz',v=v,wa=w1@ASSIGNED,wr=w1@R)
