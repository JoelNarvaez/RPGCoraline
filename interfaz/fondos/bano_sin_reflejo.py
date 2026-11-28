"""FONDO DIBUJADO CON CODIGO: EN EL ESPEJO DEL BANO NO APARECE CORALINE.

El baño oscuro del departamento de los otros padres: azulejos verdosos,
lavabo con la llave que gotea y un espejo con marco. En el espejo se ve el
pasillo lila detras de ella (con la puerta del sotano al fondo)... pero
Coraline no aparece. Ella se aleja de espaldas, sin dejar de mirarlo. Se usa
en cap09_r09.

Lo que se mueve: la gota de la llave, el foco que falla, y en el espejo una
sombra que cruza el pasillo cada 7 s.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, degradado, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = 300
X_CORALINE = 452
ESPEJO = pygame.Rect(530, 92, 70, 86)
LLAVE = (565, 214)
FOCO = (565, 40)

CAPAS = {}


def crear_reflejo() -> pygame.Surface:

    """LO QUE SE VE EN EL ESPEJO: EL PASILLO LILA (DE espejo_otra_madre.py) CHIQUITO, SIN CORALINE."""

    pasillo = pygame.Surface((ANCHO, ALTO))
    espejo_otra_madre.dibujar_pasillo(pasillo)
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill((120, 120, 150))
    pasillo.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)

    reflejo = pygame.transform.scale(pasillo.subsurface(pygame.Rect(380, 80, 220, 270)), ESPEJO.inflate(-8, -8).size)
    puerta = pygame.Rect(reflejo.get_width() // 2 - 6, 26, 12, reflejo.get_height() - 30)
    pygame.draw.rect(reflejo, (20, 16, 22), puerta)
    pygame.draw.rect(reflejo, (90, 60, 50), puerta, 1)

    return reflejo


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (40, 54, 52), (86, 110, 104), 10)

    for y in range(0, Y_PISO, 14):
        pygame.draw.line(lienzo, (60, 78, 74), (0, y), (ANCHO, y))
    for x in range(0, ANCHO, 14):
        pygame.draw.line(lienzo, (60, 78, 74), (x, 0), (x, Y_PISO))

    pygame.draw.rect(lienzo, (70, 70, 80), (0, Y_PISO, ANCHO, ALTO - Y_PISO))
    for x in range(0, ANCHO, 20):
        pygame.draw.line(lienzo, (56, 56, 66), (x, Y_PISO), (x - 10, ALTO))

    capa = capa_vacia()
    pygame.draw.rect(capa, (150, 120, 70), ESPEJO)
    pygame.draw.rect(capa, (220, 226, 224), (LLAVE[0] - 26, 218, 52, 14), border_radius=4)     # lavabo
    pygame.draw.rect(capa, (200, 206, 204), (LLAVE[0] - 6, 232, 12, Y_PISO - 232))           # pie del lavabo
    pygame.draw.rect(capa, (170, 170, 180), (LLAVE[0] - 2, LLAVE[1] - 8, 4, 8))               # la llave
    pygame.draw.line(capa, (90, 80, 70), (FOCO[0], 0), FOCO)
    pygame.draw.circle(capa, (230, 230, 200), (FOCO[0], FOCO[1] + 4), 5)
    pegar_con_contorno(lienzo, capa)

    lienzo.blit(crear_reflejo(), ESPEJO.inflate(-8, -8).topleft)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_sombra(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN EL ESPEJO, CADA 7 s CRUZA UNA SOMBRA ALTA DE MELENA (LA OTRA MADRE) POR EL PASILLO."""

    fase = tiempo % 7
    if fase > 2:
        return

    adentro = ESPEJO.inflate(-8, -8)
    x = adentro.x + int(fase / 2 * (adentro.width + 20)) - 10
    vieja = lienzo.get_clip()
    lienzo.set_clip(adentro)
    pygame.draw.circle(lienzo, (16, 12, 20), (x, adentro.y + 26), 6)
    pygame.draw.polygon(lienzo, (16, 12, 20), [(x - 5, adentro.y + 32), (x + 5, adentro.y + 32),
                                               (x + 9, adentro.bottom), (x - 9, adentro.bottom)])
    lienzo.set_clip(vieja)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_sombra(lienzo, tiempo)

    # LA GOTA DE LA LLAVE
    caida = (tiempo % 1.6) / 1.6
    pygame.draw.rect(lienzo, (170, 200, 220), (LLAVE[0] - 1, LLAVE[1] + int(caida * 6), 2, 2))

    # EL FOCO FALLA: A VECES SE APAGA TODO UN INSTANTE
    if math.sin(tiempo * 13) > 0.9 and tiempo % 3 < 1:
        detalles_ramas.oscurecer(lienzo, (0, 0, 0, 120))
    else:
        detalles_ramas.luz(lienzo, (FOCO[0], FOCO[1] + 4), 60, (240, 240, 200), 30)

    detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, lienzo)
