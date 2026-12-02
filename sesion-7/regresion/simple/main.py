import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression

archivo = Path(__file__).parent / "data"

# Cargar los datos de marketing desde un archivo CSV
df = pd.read_csv(archivo / "datos_marketing.csv")

# Crear variables indepediente (X) y dependiente (y)
X = df[["marketing"]]
y = df["ventas"]

# Inicializar el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X, y)

# Hacer predicciones utilizando el modelo entrenado
data_nueva = pd.DataFrame({"marketing": [6]})

resultado = modelo.predict(data_nueva)

print(f"Coeficiente de regresión: {modelo.coef_[0]:.4f}") # ritmo
print(f"Intercepto: {modelo.intercept_:.4f}")

# Imprimir el resultado de la predicción
print(f"Resultado de la predicción para marketing $6000: {resultado[0]*1000:.2f}")