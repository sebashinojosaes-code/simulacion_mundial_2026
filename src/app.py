import streamlit as st
import pandas as pd
import random
from collections import Counter


st.set_page_config(
    page_title="Simulador Mundial 2026",
    page_icon="⚽",
    layout="wide"
)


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


def simular_grupo(nombre_grupo, equipos):
    tabla = crear_tabla(equipos)
    partidos = []

    for i in range(len(equipos)):
        for j in range(i + 1, len(equipos)):
            equipo1 = equipos[i]
            equipo2 = equipos[j]

            goles1, goles2 = simular_partido_grupo(equipo1, equipo2)

            partidos.append({
                "Equipo 1": equipo1["seleccion"],
                "Goles 1": goles1,
                "Goles 2": goles2,
                "Equipo 2": equipo2["seleccion"],
                "Resultado": str(goles1) + " - " + str(goles2)
            })

            actualizar_tabla(tabla, equipo1, equipo2, goles1, goles2)

    tabla_ordenada = ordenar_tabla(tabla)

    tabla_final = []

    for equipo, datos in tabla_ordenada:
        tabla_final.append({
            "Equipo": equipo,
            "PTS": datos["pts"],
            "PJ": datos["pj"],
            "PG": datos["pg"],
            "PE": datos["pe"],
            "PP": datos["pp"],
            "GF": datos["gf"],
            "GC": datos["gc"],
            "DG": datos["dg"]
        })

    primero = convertir_clasificado(tabla_ordenada[0][0], tabla_ordenada[0][1], 1)
    segundo = convertir_clasificado(tabla_ordenada[1][0], tabla_ordenada[1][1], 2)
    tercero = convertir_clasificado(tabla_ordenada[2][0], tabla_ordenada[2][1], 3)

    return {
        "grupo": nombre_grupo,
        "partidos": partidos,
        "tabla": tabla_final,
        "primero": primero,
        "segundo": segundo,
        "tercero": tercero
    }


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


def simular_ronda(nombre_ronda, cruces):
    partidos = []
    ganadores = []
    perdedores = []

    for equipo1, equipo2 in cruces:
        ganador, perdedor, marcador = simular_partido_eliminacion(equipo1, equipo2)

        goles1 = marcador[0]
        goles2 = marcador[1]

        definicion = "Tiempo regular"

        if goles1 == goles2:
            definicion = "Penales"

        partidos.append({
            "Equipo 1": equipo1["seleccion"],
            "Marcador": str(goles1) + " - " + str(goles2),
            "Equipo 2": equipo2["seleccion"],
            "Ganador": ganador["seleccion"],
            "Definición": definicion
        })

        ganadores.append(ganador)
        perdedores.append(perdedor)

    return ganadores, perdedores, partidos


def simular_mundial(datos):
    primeros = []
    segundos = []
    terceros = []
    grupos_resultado = {}

    grupos = datos["grupo"].unique()

    for grupo in grupos:
        datos_grupo = datos[datos["grupo"] == grupo]
        equipos = datos_grupo.to_dict("records")

        resultado_grupo = simular_grupo(grupo, equipos)

        grupos_resultado[grupo] = resultado_grupo

        primeros.append(resultado_grupo["primero"])
        segundos.append(resultado_grupo["segundo"])
        terceros.append(resultado_grupo["tercero"])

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

    rondas = {}

    cruces_32 = crear_cruces_por_extremos(clasificados_ordenados)
    ganadores_32, perdedores_32, partidos_32 = simular_ronda("Ronda de 32", cruces_32)
    rondas["Ronda de 32"] = partidos_32

    cruces_octavos = crear_cruces_seguidos(ganadores_32)
    ganadores_octavos, perdedores_octavos, partidos_octavos = simular_ronda("Octavos de final", cruces_octavos)
    rondas["Octavos de final"] = partidos_octavos

    cruces_cuartos = crear_cruces_seguidos(ganadores_octavos)
    ganadores_cuartos, perdedores_cuartos, partidos_cuartos = simular_ronda("Cuartos de final", cruces_cuartos)
    rondas["Cuartos de final"] = partidos_cuartos

    cruces_semifinal = crear_cruces_seguidos(ganadores_cuartos)
    finalistas, perdedores_semifinal, partidos_semifinal = simular_ronda("Semifinales", cruces_semifinal)
    rondas["Semifinales"] = partidos_semifinal

    cruces_tercer_lugar = [(perdedores_semifinal[0], perdedores_semifinal[1])]
    tercer_lugar_lista, cuarto_lugar_lista, partido_tercer_lugar = simular_ronda("Tercer lugar", cruces_tercer_lugar)
    rondas["Tercer lugar"] = partido_tercer_lugar

    cruces_final = [(finalistas[0], finalistas[1])]
    campeon_lista, subcampeon_lista, partido_final = simular_ronda("Final", cruces_final)
    rondas["Final"] = partido_final

    resultado_final = {
        "Campeón": campeon_lista[0]["seleccion"],
        "Subcampeón": subcampeon_lista[0]["seleccion"],
        "Tercer lugar": tercer_lugar_lista[0]["seleccion"],
        "Cuarto lugar": cuarto_lugar_lista[0]["seleccion"]
    }

    return {
        "grupos": grupos_resultado,
        "clasificados": clasificados_ordenados,
        "rondas": rondas,
        "resultado_final": resultado_final
    }


