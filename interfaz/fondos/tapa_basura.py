"""FONDO DIBUJADO CON CODIGO: LA LLAVE EN EL BOTE DE BASURA... Y LA TAPA SE MUEVE SOLA.

La cocina de verdad de dia (cocina_sola.py, como en plan_picnic.py), de cerca. Junto a
la barra hay un bote de basura de pedal. Coraline tiro ahi la llave y cerro
la tapa, pero un minuto despues la tapa empieza a levantarse sola, muy
despacio: por la rendija se asoman unos dedos blancos de unas rojas.
Coraline retrocede con los ojos muy abiertos. Se usa en cap13_r01.

Lo que se mueve (ciclo de 5 s): la tapa que sube poco a poco y vuelve a
caer, los dedos que se asoman, el "crrr" de la tapa y el susto de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import cocina_sola
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = cocina_sola.Y_PISO
BOTE = pygame.Rect(452, Y_PISO - 46, 34, 46)
X_CORALINE = 556
CICLO = 5.0

CAMARA_X = 190
CAMARA_Y = 100
CAMARA_ANCHO = 400

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    cocina_sola.dibujar_cocina(lienzo)

    # DE DIA, COMO EN plan_picnic.py
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((30, 22, 6))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
    pygame.draw.rect(lienzo, (200, 226, 246), (408, 108, 46, 62))
    pygame.draw.line(lienzo, (90, 80, 66), (431, 108), (431, 170), 2)
    pygame.draw.line(lienzo, (90, 80, 66), (408, 139), (454, 139), 2)
    brillo(lienzo, (431, 139), 120, (255, 236, 180), 60)

    # EL BOTE DE BASURA DE PEDAL
    bote = capa_vacia()
    pygame.draw.rect(bote, (170, 176, 184), BOTE, border_bottom_left_radius=4, border_bottom_right_radius=4)
    pygame.draw.line(bote, (210, 214, 220), (BOTE.x + 4, BOTE.y + 4), (BOTE.x + 4, BOTE.bottom - 4), 2)
    pygame.draw.rect(bote, (120, 124, 132), (BOTE.centerx - 6, BOTE.bottom - 4, 12, 4))
    pegar_con_contorno(lienzo, bote)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    return lienzo


def dibujar_tapa(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA TAPA SE LEVANTA DESDE ADENTRO, DESPACITO, Y LOS DEDOS SE ASOMAN POR LA RENDIJA."""

    fase = tiempo % CICLO
    abre = min(1.0, fase / 3.5) if fase < 4.2 else max(0.0, 1 - (fase - 4.2) / 0.2)
    angulo = abre * 0.5

    bisagra = (BOTE.right, BOTE.y)
    punta = (bisagra[0] - int(math.cos(angulo) * BOTE.width), bisagra[1] - int(math.sin(angulo) * BOTE.width))
    rendija_alto = bisagra[1] - punta[1]

    pygame.draw.rect(lienzo, (8, 8, 10), (BOTE.x + 1, BOTE.y - rendija_alto, BOTE.width - 2, rendija_alto + 1))
    for i in range(4):
        if rendija_alto < 3:
            break
        x = BOTE.x + 6 + i * 6
        alto = min(rendija_alto + 2, 4 + i % 2 * 2)
        pygame.draw.rect(lienzo, personajes.MANO_HUESO, (x, BOTE.y - alto, 3, alto + 1))
        pygame.draw.rect(lienzo, personajes.MANO_UNAS, (x, BOTE.y - alto, 3, 2))

    pygame.draw.line(lienzo, COLOR_CONTORNO, bisagra, punta, 7)
    pygame.draw.line(lienzo, (150, 156, 166), bisagra, punta, 5)

    if 0.3 < abre < 0.99:
        detalles_ramas.letras(lienzo, "CRRR", BOTE.x - 6, BOTE.y - 26, (240, 236, 220), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()
    dibujar_tapa(lienzo, tiempo)
    if (tiempo % CICLO) > 1.5:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO - 94)

    lienzo = detalles_ramas.camara(lienzo, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
