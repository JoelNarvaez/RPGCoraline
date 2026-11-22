"""FONDO DIBUJADO CON CODIGO: LA FIESTA DE TE ENCIMA DEL POZO.

El claro del prado detras de la casa (jardin_pozo.py) en una tarde dorada.
Coraline extendio el mantel viejo de cuadros justo encima de la boca del
pozo y lo sostiene con las tacitas de juguete en las orillas. Se sento a un
lado con dos munecas, como si nada pasara, y "sirve el te" cantando con su
voz mas alegre (le salen notitas). Pero el pasto alto de la izquierda se
mueve raro y, a veces, entre las hojas brilla una una roja. Se usa en
cap13_n02 y en su rama cap13_r02.

Lo que se mueve: las notitas que suben, el pasto que se mece, el vapor de
la tetera, el pasto que se agita solo y la una roja que se asoma.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, orillas_oscuras, mostrar
from interfaz.fondos import escalera_otra
from interfaz.fondos import jardin_pozo

Y_PISO = jardin_pozo.Y_PISO
POZO = (548, 292)
ANCHO_POZO = 92
X_CORALINE = 462
TACITAS = [(514, 287, (120, 160, 220)), (582, 287, (230, 150, 170)), (530, 297, (240, 210, 110)), (566, 297, (150, 200, 150))]
ESCONDITE = (396, Y_PISO + 16)          # donde esta escondida la mano, en el pasto

CAPAS = {}


def dibujar_muneca(lienzo: pygame.Surface, x: int, y_piso: int, vestido: tuple, pelo: tuple) -> None:

    """UNA MUNECA DE TRAPO SENTADA: CABEZA REDONDA, OJITOS DE BOTON, VESTIDO Y PIERNAS ESTIRADAS."""

    capa = capa_vacia()
    pygame.draw.polygon(capa, vestido, [(x - 7, y_piso - 2), (x + 7, y_piso - 2), (x + 4, y_piso - 16), (x - 4, y_piso - 16)])
    pygame.draw.line(capa, (236, 220, 200), (x + 2, y_piso - 2), (x + 10, y_piso - 1), 2)
    pygame.draw.circle(capa, (240, 214, 190), (x, y_piso - 21), 6)
    pygame.draw.arc(capa, pelo, (x - 7, y_piso - 28, 14, 12), 0.0, 3.14, 3)
    pegar_con_contorno(lienzo, capa)
    lienzo.set_at((x - 2, y_piso - 21), (30, 24, 30))
    lienzo.set_at((x + 2, y_piso - 21), (30, 24, 30))
    lienzo.set_at((x, y_piso - 18), (200, 80, 90))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "mantel")

    for x, y, color in TACITAS:
        jardin_pozo.dibujar_tacita(lienzo, x, y, color)

    # LA TETERA DE JUGUETE EN EL PASTO
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, (493, Y_PISO + 11, 16, 12))
    pygame.draw.ellipse(lienzo, (246, 246, 250), (494, Y_PISO + 12, 14, 10))
    pygame.draw.line(lienzo, (246, 246, 250), (507, Y_PISO + 15), (512, Y_PISO + 12), 2)
    pygame.draw.rect(lienzo, (120, 160, 220), (498, Y_PISO + 10, 6, 2))

    dibujar_muneca(lienzo, 612, Y_PISO + 16, (120, 150, 210), (150, 90, 50))
    dibujar_muneca(lienzo, 488, Y_PISO + 6, (230, 160, 90), (240, 200, 90))
    escalera_otra.dibujar_coraline_sentada(lienzo, X_CORALINE, Y_PISO + 14, False)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NOTITAS MUSICALES QUE SALEN DE CORALINE: CANTA CON SU VOZ MAS ALEGRE."""

    for k in range(3):
        fase = (tiempo * 0.5 + k / 3) % 1
        x = X_CORALINE + 14 + int(fase * 30) + int(math.sin(tiempo * 3 + k) * 4)
        y = Y_PISO - 60 - int(fase * 40)
        color = mezclar((80, 60, 120), (200, 190, 220), fase)
        pygame.draw.circle(lienzo, color, (x, y), 2)
        pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 7))
        if k % 2 == 0:
            pygame.draw.line(lienzo, color, (x + 2, y - 7), (x + 5, y - 5))


def dibujar_vapor(lienzo: pygame.Surface, tiempo: float) -> None:

    """VAPOR (DE MENTIRITA) QUE SALE DE LA TETERA."""

    for k in range(3):
        fase = (tiempo * 0.6 + k / 3) % 1
        x = 513 + int(math.sin(fase * 6 + k) * 2)
        y = Y_PISO + 10 - int(fase * 16)
        lienzo.set_at((x, y), mezclar((250, 250, 255), (180, 200, 150), fase))


def dibujar_escondite(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL PASTO ALTO DE LA IZQUIERDA: SE MECE, Y DE VEZ EN CUANDO SE SACUDE SOLO Y SE VE UNA UNA ROJA."""

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 360, 440, Y_PISO + 24)

    fase = tiempo % 4
    if fase < 1.2:
        sacude = int(math.sin(tiempo * 30) * 2)
        x, y = ESCONDITE
        for k in range(5):
            pygame.draw.line(lienzo, (90, 140, 60), (x - 6 + k * 3, y + 6), (x - 6 + k * 3 + sacude, y - 8))
        lienzo.set_at((x + 2, y - 2), (210, 40, 50))
        lienzo.set_at((x + 3, y - 2), (240, 90, 100))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 600, ANCHO, Y_PISO + 30)
    dibujar_vapor(lienzo, tiempo)
    dibujar_notas(lienzo, tiempo)
    dibujar_escondite(lienzo, tiempo)

    mostrar(ventana, lienzo)
