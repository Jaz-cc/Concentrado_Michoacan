import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(
    "COVID19_MICHOACAN_CATALOGO.csv"
)

# Convertir fechas
for col in ["FECHA_INGRESO", "FECHA_SINTOMAS", "FECHA_DEF"]:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )
mask = df["FECHA_DEF"].notna()

df["dias_sin_atencion"] = np.where(
    mask,
    (df["FECHA_INGRESO"] - df["FECHA_SINTOMAS"]).dt.days,
    np.nan
)

df["dias_contagio"] = np.where(
    mask,
    (df["FECHA_DEF"] - df["FECHA_SINTOMAS"]).dt.days,
    np.nan
)

df["dias_atencion"] = np.where(
    mask,
    (df["FECHA_DEF"] - df["FECHA_INGRESO"]).dt.days,
    np.nan
)

print("\nVARIABLES NUMÉRICAS:\n")

columnas_numericas = df.select_dtypes(
    include=["int64", "float64"]
).columns

for col in columnas_numericas:
    print(col)

variables = [
    "EDAD",
    "dias_sin_atencion",
    "dias_contagio",
    "dias_atencion"
]

for col in variables:

    print(f"\n{'='*50}")
    print(f"Variable: {col}")
    print(f"{'='*50}")

    print("Media:", df[col].mean())
    print("Mediana:", df[col].median())

    if not df[col].mode().empty:
        print("Moda:", df[col].mode()[0])

    print("Mínimo:", df[col].min())
    print("Máximo:", df[col].max())
    print("Varianza:", df[col].var())
    print("Desviación estándar:", df[col].std())

df_def = df[df["FECHA_DEF"].notna()]

defunciones = (
    df_def["FECHA_DEF"]
    .dt.year
    .value_counts()
    .sort_index()
)

print("\nDEFUNCIONES POR AÑO")
print(defunciones)


total_casos = len(df)

total_defunciones = (
    df["FECHA_DEF"]
    .notna()
    .sum()
)

porcentaje = (
    total_defunciones
    / total_casos
) * 100

print(
    f"\nPorcentaje de mortalidad: "
    f"{porcentaje:.2f}%"
)

# ==========================
# DISTRIBUCIÓN DE EDAD
# ==========================

df["EDAD"].hist(bins=20)

plt.title("Distribución de Edad")
plt.xlabel("Edad")
plt.ylabel("Frecuencia")

plt.savefig("grafico_edad.png")
plt.close()


df["dias_sin_atencion"].hist(bins=20)

plt.title("Días sin Atención")
plt.xlabel("Días")
plt.ylabel("Frecuencia")

plt.savefig("grafico_dias_sin_atencion.png")
plt.close()

df["dias_contagio"].hist(bins=20)

plt.title("Días desde síntomas hasta defunción")
plt.xlabel("Días")
plt.ylabel("Frecuencia")

plt.savefig("grafico_dias_contagio.png")
plt.close()

df["dias_atencion"].hist(bins=20)

plt.title("Días de Atención Médica")
plt.xlabel("Días")
plt.ylabel("Frecuencia")

plt.savefig("grafico_dias_atencion.png")
plt.close()

defunciones.plot(kind="bar")

plt.title("Defunciones por Año")
plt.xlabel("Año")
plt.ylabel("Cantidad")

plt.savefig("grafico_defunciones_anuales.png")
plt.close()


print("\nCASOS POR AÑO")

casos_anuales = (
    df["FECHA_INGRESO"]
    .dt.year
    .value_counts()
    .sort_index()
)

print(casos_anuales)

casos_anuales.plot(kind="bar")

plt.title("Casos por Año")
plt.xlabel("Año")
plt.ylabel("Cantidad")

plt.savefig("grafico_casos_anuales.png")
plt.close()

variables = [
    "EDAD",
    "dias_sin_atencion",
    "dias_contagio",
    "dias_atencion"
]

resumen = df[variables].describe()

print(resumen)

# ==================================
# EXPORTAR RESULTADOS A EXCEL
# ==================================

estadisticas = []

for col in variables:

    fila = {
        "Variable": col,
        "Media": df[col].mean(),
        "Mediana": df[col].median(),
        "Moda": (
            df[col].mode()[0]
            if not df[col].mode().empty
            else np.nan
        ),
        "Minimo": df[col].min(),
        "Maximo": df[col].max(),
        "Varianza": df[col].var(),
        "Desv_Estandar": df[col].std()
    }

    estadisticas.append(fila)

df_estadisticas = pd.DataFrame(estadisticas)

df_defunciones = pd.DataFrame({
    "Año": defunciones.index,
    "Defunciones": defunciones.values
})

df_casos = pd.DataFrame({
    "Año": casos_anuales.index,
    "Casos": casos_anuales.values
})

resumen = df[variables].describe()
# ==========================
# CASOS POR SEXO
# ==========================

casos_sexo = (
    df["SEXO"]
    .value_counts()
)

df_sexo = pd.DataFrame({
    "Sexo": casos_sexo.index,
    "Casos": casos_sexo.values
})

print("\nCASOS POR SEXO")
print(df_sexo)

# ==========================
# CLASIFICACIÓN COVID
# ==========================

if "CLASIFICACION_FINAL_COVID" in df.columns:

    clasificacion = (
        df["CLASIFICACION_FINAL_COVID"]
        .value_counts()
    )

    df_clasificacion = pd.DataFrame({
        "Clasificacion": clasificacion.index,
        "Casos": clasificacion.values
    })

    print("\nCLASIFICACIÓN FINAL COVID")
    print(df_clasificacion)

else:

    df_clasificacion = pd.DataFrame()

with pd.ExcelWriter(
    "REPORTE_COVID_MICHOACAN.xlsx",
    engine="openpyxl"
) as writer:

    df_estadisticas.to_excel(
        writer,
        sheet_name="Estadisticas",
        index=False
    )

    df_defunciones.to_excel(
        writer,
        sheet_name="Defunciones_Año",
        index=False
    )

    df_casos.to_excel(
        writer,
        sheet_name="Casos_Año",
        index=False
    )

    df_sexo.to_excel(
        writer,
        sheet_name="Sexo",
        index=False
    )

    if not df_clasificacion.empty:

        df_clasificacion.to_excel(
            writer,
            sheet_name="Clasificacion",
            index=False
        )

    resumen.to_excel(
        writer,
        sheet_name="Describe"
    )

casos_sexo = (
    df["SEXO"]
    .value_counts()
)


print(
    "\nExcel generado: "
    "REPORTE_COVID_MICHOACAN.xlsx"
)