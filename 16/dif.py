import pandas as pd
import numpy as np

df = pd.read_csv("COVID19_MICHOACAN.csv")

# Convertir FECHA_DEF a datetime
df["FECHA_DEF"] = pd.to_datetime(
    df["FECHA_DEF"],
    errors="coerce"
)
# Convertir fechas
df["FECHA_INGRESO"] = pd.to_datetime(
    df["FECHA_INGRESO"],
    errors="coerce"
)

df["FECHA_SINTOMAS"] = pd.to_datetime(
    df["FECHA_SINTOMAS"],
    errors="coerce"
)

# Filtrar registros con fecha de defunción
df_def = df[df["FECHA_DEF"].notna()]

# Contar por año
conteo_anual = (
    df_def["FECHA_DEF"]
    .dt.year
    .value_counts()
    .sort_index()
)

df["EDAD"] = pd.to_numeric(
    df["EDAD"],
    errors="coerce"
)

print("Defunciones por año:")
print(conteo_anual)

print(
    f"\nTotal de registros con FECHA_DEF: {len(df_def)}"
)

# Contar fallecidos
total_defunciones = (
    df["FECHA_DEF"]
    .notna()
    .sum()
)

print(
    f"Usuarios con fecha de defunción: {total_defunciones}"
)

# Solo fallecidos
mask = df["FECHA_DEF"].notna()

# Días sin atención
df["dias_sin_atencion"] = np.where(
    mask,
    (
        df["FECHA_INGRESO"]
        - df["FECHA_SINTOMAS"]
    ).dt.days,
    np.nan
)

# Días desde síntomas hasta fallecimiento
df["dias_contagio"] = np.where(
    mask,
    (
        df["FECHA_DEF"]
        - df["FECHA_SINTOMAS"]
    ).dt.days,
    np.nan
)

# Días desde ingreso hasta fallecimiento
df["dias_atencion"] = np.where(
    mask,
    (
        df["FECHA_DEF"]
        - df["FECHA_INGRESO"]
    ).dt.days,
    np.nan
)

# Guardar
df.to_csv(
    "resultado.csv",
    index=False
)

print("\nArchivo generado: resultado.csv")

columnas = [
    "EDAD",
    "dias_sin_atencion",
    "dias_contagio",
    "dias_atencion"
]

for col in columnas:

    print(f"\nVariable: {col}")

    print("Promedio:", df[col].mean())
    print("Mínimo:", df[col].min())
    print("Máximo:", df[col].max())
    print("Mediana:", df[col].median())

    if not df[col].mode().empty:
        print("Moda:", df[col].mode()[0])

    print("Varianza:", df[col].var())


print("Desviación estándar:", df[col].std())

import matplotlib.pyplot as plt

df["EDAD"].hist(bins=20)
plt.title("Distribución de edades")
plt.show()

df["dias_sin_atencion"].hist(bins=20)
plt.title("Días sin atención")
plt.show()

df["dias_contagio"].hist(bins=20)
plt.title("Días de contagio")
plt.show()

df["dias_atencion"].hist(bins=20)
plt.title("Días de atención")
plt.show()
print("\nColumnas numéricas:")

columnas_numericas = df.select_dtypes(
    include=["number"]
).columns

for c in columnas_numericas:
    print(c)

total_registros = len(df)

porcentaje_mortalidad = (
    total_defunciones / total_registros
) * 100

print(
    f"\nPorcentaje de mortalidad: "
    f"{porcentaje_mortalidad:.2f}%"
)