import pandas as pd

def cargar_archivos(rutas):
    lista_df = []

    for ruta in rutas:
        df_temp = pd.read_csv(ruta)
        lista_df.append(df_temp)

    df = pd.concat(lista_df, ignore_index=True)
    df = df.sort_values(by=["año", "semestre"])

    return df