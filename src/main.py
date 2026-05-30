import pandas as pd
import random
from collections import Counter


def calcular_probabilidades(equipo1, equipo2):
    fuerza1 = equipo1["fuerza"]
    fuerza2 = equipo2["fuerza"]

    diferencia = fuerza1 - fuerza2

    if diferencia >= 25:
        prob1 = 0.88
        empate = 0.10
        prob2 = 0.02
    elif diferencia >= 18:
        prob1 = 0.82
        empate = 0.13
        prob2 = 0.05
    elif diferencia >= 12:
        prob1 = 0.75
        empate = 0.17
        prob2 = 0.08
    elif diferencia >= 8:
        prob1 = 0.68
        empate = 0.20
        prob2 = 0.12
    elif diferencia >= 4:
        prob1 = 0.55
        empate = 0.25
        prob2 = 0.20
    elif diferencia > -4:
        prob1 = 0.37
        empate = 0.26
        prob2 = 0.37
    elif diferencia > -8:
        prob1 = 0.20
        empate = 0.25
        prob2 = 0.55
    elif diferencia > -12:
        prob1 = 0.12
        empate = 0.20
        prob2 = 0.68
    elif diferencia > -18:
        prob1 = 0.08
        empate = 0.17
        prob2 = 0.75
    elif diferencia > -25:
        prob1 = 0.05
        empate = 0.13
        prob2 = 0.82
    else:
        prob1 = 0.02
        empate = 0.10
        prob2 = 0.88

    return prob1, empate, prob2


def fuerza_eliminacion(equipo):
    fuerza = equipo["fuerza"]

    if fuerza >= 92:
        fuerza = fuerza + 14
    elif fuerza >= 90:
        fuerza = fuerza + 12
    elif fuerza >= 88:
        fuerza = fuerza + 9
    elif fuerza >= 85:
        fuerza = fuerza + 6
    elif fuerza >= 80:
        fuerza = fuerza + 2
    elif fuerza < 70:
        fuerza = fuerza - 8
    elif fuerza < 78:
        fuerza = fuerza - 5

    return fuerza


def generar_marcador(resultado):
    if resultado == "gana1":
        return random.choice([(1, 0), (2, 0), (2, 1), (3, 1), (3, 0)])

    if resultado == "gana2":
        return random.choice([(0, 1), (0, 2), (1, 2), (1, 3), (0, 3)])

    return random.choice([(0, 0), (1, 1), (1, 1), (2, 2)])


def simular_partido_grupo(equipo1, equipo2):
    prob1, empate, prob2 = calcular_probabilidades(equipo1, equipo2)

    resultado = random.choices(
        ["gana1", "empate", "gana2"],
        weights=[prob1, empate, prob2],
        k=1
    )[0]

    return generar_marcador(resultado)


def simular_partido_eliminacion(equipo1, equipo2):
    fuerza1 = fuerza_eliminacion(equipo1)
    fuerza2 = fuerza_eliminacion(equipo2)

    prob1 = fuerza1 ** 6 / (fuerza1 ** 6 + fuerza2 ** 6)
    prob2 = fuerza2 ** 6 / (fuerza1 ** 6 + fuerza2 ** 6)

    diferencia = abs(fuerza1 - fuerza2)

    if fuerza1 > fuerza2:
        if diferencia >= 25:
            prob1 = 0.97
            prob2 = 0.03
        elif diferencia >= 18:
            prob1 = 0.93
            prob2 = 0.07
        elif diferencia >= 12:
            prob1 = 0.86
            prob2 = 0.14
        elif diferencia >= 8:
            prob1 = 0.75
            prob2 = 0.25

    if fuerza2 > fuerza1:
        if diferencia >= 25:
            prob2 = 0.97
            prob1 = 0.03
        elif diferencia >= 18:
            prob2 = 0.93
            prob1 = 0.07
        elif diferencia >= 12:
            prob2 = 0.86
            prob1 = 0.14
        elif diferencia >= 8:
            prob2 = 0.75
            prob1 = 0.25

    ganador = random.choices(
        ["equipo1", "equipo2"],
        weights=[prob1, prob2],
        k=1
    )[0]

    if ganador == "equipo1":
        marcador = random.choice([(1, 0), (2, 0), (2, 1), (3, 1), (1, 1)])
        return equipo1, equipo2, marcador

    marcador = random.choice([(0, 1), (0, 2), (1, 2), (1, 3), (1, 1)])
    return equipo2, equipo1, marcador


def crear_tabla(equipos):
    tabla = {}

    for equipo in equipos:
        tabla[equipo["seleccion"]] = {
            "pts": 0,
            "pj": 0,
            "pg": 0,
            "pe": 0,
            "pp": 0,
            "gf": 0,
            "gc": 0,
            "dg": 0,
            "grupo": equipo["grupo"],
            "fuerza": equipo["fuerza"],
            "ataque": equipo["ataque"],
            "defensa": equipo["defensa"]
        }

    return tabla


