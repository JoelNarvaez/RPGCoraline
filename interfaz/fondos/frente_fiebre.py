"""FONDO DIBUJADO CON CODIGO: NADIE LE VA A CREER... Y NO IMPORTA: ESTAN AQUI.

El salon de tarde con el sillon de la abuela (despertar_sillon.py). La mama
se inclina y le pone la mano en la frente a Coraline para ver si tiene
fiebre (un termometro en su globo). El papa, con un gorro de chef en su
nube y una olla con corazoncitos, promete cocinar lo que ella quiera.
Coraline sonrie: un corazon grande late sobre ella. Se usa en cap12_r07.

Lo que se mueve: el corazon de Coraline que late, el mercurio del
termometro que sube, el vapor de la olla con corazoncitos y las motitas.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despertar_sillon
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = despertar_sillon.Y_PISO
X_MAMA = 488
X_PAPA = 572
FRENTE = (despertar_sillon.X_CORALINE + 8, despertar_sillon.Y_ASIENTO - 54)
GLOBO_MAMA = pygame.Rect(492, 96, 40, 24)
NUBE_PAPA = pygame.Rect(568, 70, 62, 48)


def dibujar_mano_mama(lienzo: pygame.Surface) -> None:

    """EL BRAZO DE LA MAMA, DESDE SU MANO HASTA LA FRENTE DE CORALINE."""

    capa = capa_vacia()
    inicio = personajes.manos_mama(X_MAMA, Y_PISO, False, 1)
    pygame.draw.line(capa, (230, 214, 190), (inicio[0] + 4, inicio[1] - 10), FRENTE, 6)
    pygame.draw.ellipse(capa, (236, 196, 160), (FRENTE[0] - 5, FRENTE[1] - 4, 11, 8))
    pegar_con_contorno(lienzo, capa)


def dibujar_termometro(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.burbuja(lienzo, GLOBO_MAMA, (X_MAMA - 6, Y_PISO - 140))
    x, y = GLOBO_MAMA.x + 8, GLOBO_MAMA.centery
    pygame.draw.rect(lienzo, (220, 226, 236), (x, y - 2, 24, 5), border_radius=2)
    pygame.draw.circle(lienzo, (210, 50, 60), (x + 2, y), 3)
    sube = int((tiempo * 0.6 % 1) * 18)
    pygame.draw.line(lienzo, (210, 50, 60), (x + 2, y), (x + 4 + sube, y), 1)


def dibujar_nube_papa(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL PAPA PIENSA EN COCINAR: GORRO DE CHEF Y UNA OLLA DE LA QUE SALEN CORAZONCITOS."""

    detalles_ramas.nube(lienzo, NUBE_PAPA, casa_ramas.cabeza_papa(X_PAPA, Y_PISO))
    x, y = NUBE_PAPA.centerx, NUBE_PAPA.centery
    pygame.draw.rect(lienzo, (246, 246, 250), (x - 22, y - 2, 14, 10))
    for dx in (-20, -15, -10):
        pygame.draw.circle(lienzo, (246, 246, 250), (x + dx, y - 4), 4)
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x - 22, y - 8, 14, 16), 1)
    pygame.draw.rect(lienzo, (150, 150, 160), (x + 2, y, 18, 10), border_bottom_left_radius=3, border_bottom_right_radius=3)
    pygame.draw.line(lienzo, (110, 110, 120), (x, y), (x + 22, y), 2)
    sube = (tiempo * 0.6) % 1
    detalles_ramas.corazon(lienzo, x + 7, y - 9 - int(sube * 8), (236, 110, 130))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    capas = casa_ramas.salon_tarde()
    tiempo = pygame.time.get_ticks() / 1000

    lienzo = capas["atras"].copy()
    casa_ramas.coraline_en_sillon(lienzo, False)
    lienzo.blit(capas["frente"], (0, 0))
    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO, False, 1)
    dibujar_mano_mama(lienzo)
    casa_ramas.dibujar_papa(lienzo, X_PAPA, Y_PISO, False)
    lienzo.blit(capas["rayo"], (0, 0))
    despertar_sillon.dibujar_polvo(lienzo, tiempo)

    dibujar_termometro(lienzo, tiempo)
    dibujar_nube_papa(lienzo, tiempo)

    late = 1 + int(abs(math.sin(tiempo * 3)) * 1.5)
    x = despertar_sillon.X_CORALINE - 3 * late
    detalles_ramas.corazon(lienzo, x, despertar_sillon.Y_ASIENTO - 104, (236, 90, 110), late)

    lienzo.blit(capas["orillas"], (0, 0))
    mostrar(ventana, lienzo)
