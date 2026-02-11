import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# Dummy dataset (amount vs fraud)
data = {
    "amount": [1000, 2000, 50000, 120000, 150000, 30000, 80000],
    "fraud":  [0,     0,     0,      1,      1,      0,     1]
}

df = pd.DataFrame(data)

X = df[["amount"]]
y = df["fraud"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

joblib.dump(model, "fraud_model.pkl")

print("Model trained and saved successfully")
