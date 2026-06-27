import pandas as pd
from pathlib import Path

# Carpeta donde está el script
dir_actual = Path(__file__).resolve().parent

# Archivo de salida
archivo_salida = dir_actual / 'COVID19_MICHOACAN_CATALOGO.csv'

archivos_covid = [
    'COVID19MEXICO 2020.csv',
    'COVID19MEXICO 2021.csv',
    'COVID19MEXICO 2022.csv',
    'COVID19MEXICO 2023.csv',
    'COVID19MEXICO 2024.csv',
    'COVID19MEXICO 2025.csv',
    'COVID19MEXICO 2026.csv'
]

dfs_filtrados = []

print("Iniciando procesamiento...")

for nombre_archivo in archivos_covid:

    ruta_input = dir_actual / nombre_archivo

    if ruta_input.exists():

        print(f"\nProcesando: {nombre_archivo}")

        # Leer archivo
        df_año = pd.read_csv(ruta_input, low_memory=False)

        registros_originales = len(df_año)

        # Eliminar duplicados dentro del año
        df_año = df_año.drop_duplicates(subset=['ID_REGISTRO'])

        registros_sin_duplicados = len(df_año)

        print(
            f"Duplicados eliminados: "
            f"{registros_originales - registros_sin_duplicados}"
        )

        # Filtrar NAC o RES o UM = 16
        df_filtrado = df_año[
            (df_año['ENTIDAD_NAC'] == 16) |
            (df_año['ENTIDAD_RES'] == 16) |
            (df_año['ENTIDAD_UM'] == 16)
        ]

        print(f"Registros filtrados: {len(df_filtrado):,}")

        dfs_filtrados.append(df_filtrado)

    else:
        print(f"No se encontró: {nombre_archivo}")

print("\nUniendo todos los años...")

df_final = pd.concat(dfs_filtrados, ignore_index=True)

registros_antes = len(df_final)

# Eliminar duplicados globales
df_final = df_final.drop_duplicates(subset=['ID_REGISTRO'])

registros_despues = len(df_final)

print(f"Registros antes de eliminar duplicados globales: {registros_antes:,}")
print(f"Duplicados globales eliminados: {registros_antes - registros_despues:,}")
print(f"Total final de registros: {registros_despues:,}")

# Eliminar columnas que ya no necesitas
df_final = df_final.drop(columns=['FECHA_ACTUALIZACION', 'ID_REGISTRO'], errors='ignore')

# ==========================
# CATÁLOGOS COVID-19 MÉXICO
# ==========================

catalogos = {

    'ORIGEN': {
        1: 'USMER',
        2: 'FUERA DE USMER',
        99: 'NO ESPECIFICADO'
    },

    'SECTOR': {
        1: 'CRUZ ROJA',
        2: 'DIF',
        3: 'ESTATAL',
        4: 'IMSS',
        5: 'IMSS-BIENESTAR',
        6: 'ISSSTE',
        7: 'MUNICIPAL',
        8: 'PEMEX',
        9: 'PRIVADA',
        10: 'SEDENA',
        11: 'SEMAR',
        12: 'SSA',
        13: 'UNIVERSITARIO',
        14: 'CIJ',
        15: 'IMSS BIENESTAR OPD',
        99: 'NO ESPECIFICADO'
    },

    'SEXO': {
        1: 'MUJER',
        2: 'HOMBRE',
        99: 'NO ESPECIFICADO'
    },

    'TIPO_PACIENTE': {
        1: 'AMBULATORIO',
        2: 'HOSPITALIZADO',
        99: 'NO ESPECIFICADO'
    },

    'SI_NO': {
        1: 'SI',
        2: 'NO',
        97: 'NO APLICA',
        98: 'SE IGNORA',
        99: 'NO ESPECIFICADO'
    },

    'CLASIFICACION_FINAL': {
        1: 'CASO COVID CONFIRMADO',
        2: 'CASO COVID CONFIRMADO',
        3: 'CASO COVID CONFIRMADO',
        4: 'INVALIDADO POR LABORATORIO',
        5: 'NO REALIZADO POR LABORATORIO',
        6: 'CASO SOSPECHOSO',
        7: 'NEGATIVO A COVID',
        99: 'NO ESPECIFICADO'
    }
}

# ==========================
# VARIABLES SI/NO
# ==========================

