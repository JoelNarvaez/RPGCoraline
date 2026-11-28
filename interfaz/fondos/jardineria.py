"""FONDO DIBUJADO CON CODIGO: UN PROGRAMA DE JARDINERIA Y UNA CORRIENTE FRIA.

La sala de la tele (tele_ramas.py) al anochecer. En la tele dan un programa
de jardineria (una macetita con una flor que crece despacio). Por la
ventana el cielo se pone azul oscuro y la sala se apaga. Desde el salon, a
la izquierda, entra una corriente de aire frio (rayitas azules) que le pone
la piel chinita a Coraline. Se usa en cap03_r13.

Lo que se mueve: la flor de la tele que crece y se reinicia, la sala que se
va oscureciendo (ciclo de 10 s), el aire frio y el escalofrio.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import sala_tele
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tele_ramas

Y_PISO = tele_ramas.Y_PISO
X_CORALINE = sala_tele.X_CORALINE
PANTALLA = sala_tele.PANTALLA

CAPAS = {}


def dibujar_programa(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LA PANTALLA: FONDO VERDE CLARO, UNA MACETA Y UNA FLOR QUE CRECE (CICLO DE 5 s)."""

    pygame.draw.rect(lienzo, (170, 210, 160), PANTALLA, border_radius=3)
    x, piso = PANTALLA.centerx, PANTALLA.bottom - 4
    pygame.draw.rect(lienzo, (190, 100, 60), (x - 4, piso - 5, 8, 5))
    alto = 3 + int((tiempo % 5) / 5 * 12)
    pygame.draw.line(lienzo, (60, 140, 60), (x, piso - 5), (x, piso - 5 - alto))
    if alto > 8:
        pygame.draw.circle(lienzo, (240, 120, 160), (x, piso - 6 - alto), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tele_ramas.crear_sala(False, X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # ANOCHECE: TODO SE OSCURECE POCO A POCO, MENOS LA TELE
    oscuro = int(min(1.0, (tiempo % 10) / 8) * 120)
    detalles_ramas.oscurecer(lienzo, (14, 18, 50, oscuro))
    dibujar_programa(lienzo, tiempo)
    detalles_ramas.luz(lienzo, PANTALLA.center, 40, (190, 240, 190), 10 + oscuro // 4)

    # EL AIRE FRIO QUE ENTRA DESDE LA IZQUIERDA
    for i in range(5):
        fase = (tiempo * 0.5 + i / 5) % 1
        x = 400 + int(fase * 120)
        y = Y_PISO - 20 - i * 14 + int(math.sin(fase * 8 + i) * 4)
        pygame.draw.line(lienzo, (150, 190, 240), (x, y), (x + 8, y - 1))

    if math.sin(tiempo * 2) > 0.5:
        for i in range(3):
            y = Y_PISO - 60 + i * 9
            pygame.draw.line(lienzo, (170, 200, 240), (X_CORALINE - 24, y), (X_CORALINE - 28, y + 2))

    mostrar(ventana, lienzo)
