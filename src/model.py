from sklearn.ensemble import IsolationForest
def train_model(X):
    m=IsolationForest(contamination=0.05,random_state=42)
    m.fit(X)
    return m
