from utils import cargar_archivos
from modulos.materias import analisis_materias
from modulos.carreras import analisis_carreras
from modulos.tendencias import analisis_tendencias
from modulos.riesgos import analisis_riesgo

import os

def menu():
    print("\n===== SISTEMA DE ANÁLISIS ACADÉMICO =====")
    print("1. Materias con mayor reprobación")
    print("2. Promedio por carrera")
    print("3. Tendencia por semestre")
    print("4. Riesgo académico por semestre")
    print("5. Salir")

def aplicar_filtros(df):
    print("\n--- Filtros Disponibles ---")

    año = input("Ingrese año (o presione Enter para todos): ")
    carrera = input("Ingrese carrera (o Enter para todas): ")
    semestre = input("Ingrese semestre (o Enter para todos): ")

    if año:
        df = df[df["año"] == int(año)]

    if carrera:
        df = df[df["carrera"] == carrera]

    if semestre:
        df = df[df["semestre"] == int(semestre)]

    return df

def main():

    print("Ingrese las rutas de los archivos CSV separadas por coma:")
    rutas_input = input("Ejemplo: archivo1.csv, archivo2.csv\n")

    rutas = [ruta.strip() for ruta in rutas_input.split(",")]

    df = cargar_archivos(rutas)

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "5":
            print("Saliendo del sistema...")
            break

        df_filtrado = aplicar_filtros(df)

        if opcion == "1":
            analisis_materias(df_filtrado)

        elif opcion == "2":
            analisis_carreras(df_filtrado)

        elif opcion == "3":
            analisis_tendencias(df_filtrado)

        elif opcion == "4":
            analisis_riesgo(df_filtrado)

        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()