"""FONDO DIBUJADO CON CODIGO: LOS GUANTES SON CARISIMOS (Y NADIE USA GUANTES VERDES).

La tienda de ropa (tienda_partes.py). La mama ya esta formada en la caja,
de espaldas, con las camisas grises. A los guantes verdes les cuelga una
etiqueta enorme con "$$$" que se mece. Coraline los mira con la venita de
terquedad: justo por eso los quiere. Se usa en cap03_r01.

Lo que se mueve: la etiqueta que se mece, el brillo verde de los guantes, la
lampara que falla y la venita de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import tienda_ropa
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tienda_partes

GUANTES = tienda_partes.GUANTES

CAPAS = {}


def dibujar_etiqueta(lienzo: pygame.Surface, tiempo: float) -> None:

    mece = int(math.sin(tiempo * 2) * 4)
    x, y = GUANTES[0] + 10 + mece, GUANTES[1] - 30
    pygame.draw.line(lienzo, (200, 200, 200), (GUANTES[0] + 6, GUANTES[1] - 4), (x, y + 2))
    capa = capa_vacia()
    pygame.draw.polygon(capa, (250, 240, 200), [(x - 14, y - 8), (x + 14, y - 8), (x + 18, y), (x + 14, y + 8), (x - 14, y + 8)])
    pegar_con_contorno(lienzo, capa)
    detalles_ramas.letras(lienzo, "$$$", x - 11, y - 5, (200, 50, 60), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tienda_partes.crear_tienda(604, True, True)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    tienda_ropa.dibujar_brillo_guantes(lienzo, tiempo)
    tienda_ropa.dibujar_lampara_fallando(lienzo, tiempo)
    dibujar_etiqueta(lienzo, tiempo)

    if math.sin(tiempo * 4) > -0.3:
        detalles_ramas.marca_enojo(lienzo, tienda_partes.X_CORALINE - 6, tienda_partes.Y_PISO - 96)

    mostrar(ventana, lienzo)
