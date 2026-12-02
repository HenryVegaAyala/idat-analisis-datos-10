import pandas as pd
from sklearn.linear_model import LinearRegression
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
import matplotlib.pyplot as plt

archivo = Path(__file__).parent / "data" 

# Cargar los datos y limpiados de valores nulos
df = pd.read_csv(archivo / "ej2_area_precio_departamentos.csv")

# Limpieza de area y precio
data_antes = len(df)
df = df.dropna(subset=["area_m2", "precio_soles"])

print(f"1) Datos cargados: {data_antes}")
print(f"2) Datos después de eliminar valores nulos: {len(df)} ({data_antes - len(df)} eliminados)")

# 2) Separar y entrenar 
X = df[["area_m2"]]
y = df["precio_soles"]

# Creación de valores de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Entrenamiento del modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

print(f"3) Qué aprendió el modelo:")
print(f"Cada metro cuadrado cuesta S/.: {modelo.coef_[0]:.2f} soles")

# Predicción y evaluación del modelo
pred = modelo.predict(X_test)
mae = mean_absolute_error(y_test, pred)

print(f"4) Que tan bueno es el modelo")
print(f"Explica el {r2_score(y_test, pred):.0%} de las variaciones de precios")
print(f"Se equivoca en promedio +- S/. {mae:.2f} soles por departamento")

# Predicciones rápidas
tabla = pd.DataFrame({"area_m2": [50, 70, 100, 150, 200]})
tabla["precio_soles"] = modelo.predict(tabla).round(-3).astype(int)
print("Tabla de rápida de predicciones")
print(tabla.to_string(index=False))

# Predicción para un departamento de 85 m2
p = modelo.predict(pd.DataFrame({"area_m2": [85]}))[0]
print(f"Predicción para un departamento de 85 m2: S/. {p:.2f} soles")
print(f"Rango a negociar S/ {p-mae:.2f} a S/. {p+mae:.2f} soles")

m = df.sample(min(2000, len(df)), random_state=1)
xs = pd.DataFrame({"area_m2": [X.min().iloc[0], X.max().iloc[0]]})

plt.scatter(m["area_m2"], m["precio_soles"], s=8, alpha=0.4, label="Departamentos")
plt.plot(xs, modelo.predict(xs), color="purple", label="Recta del modelo")
plt.scatter([85], [p], color="red", marker="*", label="Predicción para 85 m2")
plt.show()