# archivo: ejemplo_pandas.py

import pandas as pd

# Crear un DataFrame con datos de ejemplo
data = {
    "Nombre": ["Ana", "Luis", "Sofía", "Martín"],
    "Edad": [23, 30, 27, 35],
    "Ciudad": ["Madrid", "Buenos Aires", "Lima", "Santiago"]
}

df = pd.DataFrame(data)

# Mostrar el DataFrame completo
print("DataFrame completo:")
print(df)

# Mostrar las primeras filas (head)
print("\nPrimeras filas del DataFrame:")
print(df.head(2))

# Filtrar personas mayores de 25 años
print("\nPersonas mayores de 25 años:")
print(df[df["Edad"] > 25])

# Calcular promedio de edades
promedio_edad = df["Edad"].mean()
print(f"\nPromedio de edades: {promedio_edad}")
