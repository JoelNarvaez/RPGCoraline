"""FONDO DIBUJADO CON CODIGO: "USALA, CORALINE". LA VOCECITA SE APAGA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline sentada, con
los parpados muy pesados, aprieta la piedra entre las manos y le sale una
lucecita tibia. La nina de la cofia le dice "USALA, CORALINE" y se va
apagando con los otros dos. Se usa en cap07_r18.

Lo que se mueve: la nina y su globo se desvanecen y vuelven (ciclo de 8 s),
la luz de la piedra late y salen las "z" del sueno.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import partes_ramas
from interfaz.fondos import piedra

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
PIEDRA = (X_CORALINE + 18, Y_PISO - 22)
FANTASMAS = [("cofia", 552, 194), ("capa", 584, 184), ("pequeno", 466, 216)]
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.5)
    hueco_espejo.luz_del_vidrio(lienzo)
    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO, True)
    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 2, 3, 0)

    return lienzo


def apagandose(tiempo: float) -> float:

    """1 = SE VE, 0 = YA SE APAGO. BAJA DESPACIO Y AL FINAL DEL CICLO VUELVE."""

    fase = tiempo % 8

    if fase < 4:
        return 1.0
    if fase < 7:
        return 1 - (fase - 4) / 3

    return (fase - 7)


def dibujar_luz_piedra(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ TIBIA QUE LATE EN LAS MANOS (CON BLEND_ADD PARA QUE NO SE VEA CAFE)."""

    fuerza = 30 + int((math.sin(tiempo * 2) + 1) * 20)
    capa = pygame.Surface((24, 24), pygame.SRCALPHA)

    for radio in (11, 7, 4):
        pygame.draw.circle(capa, (fuerza, int(fuerza * 0.7), int(fuerza * 0.3)), (12, 12), radio)

    lienzo.blit(capa, (PIEDRA[0] - 12, PIEDRA[1] - 12), special_flags=pygame.BLEND_ADD)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    cuanto = apagandose(tiempo)

    lienzo = CAPAS["fijo"].copy()

    for i in range(len(FANTASMAS)):
        quien, x, y = FANTASMAS[i]
        base = 170 if i == 0 else 90
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, max(4, int(base * cuanto)))

    if 0.8 < tiempo % 8 < 6:
        globo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        partes_ramas.globo_con_letras(globo, (546, 172), "ÚSALA, CORALINE", (FANTASMAS[0][1] - 2, FANTASMAS[0][2] + 22))
        globo.set_alpha(int(255 * cuanto))
        lienzo.blit(globo, (0, 0))

    dibujar_luz_piedra(lienzo, tiempo)
    partes_ramas.zetas(lienzo, X_CORALINE + 10, Y_PISO - 74, tiempo, True)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
