"""FONDO DIBUJADO CON CODIGO: NO HAY GATO EN NINGUN LADO.

El mundo gris de mundo_gris.py. Coraline busca al gato: en el muro y bajo
los arboles de papel solo queda su silueta punteada (donde deberia estar,
pero no esta). Coraline mira a un lado y a otro con signos de pregunta; esta
sola. Respira hondo: en su pecho se prende la lucecita de valor de
mundo_gris.py, todavia chiquita. Se usa en cap09_r16.

Lo que se mueve: las siluetas punteadas que aparecen y se borran por turnos,
los signos de pregunta, los arboles, la ceniza y la lucecita de valor.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import mundo_gris
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = mundo_gris.Y_PISO
X_CORALINE = mundo_gris.X_CORALINE
MURO = pygame.Rect(400, Y_PISO - 40, ANCHO - 400, 40)
LUGARES = [(430, MURO.y), (600, MURO.y), (560, Y_PISO)]          # donde podria estar el gato (pisa ahi)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (150, 150, 154), (196, 196, 198), 10)
    degradado(lienzo, pygame.Rect(0, Y_PISO - 10, ANCHO, ALTO - Y_PISO + 10), (128, 128, 130), (96, 96, 100), 4)

    # UN MURO DE LADRILLO GRIS (DONDE SIEMPRE SE SENTABA EL GATO)
    pygame.draw.rect(lienzo, (140, 138, 142), MURO)
    for y in range(MURO.y, MURO.bottom, 8):
        pygame.draw.line(lienzo, (110, 108, 112), (MURO.x, y), (MURO.right, y))
        for x in range(MURO.x + (y // 8 % 2) * 8, MURO.right, 16):
            pygame.draw.line(lienzo, (110, 108, 112), (x, y), (x, y + 8))
    pygame.draw.rect(lienzo, (160, 158, 162), (MURO.x, MURO.y - 3, MURO.width, 3))

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    lienzo = pygame.transform.grayscale(lienzo)
    partes_ramas.orillas(lienzo)

    CAPAS["silueta"] = detalles_ramas.silueta_punteada(personajes.sprite_gato(True), (60, 60, 66))

    return lienzo


def dibujar_siluetas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA ORILLA PUNTEADA DEL GATO APARECE EN UN LUGAR, SE BORRA Y APARECE EN OTRO."""

    turno = int(tiempo / 2) % len(LUGARES)
    fase = (tiempo % 2) / 2
    x, y = LUGARES[turno]

    silueta = CAPAS["silueta"].copy()
    silueta.set_alpha(int(math.sin(fase * math.pi) * 230))
    lienzo.blit(silueta, (x - silueta.get_width() // 2, y - silueta.get_height()))


def dibujar_preguntas(lienzo: pygame.Surface, tiempo: float) -> None:

    lado = 1 if math.sin(tiempo * 1.5) > 0 else -1
    brinco = int(abs(math.sin(tiempo * 4)) * 3)
    partes_ramas.letras_al_reves(lienzo, "?", X_CORALINE + lado * 16, Y_PISO - 112 - brinco, (60, 60, 70), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for x, alto, gris in mundo_gris.ARBOLES:
        mundo_gris.dibujar_arbol_de_papel(lienzo, x, alto, gris, tiempo)

    dibujar_siluetas(lienzo, tiempo)
    mundo_gris.dibujar_ceniza(lienzo, tiempo)
    dibujar_preguntas(lienzo, tiempo)
    mundo_gris.dibujar_valor(lienzo, tiempo * 0.5)

    mostrar(ventana, lienzo)
