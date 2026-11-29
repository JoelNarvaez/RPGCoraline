"""FONDO DIBUJADO CON CODIGO: PRENDEN LA LUZ Y NO HAY NADA. TIENE QUE ENFRENTARLO SOLA.

La recamara de los papas (recamara_papas.py), ahora con la lampara del buro
prendida: todo se ve calido y amarillo. Los papas se sentaron en la cama,
despeinados y con signos de pregunta; revisan la cabecera y no hay nada.
Coraline, ya de pie junto a la cama, aprieta los punos: tiene que
enfrentarlo sola (una chispa de decision). Se usa en cap12_r18.

Lo que se mueve: los signos de pregunta de los papas, la chispa de
Coraline y el foco de la lampara que zumba un poquito.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import recamara_papas
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

CAMA = recamara_papas.CAMA
Y_PISO = recamara_papas.Y_PISO
LAMPARA = (452, 214)
X_CORALINE = 470

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    recamara_papas.dibujar_cuarto(lienzo)

    # LA LUZ PRENDIDA: TODO MAS CALIDO Y CLARO
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((90, 70, 30))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
    brillo(lienzo, LAMPARA, 200, (255, 220, 150), 80)

    # BURO CON LAMPARA
    pygame.draw.rect(lienzo, (110, 76, 56), (LAMPARA[0] - 14, Y_PISO - 36, 28, 36))
    pygame.draw.line(lienzo, (80, 60, 50), (LAMPARA[0], Y_PISO - 36), (LAMPARA[0], LAMPARA[1] + 8), 2)
    pygame.draw.polygon(lienzo, (250, 230, 170), [(LAMPARA[0] - 12, LAMPARA[1] + 8), (LAMPARA[0] + 12, LAMPARA[1] + 8),
                                                  (LAMPARA[0] + 7, LAMPARA[1] - 8), (LAMPARA[0] - 7, LAMPARA[1] - 8)])
    recamara_papas.dibujar_cama(lienzo)

    # LA COBIJA PLANA Y LOS PAPAS SENTADOS (SOLO SE VEN DE LA CINTURA PARA ARRIBA)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, CAMA.inflate(2, 2))
    pygame.draw.rect(lienzo, (110, 100, 160), CAMA)

    papas = capa_vacia()
    casa_ramas.dibujar_papa(papas, 600, CAMA.y + 96, False)
    personajes.dibujar_mama(papas, 548, CAMA.y + 104, True, 1)
    recorte = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    recorte.blit(papas, (0, 0), pygame.Rect(0, 0, ANCHO, CAMA.y + 6))
    lienzo.blit(recorte, (0, 0))
    pygame.draw.rect(lienzo, (130, 120, 180), (CAMA.x + 40, CAMA.y, CAMA.width - 60, 8))

    detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(True), X_CORALINE, Y_PISO + 4)
    return lienzo


def dibujar_preguntas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i, (x, y) in enumerate([(552, 130), (604, 124)]):
        salto = int(abs(math.sin(tiempo * 3 + i)) * 4)
        detalles_ramas.letras(lienzo, "?", x, y - salto, (250, 240, 200), 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    if math.sin(tiempo * 30) > 0.95:
        detalles_ramas.oscurecer(lienzo, (0, 0, 0, 30))

    dibujar_preguntas(lienzo, tiempo)
    late = (math.sin(tiempo * 4) + 1) / 2
    partes_ramas.chispas(lienzo, (X_CORALINE + 2, Y_PISO - 98), 6 + int(late * 3), tiempo, (255, 230, 140), 5)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
