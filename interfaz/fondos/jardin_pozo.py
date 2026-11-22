"""PARTES COMPARTIDAS DEL CAPITULO 13: EL PRADO Y EL POZO VIEJO.

Detras de la casa rosa de verdad, pasando la cancha de tenis, hay un claro
con pasto alto y el pozo viejo: un aro de piedras grises con la boca negra.
Lo usan te_pozo, mano_cae y pozo_tablas:
  - dibujar_cielo(lienzo, hora): "tarde" (dorada) o "atardecer" (naranja y morado).
  - dibujar_prado(lienzo, hora): las lomas, los arboles, la casa a lo lejos y el pasto.
  - dibujar_pozo(lienzo, centro, ancho, como): el pozo; como es "abierto", "mantel"
    (con el mantel encima y las tacitas en las orillas) o "tablas" (tapado).
  - dibujar_pasto_alto(lienzo, tiempo, desde, hasta, y_piso): matas de pasto que se mecen.
"""

import math
import random

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, degradado, brillo

Y_PISO = 300

COLOR_PIEDRA = (178, 172, 160)
COLOR_PIEDRA_OSCURA = (118, 112, 106)
COLOR_MANTEL = (236, 232, 222)
COLOR_CUADRO = (200, 70, 80)

CIELOS = {
    "tarde": ((150, 186, 220), (246, 214, 160)),
    "atardecer": ((70, 60, 120), (246, 150, 90)),
}

PASTOS = {
    "tarde": ((120, 160, 80), (84, 120, 58)),
    "atardecer": ((86, 96, 70), (50, 56, 48)),
}


