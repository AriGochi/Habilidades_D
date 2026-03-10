def analisis_materias(df):
    print("\n--- Índice de Reprobación por Materia ---")

    df["reprobado"] = df["calificacion"] < 6.0
    reprobacion = df.groupby("materia")["reprobado"].mean() * 100
    reprobacion = reprobacion.sort_values(ascending=False)

    print(reprobacion.round(2))