import pandas as pd
from pathlib import Path
from sklearn.tree import DecisionTreeClassifier

# Cargar los datos
archivo = Path(__file__).parent / "data"
df = pd.read_csv(archivo / "datos_credito.csv")

# Creación de variables
X = df[["ingreso", "morosidad"]]
y = df["aprobado"]

# Crear modelo de árbol de decisión
modelo = DecisionTreeClassifier()
modelo.fit(X, y)

# Predicciones
data_consulta = pd.DataFrame({"ingreso": [2800], "morosidad": [0]})

resultado = modelo.predict(data_consulta)

print(f"Predicción de aprobación de crédito para un cliente con ingreso de 2800 y morosidad de 0: {resultado[0]}")