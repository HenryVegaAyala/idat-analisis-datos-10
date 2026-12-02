import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression

arhivo = Path(__file__).parent / "data"
df = pd.read_csv(arhivo / "datos_fuga.csv")

# Creación de variables
X = df[["antiguedad", "cuota_mensual"]]
y = df["fuga"]

# Crear modelo de regresión logística
modelo = LogisticRegression()
modelo.fit(X, y)

# Predicciones
data_consulta = pd.DataFrame({"antiguedad": [3], "cuota_mensual": [50]})
resultado = modelo.predict(data_consulta)
porcentaje = modelo.predict_proba(data_consulta)[0,1]

print(f"Predicción de fuga para un cliente con antigüedad de 3 años y cuota mensual de 50: {resultado[0]}")
print(f"Probabilidad de fuga: {porcentaje:.2%}")