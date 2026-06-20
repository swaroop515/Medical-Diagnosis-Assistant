import pandas as pd
import pickle
import os

from sklearn.ensemble import RandomForestClassifier


data_path = "data/archive (2)/Training.csv"


df = pd.read_csv(data_path)

df.fillna(0, inplace=True)


X = df.drop("prognosis", axis=1)
y = df["prognosis"]


model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)


model.fit(X,y)


os.makedirs("models", exist_ok=True)


pickle.dump(
    model,
    open("models/diagnosis_model.pkl","wb")
)


pickle.dump(
    list(X.columns),
    open("models/symptoms.pkl","wb")
)


print("Model trained successfully!")