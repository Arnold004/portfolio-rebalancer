import json, numpy as np
T=["FIF","MMF","USD_MMF","EQTY.KE","KCB.KE","SCOM.KE"]
price=dict(zip(T,[108.5,1.0,1359.96,94.75,85.0,33.0]))
units=dict(zip(T,[38000,2100000,1383.12,34000,24500,48242]))
er=np.array([.112,.1055,.052,.185,.192,.16]); vol=np.array([.032,.006,.048,.245,.268,.21])
beta=np.array([.08,.01,-.05,1.28,1.35,1.12])
C=np.array([[1,.42,-.08,.12,.10,.15],[.42,1,-.05,.03,.02,.04],[-.08,-.05,1,-.18,-.16,-.14],
 [.12,.03,-.18,1,.78,.54],[.10,.02,-.16,.78,1,.51],[.15,.04,-.14,.54,.51,1]])
cov=np.outer(vol,vol)*C
rf=.0875; sm=.15
mv0=np.array([units[t]*price[t] for t in T]); NAV=mv0.sum()
w0=mv0/NAV
tgt=np.array([.35,.15,.15,.15,.10,.10])
# buffered variant: USD MMF held at 14% (1pt under RBA 15% offshore cap), residual to FIF
tgt_b=tgt.copy(); tgt_b[2]=.14; tgt_b[0]=.36
# equity trades
eq=[3,4,5]; sell={}
for i in eq:
    amt=(w0[i]-tgt_b[i])*NAV; sh=int(round(amt/price[T[i]])); sell[T[i]]=sh
sell_notional=sum(sell[T[i]]*price[T[i]] for i in eq)
cost=sell_notional*0.021/2
cash=sell_notional-cost
buy_usd=(tgt_b[2]-w0[2])*NAV; buy_mmf=(tgt_b[1]-w0[1])*NAV
buy_fif=cash-buy_usd-buy_mmf
q={ "FIF":round(buy_fif/108.5,2),"MMF":round(buy_mmf,2),"USD_MMF":round(buy_usd/1359.96,2)}
mv1=mv0.copy()
for i,t in enumerate(T):
    if t in sell: mv1[i]-=sell[t]*price[t]
    if t in q: mv1[i]+=q[t]*price[t]
NAV1=mv1.sum(); w1=mv1/NAV1
def m(w):
    r=w@er; s=np.sqrt(w@cov@w); b=w@beta
    sh=(r-rf)/s; so=(r-rf)/(0.694*s); mdd=-1.218*s
    resid=max(s**2-(b*sm)**2,0); te=np.sqrt((b-.6)**2*sm**2+resid)
    top5=np.sort(w)[::-1][:5].sum()
    return dict(expected_return=round(r,4),volatility=round(s,4),sharpe_ratio=round(sh,3),sortino_ratio=round(so,3),
      max_drawdown_estimate=round(mdd,4),tracking_error_vs_benchmark=round(te,4),beta=round(b,3),concentration_risk_top5=round(top5,4))
pre,post=m(w0),m(w1)
print(pre);print(post);print(sell,q,round(cost),NAV,NAV1)
print(np.round(w1,4))
json.dump(dict(sell=sell,q=q,cost=cost,pre=pre,post=post,w0=w0.tolist(),w1=w1.tolist(),
 buy=dict(fif=buy_fif,mmf=buy_mmf,usd=buy_usd)),open("/tmp/calc.json","w"))
