import pandas as pd
import requests
import os

# ⚠️ Mets TON vrai chemin Kedro ici
path_kedro = r"C:/Users/nouss/Desktop/MLOPS/purchase-predict/purchase-predict"

dataset = pd.read_csv(
    os.path.join(path_kedro, r"data/03_primary/primary.csv")
)

dataset = dataset.drop(["user_session", "user_id", "purchased"], axis=1)

# # On prend quelques lignes
# sample = dataset.sample(5)

# # Convertir en JSON
# data_json = sample.to_json()

# Requête POST
requests.post(
    "http://127.0.0.1:5000/predict", json=dataset.sample(n=10).to_json()
).json()
