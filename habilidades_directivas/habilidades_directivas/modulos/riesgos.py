def analisis_riesgo(df):
    print("\n--- Análisis de Riesgo por Semestre ---")

    promedio_semestre = df.groupby("semestre")["calificacion"].mean()
    df["reprobado"] = df["calificacion"] < 6.0
    reprobacion_semestre = df.groupby("semestre")["reprobado"].mean() * 100

    resumen = promedio_semestre.to_frame(name="Promedio")
    resumen["% Reprobación"] = reprobacion_semestre

    print("\nResumen por semestre:")
    print(resumen.round(2))

    semestres_riesgo = resumen[
        (resumen["Promedio"] < 7.0) |
        (resumen["% Reprobación"] > 20)
    ]

    if len(semestres_riesgo) > 0:
        print("\n⚠ Semestres en posible riesgo:")
        print(semestres_riesgo.round(2))
    else:
        print("\nNo se detectaron semestres en riesgo.")