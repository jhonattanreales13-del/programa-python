# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana

Descripción:
    A partir de una matriz con las horas trabajadas de lunes a viernes por
    cada recurso, el programa calcula el total semanal y clasifica la
    jornada laboral:
        - Total > 40 horas  -> "Sobretiempo"
        - Total <= 40 horas -> "Horario estándar"
"""

# Constante de negocio: umbral de horas semanales
UMBRAL_HORAS = 40


def calcular_total_y_jornada(fila):
    """
    Recibe una fila de la matriz con el formato:
        [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    Retorna una tupla (total_horas, clasificacion).
    """
    total = 0
    # Se recorren solo las horas (posición 1 en adelante), omitiendo el nombre
    for i in range(1, len(fila)):
        total += fila[i]

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 60)
    print("INFORME DE HORAS TRABAJADAS SEMANALES")
    print("=" * 60)
    print(f"{'Recurso':<12}{'Total horas':<14}{'Clasificación'}")
    print("-" * 60)

    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = calcular_total_y_jornada(fila)
        print(f"{nombre:<12}{total:<14}{clasificacion}")

    print("=" * 60)


def main():
    # Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos",  8, 8, 9, 8, 9],     # 42 horas -> Sobretiempo
        ["Laura",   8, 8, 8, 8, 8],     # 40 horas -> Horario estándar (límite)
        ["Andrés",  7, 8, 6, 8, 7],     # 36 horas -> Horario estándar
        ["Marcela", 10, 9, 9, 10, 8],   # 46 horas -> Sobretiempo
    ]

    mostrar_informe(matriz_horas)


if __name__ == "__main__":
    main()
