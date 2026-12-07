# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
Estudiante: Juan Daniel Flórez Serrano
"""

# ----------------------------------------------------------------------
# Constantes de la lógica de negocio (umbrales)
# ----------------------------------------------------------------------
DURACION_ALTA = 180   # segundos: "Alto" exige duración MAYOR a este valor
CLICS_ALTOS = 8       # "Alto" exige clics MAYORES a este valor
DURACION_BAJA = 60    # segundos: "Bajo" si duración MENOR a este valor
CLICS_BAJOS = 3       # "Bajo" si clics MENORES a este valor

# ----------------------------------------------------------------------
# Matriz de datos iniciales
# Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
# ----------------------------------------------------------------------
sesiones = [
    [101, 200, 10],   # Alto
    [102, 45, 12],    # Bajo  (duración < 60)
    [103, 120, 5],    # Medio
    [104, 300, 2],    # Bajo  (clics < 3)
    [105, 180, 9],    # Medio (180 no es > 180: caso límite)
    [106, 90, 8],     # Medio (8 no es > 8: caso límite)
    [107, 60, 3],     # Medio (60 no es < 60 y 3 no es < 3: caso límite)
    [108, 250, 15],   # Alto
]


# ----------------------------------------------------------------------
# Módulo (función): clasificación de compromiso de UNA sesión
# ----------------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Retorna "Alto", "Medio" o "Bajo" según la duración y los clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ----------------------------------------------------------------------
# Módulo (procedimiento): recorre la matriz y muestra el informe
# ----------------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre la matriz, clasifica cada sesión e imprime el informe."""
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-" * 40)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        conteo[clasificacion] += 1

        print(f"{id_cliente:<15}{clasificacion:<15}")

    print("-" * 40)
    print(f"Total de sesiones analizadas: {len(matriz)}")
    for nivel in ("Alto", "Medio", "Bajo"):
        print(f"  Compromiso {nivel}: {conteo[nivel]}")
    print("=" * 40)


# ----------------------------------------------------------------------
# Programa principal
# ----------------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(sesiones)
