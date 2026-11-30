"""Motor del juego: carga los nodos de historia/ y decide cómo se avanza."""

import json
import os

from juego import inventario
from juego import estadisticas
from juego import recuerdos


def cargar_archivo(ruta: str) -> dict:
    """Lee un archivo de capítulo y regresa su contenido completo."""
    with open(ruta, "r", encoding="utf-8") as archivo:
        datos: dict = json.load(archivo)
    return datos


def archivos_de_historia(carpeta: str) -> list:
    """Regresa las rutas de todos los .json de la carpeta, en orden."""
    nombres: list = os.listdir(carpeta)
    nombres.sort()
    rutas: list = []
    for nombre in nombres:
        if nombre.endswith(".json"):
            rutas.append(os.path.join(carpeta, nombre))
    return rutas


def cargar_historia(carpeta: str) -> dict:
    """Lee todos los .json de la carpeta y junta sus nodos en un solo diccionario."""
    nodos: dict = {}
    for ruta in archivos_de_historia(carpeta):
        datos: dict = cargar_archivo(ruta)
        for nombre_nodo in datos["nodos"]:
            nodos[nombre_nodo] = datos["nodos"][nombre_nodo]
    return nodos


def cargar_capitulos(carpeta: str) -> dict:
    """Lee el número y el título de cada capítulo, para mostrarlos en pantalla."""
    capitulos: dict = {}
    for ruta in archivos_de_historia(carpeta):
        datos: dict = cargar_archivo(ruta)
        for nombre_nodo in datos["nodos"]:
            capitulos[nombre_nodo[:5]] = {"numero": datos["capitulo"], "titulo": datos["titulo"]}
    return capitulos


def nodo_actual(estado: dict, nodos: dict) -> dict:
    """Regresa el nodo en el que va el jugador."""
    return nodos[estado["nodo_actual"]]


def es_final(nodo: dict) -> bool:
    """True si el nodo es un final (tiene el campo "final")."""
    return "final" in nodo


def cumple_requisitos(opcion: dict, estado: dict) -> bool:
    """True si el jugador cumple todo lo que pide el "requiere" de la opción."""
    if "requiere" not in opcion:
        return True
    requiere: dict = opcion["requiere"]

    if "objetos" in requiere:
        for objeto in requiere["objetos"]:
            if not inventario.tiene_objeto(estado, objeto):
                return False

    if "estadisticas" in requiere:
        for nombre in requiere["estadisticas"]:
            minimo: int = requiere["estadisticas"][nombre]
            if not estadisticas.cumple_requisito(estado, nombre, minimo):
                return False

    if "recuerdos" in requiere:
        for recuerdo in requiere["recuerdos"]:
            if not recuerdos.tiene_recuerdo(estado, recuerdo):
                return False

    return True


def opciones_disponibles(nodo: dict, estado: dict) -> list:
    """Regresa solo las opciones cuyo "requiere" se cumple con el estado actual."""
    disponibles: list = []
    for opcion in nodo["opciones"]:
        if cumple_requisitos(opcion, estado):
            disponibles.append(opcion)
    return disponibles


def aplicar_efectos(opcion: dict, estado: dict) -> None:
    """Aplica los "efectos" de la opción elegida (objetos, estadísticas y recuerdos)."""
    if "efectos" not in opcion:
        return
    efectos: dict = opcion["efectos"]

    if "agregar_objetos" in efectos:
        for objeto in efectos["agregar_objetos"]:
            inventario.agregar_objeto(estado, objeto)

    if "quitar_objetos" in efectos:
        for objeto in efectos["quitar_objetos"]:
            inventario.quitar_objeto(estado, objeto)

    if "estadisticas" in efectos:
        for nombre in efectos["estadisticas"]:
            estadisticas.modificar(estado, nombre, efectos["estadisticas"][nombre])

    if "recordar" in efectos:
        for recuerdo in efectos["recordar"]:
            recuerdos.agregar_recuerdo(estado, recuerdo)


def es_revision(nodo: dict) -> bool:
    """True si el nodo es una revisión: no se muestra, solo decide a dónde se sigue
    según una estadística acumulada o un recuerdo (campo "revision")."""
    return "revision" in nodo


def es_desenlace(nodo: dict) -> bool:
    """True si el nodo es el desenlace: no se muestra, elige el final según las estadísticas."""
    return "desenlace" in nodo


def resolver_revision(nodo: dict, estado: dict) -> str:
    """Regresa el destino de una revisión: "si_cumple" si la estadística llega al mínimo
    (o si el jugador tiene el recuerdo), "si_no" si no."""
    revision: dict = nodo["revision"]
    if "recuerdo" in revision:
        cumple: bool = recuerdos.tiene_recuerdo(estado, revision["recuerdo"])
    else:
        cumple = estadisticas.cumple_requisito(estado, revision["estadistica"], revision["minimo"])

    if cumple:
        return revision["si_cumple"]
    else:
        return revision["si_no"]


def elegir_final(estado: dict) -> str:
    """Elige el final de la ruta del libro según lo que el jugador acumuló en toda la partida:
    sus estadísticas y lo que Coraline recuerda de sus decisiones."""
    cordura: int = estado["estadisticas"]["cordura"]
    confianza_gato: int = estado["estadisticas"]["confianza_gato"]

    if cordura <= estadisticas.CORDURA_FINAL_PESADILLAS:
        return "final_pesadillas"
    elif recuerdos.tiene_recuerdo(estado, "rechazo_a_los_ninos"):
        return "final_fantasmas"
    elif recuerdos.tiene_recuerdo(estado, "mama_le_creyo") and cordura >= estadisticas.CORDURA_FINAL_FAMILIA:
        return "final_familia"
    elif cordura >= estadisticas.CORDURA_FINAL_BUENO and confianza_gato >= estadisticas.GATO_FINAL_BUENO:
        return "final_bueno"
    elif recuerdos.tiene_recuerdo(estado, "pidio_ver_circo"):
        return "final_circo"
    else:
        return "final_canonico"


def saltar_automaticos(estado: dict, nodos: dict) -> None:
    """Si el jugador cayó en una revisión o en el desenlace, lo manda a donde le toca.
    Se repite porque una revisión puede llevar a otra."""
    nodo: dict = nodo_actual(estado, nodos)
    while es_revision(nodo) or es_desenlace(nodo):
        if es_desenlace(nodo):
            estado["nodo_actual"] = elegir_final(estado)
        else:
            estado["nodo_actual"] = resolver_revision(nodo, estado)
        nodo = nodo_actual(estado, nodos)


def elegir_opcion(opcion: dict, estado: dict, nodos: dict) -> None:
    """Lo que pasa cuando el jugador elige una opción:
    aplica sus efectos, mueve al jugador al nodo destino y resuelve las revisiones."""
    aplicar_efectos(opcion, estado)
    # LA FRASE PUENTE DE LA OPCION (SI TIENE) ENLAZA LO QUE ELIGIO CON LA ESCENA SIGUIENTE
    estado["puente"] = opcion.get("puente", "")
    estado["nodo_actual"] = opcion["destino"]
    saltar_automaticos(estado, nodos)


def es_minijuego(nodo: dict) -> bool:
    """True si el nodo tiene un minijuego en lugar de opciones."""
    return "minijuego" in nodo


def resolver_minijuego(minijuego: dict, estado: dict, gano: bool, nodos: dict) -> None:
    """Aplica el resultado del minijuego ("exito" o "fallo"): sus efectos y su destino."""
    if gano:
        resultado: dict = minijuego["exito"]
    else:
        resultado = minijuego["fallo"]
    elegir_opcion(resultado, estado, nodos)
