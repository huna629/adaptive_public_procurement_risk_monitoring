from sklearn.metrics import f1_score
def evaluate(y,p):
    return {"f1":float(f1_score(y,p,zero_division=0))}
