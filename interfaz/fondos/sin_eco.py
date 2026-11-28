"""FONDO DIBUJADO CON CODIGO: SU VOZ SUENA PLANA, SIN ECO.

El mundo gris de mundo_gris.py. Coraline llama al gato con las manos en la
boca: su globo "¡GATO!" sale con color, pero se va poniendo gris, se aplasta
y se deshace. Las ondas de su voz no rebotan: avanzan un poco y se quedan
planas, como rayas. Nadie contesta. Se usa en cap09_r17.

Lo que se mueve (ciclo de 5 s): el grito que sale, se aplasta y se borra; las
ondas que se aplanan; la ceniza y los arboles de papel.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, mostrar
from interfaz.fondos import mundo_gris
from interfaz.fondos import partes_ramas

Y_PISO = mundo_gris.Y_PISO
X_CORALINE = mundo_gris.X_CORALINE
BOCA = (X_CORALINE + 12, Y_PISO - 62)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = mundo_gris.crear_fijo()

    # LAS MANOS EN LA BOCA, COMO MEGAFONO (EN GRIS, COMO TODO)
    capa = capa_vacia()
    pygame.draw.line(capa, (150, 150, 150), (X_CORALINE + 2, Y_PISO - 50), (BOCA[0], BOCA[1] + 2), 4)
    pygame.draw.circle(capa, (60, 60, 64), (BOCA[0] + 1, BOCA[1] + 1), 3)
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO SALE DE COLOR, SE PONE GRIS Y SE APLASTA HASTA DESAPARECER."""

    fase = tiempo % 5

    if fase > 3.5:
        return

    gris = min(1.0, fase / 2)
    color = mezclar((250, 236, 200), (170, 170, 172), gris)
    tinta = mezclar((200, 60, 80), (110, 110, 114), gris)

    globo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    partes_ramas.globo_con_letras(globo, (BOCA[0] + 46, 170), "¡GATO!", BOCA, True, color, tinta, 2)

    if fase > 2:
        aplasta = (fase - 2) / 1.5
        rect = pygame.Rect(BOCA[0] - 2, 150, 110, 40)
        pedazo = globo.subsurface(rect).copy()
        alto = max(1, int(rect.height * (1 - aplasta)))
        globo.fill((0, 0, 0, 0), rect)
        globo.blit(pygame.transform.scale(pedazo, (rect.width, alto)), (rect.x, rect.bottom - alto))
        globo.set_alpha(int(255 * (1 - aplasta)))

    lienzo.blit(globo, (0, 0))


def dibujar_ondas_planas(lienzo: pygame.Surface, tiempo: float) -> None:

    """ONDAS QUE SALEN CURVAS Y SE VAN ENDEREZANDO HASTA SER RAYAS PLANAS QUE SE BORRAN."""

    for i in range(3):
        fase = (tiempo * 0.7 + i / 3) % 1
        x = BOCA[0] + 6 + int(fase * 50)
        alto = int(14 * (1 - fase)) + 2
        curva = int(6 * (1 - fase))
        color = mezclar((240, 240, 240), (150, 150, 154), fase)
        pygame.draw.lines(lienzo, color, False, [(x, BOCA[1] - alto), (x + curva, BOCA[1]), (x, BOCA[1] + alto)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for x, alto, gris in mundo_gris.ARBOLES:
        mundo_gris.dibujar_arbol_de_papel(lienzo, x, alto, gris, tiempo)

    mundo_gris.dibujar_ceniza(lienzo, tiempo)
    dibujar_ondas_planas(lienzo, tiempo)
    dibujar_grito(lienzo, tiempo)

    mostrar(ventana, lienzo)
