"""FONDO DIBUJADO CON CODIGO: LAS DOS CANICAS, LO UNICO CON COLOR EN TODO EL MUNDO.

Muy de cerca, en el mundo gris (mundo_gris.py): la mano de Coraline, toda
gris, abierta, con las dos canicas encima. Las canicas brillan tibias con
sus colores (azul y rosa) y su luz pinta un poquito el guante. Una vocecita
le da las gracias: hilitos palidos que salen de las canicas. Junto a ellas
queda el lugar vacio de la tercera (un circulo punteado). Se usa en
cap09_r15.

La escena se dibuja a la mitad (320 x 180) y se agranda al doble.

Lo que se mueve: el latido de luz de las canicas (con BLEND_ADD, para que no
se vea cafe), el remolino de color dentro, la ceniza y los hilitos de la voz.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas

MITAD = (ANCHO // 2, ALTO // 2)
CANICAS = [((236, 118), (120, 200, 230)), ((262, 112), (230, 150, 200))]
VACIA = (286, 120)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    """EL FONDO GRIS BORROSO Y LA MANO ABIERTA (MANGA, GUANTE Y DEDOS), TODO EN GRIS."""

    fondo = pygame.Surface(MITAD)
    degradado(fondo, pygame.Rect(0, 0, MITAD[0], MITAD[1]), (170, 170, 174), (110, 110, 114), 8)

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    pygame.draw.polygon(capa, personajes.AMARILLO, [(120, 182), (190, 182), (230, 148), (196, 126)])
    pygame.draw.line(capa, personajes.AMARILLO_SOMBRA, (180, 182), (222, 146), 4)
    pygame.draw.ellipse(capa, personajes.AZUL_OSCURO, (196, 112, 90, 40))
    for i in range(4):
        dedo = pygame.Rect(276 + (i % 2) * 2, 112 + i * 8, 22, 7)
        pygame.draw.rect(capa, personajes.PIEL_CHIBI, dedo, border_radius=3)
    pygame.draw.ellipse(capa, personajes.PIEL_CHIBI, (210, 98, 22, 14))

    con_orilla = pygame.Surface(MITAD, pygame.SRCALPHA)
    pegar_con_contorno(con_orilla, capa)
    fondo.blit(con_orilla, (0, 0))

    fondo = pygame.transform.grayscale(fondo)

    # EL LUGAR DE LA TERCERA CANICA: UN CIRCULO PUNTEADO
    for i in range(12):
        angulo = i / 12 * math.pi * 2
        fondo.set_at((VACIA[0] + int(math.cos(angulo) * 8), VACIA[1] + int(math.sin(angulo) * 8)), (220, 220, 224))

    return fondo


def dibujar_canicas(mitad: pygame.Surface, tiempo: float) -> None:

    for i in range(len(CANICAS)):

        (x, y), color = CANICAS[i]
        late = (math.sin(tiempo * 2 + i * 1.5) + 1) / 2

        # LA LUZ DE COLOR SE SUMA AL GRIS DE ALREDEDOR
        capa = pygame.Surface((60, 60))
        for radio, k in [(28, 0.25), (18, 0.5), (11, 0.9)]:
            pygame.draw.circle(capa, tuple(int(c * k * (0.5 + late * 0.5)) for c in color), (30, 30), radio)
        mitad.blit(capa, (x - 30, y - 30), special_flags=pygame.BLEND_ADD)

        pygame.draw.circle(mitad, (40, 40, 50), (x, y), 9)
        pygame.draw.circle(mitad, (236, 242, 250), (x, y), 8)

        for j in range(3):
            angulo = tiempo * 2 + j * 2.1 + i
            pygame.draw.circle(mitad, color, (x + int(math.cos(angulo) * 4), y + int(math.sin(angulo) * 4)), 2)
        pygame.draw.circle(mitad, color, (x, y), 2)
        pygame.draw.rect(mitad, (255, 255, 255), (x - 4, y - 5, 2, 2))


def dibujar_gracias(mitad: pygame.Surface, tiempo: float) -> None:

    """HILITOS PALIDOS QUE SUBEN ONDULANDO DE LAS CANICAS (LA VOCECITA QUE DA LAS GRACIAS)."""

    for i in range(len(CANICAS)):
        (x, y), color = CANICAS[i]
        fase = (tiempo * 0.5 + i * 0.5) % 1
        alfa = int(200 * (1 - fase))
        capa = pygame.Surface(MITAD, pygame.SRCALPHA)
        puntos = [(x + int(math.sin(fase * 6 + k * 0.6) * 4) + k, y - 12 - k * 3 - int(fase * 20)) for k in range(8)]
        pygame.draw.lines(capa, (240, 244, 255, alfa), False, puntos)
        mitad.blit(capa, (0, 0))


def dibujar_ceniza(mitad: pygame.Surface, tiempo: float) -> None:

    for i in range(14):
        x = (i * 37) % MITAD[0] + int(math.sin(tiempo + i) * 4)
        y = int((tiempo * 10 + i * 29) % MITAD[1])
        mitad.set_at((x, y), (200, 200, 204) if i % 2 else (100, 100, 104))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    mitad = CAPAS["fijo"].copy()
    dibujar_ceniza(mitad, tiempo)
    dibujar_canicas(mitad, tiempo)
    dibujar_gracias(mitad, tiempo)

    lienzo = pygame.transform.scale(mitad, (ANCHO, ALTO))
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
