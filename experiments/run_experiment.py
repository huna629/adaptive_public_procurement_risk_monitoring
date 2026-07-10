from src.data_generator import generate_contract_history
from src.preprocessing import create_features
from src.model import train_model
from src.baseline import threshold_detector
from src.evaluation import evaluate

df=generate_contract_history()
X=create_features(df)[["log_amount","bid_count","delay_rate","supplier_concentration","competition_risk"]]
m=train_model(X)
p=(m.predict(X)==-1).astype(int)
print(evaluate(df.risk_event,p))
print(evaluate(df.risk_event,threshold_detector(df)))
