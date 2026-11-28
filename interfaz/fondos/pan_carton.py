"""FONDO DIBUJADO CON CODIGO: EL PAN DE SU COCINA SABE A CARTON.

El salon de la puerta pequena (salon_partes.py) de noche. Coraline se come
un pan duro de su cocina (sabe a carton comparado con ese olor): mordidas
que caen como migajas. La puerta pequena ya esta entreabierta otra vez y
por la rendija sale una luz calida que la llama. Se usa en cap03_r18.

Lo que se mueve: el pan que sube a la boca y le quedan mordidas, las migajas
que caen, la luz de la rendija que late y el polvo dentro de la luz.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_partes

Y_PISO = salon_partes.Y_PISO
PUERTA = salon_partes.PUERTA
X_CORALINE = 436

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = salon_partes.crear_salon(110)
    pygame.draw.polygon(lienzo, (10, 8, 12), [(PUERTA.right - 10, PUERTA.y + 6), (PUERTA.right - 2, PUERTA.y + 4),
                                              (PUERTA.right - 2, PUERTA.bottom), (PUERTA.right - 10, PUERTA.bottom - 2)])
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_luz(lienzo: pygame.Surface, tiempo: float) -> None:

    fuerza = 50 + int((math.sin(tiempo * 1.5) + 1) * 30)
    rendija = (PUERTA.right - 6, PUERTA.centery)
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(capa, (255, 210, 140, fuerza // 2), [(rendija[0], PUERTA.y + 8), (rendija[0], PUERTA.bottom - 4),
                                                             (rendija[0] + 70, Y_PISO + 30), (rendija[0] + 20, Y_PISO + 30)])
    pygame.draw.line(capa, (255, 230, 170, fuerza), (rendija[0], PUERTA.y + 8), (rendija[0], PUERTA.bottom - 4), 2)
    lienzo.blit(capa, (0, 0))

    for i in range(4):
        x = rendija[0] + 10 + (i * 13 + int(tiempo * 4)) % 40
        y = PUERTA.y + 20 + (i * 17) % 50 + int(math.sin(tiempo + i) * 3)
        lienzo.set_at((x, y), (255, 240, 200))


def dibujar_pan(lienzo: pygame.Surface, tiempo: float) -> None:

    sube = (math.sin(tiempo * 1.5) + 1) / 2
    x = X_CORALINE + 14
    y = Y_PISO - 46 - int(sube * 14)
    capa = capa_vacia()
    pygame.draw.ellipse(capa, (200, 160, 100), (x - 6, y - 4, 12, 8))
    pygame.draw.circle(capa, (0, 0, 0, 0), (x + 6, y - 2), 3)
    pegar_con_contorno(lienzo, capa)

    for i in range(3):
        caida = int((tiempo * 30 + i * 11) % 40)
        lienzo.set_at((x - 2 + i * 3, y + 6 + caida), (200, 160, 100))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    dibujar_luz(lienzo, tiempo)
    dibujar_pan(lienzo, tiempo)

    mostrar(ventana, lienzo)
