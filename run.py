from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.optimize import linprog
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
PANTRIES=["North","Central","South","East","West"]

def generate():
    rng=np.random.default_rng(42)
    rows=[]
    for w in range(80):
        for i,p in enumerate(PANTRIES):
            holiday=int(w%52 in (47,51))
            demand=max(1,round(95+30*i+18*np.sin(2*np.pi*w/52)+40*holiday+rng.normal(0,9)))
            rows.append(dict(week=w,pantry=p,holiday=holiday,demand=demand))
    rows.append(dict(week=0,pantry="North",holiday=0,demand=-10))
    rows.append(rows[0].copy())
    return pd.DataFrame(rows)

def validate(df):
    mask=df.week.ge(0)&df.pantry.isin(PANTRIES)&df.demand.gt(0)&df.holiday.isin([0,1])
    valid=df.loc[mask].copy()
    duplicate=valid.duplicated(["week","pantry"],keep="first")
    rejected=pd.concat([df.loc[~mask].assign(reason="invalid record"),valid.loc[duplicate].assign(reason="duplicate key")])
    clean=valid.loc[~duplicate].copy()
    if clean.empty or len(rejected)/len(df)>0.05:
        raise ValueError("Quality gate failed")
    return clean,rejected

def features(df):
    return pd.DataFrame({"pantry_id":df.pantry.map({p:i for i,p in enumerate(PANTRIES)}),
                         "season_sin":np.sin(2*np.pi*df.week/52),
                         "season_cos":np.cos(2*np.pi*df.week/52),
                         "holiday":df.holiday})

def allocate(demand,supply):
    d=np.asarray(demand,dtype=float)
    if d.ndim!=1 or len(d)==0 or not np.isfinite(d).all() or (d<=0).any() or not np.isfinite(supply) or supply<0:
        raise ValueError("Invalid demand or supply")
    n=len(d)
    # x_i >= t*d_i; sum(x_i) <= supply; 0 <= x_i <= demand_i.
    A=np.vstack([np.column_stack([-np.eye(n),d]),np.r_[np.ones(n),0]])
    b=np.r_[np.zeros(n),supply]
    bounds=[(0,float(v)) for v in d]+[(0,1)]
    first=linprog(np.r_[np.zeros(n),-1],A_ub=A,b_ub=b,bounds=bounds,method="highs")
    if not first.success: raise RuntimeError(first.message)
    bounds[-1]=(max(0,first.x[-1]-1e-9),1)
    second=linprog(np.r_[-np.ones(n),0],A_ub=A,b_ub=b,bounds=bounds,method="highs")
    if not second.success: raise RuntimeError(second.message)
    return second.x[:n]

def greedy(demand,supply):
    out=[]
    for d in demand:
        x=min(float(d),supply);out.append(x);supply-=x
    return np.array(out)

def main():
    data=ROOT/"data";assets=ROOT/"assets"
    data.mkdir(exist_ok=True);assets.mkdir(exist_ok=True)
    raw=generate();raw.to_csv(data/"raw.csv",index=False)
    clean,bad=validate(raw)
    clean.to_csv(data/"curated.csv",index=False);bad.to_csv(data/"quarantine.csv",index=False)
    train=clean[clean.week<64];test=clean[clean.week>=64].copy()
    model=GradientBoostingRegressor(random_state=42).fit(features(train),train.demand)
    test["forecast"]=model.predict(features(test)).clip(min=1)
    test.to_csv(data/"forecasts.csv",index=False)
    latest=test[test.week==79].copy()
    d=latest.forecast.to_numpy()
    supply=float(d.sum()*.65)
    latest["greedy"]=greedy(d,supply)
    latest["fair"]=allocate(d,supply)
    latest["greedy_fill"]=latest.greedy/latest.forecast
    latest["fair_fill"]=latest.fair/latest.forecast
    latest.to_csv(data/"allocation.csv",index=False)
    metrics={"forecast_mae":float(mean_absolute_error(test.demand,test.forecast)),
             "supply":supply,"min_greedy_fill":float(latest.greedy_fill.min()),
             "min_fair_fill":float(latest.fair_fill.min()),"valid_rows":len(clean),"quarantined_rows":len(bad)}
    (data/"metrics.json").write_text(json.dumps(metrics,indent=2))
    fig,ax=plt.subplots(figsize=(9,4))
    latest.set_index("pantry")[["greedy_fill","fair_fill"]].mul(100).plot.bar(ax=ax)
    ax.set(title="Synthetic allocation | Pantry demand coverage",ylabel="Forecast demand filled (%)",ylim=(0,105))
    ax.tick_params(axis="x",rotation=0);fig.tight_layout();fig.savefig(assets/"allocation-preview.png",dpi=160);plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,4))
    weekly=test.groupby("week")[["demand","forecast"]].sum()
    weekly.plot(ax=ax);ax.set(title="Holdout weeks | Total demand vs forecast",ylabel="Demand units")
    fig.tight_layout();fig.savefig(assets/"forecast-preview.png",dpi=160);plt.close(fig)
    print(json.dumps(metrics,indent=2))

if __name__=="__main__": main()