def ejecutar_montecarlo(datos, cantidad):
    campeones = Counter()
    subcampeones = Counter()
    terceros = Counter()
    cuartos = Counter()

    barra = st.progress(0)

    for i in range(cantidad):
        resultado = simular_mundial(datos)

        campeones[resultado["resultado_final"]["Campeón"]] += 1
        subcampeones[resultado["resultado_final"]["Subcampeón"]] += 1
        terceros[resultado["resultado_final"]["Tercer lugar"]] += 1
        cuartos[resultado["resultado_final"]["Cuarto lugar"]] += 1

        barra.progress((i + 1) / cantidad)

    filas = []

    for equipo, veces in campeones.most_common():
        filas.append({
            "Equipo": equipo,
            "Veces campeón": veces,
            "Probabilidad (%)": round(veces / cantidad * 100, 2)
        })

    return pd.DataFrame(filas)


def cargar_datos():
    return pd.read_csv("data/selecciones.csv")

def mostrar_dataframe(datos):
    df = pd.DataFrame(datos)
    df.index = df.index + 1
    st.dataframe(df, use_container_width=True)

datos = cargar_datos()

st.sidebar.title("Menú")
pagina = st.sidebar.radio(
    "Selecciona una página",
    [
        "Simular Mundial",
        "Fase de grupos",
        "Llaves eliminatorias",
        "Monte Carlo",
        "Metodología"
    ]
)

st.title("⚽ Simulador Mundial 2026")

if "resultado" not in st.session_state:
    st.session_state["resultado"] = None


if pagina == "Simular Mundial":
    st.subheader("Simulación de una corrida completa")

    st.write(
        "Presiona el botón para simular un Mundial completo. "
        "El programa calculará fase de grupos, clasificados, llaves, final y campeón."
    )

    if st.button("Simular Mundial 2026"):
        st.session_state["resultado"] = simular_mundial(datos)
        st.success("Simulación realizada correctamente")

    if st.session_state["resultado"] is not None:
        resultado_final = st.session_state["resultado"]["resultado_final"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Campeón", resultado_final["Campeón"])
        col2.metric("Subcampeón", resultado_final["Subcampeón"])
        col3.metric("Tercer lugar", resultado_final["Tercer lugar"])
        col4.metric("Cuarto lugar", resultado_final["Cuarto lugar"])

        st.info("Ahora puedes ir a Fase de grupos o Llaves eliminatorias para ver el detalle de esta misma simulación.")


elif pagina == "Fase de grupos":
    st.subheader("Fase de grupos")

    if st.session_state["resultado"] is None:
        st.warning("Primero debes simular un Mundial en la página 'Simular Mundial'.")
    else:
        grupos = st.session_state["resultado"]["grupos"]

        for nombre_grupo, datos_grupo in grupos.items():
            with st.expander("Grupo " + str(nombre_grupo), expanded=False):
                st.write("Partidos simulados")
                mostrar_dataframe(datos_grupo["partidos"])

                st.write("Tabla final del grupo")
                mostrar_dataframe(datos_grupo["tabla"])


elif pagina == "Llaves eliminatorias":
    st.subheader("Llaves eliminatorias")

    if st.session_state["resultado"] is None:
        st.warning("Primero debes simular un Mundial en la página 'Simular Mundial'.")
    else:
        rondas = st.session_state["resultado"]["rondas"]

        for nombre_ronda, partidos in rondas.items():
            st.markdown("### " + nombre_ronda)
            mostrar_dataframe(partidos)


elif pagina == "Monte Carlo":
    st.subheader("Simulación Monte Carlo")

    st.write(
        "Aquí puedes repetir el Mundial muchas veces para estimar probabilidades de campeonato."
    )

    cantidad = st.number_input(
        "¿Cuántas simulaciones quieres hacer?",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100
    )

    if st.button("Ejecutar Monte Carlo"):
        resultados_mc = ejecutar_montecarlo(datos, int(cantidad))

        st.success("Simulación Monte Carlo finalizada")

        st.write("Tabla de probabilidades de campeón")
        resultados_mc.index = resultados_mc.index + 1
        st.dataframe(resultados_mc, use_container_width=True)

        st.write("Gráfico de barras")
        grafico = resultados_mc.head(15).set_index("Equipo")["Probabilidad (%)"]
        st.bar_chart(grafico)


elif pagina == "Metodología":
    st.subheader("Metodología de simulación")

    st.write(
        "El proyecto utiliza simulación Monte Carlo aplicada al Mundial 2026. "
        "Cada partido se representa como un evento aleatorio, pero no completamente al azar. "
        "El resultado depende de probabilidades ponderadas según la fuerza de cada selección."
    )

    st.markdown("### Variables utilizadas")

    st.write(
        "- Fuerza general de la selección\n"
        "- Ataque\n"
        "- Defensa\n"
        "- Grupo\n"
        "- Rendimiento estimado para fase eliminatoria"
    )

    st.markdown("### Relación con la materia")

    st.write(
        "Cada ejecución del programa representa una corrida de simulación. "
        "Cuando se ejecuta Monte Carlo, el Mundial se repite muchas veces para obtener "
        "frecuencias y probabilidades de campeonato. Por eso el modelo permite analizar "
        "escenarios posibles bajo incertidumbre."
    )