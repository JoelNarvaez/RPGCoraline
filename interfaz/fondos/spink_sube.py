"""FONDO DIBUJADO CON CODIGO: LA SENORITA SPINK SUBE RESOPLANDO: "EL TE YA ESTA SERVIDO".

La sala de la tele (tele_ramas.py) con la puerta del departamento abierta a
la izquierda. Tocaron ("TOC TOC") y es la senorita Spink, que subio la
escalera resoplando (nubecitas de aire) para decir que el te ya esta servido
y que no acepta un no. La mama se rie ("JA") y Coraline va a bajar. Se usa
en cap02_r18.

Lo que se mueve (ciclo de 6 s): el "TOC TOC" al principio, los resoplidos de
Spink, su globo con una tetera, la risa de la mama y el vapor del cafe.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, degradado, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sala_tele
from interfaz.fondos import tele_mama
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import tele_ramas

Y_PISO = tele_ramas.Y_PISO
PUERTA = pygame.Rect(400, 150, 50, Y_PISO - 150)
X_SPINK = 430
X_CORALINE = 486
X_MAMA = 560

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_tele.dibujar_sala(lienzo)
    tele_mama.dibujar_pantalla_apagada(lienzo)

    capa = capa_vacia()
    pygame.draw.rect(capa, (90, 60, 50), PUERTA.inflate(8, 4).move(0, -2))
    pegar_con_contorno(lienzo, capa)
    degradado(lienzo, PUERTA, (150, 130, 110), (100, 84, 74), 6)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO + 10, False, 1)
    tele_ramas.dibujar_taza(lienzo, personajes.manos_mama(X_MAMA, Y_PISO + 10, False, 1))
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 8, False)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_tetera(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (240, 236, 230), (x - 7, y - 5, 14, 11))
    pygame.draw.line(capa, (240, 236, 230), (x + 6, y), (x + 10, y - 4), 2)
    pygame.draw.rect(capa, (220, 90, 110), (x - 2, y - 7, 4, 2))
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)

    if fase < 1.2:
        detalles_ramas.letras(lienzo, "TOC TOC", PUERTA.x + 2, PUERTA.y - 16, (250, 240, 220), 2)
    else:
        partes_ramas.vaho(lienzo, (X_SPINK + 12, 192), tiempo * 1.5, True)
        cocina_ramas.globo_dibujo(lienzo, (X_SPINK + 50, 132), 22, 18, dibujar_tetera, (X_SPINK + 6, 190))

    if fase > 3:
        brinco = int(abs(math.sin(tiempo * 6)) * 3)
        detalles_ramas.letras(lienzo, "JA", X_MAMA + 6, 140 - brinco, (240, 140, 170), 2)

    mostrar(ventana, lienzo)
