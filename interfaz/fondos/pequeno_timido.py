"""FONDO DIBUJADO CON CODIGO: EL MAS PEQUENO SE ASOMA, TIMIDO.

El hueco de hueco_espejo.py visto de cerca (al doble). Pasa mucho tiempo (o
nada); Coraline esta sentada, callada. El fantasma mas pequeno se asoma desde
lo oscuro y le pregunta, muy bajito, "¿YA NO ESTAS ENOJADA?". Los otros dos
esperan lejos. Se usa en cap07_r10.

Lo que se mueve: el pequeno se asoma y se vuelve a esconder (ciclo de 6 s),
su globo sale cuando ya se asomo; los otros dos flotan apenas visibles.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 502
PEQUENO = (550, 214)                      # donde queda cuando ya se asomo
LEJOS = [("capa", 576, 172), ("cofia", 592, 186)]
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.5)
    hueco_espejo.luz_del_vidrio(lienzo)
    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO, False)

    return lienzo


def asomado(tiempo: float) -> float:

    """0 = ESCONDIDO EN LO OSCURO, 1 = ASOMADO. SE ASOMA DESPACIO Y SE ESCONDE RAPIDO."""

    fase = tiempo % 6

    if fase < 2:
        return (1 - math.cos(fase / 2 * math.pi)) / 2
    if fase < 5:
        return 1.0
    if fase < 5.5:
        return 1 - (fase - 5) / 0.5

    return 0.0


def dibujar_pequeno(lienzo: pygame.Surface, tiempo: float) -> None:

    cuanto = asomado(tiempo)
    x = PEQUENO[0] + int((1 - cuanto) * 30)

    detalles_ramas.luz(lienzo, (x, PEQUENO[1] + 40), 26, (190, 206, 246), int(10 + cuanto * 30))
    hueco_espejo.dibujar_fantasma(lienzo, "pequeno", x, PEQUENO[1], tiempo, int(40 + cuanto * 130))

    if cuanto >= 1 and tiempo % 6 > 2.4:
        boca = (x - 2, PEQUENO[1] + 46)
        partes_ramas.globo_con_letras(lienzo, (540, 176), "¿YA NO ESTÁS ENOJADA?", boca)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for quien, x, y in LEJOS:
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, 45)

    dibujar_pequeno(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
