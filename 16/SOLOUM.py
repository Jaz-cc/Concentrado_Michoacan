import pandas as pd
from pathlib import Path

# Carpeta donde está el script
dir_actual = Path(__file__).resolve().parent

# Archivo de salida
archivo_salida = dir_actual / 'COVID19_MICHOACAN_SOLO_UM.csv'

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

        print(f"\n{'='*60}")
        print(f"Procesando: {nombre_archivo}")

        # Leer archivo
        df_año = pd.read_csv(ruta_input, low_memory=False)

        registros_originales = len(df_año)

        print(f"Registros originales: {registros_originales:,}")

        # Eliminar duplicados dentro del año
        df_año = df_año.drop_duplicates(subset=['ID_REGISTRO'])

        registros_sin_duplicados = len(df_año)

        print(
            f"Duplicados eliminados: "
            f"{registros_originales - registros_sin_duplicados:,}"
        )

        print(f"Registros después de eliminar duplicados: {registros_sin_duplicados:,}")

        # Conteos de control
        nac16 = (df_año['ENTIDAD_NAC'] == 16).sum()
        res16 = (df_año['ENTIDAD_RES'] == 16).sum()
        um16 = (df_año['ENTIDAD_UM'] == 16).sum()

        print(f"NAC = 16: {nac16:,}")
        print(f"RES = 16: {res16:,}")
        print(f"UM  = 16: {um16:,}")

        # SOLO UM (sin NAC=16 y sin RES=16)
        df_filtrado = df_año[
            (df_año['ENTIDAD_UM'] == 16) &
            (df_año['ENTIDAD_NAC'] != 16) &
            (df_año['ENTIDAD_RES'] != 16)
        ]

        print(f"Registros filtrados (SOLO UM): {len(df_filtrado):,}")

        dfs_filtrados.append(df_filtrado)

    else:
        print(f"No se encontró: {nombre_archivo}")

print("\n" + "=" * 60)
print("Uniendo todos los años...")

df_final = pd.concat(dfs_filtrados, ignore_index=True)

registros_antes = len(df_final)

print(f"Registros antes de eliminar duplicados globales: {registros_antes:,}")

# Eliminar duplicados globales por ID
df_final = df_final.drop_duplicates(subset=['ID_REGISTRO'])

registros_despues = len(df_final)

print(f"Duplicados globales eliminados: {registros_antes - registros_despues:,}")
print(f"Total final de registros: {registros_despues:,}")

# Guardar resultado
df_final.to_csv(
    archivo_salida,
    index=False,
    encoding='utf-8-sig'
)

print("\nProceso terminado.")
print(f"Archivo generado: {archivo_salida}") 