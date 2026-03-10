def analisis_carreras(df):
    print("\n--- Promedio General por Carrera ---")

    promedio = df.groupby("carrera")["calificacion"].mean()
    promedio = promedio.sort_values(ascending=False)

    print(promedio.round(2))