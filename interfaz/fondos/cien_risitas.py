"""FONDO DIBUJADO CON CODIGO: CIEN RISITAS CHILLONAS EN LA OSCURIDAD.

El atico del otro mundo (atico_voz.py). Coraline le dijo a la voz que no le
cree. La oscuridad del fondo se llena de risitas: "JI" que brotan por todos
lados, cada una junto a un par de ojos rojos, y brincan y se borran. Coraline
frunce el ceño (venita de enojo). Se usa en cap10_r08.

Lo que se mueve: las risitas que aparecen en lugares distintos, brincan y se
borran; los ojos rojos que parpadean, la venita y la neblina.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_voz
from interfaz.fondos import detalles_ramas

X_CORALINE = atico_voz.X_CORALINE
Y_PISO = atico_voz.Y_PISO

OJOS = [(530, 110), (560, 150), (612, 120), (590, 214), (548, 262), (600, 280), (626, 172),
        (575, 96), (520, 200), (610, 60), (540, 60), (630, 240)]

CAPAS = {}


def dibujar_risitas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i, (x, y) in enumerate(OJOS):

        fase = (tiempo * 0.7 + i * 0.37) % 1
        if fase > 0.6:
            continue

        brinco = int(abs(math.sin(fase * 20)) * 3)
        alfa = int(255 * (1 - fase / 0.6))
        color = (250, 120, 140) if i % 2 else (240, 230, 240)

        capa = pygame.Surface((10, 8), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "JI", 1, 1, (*color, 255))
        capa.set_alpha(alfa)
        lienzo.blit(capa, (x + 4, y - 10 - brinco))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = atico_voz.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, OJOS)
    dibujar_risitas(lienzo, tiempo)
    atico_voz.dibujar_boca(lienzo, tiempo)

    if math.sin(tiempo * 4) > -0.3:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE - 6, Y_PISO - 96)

    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
