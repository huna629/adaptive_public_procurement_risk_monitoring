import numpy as np
def create_features(df):
    x=df.copy()
    x["log_amount"]=np.log1p(x["award_amount"])
    x["competition_risk"]=1/x["bid_count"]
    return x
