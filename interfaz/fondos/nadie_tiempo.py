"""FONDO DIBUJADO CON CODIGO: NADIE TIENE TIEMPO HOY.

La sala de la tele (tele_ramas.py). La mama ya se da la vuelta hacia su
escritorio con su taza de cafe, mientras le promete ir a comprar ropa para
la escuela. Coraline se queda sola junto al sofa: en su nube, una bolsa de
tienda con camisas grises... tachada. Ella no quiere ropa nueva: quiere que
alguien le haga caso hoy. Se usa en cap01_r10.

Lo que se mueve: la mama que se aleja y regresa (ciclo de 7 s), el vapor del
cafe, la nube con la X que late y el suspiro de Coraline.
"""

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import tele_ramas

Y_PISO = tele_ramas.Y_PISO
X_CORALINE = 452
NUBE = pygame.Rect(420, 100, 60, 44)

CAPAS = {}


def dibujar_bolsa(lienzo: pygame.Surface) -> None:

    x, y = NUBE.centerx, NUBE.centery + 2
    capa = capa_vacia()
    pygame.draw.rect(capa, (220, 200, 170), (x - 9, y - 6, 18, 16))
    pygame.draw.arc(capa, (150, 120, 90), (x - 5, y - 12, 10, 10), 0, 3.2, 1)
    for dx in (-5, 0, 5):
        pygame.draw.rect(capa, (150, 150, 156), (x + dx - 2, y - 9, 4, 6))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x - 12, y - 12), (x + 12, y + 12), 2)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x + 12, y - 12), (x - 12, y + 12), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tele_ramas.crear_sala(False, X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()

    # LA MAMA CAMINA HACIA LA DERECHA (A SU ESCRITORIO) Y SALE; LUEGO VUELVE A EMPEZAR
    if fase < 4:
        x = 540 + int(fase / 4 * 110)
        personajes.dibujar_mama(lienzo, x, Y_PISO + 10, True, 1)
        tele_ramas.dibujar_taza(lienzo, personajes.manos_mama(x, Y_PISO + 10, True, 1))

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 2, Y_PISO - 84))
    dibujar_bolsa(lienzo)

    if fase > 4:
        partes_ramas.vaho(lienzo, (X_CORALINE + 12, Y_PISO - 54), tiempo, True)

    mostrar(ventana, lienzo)
