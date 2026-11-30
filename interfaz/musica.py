"""MUSICA DE FONDO: ELIGE LA PISTA SEGUN LA PANTALLA Y LA ESCENA, Y CAMBIA SUAVE."""

import os

import pygame

import config
from juego import motor

PISTAS: list = ["menu", "aburrido", "alegria", "misterio", "suspenso", "peligro", "triste", "otro_mundo", "inquietud"]
EFECTOS: list = ["decision_mala", "decision_buena"]

ESCENAS_TENSAS: int = 2          # cuantas escenas dura el suspenso despues de una mala decision
CORDURA_INQUIETA: int = 3        # con esta cordura o menos, la musica se vuelve "inquietud"
PISTAS_QUE_NO_CAMBIAN: list = ["suspenso", "peligro", "triste"]   # ya son tensas o tristes

# LA MUSICA DE CADA CAPITULO (LAS ESCENAS CLAVE CAMBIAN CON "musica" EN SU NODO)
POR_CAPITULO: dict = {
    "cap01": "aburrido",     # la mudanza y la tarde de lluvia
    "cap02": "misterio",     # la niebla, las vecinas y la piedra
    "cap03": "otro_mundo",   # la otra casa, dulce y rara
    "cap04": "otro_mundo",
    "cap05": "triste",       # sola en casa
    "cap06": "misterio",     # detras del espejo
    "cap07": "triste",       # los ninos fantasma
    "cap08": "suspenso",     # el juego y el teatro abandonado
    "cap09": "suspenso",     # el sotano
    "cap10": "suspenso",     # las ratas del atico
    "cap11": "peligro",      # el ultimo truco
    "cap12": "alegria",      # de vuelta en casa
    "cap13": "suspenso",     # el pozo
}

POR_FINAL: dict = {"canonico": "alegria", "bueno": "alegria", "agridulce": "triste", "malo": "suspenso"}

SEGUNDOS_FUNDIDO: float = 1.2


def pista_de_la_escena(nombre: str, nodo: dict) -> str:
    """La pista de una escena: la de su nodo o, si no tiene, la de su capitulo."""
    if "musica" in nodo:
        return nodo["musica"]
    return POR_CAPITULO.get(nombre[:5], "misterio")


def pista_deseada(contexto: dict) -> str:
    """Que pista deberia sonar ahora mismo."""
    pantalla: str = contexto["pantalla"]
    if pantalla in ["intro", "menu", "nombre"] or contexto["estado"] is None:
        return "menu"
    if pantalla == "minijuego":
        return "peligro"
    nodo: dict = motor.nodo_actual(contexto["estado"], contexto["nodos"])
    if pantalla == "final":
        return POR_FINAL.get(nodo.get("final", ""), "triste")
    base: str = pista_de_la_escena(contexto["estado"]["nodo_actual"], nodo)
    return pista_segun_decisiones(contexto, base)


def pista_segun_decisiones(contexto: dict, base: str) -> str:
    """La musica de la escena cambia segun como le va al jugador."""
    if base in PISTAS_QUE_NO_CAMBIAN:
        return base
    elif contexto["estado"]["estadisticas"]["cordura"] <= CORDURA_INQUIETA:
        return "inquietud"
    elif contexto.get("escenas_tensas", 0) > 0:
        return "suspenso"
    else:
        return base


def tipo_de_decision(opcion: dict) -> str:
    """ "mala" si baja la cordura o la confianza del gato, "buena" si solo las sube, "" si no las toca."""
    cambios: dict = opcion.get("efectos", {}).get("estadisticas", {})
    baja: bool = cambios.get("cordura", 0) < 0 or cambios.get("confianza_gato", 0) < 0
    sube: bool = cambios.get("cordura", 0) > 0 or cambios.get("confianza_gato", 0) > 0
    if baja:
        return "mala"
    elif sube:
        return "buena"
    return ""


def reaccionar(contexto: dict, opcion: dict) -> None:
    """Se llama al elegir una opcion (o al terminar un minijuego) ANTES de aplicarla."""
    if contexto.get("escenas_tensas", 0) > 0:
        contexto["escenas_tensas"] = contexto["escenas_tensas"] - 1
    tipo: str = tipo_de_decision(opcion)
    if tipo == "mala":
        contexto["escenas_tensas"] = ESCENAS_TENSAS
        sonar_efecto(contexto, "decision_mala")
    elif tipo == "buena":
        contexto["escenas_tensas"] = 0
        sonar_efecto(contexto, "decision_buena")


def sonar_efecto(contexto: dict, nombre: str) -> None:
    """Un sonido corto encima de la musica (si hay audio y no esta en silencio)."""
    if contexto.get("sin_audio", False) or contexto.get("silencio", False) or pygame.mixer.get_init() is None:
        return
    if "efectos" not in contexto:
        contexto["efectos"] = {}
    if nombre not in contexto["efectos"]:
        ruta: str = os.path.join(config.RUTA_SONIDOS, nombre + ".wav")
        if not os.path.exists(ruta):
            return
        contexto["efectos"][nombre] = pygame.mixer.Sound(ruta)
        contexto["efectos"][nombre].set_volume(config.VOLUMEN_EFECTOS)
    contexto["efectos"][nombre].play()


def hay_audio() -> bool:
    """False si la computadora no tiene sonido (el juego sigue funcionando sin musica)."""
    if pygame.mixer.get_init() is None:
        try:
            pygame.mixer.init()
        except pygame.error:
            return False
    return pygame.mixer.get_init() is not None


def actualizar(contexto: dict) -> None:
    """Se llama en cada vuelta del juego: si hace falta, cambia de pista con un fundido."""
    if contexto.get("sin_audio", False):
        return
    if not hay_audio():
        contexto["sin_audio"] = True
        return

    deseada: str = pista_deseada(contexto)
    if deseada == contexto.get("pista_actual", ""):
        return

    # PRIMERO SE APAGA LA QUE SUENA; CUANDO YA NO SUENA, ENTRA LA NUEVA
    if pygame.mixer.music.get_busy():
        if not contexto.get("apagando", False):
            pygame.mixer.music.fadeout(int(SEGUNDOS_FUNDIDO * 1000 * 0.6))
            contexto["apagando"] = True
        return

    contexto["apagando"] = False
    ruta: str = os.path.join(config.RUTA_SONIDOS, deseada + ".wav")
    if not os.path.exists(ruta):
        contexto["pista_actual"] = deseada
        return
    pygame.mixer.music.load(ruta)
    pygame.mixer.music.set_volume(volumen(contexto))
    pygame.mixer.music.play(-1, fade_ms=int(SEGUNDOS_FUNDIDO * 1000))
    contexto["pista_actual"] = deseada


def volumen(contexto: dict) -> float:
    if contexto.get("silencio", False):
        return 0.0
    return config.VOLUMEN_MUSICA


def alternar_silencio(contexto: dict) -> None:
    """Tecla M: quita o regresa la musica."""
    contexto["silencio"] = not contexto.get("silencio", False)
    if not contexto.get("sin_audio", False) and pygame.mixer.get_init() is not None:
        pygame.mixer.music.set_volume(volumen(contexto))
