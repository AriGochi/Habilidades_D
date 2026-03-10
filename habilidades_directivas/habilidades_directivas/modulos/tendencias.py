def analisis_tendencias(df):
    print("\n--- Tendencia de Promedio por Semestre ---")

    tendencia = df.groupby("semestre")["calificacion"].mean()

    print(tendencia.round(2))