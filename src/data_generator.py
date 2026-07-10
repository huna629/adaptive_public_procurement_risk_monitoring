import numpy as np
import pandas as pd

def generate_contract_history(n=1000, seed=42):
    rng=np.random.default_rng(seed)
    df=pd.DataFrame({
        "month":range(n),
        "award_amount":rng.lognormal(10,1,n),
        "bid_count":rng.poisson(4,n)+1,
        "delay_rate":rng.beta(2,8,n),
        "supplier_concentration":rng.beta(2,5,n)
    })
    idx=rng.choice(n,30,replace=False)
    df.loc[idx,"delay_rate"] += rng.uniform(.3,.6,30)
    df["risk_event"]=0
    df.loc[idx,"risk_event"]=1
    return df
