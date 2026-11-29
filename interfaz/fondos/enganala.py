"""FONDO DIBUJADO CON CODIGO: "ELLA ESPERA QUE PELEES. TU ENGANALA".

El prado del sueno (picnic_prado.py). El nino de la capa flota frente a
Coraline y le explica, muy serio, con un dedo levantado: en su nube, la
otra madre con guantes de box esperando pelea, y al lado Coraline que le
guina un ojo con la llave escondida detras de la espalda. Coraline lo
piensa (una chispita de idea). Los otros dos ninos juegan al fondo. Se usa
en cap12_r11.

Lo que se mueve: los guantes que se agitan, el guino, la chispita de idea,
los ninos que flotan y los petalos.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import picnic_prado
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = picnic_prado.Y_PISO
X_CORALINE = 452
X_NINO = 508
NUBE = pygame.Rect(470, 60, 140, 70)


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_NINO, Y_PISO - 100))
    tinta = detalles_ramas.COLOR_TINTA

    # LA OTRA MADRE CON GUANTES DE BOX (MONITO SIMPLE)
    x, y = NUBE.x + 40, NUBE.centery + 2
    pygame.draw.circle(lienzo, (20, 18, 26), (x, y - 14), 7)
    pygame.draw.circle(lienzo, (244, 196, 160), (x, y - 12), 5)
    pygame.draw.circle(lienzo, (20, 18, 26), (x - 2, y - 13), 1)
    pygame.draw.circle(lienzo, (20, 18, 26), (x + 2, y - 13), 1)
    pygame.draw.polygon(lienzo, (66, 38, 36), [(x - 6, y - 6), (x + 6, y - 6), (x + 9, y + 14), (x - 9, y + 14)])
    golpe = int(math.sin(tiempo * 8) * 3)
    for lado in (-1, 1):
        pygame.draw.circle(lienzo, (210, 40, 50), (x + lado * 12 + (golpe if lado > 0 else 0), y - 4), 4)

    # CORALINE GUINANDO, CON LA LLAVE DETRAS
    x2 = NUBE.right - 40
    pygame.draw.circle(lienzo, (40, 50, 160), (x2, y - 13), 7)
    pygame.draw.circle(lienzo, (236, 196, 168), (x2, y - 11), 5)
    if (tiempo % 2) < 1.2:
        pygame.draw.line(lienzo, tinta, (x2 + 1, y - 12), (x2 + 3, y - 12))
    else:
        pygame.draw.rect(lienzo, tinta, (x2 + 1, y - 13, 2, 2))
    pygame.draw.rect(lienzo, (225, 174, 28), (x2 - 6, y - 5, 12, 18))
    pygame.draw.line(lienzo, (22, 20, 26), (x2 - 12, y + 4), (x2 - 4, y + 4), 2)
    pygame.draw.circle(lienzo, (22, 20, 26), (x2 - 13, y + 4), 2, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = casa_ramas.prado()
    picnic_prado.dibujar_petalos(lienzo, tiempo)
    casa_ramas.nino(lienzo, "cofia", 586, Y_PISO - 92, tiempo)
    casa_ramas.nino(lienzo, "pequeno", 616, Y_PISO - 104, tiempo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)
    casa_ramas.nino(lienzo, "capa", X_NINO, Y_PISO - 94, tiempo)

    # EL DEDO LEVANTADO DEL NINO DE LA CAPA
    pygame.draw.line(lienzo, (240, 200, 170), (X_NINO - 12, Y_PISO - 60), (X_NINO - 14, Y_PISO - 72), 2)

    dibujar_nube(lienzo, tiempo)
    late = (math.sin(tiempo * 4) + 1) / 2
    partes_ramas.chispas(lienzo, (X_CORALINE + 2, Y_PISO - 100), 6 + int(late * 3), tiempo, (255, 240, 160), 5)

    mostrar(ventana, lienzo)
