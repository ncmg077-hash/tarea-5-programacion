
# ==========================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes
# ==========================================================

# Matriz con los datos de las sesiones:
# [ID del cliente, duracion en segundos, numero de clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 40, 5],
    ["C003", 120, 6],
    ["C004", 200, 4],
    ["C005", 45, 2]
]


# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion principal para mostrar el informe
def generar_informe(matriz):

    print("\n==============================================")
    print("     INFORME DE COMPROMISO DE CLIENTES")
    print("==============================================")

    print("{:<12} {:<18} {:<12}".format(
        "ID CLIENTE", "DURACION (SEG)", "CLASIFICACION"
    ))

    print("----------------------------------------------")

    # Recorrer la matriz y clasificar cada sesion
    for sesion in matriz:

        identificacion = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print("{:<12} {:<18} {:<12}".format(
            identificacion, duracion, clasificacion
        ))

    print("==============================================")


# Programa principal
generar_informe(sesiones)
