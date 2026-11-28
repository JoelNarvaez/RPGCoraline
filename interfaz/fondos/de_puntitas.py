"""FONDO DIBUJADO CON CODIGO: DE PUNTITAS SOBRE UNA SILLA, A CENTIMETROS DE LA LLAVE.

La cocina en silencio (cocina_sola.py, sin la silla del piso). Coraline
arrastro la silla hasta la puerta, le puso encima dos libros y se para de
puntitas: la llave negra esta alla arriba, entre el
polvo, a unos centimetros de sus dedos. Desde el estudio, a la izquierda, se
oye a la mama hablando por telefono (un globo con un telefono). Se usa en
cap01_r05.

Lo que se mueve: el temblor de las piernas, el destello de la llave, el reloj, el polvo y el
globo del telefono.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import cocina_sola
from interfaz.fondos import cocina_ramas
from interfaz.fondos import partes_ramas

Y_PISO = cocina_sola.Y_PISO
LLAVE = cocina_sola.LLAVE
X_CORALINE = 594
SILLA = pygame.Rect(X_CORALINE - 16, Y_PISO - 34, 32, 6)
PIE = SILLA.y - 12                                     # donde pisa: encima de los dos libros

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    cocina_sola.dibujar_cocina(lienzo, False)
    cocina_sola.dibujar_llave(lienzo)

    # LA SILLA Y LOS DOS LIBROS ENCIMA
    capa = capa_vacia()
    pygame.draw.rect(capa, (130, 90, 60), SILLA)
    for x in (SILLA.x + 2, SILLA.right - 5):
        pygame.draw.line(capa, (110, 76, 52), (x, SILLA.bottom), (x, Y_PISO), 3)
    pygame.draw.line(capa, (110, 76, 52), (SILLA.right - 3, SILLA.y), (SILLA.right - 3, SILLA.y - 30), 3)
    pygame.draw.rect(capa, (60, 90, 150), (SILLA.x + 4, SILLA.y - 6, 24, 6))
    pygame.draw.rect(capa, (170, 60, 60), (SILLA.x + 6, SILLA.y - 12, 20, 6))
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, (431, 140), 120, (210, 220, 230), 45)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_telefono(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.arc(capa, (40, 40, 46), (x - 8, y - 6, 16, 12), 0, 3.2, 3)
    pygame.draw.rect(capa, (40, 40, 46), (x - 9, y - 1, 4, 3))
    pygame.draw.rect(capa, (40, 40, 46), (x + 5, y - 1, 4, 3))
    pegar_con_contorno(lienzo, capa)
    # DOS PUNTITOS DE VOZ QUE SALEN DEL AURICULAR
    for px, py in [(x + 11, y - 4), (x + 13, y - 1)]:
        lienzo.set_at((px, py), (90, 90, 100))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    cocina_sola.dibujar_reloj(lienzo, tiempo)
    cocina_sola.dibujar_polvo(lienzo, tiempo)

    # CORALINE DE PUNTITAS (TIEMBLA UN PIXEL) MIRANDO LA LLAVE
    tiembla = int(tiempo * 10) % 2
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE + tiembla, PIE - 2, False)

    cocina_sola.dibujar_destello_llave(lienzo, tiempo)

    if tiempo % 6 > 1:
        cocina_ramas.globo_dibujo(lienzo, (440, 120), 26, 16, dibujar_telefono, (400, 150))

    mostrar(ventana, lienzo)
