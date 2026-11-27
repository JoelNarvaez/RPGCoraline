"""FONDO DIBUJADO CON CODIGO: LA AGUJA, DE CERCA.

Muy de cerca, sobre el mantel de rayas de la mesa: la cajita abierta con los
dos botones negros y el carrete de hilo. La mano de Coraline (con la manga
del impermeable) sostiene la aguja, larga, plateada y muy afilada. Al fondo,
desenfocada, la cocina de cocina_propuesta.py con la otra madre que se rie
bajito. Se usa en cap04_r17.

cajita_completa.py (cap04_r19) reutiliza el fondo desenfocado, la mesa y la
cajita (con la aguja de vuelta en su lugar).

Lo que se mueve: un destello corre por la aguja, el "pinchazo" (una
estrellita roja en la yema del dedo) y el "je je" de la otra madre.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cocina_propuesta
from interfaz.fondos import detalles_ramas

U = 5                                   # cada pixel de la cajita mide U pixeles del lienzo
CAJITA = (520, 196)                     # centro de arriba de la cajita grande
Y_MESA = 250

IMPERMEABLE = (232, 190, 52)
IMPERMEABLE_SOMBRA = (186, 140, 30)
PIEL = (236, 196, 168)
PIEL_SOMBRA = (204, 160, 140)
PLATA = (214, 220, 230)
MANO = (480, 150)                         # yema del indice de Coraline
AGUJA = ((330, 214), (494, 166))          # punta (a la izquierda) y ojo (entre los dedos)

CAPAS = {}


# --------------------------------------------------
# PARTES COMPARTIDAS CON cajita_completa.py
# --------------------------------------------------

def crear_fondo_cerca() -> pygame.Surface:

    """LA COCINA DE cocina_propuesta.py DESENFOCADA Y CALIDA, CON EL MANTEL ENCIMA."""

    lienzo = cocina_propuesta.crear_fijo().copy()
    lienzo = detalles_ramas.camara(lienzo, 400, 100, 240)

    detalles_ramas.borroso(lienzo, pygame.Rect(0, 0, ANCHO, ALTO), 8)
    detalles_ramas.oscurecer(lienzo, (40, 16, 20, 70))

    # EL MANTEL DE RAYAS ROJAS Y BLANCAS, MUY DE CERCA
    pygame.draw.rect(lienzo, (236, 226, 214), (0, Y_MESA, ANCHO, ALTO - Y_MESA))
    for x in range(-40, ANCHO + 40, 36):
        pygame.draw.polygon(lienzo, (196, 70, 70), [(x, Y_MESA), (x + 14, Y_MESA), (x + 4, ALTO), (x - 14, ALTO)])
    pygame.draw.line(lienzo, (150, 120, 110), (0, Y_MESA), (ANCHO, Y_MESA), 2)

    brillo(lienzo, (CAJITA[0], CAJITA[1] - 20), 160, (255, 190, 120), 36)

    return lienzo


def sprite_cajita(con_aguja: bool) -> pygame.Surface:

    """LA CAJITA DE LOS BOTONES EN PIXELES CHICOS (36 x 24). SE AGRANDA CON U."""

    caja = pygame.Surface((36, 24), pygame.SRCALPHA)

    # TAPA ABIERTA HACIA ATRAS, FORRADA DE TERCIOPELO
    pygame.draw.rect(caja, (91, 42, 42), (4, 0, 28, 9))
    pygame.draw.rect(caja, (120, 36, 60), (6, 2, 24, 6))

    # LA CAJA Y SU HUECO
    pygame.draw.rect(caja, (91, 42, 42), (2, 9, 32, 13))
    pygame.draw.rect(caja, (151, 75, 65), (3, 10, 30, 11))
    pygame.draw.rect(caja, (70, 24, 44), (5, 11, 26, 6))
    pygame.draw.line(caja, (190, 110, 90), (3, 18), (32, 18))

    # DOS BOTONES NEGROS CON SUS CUATRO AGUJERITOS
    for cx in (10, 18):
        pygame.draw.circle(caja, (24, 20, 26), (cx, 14), 3)
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            caja.set_at((cx + dx, 14 + dy), (90, 84, 96))
        caja.set_at((cx - 2, 12), (150, 146, 160))

    # CARRETE DE HILO NEGRO
    pygame.draw.rect(caja, (200, 170, 120), (24, 11, 6, 7))
    pygame.draw.rect(caja, (30, 26, 32), (25, 12, 4, 5))

    if con_aguja:
        pygame.draw.line(caja, PLATA, (6, 17), (31, 9))
        caja.set_at((30, 9), (60, 60, 70))

    return caja


def dibujar_cajita(lienzo: pygame.Surface, x: int, y: int, u: int, con_aguja: bool) -> pygame.Rect:

    """LA CAJITA AGRANDADA u VECES, CON SU CONTORNO. (x, y) ES EL CENTRO DE ARRIBA."""

    caja = sprite_cajita(con_aguja)
    silueta = pygame.mask.from_surface(caja, 127).to_surface(setcolor=detalles_ramas.COLOR_CONTORNO,
                                                            unsetcolor=(0, 0, 0, 0))
    con_orilla = pygame.Surface((38, 26), pygame.SRCALPHA)
    for dx, dy in [(0, 1), (2, 1), (1, 0), (1, 2)]:
        con_orilla.blit(silueta, (dx, dy))
    con_orilla.blit(caja, (1, 1))

    grande = pygame.transform.scale(con_orilla, (38 * u, 26 * u))
    rect = grande.get_rect(midtop=(x, y))

    sombra = pygame.Surface((rect.width, u * 4), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (60, 20, 20, 90), sombra.get_rect())
    lienzo.blit(sombra, (rect.x, rect.bottom - u * 3))

    lienzo.blit(grande, rect)

    return rect


def dibujar_mano(lienzo: pygame.Surface, x: int, y: int, u: int) -> None:

    """LA MANO DE CORALINE QUE ENTRA DESDE LA DERECHA CON LA MANGA AMARILLA. (x, y) ES LA YEMA DEL INDICE."""

    mano = pygame.Surface((40, 22), pygame.SRCALPHA)

    pygame.draw.rect(mano, IMPERMEABLE, (24, 4, 16, 16))
    pygame.draw.rect(mano, IMPERMEABLE_SOMBRA, (24, 14, 16, 6))
    pygame.draw.rect(mano, (60, 40, 80), (22, 4, 3, 16))                     # puño azul del sueter
    pygame.draw.ellipse(mano, PIEL, (10, 5, 16, 13))
    pygame.draw.rect(mano, PIEL, (2, 7, 12, 4))                              # indice estirado
    pygame.draw.rect(mano, PIEL_SOMBRA, (2, 10, 10, 1))
    pygame.draw.rect(mano, PIEL, (6, 12, 8, 4))                              # pulgar
    pygame.draw.rect(mano, PIEL_SOMBRA, (12, 15, 8, 3))

    silueta = pygame.mask.from_surface(mano, 127).to_surface(setcolor=detalles_ramas.COLOR_CONTORNO,
                                                            unsetcolor=(0, 0, 0, 0))
    con_orilla = pygame.Surface((42, 24), pygame.SRCALPHA)
    for dx, dy in [(0, 1), (2, 1), (1, 0), (1, 2)]:
        con_orilla.blit(silueta, (dx, dy))
    con_orilla.blit(mano, (1, 1))

    grande = pygame.transform.scale(con_orilla, (42 * u, 24 * u))
    lienzo.blit(grande, (x - 3 * u, y - 8 * u))


# --------------------------------------------------
# ESTA ESCENA
# --------------------------------------------------

def crear_fijo() -> pygame.Surface:

    lienzo = crear_fondo_cerca().copy()

    dibujar_cajita(lienzo, CAJITA[0] - 30, CAJITA[1], U, False)

    # LA AGUJA, LARGUISIMA, ENTRE LOS DEDOS
    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, (AGUJA[0][0] - 2, AGUJA[0][1]),
                     (AGUJA[1][0] + 2, AGUJA[1][1]), 6)
    pygame.draw.line(lienzo, PLATA, AGUJA[0], AGUJA[1], 4)
    pygame.draw.line(lienzo, (255, 255, 255), AGUJA[0], AGUJA[1], 1)
    pygame.draw.ellipse(lienzo, (60, 60, 70), (AGUJA[1][0] - 9, AGUJA[1][1] - 3, 7, 4))   # el ojo

    dibujar_mano(lienzo, MANO[0], MANO[1], 4)

    orillas_oscuras(lienzo)

    return lienzo



def dibujar_destello(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN BRILLO QUE CORRE POR LA AGUJA, DE LA PUNTA AL OJO."""

    fase = (tiempo * 0.7) % 1
    (x1, y1), (x2, y2) = AGUJA
    x = int(x1 + (x2 - x1) * fase)
    y = int(y1 + (y2 - y1) * fase)

    pygame.draw.line(lienzo, (255, 255, 255), (x - 6, y), (x + 6, y))
    pygame.draw.line(lienzo, (255, 255, 255), (x, y - 6), (x, y + 6))
    detalles_ramas.luz(lienzo, (x, y), 14, (255, 255, 255), 60)