variables_si_no = [
    'INTUBADO',
    'NEUMONIA',
    'EMBARAZO',
    'DIABETES',
    'EPOC',
    'ASMA',
    'INMUSUPR',
    'HIPERTENSION',
    'OTRA_COM',
    'CARDIOVASCULAR',
    'OBESIDAD',
    'RENAL_CRONICA',
    'TABAQUISMO',
    'OTRO_CASO',
    'TOMA_MUESTRA_LAB',
    'TOMA_MUESTRA_ANTIGENO',
    'UCI'
]
entidades = {
    1: 'AGUASCALIENTES',
    2: 'BAJA CALIFORNIA',
    3: 'BAJA CALIFORNIA SUR',
    4: 'CAMPECHE',
    5: 'COAHUILA',
    6: 'COLIMA',
    7: 'CHIAPAS',
    8: 'CHIHUAHUA',
    9: 'CIUDAD DE MEXICO',
    10: 'DURANGO',
    11: 'GUANAJUATO',
    12: 'GUERRERO',
    13: 'HIDALGO',
    14: 'JALISCO',
    15: 'MEXICO',
    16: 'MICHOACAN',
    17: 'MORELOS',
    18: 'NAYARIT',
    19: 'NUEVO LEON',
    20: 'OAXACA',
    21: 'PUEBLA',
    22: 'QUERETARO',
    23: 'QUINTANA ROO',
    24: 'SAN LUIS POTOSI',
    25: 'SINALOA',
    26: 'SONORA',
    27: 'TABASCO',
    28: 'TAMAULIPAS',
    29: 'TLAXCALA',
    30: 'VERACRUZ',
    31: 'YUCATAN',
    32: 'ZACATECAS',
    36: 'ESTADOS UNIDOS',
    97: 'NO APLICA',
    98: 'SE IGNORA',
    99: 'NO ESPECIFICADO'
}

if 'NACIONALIDAD' in df_final.columns:
    df_final['NACIONALIDAD'] = df_final['NACIONALIDAD'].replace({
        1: 'MEXICANA',
        2: 'EXTRANJERA',
        99: 'NO ESPECIFICADO'
    })

for col in ['ENTIDAD_NAC', 'ENTIDAD_RES', 'ENTIDAD_UM']:
    if col in df_final.columns:
        df_final[col] = df_final[col].replace(entidades)

resultado_lab = {
    1: "POSITIVO A SARS-COV-2",
    2: "NO POSITIVO A SARS-COV-2",
    3: "RESULTADO PENDIENTE",
    4: "RESULTADO NO ADECUADO",
    97: "NO APLICA",
    99: "NO ESPECIFICADO"
}

if "RESULTADO_LAB" in df_final.columns:
    df_final["RESULTADO_LAB"] = (
        df_final["RESULTADO_LAB"]
        .replace(resultado_lab)
    )
if "INDIGENA" in df_final.columns:
    df_final["INDIGENA"] = (
        df_final["INDIGENA"]
        .replace(catalogos["SI_NO"])
    )

if "HABLA_LENGUA_INDIG" in df_final.columns:
    df_final["HABLA_LENGUA_INDIG"] = (
        df_final["HABLA_LENGUA_INDIG"]
        .replace(catalogos["SI_NO"])
    )

if "MIGRANTE" in df_final.columns:
    df_final["MIGRANTE"] = (
        df_final["MIGRANTE"]
        .replace(catalogos["SI_NO"])
    )
resultado_antigeno = {
    1: "POSITIVO A SARS-COV-2",
    2: "NO POSITIVO A SARS-COV-2",
    97: "NO APLICA",
    99: "NO ESPECIFICADO"
}

if "RESULTADO_ANTIGENO" in df_final.columns:
    df_final["RESULTADO_ANTIGENO"] = (
        df_final["RESULTADO_ANTIGENO"]
        .replace(resultado_antigeno)
    )

print(
    df_final["PAIS_ORIGEN"]
    .value_counts(dropna=False)
)
if "PAIS_ORIGEN" in df_final.columns:

    df_final["PAIS_ORIGEN"] = (
        df_final["PAIS_ORIGEN"]
        .replace({
            "97": "NO APLICA",
            "98": "SE IGNORA",
            "99": "NO ESPECIFICADO",
            97: "NO APLICA",
            98: "SE IGNORA",
            99: "NO ESPECIFICADO"
        })
    )
