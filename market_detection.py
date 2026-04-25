import numpy as np
from sklearn.ensemble import IsolationForest
import time

# Train model with normal data
train_data = np.random.normal(0, 1, (100, 3))
model = IsolationForest(contamination=0.05)
model.fit(train_data)

print("Running Real-Time Market Detection...\n")

while True:
    # Simulated new data (price, volume, OI)
    new_data = np.random.normal(0, 1, (1, 3))

    result = model.predict(new_data)

    print("Data:", new_data)

    if result[0] == -1:
        print("Anomaly Detected!\n")
    else:
        print("Normal\n")

    time.sleep(1)
