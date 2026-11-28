"""FONDO DIBUJADO CON CODIGO: "YO NO SOY NADA. PERO TU... TU ERES REAL".

El sotano con lo que queda del otro padre (padre_derretido.py). Le dice a
Coraline que no le de las gracias. Una luz tibia cae sobre ella (lo unico con
color de verdad en el sotano), mientras el se ve cada vez mas palido. En su
globo: "TU ERES REAL". Un corazoncito palido sube de el y se deshace. Se usa
en cap09_r13.

Lo que se mueve: la luz tibia sobre Coraline que late despacio, el
corazoncito que sube, el globo que sale y se va, la masa y el foco.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import sotano
from interfaz.fondos import padre_derretido
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = padre_derretido.Y_PISO
X_PADRE = padre_derretido.X_PADRE
ALTO_PADRE = padre_derretido.ALTO_PADRE
X_CORALINE = padre_derretido.X_CORALINE
CARA = (X_PADRE - 6, Y_PISO - ALTO_PADRE - 8)

CAPAS = {}


def dibujar_luz_tibia(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ CALIDA SOBRE CORALINE, SUMADA (BLEND_ADD) PARA QUE BRILLE SIN MANCHAR."""

    fuerza = 26 + int((math.sin(tiempo * 1.2) + 1) * 10)
    capa = pygame.Surface((90, 120))
    for radio, k in [(44, 0.5), (32, 0.8), (20, 1.0)]:
        pygame.draw.ellipse(capa, (int(fuerza * k), int(fuerza * 0.75 * k), int(fuerza * 0.35 * k)),
                            (45 - radio, 60 - radio * 1.3, radio * 2, radio * 2.6))
    lienzo.blit(capa, (X_CORALINE - 45, Y_PISO - 106), special_flags=pygame.BLEND_ADD)


def dibujar_corazon(lienzo: pygame.Surface, tiempo: float) -> None:

    fase = (tiempo * 0.3) % 1
    alfa = int(220 * (1 - fase))
    capa = pygame.Surface((8, 7), pygame.SRCALPHA)
    detalles_ramas.corazon(capa, 0, 0, (236, 230, 226, alfa))
    lienzo.blit(capa, (CARA[0] - 3 + int(math.sin(fase * 7) * 3), CARA[1] - 14 - int(fase * 30)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = padre_derretido.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    sotano.dibujar_foco(lienzo, tiempo)
    sotano.dibujar_padre_derretido(lienzo, X_PADRE, Y_PISO, tiempo, ALTO_PADRE - 6, False, 1)

    dibujar_luz_tibia(lienzo, tiempo)
    dibujar_corazon(lienzo, tiempo)

    if tiempo % 7 > 1:
        partes_ramas.globo_con_letras(lienzo, (474, 172), "TÚ ERES REAL", (CARA[0] + 2, CARA[1] - 6),
                                      False, (226, 222, 214), (60, 50, 60), 2)

    mostrar(ventana, lienzo)
