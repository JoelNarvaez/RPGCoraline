"""FONDO DIBUJADO CON CODIGO: EL GATO TRAE LA TERCERA CANICA.

El mismo descanso de la escalera de escalera_otra.py, pero ahora con luz: la
canica que el gato deja caer a los pies de Coraline brilla calientita y
alumbra todo el rincon. El gato, muy satisfecho consigo mismo, todavia tiene
la rata colgando de la boca. Coraline ya abrio los ojos y le da las gracias:
salen corazoncitos. Se usa con "espejo" (el descanso queda a la izquierda) en
cap10_n04 y en su rama cap10_r04.

Lo que se mueve: el brillo de la canica que late, sus destellos, la cola de
la rata que cuelga, el gato que parpadea y los corazoncitos que suben.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra

Y_PISO = escalera_otra.Y_DESCANSO
X_CORALINE = 520
X_GATO = 598
CANICA = (556, Y_PISO - 3)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    escalera_otra.dibujar_escalera(lienzo)

    # LA LUZ TIBIA DE LA CANICA ALUMBRA EL RINCON (SE SUMA A LA PARED LILA)
    capa = pygame.Surface((ANCHO, ALTO))
    brillo(capa, CANICA, 130, (170, 110, 40), 255)
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_rata_en_la_boca(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA RATA COLGANDO DEL HOCICO DEL GATO, CABEZA ABAJO, CON LA COLA QUE SE MECE."""

    boca = (X_GATO - 6, Y_PISO - 46)
    mece = math.sin(tiempo * 2) * 6

    # LA RATA VA DE LADO, AGARRADA DEL LOMO, Y SE MECE UN POQUITO
    capa = pygame.Surface((40, 40), pygame.SRCALPHA)
    personajes.dibujar_rata_negra(capa, 20, 26, False, 0)
    capa = pygame.transform.rotate(capa, -40 + mece)
    lienzo.blit(capa, (boca[0] - capa.get_width() + 12, boca[1] - 14))

    # LA COLA CUELGA HASTA CASI EL PISO
    punta = (boca[0] - 22 + int(mece), Y_PISO - 8)
    pygame.draw.lines(lienzo, personajes.RATA_COLA, False,
                      [(boca[0] - 16, boca[1] + 8), (boca[0] - 20, boca[1] + 20), punta])


def dibujar_canica(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA TERCERA CANICA EN EL PISO: LATE Y ECHA DESTELLOS EN CRUZ."""

    late = (math.sin(tiempo * 3) + 1) / 2
    brillo(lienzo, CANICA, 18 + int(late * 6), (255, 220, 150), 150)
    pygame.draw.circle(lienzo, COLOR_CONTORNO, CANICA, 4)
    pygame.draw.circle(lienzo, (250, 210, 140), CANICA, 3)
    lienzo.set_at((CANICA[0] - 1, CANICA[1] - 1), (255, 255, 240))

    for k in range(4):
        angulo = k * math.pi / 2 + tiempo * 0.5
        largo = 6 + int(late * 5)
        fin = (CANICA[0] + int(math.cos(angulo) * largo), CANICA[1] + int(math.sin(angulo) * largo))
        pygame.draw.line(lienzo, (255, 240, 200), CANICA, fin)


def dibujar_corazones(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORAZONCITOS QUE SUBEN DE CORALINE HACIA EL GATO: LE DA LAS GRACIAS DE CORAZON."""

    for i in range(3):
        fase = (tiempo * 0.35 + i / 3) % 1
        x = X_CORALINE + 14 + int(fase * 40) + int(math.sin(tiempo * 2 + i) * 3)
        y = Y_PISO - 90 - int(fase * 40)
        color = mezclar((240, 110, 140), (150, 130, 170), fase)
        pygame.draw.circle(lienzo, color, (x - 2, y), 2)
        pygame.draw.circle(lienzo, color, (x + 2, y), 2)
        pygame.draw.polygon(lienzo, color, [(x - 4, y + 1), (x + 4, y + 1), (x, y + 5)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO, False, tiempo)
    dibujar_rata_en_la_boca(lienzo, tiempo)
    dibujar_canica(lienzo, tiempo)
    dibujar_corazones(lienzo, tiempo)

    mostrar(ventana, lienzo)
