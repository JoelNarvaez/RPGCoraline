"""FONDO DIBUJADO CON CODIGO: LA OTRA MADRE ABRE LA PUERTA... Y SOLO HAY PASILLO.

El salon de la otra madre (salon_otro.py). Sonriendo, la otra madre saco la
llave negra (le cuelga de las manos) y abrio la puerta pequena para
demostrarle a Coraline que se equivoca: detras solo esta el pasillo oscuro,
del que sale aire frio. Coraline, con el gato en brazos, sabe que tiene una
sola oportunidad: el gato tiene las orejas atentas y la cola inquieta. Se
usa en cap11_n03 y en su rama cap11_r03.

Lo que se mueve: el aire frio que sale del pasillo, la llave que se mece y
brilla, la sonrisa de la otra madre, el gato y la chispa de "ahora o nunca".
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro

PUERTA = salon_otro.PUERTA
X_MADRE = 488
X_CORALINE = 378
MANOS = (X_MADRE, 212)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_salon(lienzo, "pasillo")

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_aire_frio(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS AZULES DE AIRE FRIO QUE SALEN DEL PASILLO Y SE ARRASTRAN POR EL PISO."""

    for k in range(6):
        fase = (tiempo * 0.4 + k / 6) % 1
        x = PUERTA.right - 6 + int(fase * 150)
        y = PUERTA.bottom - 8 - (k % 3) * 9 + int(math.sin(fase * 6 + k) * 3)
        largo = 6 + int(fase * 10)
        color = mezclar((170, 200, 230), (90, 50, 60), fase)
        pygame.draw.line(lienzo, color, (x, y), (x + largo, y))


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE NEGRA COLGANDO DE LOS DEDOS DE LA OTRA MADRE: SE MECE Y BRILLA."""

    mece = math.sin(tiempo * 2.4) * 0.35
    largo = 16
    punta = (MANOS[0] + int(math.sin(mece) * largo), MANOS[1] + int(math.cos(mece) * largo))

    # CONTORNO CLARO PARA QUE LA LLAVE NEGRA SE VEA SOBRE EL VESTIDO OSCURO
    for color, grueso in [((150, 140, 160), 4), ((24, 20, 28), 2)]:
        pygame.draw.line(lienzo, color, MANOS, punta, grueso)
        pygame.draw.circle(lienzo, color, MANOS, 4, grueso - 1)
        pygame.draw.line(lienzo, color, punta, (punta[0] + 4, punta[1]), grueso)
        pygame.draw.line(lienzo, color, (punta[0], punta[1] - 4), (punta[0] + 4, punta[1] - 4), grueso - 1)

    if (tiempo % 2.5) < 0.25:
        lienzo.set_at((punta[0] - 1, punta[1] - 6), (255, 250, 230))
        lienzo.set_at((punta[0] - 2, punta[1] - 6), (200, 200, 220))
        lienzo.set_at((punta[0] - 1, punta[1] - 7), (200, 200, 220))


def dibujar_chispa(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA CHISPITA BLANCA SOBRE CORALINE: SE LE OCURRIO ALGO (UNA SOLA OPORTUNIDAD)."""

    late = (math.sin(tiempo * 4) + 1) / 2
    x, y = X_CORALINE + 2, salon_otro.Y_PISO - 104
    largo = 3 + int(late * 3)
    color = mezclar((255, 220, 120), (255, 255, 255), late)

    pygame.draw.line(lienzo, color, (x - largo, y), (x + largo, y))
    pygame.draw.line(lienzo, color, (x, y - largo), (x, y + largo))
    lienzo.set_at((x - 2, y - 2), color)
    lienzo.set_at((x + 2, y + 2), color)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    salon_otro.dibujar_fuego(lienzo, tiempo)
    salon_otro.dibujar_bola_en_repisa(lienzo, tiempo)
    dibujar_aire_frio(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_llave(lienzo, tiempo)
    salon_otro.dibujar_coraline_con_gato(lienzo, X_CORALINE, tiempo, True)
    dibujar_chispa(lienzo, tiempo)

    mostrar(ventana, lienzo)
