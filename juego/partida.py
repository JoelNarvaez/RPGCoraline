"""Estado de una partida y guardado/carga en archivo JSON. No usa pygame."""

import json
import os

from juego.estadisticas import ESTADISTICAS_INICIALES

NODO_INICIAL: str = "cap01_n01"


LARGO_MINIMO_NOMBRE: int = 2
LARGO_MAXIMO_NOMBRE: int = 12


def validar_nombre(nombre: str) -> str:
    """Revisa el nombre del jugador. Regresa "" si está bien, o el motivo por el que no sirve."""
    limpio: str = nombre.strip()
    if len(limpio) < LARGO_MINIMO_NOMBRE:
        return "Escribe al menos " + str(LARGO_MINIMO_NOMBRE) + " letras"
    elif len(limpio) > LARGO_MAXIMO_NOMBRE:
        return "Máximo " + str(LARGO_MAXIMO_NOMBRE) + " letras"
    for letra in limpio:
        if not letra.isalpha() and letra != " ":
            return "Solo letras y espacios (sin números ni símbolos)"
    return ""


def nuevo_estado() -> dict:
    """Estado de una partida nueva."""
    estado: dict = {
        "nodo_actual": NODO_INICIAL,
        "inventario": [],
        "estadisticas": dict(ESTADISTICAS_INICIALES),
        "recuerdos": [],
        "jugador": "",
    }
    return estado


def guardar_partida(estado: dict, ruta: str) -> None:
    """Escribe el estado en un archivo JSON (crea la carpeta si no existe)."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(estado, archivo, ensure_ascii=False, indent=2)


def cargar_partida(ruta: str) -> dict:
    """Regresa el estado guardado, o None si no existe el archivo o está dañado."""
    if not os.path.exists(ruta):
        return None
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            estado: dict = json.load(archivo)
    except json.JSONDecodeError:
        return None
    return estado


def cargar_finales_descubiertos(ruta: str) -> list:
    """Los finales que el jugador ya vio en cualquier partida (se guardan aparte de la partida)."""
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            finales: list = json.load(archivo)
    except json.JSONDecodeError:
        return []
    return finales


def registrar_final(nombre: str, ruta: str) -> list:
    """Agrega el final a los descubiertos (si no estaba) y regresa la lista completa."""
    finales: list = cargar_finales_descubiertos(ruta)
    if nombre not in finales:
        finales.append(nombre)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(finales, archivo, ensure_ascii=False, indent=2)
    return finales
