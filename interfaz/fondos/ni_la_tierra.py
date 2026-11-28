"""FONDO DIBUJADO CON CODIGO: AQUI NI LA TIERRA LE HACE CASO.

La escalera del otro mundo (escalera_otra.py). Coraline desea con todas sus
fuerzas que se la trague la tierra: en su nube se ve ella cayendo por un
agujero... pero el piso del descanso no se abre (un hoyito dibujado a lapiz
que se borra). La tos se oye de nuevo, mas cerca: un "COF" grande junto a
ella. Se usa en cap10_r18.

Lo que se mueve (ciclo de 6 s): la nube con Coraline que cae, el hoyito que
se dibuja y se borra en el piso, el "COF" cercano y el polvo.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra
from interfaz.fondos import detalles_ramas

X_CORALINE = escalera_otra.X_CORALINE
Y_DESCANSO = escalera_otra.Y_DESCANSO
CABEZA = (X_CORALINE + 2, Y_DESCANSO - 70)
NUBE = pygame.Rect(426, 120, 70, 52)
HOYO = pygame.Rect(X_CORALINE - 26, Y_DESCANSO - 2, 52, 8)

CAPAS = {}


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NUBE: UN AGUJERO NEGRO Y UNA CORALINE CHIQUITA QUE CAE DANDO VUELTAS."""

    detalles_ramas.nube(lienzo, NUBE, CABEZA)
    x, y = NUBE.centerx, NUBE.centery + 8
    pygame.draw.ellipse(lienzo, (20, 16, 24), (x - 16, y - 4, 32, 10))

    sprite = personajes.sprite_coraline_chica(True)
    chica = pygame.transform.scale(sprite, (sprite.get_width() // 4, sprite.get_height() // 4))
    chica = pygame.transform.rotate(chica, (tiempo * 200) % 360)
    caida = int((tiempo * 10) % 14)
    lienzo.blit(chica, (x - chica.get_width() // 2, y - 20 + caida - chica.get_height() // 2))


def dibujar_hoyo_de_lapiz(lienzo: pygame.Surface, fase: float) -> None:

    """UN HOYITO DIBUJADO A LAPIZ QUE APARECE EN EL PISO... Y SE BORRA: LA TIERRA NO SE ABRE."""

    if fase < 2 or fase > 4.5:
        return

    alfa = int(220 * (1 - abs(fase - 3.2) / 1.3))
    capa = pygame.Surface((HOYO.width + 2, HOYO.height + 2), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (*escalera_otra.COLOR_LAPIZ, max(0, alfa)), capa.get_rect(), 1)
    for i in range(4):
        pygame.draw.line(capa, (*escalera_otra.COLOR_LAPIZ, max(0, alfa // 2)), (8 + i * 10, 3), (12 + i * 10, 6))
    lienzo.blit(capa, HOYO.topleft)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = escalera_otra.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    escalera_otra.dibujar_polvo(lienzo, tiempo)

    dibujar_nube(lienzo, tiempo)
    dibujar_hoyo_de_lapiz(lienzo, fase)

    if fase > 4.4:
        brinco = int(abs(math.sin(tiempo * 8)) * 2)
        detalles_ramas.letras(lienzo, "COF", X_CORALINE + 40, Y_DESCANSO - 50 - brinco, (230, 226, 240), 3)

    mostrar(ventana, lienzo)