def dibujar_pinchazo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA ESTRELLITA ROJA EN LA YEMA DEL DEDO: SIENTE EL PINCHAZO SIN QUE LA AGUJA LA TOQUE."""

    if tiempo % 3 > 0.6:
        return

    x, y = MANO[0] + 2, MANO[1] + 4
    for i in range(8):
        angulo = i / 8 * math.pi * 2
        largo = 10 if i % 2 == 0 else 6
        pygame.draw.line(lienzo, (230, 40, 50), (x, y), (x + int(math.cos(angulo) * largo), y + int(math.sin(angulo) * largo)), 2)

    detalles_ramas.letras(lienzo, "!", x + 12, y - 28, (230, 40, 50), 3)


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL "JE JE" BAJITO DE LA OTRA MADRE, ALLA ATRAS, QUE SUBE Y SE BORRA."""

    fase = (tiempo * 0.5) % 1
    capa = pygame.Surface((80, 30), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "JE JE", 2, 6, (250, 220, 230, 255), 2)
    capa.set_alpha(int(200 * (1 - fase)))

    lienzo.blit(capa, (560, 70 - int(fase * 20)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_destello(lienzo, tiempo)
    dibujar_pinchazo(lienzo, tiempo)
    dibujar_risa(lienzo, tiempo)

    mostrar(ventana, lienzo)
