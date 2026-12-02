import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans

# Cargar los datos
arhivo = Path(__file__).parent / "data"
df = pd.read_csv(arhivo / "datos_clientes.csv")

# Creación de variables
X = df[["gasto_anual", "visitas_mes"]]

# Crear modelo de clustering
modelo = KMeans(n_clusters=2, random_state=42)
modelo.fit(X)

# Predicciones
bajo = pd.DataFrame({"gasto_anual": [50], "visitas_mes": [1]})
vip = pd.DataFrame({"gasto_anual": [1500], "visitas_mes": [8]})

print(modelo.labels_)

print(f"Predicción de cluster para un cliente con gasto anual de 50 y visitas al mes de 1: {modelo.predict(bajo)[0]}")
print(f"Predicción de cluster para un cliente con gasto anual de 1500 y visitas al mes de 8: {modelo.predict(vip)[0]}")