def actualizar_tabla(tabla, equipo1, equipo2, goles1, goles2):
    nombre1 = equipo1["seleccion"]
    nombre2 = equipo2["seleccion"]

    tabla[nombre1]["pj"] += 1
    tabla[nombre2]["pj"] += 1

    tabla[nombre1]["gf"] += goles1
    tabla[nombre1]["gc"] += goles2

    tabla[nombre2]["gf"] += goles2
    tabla[nombre2]["gc"] += goles1

    if goles1 > goles2:
        tabla[nombre1]["pts"] += 3
        tabla[nombre1]["pg"] += 1
        tabla[nombre2]["pp"] += 1
    elif goles2 > goles1:
        tabla[nombre2]["pts"] += 3
        tabla[nombre2]["pg"] += 1
        tabla[nombre1]["pp"] += 1
    else:
        tabla[nombre1]["pts"] += 1
        tabla[nombre2]["pts"] += 1
        tabla[nombre1]["pe"] += 1
        tabla[nombre2]["pe"] += 1

    tabla[nombre1]["dg"] = tabla[nombre1]["gf"] - tabla[nombre1]["gc"]
    tabla[nombre2]["dg"] = tabla[nombre2]["gf"] - tabla[nombre2]["gc"]


def ordenar_tabla(tabla):
    return sorted(
        tabla.items(),
        key=lambda x: (x[1]["pts"], x[1]["dg"], x[1]["gf"], x[1]["fuerza"]),
        reverse=True
    )


def convertir_clasificado(equipo, datos, posicion):
    return {
        "seleccion": equipo,
        "grupo": datos["grupo"],
        "pts": datos["pts"],
        "dg": datos["dg"],
        "gf": datos["gf"],
        "fuerza": datos["fuerza"],
        "ataque": datos["ataque"],
        "defensa": datos["defensa"],
        "posicion_grupo": posicion
    }


def simular_grupo(nombre_grupo, equipos, imprimir):
    if imprimir:
        print("\n==============================")
        print("GRUPO", nombre_grupo)
        print("==============================")

    tabla = crear_tabla(equipos)

    for i in range(len(equipos)):
        for j in range(i + 1, len(equipos)):
            equipo1 = equipos[i]
            equipo2 = equipos[j]

            goles1, goles2 = simular_partido_grupo(equipo1, equipo2)

            if imprimir:
                print(equipo1["seleccion"], goles1, "-", goles2, equipo2["seleccion"])

            actualizar_tabla(tabla, equipo1, equipo2, goles1, goles2)

    tabla_ordenada = ordenar_tabla(tabla)

    if imprimir:
        print("\nTabla final Grupo", nombre_grupo)
        print("Equipo | PTS | PJ | PG | PE | PP | GF | GC | DG")

        for equipo, datos in tabla_ordenada:
            print(
                equipo,
                "|", datos["pts"],
                "|", datos["pj"],
                "|", datos["pg"],
                "|", datos["pe"],
                "|", datos["pp"],
                "|", datos["gf"],
                "|", datos["gc"],
                "|", datos["dg"]
            )

    primero = convertir_clasificado(tabla_ordenada[0][0], tabla_ordenada[0][1], 1)
    segundo = convertir_clasificado(tabla_ordenada[1][0], tabla_ordenada[1][1], 2)
    tercero = convertir_clasificado(tabla_ordenada[2][0], tabla_ordenada[2][1], 3)

    return primero, segundo, tercero


