import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression

# Cargar los datos
archivo = Path(__file__).parent / "data"
df = pd.read_csv(archivo / "datos_salarios.csv")

# Creación de variables
X = df[["experiencia", "estudios"]]
y = df["salario"]

# Crear el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X, y)

# Predicciones
data_consulta = pd.DataFrame({"experiencia": [4], "estudios": [5]})

resultado = modelo.predict(data_consulta)

print(f"Coeficientes del modelo: {modelo.coef_}")
print(f"Intercepto del modelo: {modelo.intercept_}")

print(f"El salario estimado para una persona con 4 años de experiencia y 5 años de estudios es: {resultado[0]:.2f}")