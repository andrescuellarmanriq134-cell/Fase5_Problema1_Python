# Fase 5 - Evaluación Final POA

# Problema 1: Compromiso de clientes

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

def mostrar_informe(matriz_sesiones):

    print("\n===== INFORME DE COMPROMISO =====")
    print("ID del cliente | Nivel de compromiso")
    print("-----------------------------------")

    for sesion in matriz_sesiones:

        identificador = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print(identificador, "|", nivel)

def main():

    sesiones = [
        [1001, 240, 12],
        [1002, 45, 5],
        [1003, 120, 6],
        [1004, 200, 4],
        [1005, 50, 2]
    ]

    mostrar_informe(sesiones)

if __name__ == "__main__":
    main()