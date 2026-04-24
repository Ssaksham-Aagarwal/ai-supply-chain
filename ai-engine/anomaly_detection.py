import numpy as np
from sklearn.ensemble import IsolationForest

def detect_anomaly(history):
    if len(history) < 3:
        return False

    # Convert timestamps to numbers
    times = [i for i in range(len(history))]
    X = np.array(times).reshape(-1, 1)

    model = IsolationForest(contamination=0.2)
    model.fit(X)

    preds = model.predict(X)

    return -1 in preds