# ==========================
# CONVERSIÓN
# ==========================
print(
    sorted(
        df_final["MUNICIPIO_RES"]
        .dropna()
        .unique()
    )
)

df_final["FECHA_DEF"] = pd.to_datetime(
    df_final["FECHA_DEF"].replace("9999-99-99", pd.NA),
    errors="coerce"
)

for columna, mapa in catalogos.items():
    if columna in df_final.columns:
        df_final[columna] = df_final[columna].replace(mapa)

for columna in variables_si_no:
    if columna in df_final.columns:
        df_final[columna] = df_final[columna].replace(
            catalogos['SI_NO']
        )

print("Catálogos convertidos correctamente.")

# Guardar resultado
df_final.to_csv(
    archivo_salida,
    index=False,
    encoding='utf-8-sig'
)
clasificacion_final_covid = {
    1: "CASO DE COVID-19 CONFIRMADO POR ASOCIACION CLINICA EPIDEMIOLOGICA",
    2: "CASO DE COVID-19 CONFIRMADO POR COMITE DE DICTAMINACION",
    3: "CASO DE SARS-COV-2 CONFIRMADO",
    4: "INVALIDO POR LABORATORIO",
    5: "NO REALIZADO POR LABORATORIO",
    6: "CASO SOSPECHOSO",
    7: "NEGATIVO A SARS-COV-2"
}
if "CLASIFICACION_FINAL_COVID" in df_final.columns:
    df_final["CLASIFICACION_FINAL_COVID"] = (
        df_final["CLASIFICACION_FINAL_COVID"]
        .replace(clasificacion_final_covid)
    )

print(
    df_final["CLASIFICACION_FINAL_COVID"]
    .value_counts(dropna=False)
)
print(
    df_final["RESULTADO_PCR"]
    .value_counts(dropna=False)
)

print(
    df_final["RESULTADO_PCR_COINFECCION"]
    .value_counts(dropna=False)
)
print("\nProceso terminado.")
print(f"Archivo generado: {archivo_salida}")
print("\nColumnas aún numéricas:")

for col in df_final.columns:

    if str(df_final[col].dtype) in [
        "int64",
        "float64",
        "Int64"
    ]:

        print(
            f"{col}: "
            f"{df_final[col].nunique()} valores únicos"
        )

print("\nPosibles columnas sin catalogar:\n")

for col in df_final.columns:

    if df_final[col].dtype != "object":

        valores = df_final[col].dropna().unique()

        if len(valores) <= 120:

            print(
                f"{col}: "
                f"{sorted(valores)[:20]}"
            )

# ==========================
# MUNICIPIOS DE RESIDENCIA
# ==========================

if (
    "MUNICIPIO_RES" in df_final.columns and
    "ENTIDAD_RES" in df_final.columns
):

    municipios = pd.read_csv(
        "Muni.csv",
        dtype=str,
        encoding="utf-8"
    )

    municipios["CLAVE_ENTIDAD"] = (
        municipios["CLAVE_ENTIDAD"]
        .str.zfill(2)
    )

    municipios["CLAVE_MUNICIPIO"] = (
        municipios["CLAVE_MUNICIPIO"]
        .str.zfill(3)
    )

    municipios["CLAVE"] = (
        municipios["CLAVE_ENTIDAD"]
        + municipios["CLAVE_MUNICIPIO"]
    )

    dic_municipios = dict(
        zip(
            municipios["CLAVE"],
            municipios["MUNICIPIO"]
        )
    )

    df_final["CLAVE_MUN"] = (
        df_final["ENTIDAD_RES"]
        .astype(int)
        .astype(str)
        .str.zfill(2)
        +
        df_final["MUNICIPIO_RES"]
        .astype(int)
        .astype(str)
        .str.zfill(3)
    )

    df_final["MUNICIPIO_RES"] = (
        df_final["CLAVE_MUN"]
        .map(dic_municipios)
    )

    df_final.drop(
        columns=["CLAVE_MUN"],
        inplace=True
    )

    print("Municipios convertidos correctamente.")

for col in ['ENTIDAD_NAC', 'ENTIDAD_RES', 'ENTIDAD_UM']:
    if col in df_final.columns:
        df_final[col] = df_final[col].replace(entidades)