def dibujar_cielo(lienzo: pygame.Surface, hora: str) -> None:

    """CIELO EN DEGRADADO Y UN SOL BAJO (DORADO EN LA TARDE, NARANJA AL ATARDECER)."""

    arriba, abajo = CIELOS[hora]
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), arriba, abajo, 14)

    sol = (470, 120) if hora == "tarde" else (420, 196)
    color = (255, 236, 180) if hora == "tarde" else (255, 170, 100)
    brillo(lienzo, sol, 100, color, 110)
    pygame.draw.circle(lienzo, color, sol, 14)

    # NUBES ALARGADAS
    for cx, cy, largo in [(360, 70, 60), (560, 50, 80), (500, 150, 50)]:
        nube = mezclar(abajo, (255, 255, 255), 0.5) if hora == "tarde" else (200, 110, 120)
        pygame.draw.ellipse(lienzo, nube, (cx - largo // 2, cy - 4, largo, 8))
        pygame.draw.ellipse(lienzo, nube, (cx - largo // 4, cy - 9, largo // 2, 10))


def dibujar_prado(lienzo: pygame.Surface, hora: str) -> None:

    """LOMAS, UNA FILA DE ARBOLES OSCUROS, LA CASA ROSA CHIQUITA A LO LEJOS Y EL PASTO."""

    claro, oscuro = PASTOS[hora]

    # LA CASA ROSA A LO LEJOS (UNA SILUETA CON TORRECITA Y DOS VENTANAS)
    rosa = (220, 150, 170) if hora == "tarde" else (140, 90, 110)
    pygame.draw.rect(lienzo, rosa, (330, 206, 46, 40))
    pygame.draw.polygon(lienzo, (92, 44, 42), [(326, 208), (353, 188), (380, 208)])
    pygame.draw.rect(lienzo, mezclar(rosa, (0, 0, 0), 0.15), (322, 196, 9, 50))
    pygame.draw.polygon(lienzo, (92, 44, 42), [(320, 198), (326, 180), (333, 198)])
    for x in [340, 360]:
        ventana = (250, 220, 140) if hora == "atardecer" else (180, 196, 214)
        pygame.draw.rect(lienzo, ventana, (x, 216, 6, 7))

    # FILA DE ARBOLES DETRAS DEL CLARO
    azar = random.Random(3)
    arbol = mezclar(oscuro, (20, 30, 30), 0.3)
    for k in range(16):
        x = 390 + k * 18 + azar.randint(-4, 4)
        r = 14 + azar.randint(0, 8)
        pygame.draw.circle(lienzo, arbol, (x, 232 - azar.randint(0, 14)), r)
    pygame.draw.rect(lienzo, arbol, (390, 226, ANCHO - 390, 30))

    # LOMAS Y EL CLARO
    pygame.draw.ellipse(lienzo, mezclar(claro, oscuro, 0.3), (-80, 220, 520, 90))
    degradado(lienzo, pygame.Rect(0, 246, ANCHO, ALTO - 246), claro, oscuro, 8)

    # LA CANCHA DE TENIS VIEJA A LA IZQUIERDA: UNA REJA DE ALAMBRE CON POSTES
    reja = mezclar(oscuro, (200, 200, 200), 0.35)
    for x in range(30, 280, 4):
        for y in range(238, 262, 4):
            lienzo.set_at((x + (y // 4) % 2 * 2, y), reja)
    for x in range(30, 281, 50):
        pygame.draw.line(lienzo, mezclar(reja, (0, 0, 0), 0.3), (x, 232), (x, 264), 2)
    pygame.draw.line(lienzo, mezclar(reja, (0, 0, 0), 0.3), (30, 232), (280, 232), 2)

    # UN ARBOL GRANDE ADELANTE, A LA IZQUIERDA
    tronco = mezclar(oscuro, (60, 40, 30), 0.5)
    pygame.draw.polygon(lienzo, tronco, [(70, ALTO), (100, ALTO), (94, 200), (78, 200)])
    hojas = mezclar(arbol, (0, 0, 0), 0.15)
    for cx, cy, r in [(86, 180, 46), (50, 200, 34), (126, 196, 36)]:
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (cx, cy), r + 1)
    for cx, cy, r in [(86, 180, 46), (50, 200, 34), (126, 196, 36)]:
        pygame.draw.circle(lienzo, hojas, (cx, cy), r)
        pygame.draw.circle(lienzo, mezclar(hojas, claro, 0.35), (cx - r // 3, cy - r // 3), r // 2)
        for k in range(8):
            lienzo.set_at((cx - r // 2 + (k * 13) % r, cy - r // 2 + (k * 7) % r), mezclar(hojas, claro, 0.6))

    # PASTITO CORTO POR TODO EL PISO
    for k in range(260):
        x = azar.randrange(ANCHO)
        y = 250 + azar.randrange(ALTO - 250)
        pygame.draw.line(lienzo, mezclar(claro, (255, 255, 255), 0.15) if k % 3 else oscuro,
                         (x, y), (x + azar.randint(-1, 1), y - 3))


def dibujar_pozo(lienzo: pygame.Surface, centro: tuple, ancho: int, como: str) -> None:

    """EL POZO VIEJO VISTO UN POCO DESDE ARRIBA: ARO DE PIEDRAS, BOCA NEGRA Y LO QUE LO TAPE."""

    x, y = centro
    alto = ancho // 3
    aro = pygame.Rect(x - ancho // 2, y - alto // 2, ancho, alto)

    # EL MURITO DE PIEDRAS (LA PARTE DE ENFRENTE)
    frente = pygame.Rect(aro.x, y, ancho, alto // 2 + 10)
    pygame.draw.rect(lienzo, COLOR_PIEDRA_OSCURA, frente)
    pygame.draw.ellipse(lienzo, COLOR_PIEDRA_OSCURA, (aro.x, frente.bottom - alto // 2, ancho, alto))
    for fila in range(2):
        for k in range(7):
            px = aro.x + 4 + k * (ancho - 8) // 7 + (fila * (ancho // 14))
            py = y + 3 + fila * 8
            if px < aro.right - 8:
                pygame.draw.rect(lienzo, COLOR_PIEDRA, (px, py, ancho // 8, 6), border_radius=2)

    # LA ORILLA DE ARRIBA Y LA BOCA
    pygame.draw.ellipse(lienzo, COLOR_PIEDRA, aro.inflate(6, 4))
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, aro.inflate(6, 4), 1)
    boca = aro.inflate(-10, -6)

    if como == "abierto" or como == "hundido":
        pygame.draw.ellipse(lienzo, (6, 6, 10), boca)

    if como == "mantel":
        dibujar_mantel(lienzo, boca, 0)

    if como == "tablas":
        pygame.draw.ellipse(lienzo, (6, 6, 10), boca)
        # TABLAS ACOSTADAS ENCIMA DE LA BOCA, UNA JUNTO A OTRA, UN POCO CHUECAS
        grueso = max(4, alto // 4)
        for k in range(4):
            yy = aro.y - 2 + k * grueso
            chueco = (k % 2) * 3 - 1
            tabla = [(aro.x - 6, yy + chueco), (aro.right + 6, yy - chueco), (aro.right + 6, yy - chueco + grueso - 1),
                     (aro.x - 6, yy + chueco + grueso - 1)]
            pygame.draw.polygon(lienzo, (120, 90, 60), tabla)
            pygame.draw.polygon(lienzo, (70, 48, 34), tabla, 1)
            pygame.draw.line(lienzo, (150, 116, 80), (aro.x - 4, yy + chueco + 1), (aro.right + 4, yy - chueco + 1))
            lienzo.set_at((aro.x - 2, yy + chueco + grueso // 2), (200, 200, 210))
            lienzo.set_at((aro.right + 2, yy - chueco + grueso // 2), (200, 200, 210))


def dibujar_mantel(lienzo: pygame.Surface, boca: pygame.Rect, hundido: int) -> None:

    """EL MANTEL DE CUADROS SOBRE LA BOCA DEL POZO. hundido (0 A ...) LO HACE COLGAR HACIA ADENTRO."""

    mantel = boca.inflate(16, 8)
    pygame.draw.ellipse(lienzo, COLOR_MANTEL, mantel)
    for k in range(0, mantel.width, 8):
        pygame.draw.line(lienzo, COLOR_CUADRO, (mantel.x + k, mantel.y + 2), (mantel.x + k, mantel.bottom - 3), 3)
    for k in range(mantel.y + 3, mantel.bottom, 6):
        pygame.draw.line(lienzo, mezclar(COLOR_CUADRO, COLOR_MANTEL, 0.4), (mantel.x + 4, k), (mantel.right - 4, k), 2)
    if hundido > 0:
        sombra = pygame.Surface(mantel.size, pygame.SRCALPHA)
        pygame.draw.ellipse(sombra, (0, 0, 0, min(220, hundido * 20)), sombra.get_rect().inflate(-mantel.width // 3, -4))
        lienzo.blit(sombra, mantel.topleft)
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, mantel, 1)

    # LAS ORILLAS QUE CUELGAN POR ENFRENTE DEL MURITO
    for k in range(5):
        x = mantel.x + 6 + k * (mantel.width - 12) // 4
        pygame.draw.polygon(lienzo, COLOR_MANTEL, [(x - 5, mantel.centery + 2), (x + 5, mantel.centery + 2), (x, mantel.bottom + 6)])
        pygame.draw.line(lienzo, COLOR_CUADRO, (x, mantel.centery + 3), (x, mantel.bottom + 4))


def dibujar_tacita(lienzo: pygame.Surface, x: int, y: int, color: tuple) -> None:

    """UNA TACITA DE JUGUETE CON SU PLATITO. (x, y) ES DONDE SE APOYA."""

    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, (x - 6, y - 2, 13, 5))
    pygame.draw.ellipse(lienzo, (246, 246, 250), (x - 5, y - 2, 11, 4))
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 4, y - 8, 9, 7))
    pygame.draw.rect(lienzo, color, (x - 3, y - 7, 7, 5))
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (x + 5, y - 5), 2, 1)


def dibujar_pasto_alto(lienzo: pygame.Surface, tiempo: float, desde: int, hasta: int, y_piso: int,
                       color: tuple = (70, 110, 50)) -> None:

    """MATAS DE PASTO ALTO QUE SE MECEN CON EL AIRE."""

    for k, x in enumerate(range(desde, hasta, 5)):
        alto = 10 + (k * 7) % 9
        mece = int(math.sin(tiempo * 2 + k * 0.6) * 2)
        pygame.draw.line(lienzo, color, (x, y_piso), (x + mece, y_piso - alto), 1)
        pygame.draw.line(lienzo, mezclar(color, (255, 255, 200), 0.2), (x + 2, y_piso), (x + 2 + mece, y_piso - alto + 3), 1)
