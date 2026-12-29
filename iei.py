"""Integrated Efficiency Index (IEI), version 1.1.0: assigned and rule-based scores, robustness to weights, anchors, transferred scores and aggregation.
inputs.csv: values of the source cases and anchors; case_c.csv: Case C data (doi 10.56143/2181-2438-2026-3-132-138). Seed 2026. Usage: python3 iei.py"""
import csv
import numpy as np
P={r['key']:float(r['value']) for r in csv.DictReader(open('inputs.csv'))}
TR=['MAN TGS 33.480','Shacman X3000','KAMAZ-65201']
C={r['quantity']:np.array([float(r[t]) for t in TR]) for r in csv.DictReader(open('case_c.csv'))}
TT=C['fuel_flat']/C['fuel_mountain_average']                       # terrain ratio of the three trucks
COST=C['purchase']+C['fuel_5_years']+C['oil_products']+C['spare_parts']+C['service_labour']-C['residual_value']; TCO=COST/C['distance']
W=np.array([.30,.22,.18,.15,.15]); K=['F','M','T','D','R']; ASSIGNED=np.array([.85,.78,.74,.92,.80])
def scores(s=P['fuel_saving_B'],sref=P['fuel_ref'],dt=P['downtime_digital']/P['downtime_conventional'],T=TT[0],U=P['U_dynamic'],pb=P['payback_months'],H=P['horizon_months']):
    return np.clip(np.array([s/sref,1-dt,T,1-U/100,1-pb/H]),0,1)   # all scores limited to 0-1
def arith(x,w=W): return x@w
def geom(x,w=W): return float(np.exp(np.log(x)@w))
if __name__=='__main__':
    R=scores(); print('Case C: T of the three trucks',TT.round(3),' net cost',COST,' TCO',TCO.round(4),' rel. to MAN',(TCO/TCO[0]-1).round(3),' MAN against KAMAZ %.1f %%'%(100*(1-C['fuel_mountain_average'][0]/C['fuel_mountain_average'][2])))
    print('rule-based scores',{k:float(v) for k,v in zip(K,R.round(4))})
    for n,x in(('assigned',ASSIGNED),('rule-based',R)): print('%-10s contributions %s IEI %.4f | geometric %.3f'%(n,(x*W).round(4),arith(x),geom(x)))
    print('\nfuel reference'); 
    for a in(9.3,15.,20.,27.,28.1): x=scores(sref=a); print(' s_ref %.1f %%  F %.3f  IEI %.3f'%(a,x[0],arith(x)))
    print('\none weight +-25 %, others rescaled')
    for i,k in enumerate(K):
        o=[]
        for f in(.75,1.25):
            w=W.copy(); w[i]*=f; m=np.arange(5)!=i; w[m]*=(1-w[i])/w[m].sum(); o+=[arith(ASSIGNED,w),arith(R,w)]
        print(k,'assigned %.3f-%.3f  rule-based %.3f-%.3f'%(min(o[0],o[2]),max(o[0],o[2]),min(o[1],o[3]),max(o[1],o[3])))
    g=np.random.default_rng(2026); n=100000; pct=lambda v:tuple(float(q) for q in np.percentile(v,[5,50,95]).round(3)); wd=lambda v:float(np.subtract(*np.percentile(v,[95,5])))
    w0=g.dirichlet(50*W,n); w1=g.dirichlet(np.ones(5),n)
    for nm,w in(('weights Dirichlet(50w)',w0),('weights uniform on simplex',w1)): print(nm,'sd of weights',w.std(0).round(3),'assigned',pct(w@ASSIGNED),'rule-based',pct(w@R))
    print('\none input at a time (rule-based)'); dT=TT[0]-TT[2]
    for nm,a in(('H 6 / 24 months',({'H':6.},{'H':24.})),('U 4.1 / 12 %',({'U':P['U_static']},{'U':P['U_high']})),('T %.3f / %.3f'%(TT[0]-dT,TT[0]+dT),({'T':TT[0]-dT},{'T':TT[0]+dT})),('M from downtime days',({'dt':P['downtime_days_digital']/P['downtime_days_conventional']},))): print(nm,[round(float(arith(scores(**k))),3) for k in a])
    own=np.array([0,1,4]); print('index of the scores from Case B only (F, M, R, weights rescaled): %.3f'%(R[own]@W[own]/W[own].sum()))
    s=g.uniform(P['fuel_ref_low'],P['fuel_ref_high'],n); h=g.uniform(6,24,n); u=g.uniform(P['U_static'],P['U_high'],n); t=g.uniform(TT[0]-dT,TT[0]+dT,n)
    base=dict(sref=np.full(n,P['fuel_ref']),H=np.full(n,P['horizon_months']),U=np.full(n,P['U_dynamic']),T=np.full(n,TT[0]))
    def X(**k): a={**base,**k}; return np.clip(np.column_stack([P['fuel_saving_B']/a['sref'],np.full(n,1-P['downtime_digital']/P['downtime_conventional']),a['T'],1-a['U']/100,1-P['payback_months']/a['H']]),0,1)
    print('\nMonte Carlo, 5/50/95 % and width of the 90 % interval')
    A=X(sref=s,H=h,U=u,T=t); v=(A*w0).sum(1)
    for nm,q in(('transferred scores T and D only',X(U=u,T=t)@W),('fuel reference and period only',X(sref=s,H=h)@W),('all anchors and scores, fixed weights',A@W),('weights Dirichlet(50w) only',w0@R),('weights Dirichlet(10w) only',g.dirichlet(10*W,n)@R),('weights uniform on simplex only',w1@R),('all, with Dirichlet(50w) weights',v)): print(' %-40s'%nm,pct(q),'width %.3f'%wd(q))
    rk=lambda a:a.argsort().argsort()
    for i,k in enumerate(K): print(' rank corr with',k,'score',round(float(np.corrcoef(rk(A[:,i]),rk(v))[0,1]),2) if A[:,i].std()>0 else 'fixed',' weight',round(float(np.corrcoef(rk(w0[:,i]),rk(v))[0,1]),2))
    print(' share above the assigned value: %.3f'%(v>ASSIGNED@W).mean(),' share with F = 1: %.3f'%(A[:,0]>=1).mean())
    print('\nconsistency: fuel MAN %+.1f %%, interval %+.1f %%, uncertainty %+.1f %%, downtime cost %+.0f %%, B saving %.1f %%'%(100*(1/TT[0]-1),100*(P['K0']-1),100*(P['U_dynamic']/P['U_static']-1),100*(P['downtime_digital']/P['downtime_conventional']-1),100*(1-P['fuel_after_B']/P['fuel_before_B'])))
    np.savez('dist.npz',v=v,wa=w1@ASSIGNED,wr=w1@R)
