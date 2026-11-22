"""FONDO DIBUJADO CON CODIGO: CORALINE VACIA SUS BOLSILLOS SOBRE LA CAMA.

Vista desde arriba, de cerca: la colcha de parches de su cama de verdad (los
mismos colores de la cama de valentia_gato.py, cap. 5), con la luz tibia de
la lampara del buro. Encima estan las cosas que trajo: tres canicas de
vidrio, la piedra con agujero (piedra.py), la llave negra y la bola de nieve
de salon_otro.py, ahora vacia. Las manos de Coraline la agitan y los copos
caen sobre nada. Se usa en cap12_n02 y en su rama cap12_r02.

dibujar_colcha() tambien la usa mano_cobija.py (el minijuego de la mano).

Lo que se mueve: la bola que se agita en las manos de Coraline, la nieve que
cae adentro, los reflejos de las canicas y el brillo de la llave.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import piedra
from interfaz.fondos import salon_otro

TAMANO_PARCHE = 36
COLORES_PARCHES = [(150, 80, 96), (90, 110, 150), (190, 150, 80), (110, 140, 100), (200, 186, 170)]

CANICAS = [((420, 236), (120, 170, 220)), ((448, 256), (220, 120, 110)), ((414, 270), (130, 200, 150))]
PIEDRA = (600, 236)
LLAVE = (580, 160)
BOLA = (512, 262)

CAPAS = {}


def dibujar_colcha(lienzo: pygame.Surface) -> None:

    """LA COLCHA DE PARCHES VISTA DESDE ARRIBA, CON PESPUNTES, ARRUGAS Y UN PARCHE DE FLORES."""

    for i, x in enumerate(range(0, ANCHO, TAMANO_PARCHE)):
        for j, y in enumerate(range(0, ALTO, TAMANO_PARCHE)):
            color = COLORES_PARCHES[(i * 2 + j * 3) % len(COLORES_PARCHES)]
            # ARRUGAS: CADA PARCHE UN POQUITO MAS CLARO U OSCURO
            sombra = math.sin(x * 0.02 + y * 0.03) * 0.12
            if sombra > 0:
                color = mezclar(color, (255, 255, 255), sombra)
            else:
                color = mezclar(color, (0, 0, 0), -sombra)
            parche = pygame.Rect(x, y, TAMANO_PARCHE, TAMANO_PARCHE)
            pygame.draw.rect(lienzo, color, parche)

            # DIBUJITO DEL PARCHE: RAYAS, PUNTOS O FLORES
            figura = (i + j) % 3
            claro = mezclar(color, (255, 255, 255), 0.25)
            if figura == 0:
                for k in range(4, TAMANO_PARCHE, 8):
                    pygame.draw.line(lienzo, claro, (x + k, y + 2), (x + k, y + TAMANO_PARCHE - 3))
            elif figura == 1:
                for k in range(6, TAMANO_PARCHE, 10):
                    for m in range(6, TAMANO_PARCHE, 10):
                        lienzo.set_at((x + k, y + m), claro)
            else:
                centro = (x + TAMANO_PARCHE // 2, y + TAMANO_PARCHE // 2)
                for angulo in range(5):
                    a = angulo * 1.256
                    pygame.draw.circle(lienzo, claro, (centro[0] + int(math.cos(a) * 4), centro[1] + int(math.sin(a) * 4)), 2)
                pygame.draw.circle(lienzo, (240, 210, 120), centro, 2)

            # PESPUNTE ALREDEDOR DEL PARCHE
            for k in range(0, TAMANO_PARCHE, 4):
                lienzo.set_at((x + k, y + 1), mezclar(color, (0, 0, 0), 0.35))
                lienzo.set_at((x + 1, y + k), mezclar(color, (0, 0, 0), 0.35))


def dibujar_canica(lienzo: pygame.Surface, centro: tuple, color: tuple, tiempo: float) -> None:

    """CANICA DE VIDRIO CON UN REMOLINO DE COLOR ADENTRO Y UN REFLEJO QUE SE MUEVE."""

    x, y = centro
    sombra = pygame.Surface((18, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 90), sombra.get_rect())
    lienzo.blit(sombra, (x - 7, y + 4))

    pygame.draw.circle(lienzo, COLOR_CONTORNO, centro, 7)
    pygame.draw.circle(lienzo, mezclar(color, (255, 255, 255), 0.55), centro, 6)
    pygame.draw.arc(lienzo, color, (x - 5, y - 5, 10, 10), 0.4, 3.4, 2)
    pygame.draw.arc(lienzo, mezclar(color, (0, 0, 0), 0.3), (x - 3, y - 3, 6, 6), 3.4, 6.2, 1)
    reflejo = int(math.sin(tiempo * 1.5 + x) * 1)
    pygame.draw.rect(lienzo, (255, 255, 255), (x - 3 + reflejo, y - 4, 2, 2))


def dibujar_llave(lienzo: pygame.Surface, centro: tuple, tiempo: float) -> None:

    """LA LLAVE NEGRA GRANDE, DE LADO, CON SU CORDEL, Y UN DESTELLO DE VEZ EN CUANDO."""

    x, y = centro
    negro = (22, 20, 26)
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (x - 18, y), 8)
    pygame.draw.circle(lienzo, negro, (x - 18, y), 7)
    pygame.draw.circle(lienzo, mezclar(COLORES_PARCHES[1], (0, 0, 0), 0.1), (x - 18, y), 3)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 12, y - 3, 30, 6))
    pygame.draw.rect(lienzo, negro, (x - 11, y - 2, 28, 4))
    for dx, alto in [(10, 7), (15, 5)]:
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x + dx - 1, y + 1, 5, alto + 1))
        pygame.draw.rect(lienzo, negro, (x + dx, y + 2, 3, alto - 1))
    pygame.draw.line(lienzo, (80, 76, 90), (x - 9, y - 1), (x + 14, y - 1))

    # EL CORDEL QUE TODAVIA NO SE CUELGA
    pygame.draw.lines(lienzo, (230, 220, 200), False, [(x - 25, y), (x - 34, y + 12), (x - 30, y + 28), (x - 40, y + 40)])

    if (tiempo % 3) < 0.3:
        pygame.draw.line(lienzo, (255, 255, 240), (x + 2, y - 6), (x + 2, y - 1))
        pygame.draw.line(lienzo, (255, 255, 240), (x, y - 4), (x + 4, y - 4))


def dibujar_manos_y_bola(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS MANOS DE CORALINE (CON SUS GUANTES SIN DEDOS) AGITAN LA BOLA VACIA."""

    agita = int(math.sin(tiempo * 14) * 3) if (tiempo % 3) < 1.0 else 0
    x, y = BOLA[0] + agita, BOLA[1]

    # LAS MANGAS AMARILLAS ENTRAN DESDE ABAJO DE LA ORILLA DERECHA
    for lado in [-1, 1]:
        mano = (x + lado * 24, y + 18)
        codo = (mano[0] + lado * 16, ALTO + 6)
        pygame.draw.line(lienzo, COLOR_CONTORNO, codo, mano, 22)
        pygame.draw.line(lienzo, personajes.CORALINE_COLORES["B"], codo, mano, 20)
        pygame.draw.line(lienzo, personajes.CORALINE_COLORES["C"], (codo[0] + lado * 6, codo[1]), (mano[0] + lado * 6, mano[1] + 4), 3)
        pygame.draw.circle(lienzo, COLOR_CONTORNO, mano, 8)
        pygame.draw.circle(lienzo, personajes.CORALINE_COLORES["E"], mano, 7)
        pygame.draw.circle(lienzo, personajes.CORALINE_COLORES["F"], (mano[0] - lado * 3, mano[1] - 3), 4)

    salon_otro.dibujar_bola_nieve(lienzo, (x, y), 24, tiempo * (3 if agita else 1), False)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    dibujar_colcha(lienzo)

    # LUZ TIBIA DE LA LAMPARA (ARRIBA A LA DERECHA) Y LO DEMAS EN PENUMBRA
    lienzo.fill((170, 156, 150), special_flags=pygame.BLEND_MULT)
    capa = pygame.Surface((ANCHO, ALTO))
    brillo(capa, (520, 200), 240, (100, 70, 34), 255)
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 4, 8, 22)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for centro, color in CANICAS:
        dibujar_canica(lienzo, centro, color, tiempo)
    dibujar_llave(lienzo, LLAVE, tiempo)
    dibujar_manos_y_bola(lienzo, tiempo)

    mostrar(ventana, lienzo)