def crear_cruces_por_extremos(equipos):
    cruces = []

    for i in range(len(equipos) // 2):
        cruces.append((equipos[i], equipos[len(equipos) - 1 - i]))

    return cruces


def crear_cruces_seguidos(equipos):
    cruces = []

    for i in range(0, len(equipos), 2):
        cruces.append((equipos[i], equipos[i + 1]))

    return cruces


def simular_ronda(nombre_ronda, cruces, imprimir):
    if imprimir:
        print("\n==============================")
        print(nombre_ronda)
        print("==============================")

    ganadores = []
    perdedores = []

    for equipo1, equipo2 in cruces:
        ganador, perdedor, marcador = simular_partido_eliminacion(equipo1, equipo2)

        goles1 = marcador[0]
        goles2 = marcador[1]

        if imprimir:
            if goles1 == goles2:
                print(
                    equipo1["seleccion"], goles1, "-", goles2, equipo2["seleccion"],
                    "| Gana por penales:", ganador["seleccion"]
                )
            else:
                print(
                    equipo1["seleccion"], goles1, "-", goles2, equipo2["seleccion"],
                    "| Clasifica:", ganador["seleccion"]
                )

        ganadores.append(ganador)
        perdedores.append(perdedor)

    return ganadores, perdedores


def mostrar_clasificados(clasificados):
    print("\n==============================")
    print("CLASIFICADOS A RONDA DE 32")
    print("==============================")

    contador = 1

    for equipo in clasificados:
        print(
            contador,
            equipo["seleccion"],
            "- Grupo", equipo["grupo"],
            "- Pos:", equipo["posicion_grupo"],
            "- PTS:", equipo["pts"],
            "- DG:", equipo["dg"]
        )
        contador += 1


def simular_mundial(datos, imprimir):
    primeros = []
    segundos = []
    terceros = []

    grupos = datos["grupo"].unique()

    for grupo in grupos:
        datos_grupo = datos[datos["grupo"] == grupo]
        equipos = datos_grupo.to_dict("records")

        primero, segundo, tercero = simular_grupo(grupo, equipos, imprimir)

        primeros.append(primero)
        segundos.append(segundo)
        terceros.append(tercero)

    mejores_terceros = sorted(
        terceros,
        key=lambda x: (x["pts"], x["dg"], x["gf"], x["fuerza"]),
        reverse=True
    )[:8]

    clasificados = primeros + segundos + mejores_terceros

    clasificados_ordenados = sorted(
        clasificados,
        key=lambda x: (x["posicion_grupo"], -x["pts"], -x["dg"], -x["gf"], -x["fuerza"])
    )

    if imprimir:
        mostrar_clasificados(clasificados_ordenados)

    cruces_32 = crear_cruces_por_extremos(clasificados_ordenados)
    ganadores_32, perdedores_32 = simular_ronda("RONDA DE 32", cruces_32, imprimir)

    cruces_octavos = crear_cruces_seguidos(ganadores_32)
    ganadores_octavos, perdedores_octavos = simular_ronda("OCTAVOS DE FINAL", cruces_octavos, imprimir)

    cruces_cuartos = crear_cruces_seguidos(ganadores_octavos)
    ganadores_cuartos, perdedores_cuartos = simular_ronda("CUARTOS DE FINAL", cruces_cuartos, imprimir)

    cruces_semifinal = crear_cruces_seguidos(ganadores_cuartos)
    finalistas, perdedores_semifinal = simular_ronda("SEMIFINALES", cruces_semifinal, imprimir)

    cruces_tercer_lugar = [(perdedores_semifinal[0], perdedores_semifinal[1])]
    tercer_lugar_lista, cuarto_lugar_lista = simular_ronda("PARTIDO POR TERCER LUGAR", cruces_tercer_lugar, imprimir)

    cruces_final = [(finalistas[0], finalistas[1])]
    campeon_lista, subcampeon_lista = simular_ronda("FINAL", cruces_final, imprimir)

    campeon = campeon_lista[0]
    subcampeon = subcampeon_lista[0]
    tercer_lugar = tercer_lugar_lista[0]
    cuarto_lugar = cuarto_lugar_lista[0]

    if imprimir:
        print("\n==============================")
        print("RESULTADO FINAL DEL MUNDIAL")
        print("==============================")
        print("Campeon:", campeon["seleccion"])
        print("Subcampeon:", subcampeon["seleccion"])
        print("Tercer lugar:", tercer_lugar["seleccion"])
        print("Cuarto lugar:", cuarto_lugar["seleccion"])

    return campeon["seleccion"], subcampeon["seleccion"], tercer_lugar["seleccion"], cuarto_lugar["seleccion"]


def ejecutar_montecarlo(datos, cantidad):
    campeones = Counter()
    subcampeones = Counter()
    terceros = Counter()
    cuartos = Counter()

    for i in range(cantidad):
        campeon, subcampeon, tercer_lugar, cuarto_lugar = simular_mundial(datos, False)

        campeones[campeon] += 1
        subcampeones[subcampeon] += 1
        terceros[tercer_lugar] += 1
        cuartos[cuarto_lugar] += 1

    print("\n==============================")
    print("RESULTADOS MONTE CARLO")
    print("==============================")
    print("Cantidad de simulaciones:", cantidad)

    print("\nProbabilidad de salir campeon")
    print("Equipo | Veces campeon | Probabilidad")

    for equipo, veces in campeones.most_common(15):
        probabilidad = veces / cantidad * 100
        print(equipo, "|", veces, "|", round(probabilidad, 2), "%")

    print("\nTop subcampeones")
    print("Equipo | Veces subcampeon")

    for equipo, veces in subcampeones.most_common(10):
        print(equipo, "|", veces)

    print("\nTop terceros lugares")
    print("Equipo | Veces tercer lugar")

    for equipo, veces in terceros.most_common(10):
        print(equipo, "|", veces)


def main():
    datos = pd.read_csv("data/selecciones.csv")

    print("SIMULADOR MUNDIAL 2026")
    print("1. Simular un Mundial completo")
    print("2. Simular Monte Carlo")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        simular_mundial(datos, True)
    elif opcion == "2":
        cantidad = int(input("Cuantas simulaciones quieres hacer: "))
        ejecutar_montecarlo(datos, cantidad)
    else:
        print("Opcion no valida")


main()