"""PARTES COMPARTIDAS DEL CAPITULO 11: EL SALON DE LA OTRA MADRE.

Es el salon del otro departamento, el del final: papel tapiz color vino con
rombos, una chimenea con repisa a la derecha y, sobre la repisa, la bola de
nieve con dos figuritas adentro (los papas de Coraline). En la pared esta la
puerta pequena, que en este mundo da a una pared de ladrillos. Como el otro
mundo ya se esta gastando, los colores estan un poco apagados y las orillas
del cuarto se pierden en lo oscuro.

Lo usan salon_reclamo, bola_nieve, puerta_pasillo y salon_gato:
  - dibujar_salon(lienzo, puerta): pared, piso, chimenea y la puerta pequena
    ("cerrada", "ladrillos" o "pasillo").
  - dibujar_fuego(lienzo, tiempo): las llamas de la chimenea.
  - dibujar_bola_nieve(lienzo, centro, radio, tiempo): la bola con los papas y la nieve.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, degradado, brillo
from interfaz.fondos import personajes

Y_PISO = 300

CHIMENEA = pygame.Rect(540, 196, 92, Y_PISO - 196)
HOGAR = pygame.Rect(558, 236, 56, Y_PISO - 236)            # el hueco del fuego
REPISA = pygame.Rect(532, 190, 108, 8)
BOLA = (586, 172)                                           # la bola de nieve sobre la repisa
PUERTA = pygame.Rect(410, 226, 46, Y_PISO - 226)            # la puerta pequena

COLOR_PARED = (110, 46, 58)
COLOR_ROMBOS = (138, 70, 76)
COLOR_MADERA = (82, 50, 44)
COLOR_MADERA_CLARA = (122, 80, 62)
COLOR_PIEDRA = (150, 130, 124)

CAPAS = {}


def dibujar_pared(lienzo: pygame.Surface) -> None:

    """PAPEL TAPIZ COLOR VINO CON ROMBOS, MOLDURA ARRIBA Y ZOCLO."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), mezclar(COLOR_PARED, (0, 0, 0), 0.55), COLOR_PARED, 20)

    for fila, y in enumerate(range(30, Y_PISO - 20, 22)):
        for x in range(10 + (fila % 2) * 14, ANCHO, 28):
            pygame.draw.polygon(lienzo, mezclar(COLOR_ROMBOS, (0, 0, 0), 0.4 - y / Y_PISO * 0.4),
                                [(x, y - 4), (x + 3, y), (x, y + 4), (x - 3, y)])

    pygame.draw.rect(lienzo, (40, 18, 22), (0, 0, ANCHO, 12))
    pygame.draw.rect(lienzo, (150, 110, 80), (0, 12, ANCHO, 2))
    pygame.draw.rect(lienzo, COLOR_MADERA, (0, Y_PISO - 10, ANCHO, 10))
    pygame.draw.line(lienzo, COLOR_MADERA_CLARA, (0, Y_PISO - 11), (ANCHO, Y_PISO - 11))


def dibujar_piso(lienzo: pygame.Surface) -> None:

    """PISO DE DUELA CON UN TAPETE REDONDO, VISTO DE LADO."""

    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (78, 52, 44), (30, 20, 20), 6)

    y = Y_PISO + 4
    separacion = 6
    while y < ALTO:
        pygame.draw.line(lienzo, (44, 28, 26), (0, y), (ANCHO, y))
        y = y + separacion
        separacion = separacion + 2

    tapete = pygame.Rect(380, Y_PISO + 8, 250, 34)
    pygame.draw.ellipse(lienzo, (70, 40, 70), tapete)
    pygame.draw.ellipse(lienzo, (110, 70, 100), tapete.inflate(-16, -8), 2)
    pygame.draw.ellipse(lienzo, (140, 100, 70), tapete.inflate(-60, -18), 1)


def dibujar_chimenea(lienzo: pygame.Surface) -> None:

    """CHIMENEA DE PIEDRA CON REPISA DE MADERA Y UN ESPEJO OVALADO ENCIMA."""

    pygame.draw.rect(lienzo, COLOR_PIEDRA, CHIMENEA)
    for fila, y in enumerate(range(CHIMENEA.y + 2, CHIMENEA.bottom, 9)):
        pygame.draw.line(lienzo, mezclar(COLOR_PIEDRA, (0, 0, 0), 0.3), (CHIMENEA.x, y), (CHIMENEA.right, y))
        for x in range(CHIMENEA.x + (fila % 2) * 9, CHIMENEA.right, 18):
            pygame.draw.line(lienzo, mezclar(COLOR_PIEDRA, (0, 0, 0), 0.3), (x, y), (x, y + 9))
    pygame.draw.rect(lienzo, COLOR_CONTORNO, CHIMENEA, 1)

    pygame.draw.rect(lienzo, (16, 10, 12), HOGAR, border_top_left_radius=20, border_top_right_radius=20)
    pygame.draw.rect(lienzo, (60, 50, 48), (HOGAR.x - 4, HOGAR.bottom - 4, HOGAR.width + 8, 4))

    pygame.draw.rect(lienzo, COLOR_MADERA, REPISA)
    pygame.draw.line(lienzo, COLOR_MADERA_CLARA, REPISA.topleft, REPISA.topright)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, REPISA, 1)

    # ESPEJO OVALADO SOBRE LA REPISA, QUE YA NO REFLEJA NADA
    espejo = pygame.Rect(556, 70, 60, 74)
    pygame.draw.ellipse(lienzo, (170, 130, 70), espejo.inflate(8, 8))
    pygame.draw.ellipse(lienzo, (40, 30, 40), espejo)
    pygame.draw.arc(lienzo, (90, 80, 100), espejo.inflate(-14, -14), 2.0, 2.8, 2)

    # CANDELEROS EN LA REPISA
    for x in [544, 628]:
        pygame.draw.rect(lienzo, (180, 150, 90), (x - 2, REPISA.y - 12, 4, 12))
        pygame.draw.rect(lienzo, (230, 220, 200), (x - 1, REPISA.y - 20, 3, 8))


def dibujar_puerta(lienzo: pygame.Surface, como: str) -> None:

    """LA PUERTA PEQUENA. como: "cerrada", "ladrillos" (abierta, solo ladrillos) o "pasillo" (abierta, oscuro)."""

    marco = PUERTA.inflate(6, 4).move(0, -2)
    pygame.draw.rect(lienzo, (40, 20, 22), marco)

    if como == "cerrada":
        pygame.draw.rect(lienzo, (86, 64, 60), PUERTA)
        tablero = PUERTA.inflate(-14, -16)
        pygame.draw.rect(lienzo, (66, 48, 46), tablero, 1, border_top_left_radius=10, border_top_right_radius=10)
        pygame.draw.circle(lienzo, (150, 130, 90), (PUERTA.x + 6, PUERTA.centery), 2)
        return

    if como == "ladrillos":
        pygame.draw.rect(lienzo, (130, 56, 46), PUERTA)
        for fila, y in enumerate(range(PUERTA.y, PUERTA.bottom, 6)):
            pygame.draw.line(lienzo, (80, 36, 32), (PUERTA.x, y), (PUERTA.right - 1, y))
            for x in range(PUERTA.x + (fila % 2) * 6, PUERTA.right, 12):
                pygame.draw.line(lienzo, (80, 36, 32), (x, y), (x, y + 6))
    else:
        # EL PASILLO: CADA VEZ MAS OSCURO, CON UNA LUZ DEBIL AL FONDO
        for i in range(8):
            caja = PUERTA.inflate(-i * 5, -i * 7)
            pygame.draw.rect(lienzo, mezclar((40, 54, 70), (4, 4, 10), i / 7), caja)
        pygame.draw.rect(lienzo, (120, 150, 170), (PUERTA.centerx - 1, PUERTA.centery - 2, 3, 4))

    # LA HOJA DE LA PUERTA, ABIERTA HACIA LA IZQUIERDA (SE VE DE CANTO)
    hoja = [(PUERTA.x, PUERTA.y), (PUERTA.x - 18, PUERTA.y + 6), (PUERTA.x - 18, PUERTA.bottom + 2), (PUERTA.x, PUERTA.bottom)]
    pygame.draw.polygon(lienzo, (86, 64, 60), hoja)
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, hoja, 1)


def dibujar_muebles(lienzo: pygame.Surface) -> None:

    """UN SILLON DE RESPALDO ALTO A LA IZQUIERDA Y UNA LAMPARA DE PIE."""

    sillon = pygame.Rect(250, Y_PISO - 56, 70, 56)
    pygame.draw.rect(lienzo, (70, 40, 70), (sillon.x + 6, sillon.y, sillon.width - 12, 30), border_radius=8)
    pygame.draw.rect(lienzo, (90, 56, 90), (sillon.x, sillon.y + 26, sillon.width, 20), border_radius=4)
    pygame.draw.rect(lienzo, (60, 34, 60), (sillon.x, sillon.y + 18, 10, 30), border_radius=4)
    pygame.draw.rect(lienzo, (60, 34, 60), (sillon.right - 10, sillon.y + 18, 10, 30), border_radius=4)
    pygame.draw.line(lienzo, COLOR_MADERA, (sillon.x + 4, sillon.bottom - 10), (sillon.x + 4, sillon.bottom), 2)
    pygame.draw.line(lienzo, COLOR_MADERA, (sillon.right - 4, sillon.bottom - 10), (sillon.right - 4, sillon.bottom), 2)

    pygame.draw.line(lienzo, (40, 30, 30), (350, Y_PISO), (350, 170), 2)
    pygame.draw.line(lienzo, (40, 30, 30), (340, Y_PISO), (360, Y_PISO), 2)
    pygame.draw.polygon(lienzo, (210, 170, 120), [(338, 172), (362, 172), (356, 150), (344, 150)])
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(338, 172), (362, 172), (356, 150), (344, 150)], 1)


def dibujar_salon(lienzo: pygame.Surface, puerta: str) -> None:

    """EL SALON COMPLETO, SIN PERSONAJES. puerta: "cerrada", "ladrillos" O "pasillo"."""

    dibujar_pared(lienzo)
    dibujar_piso(lienzo)
    dibujar_muebles(lienzo)
    dibujar_chimenea(lienzo)
    dibujar_puerta(lienzo, puerta)

    # LUZ DE LA LAMPARA Y DE LA CHIMENEA
    brillo(lienzo, (350, 164), 90, (240, 190, 130), 50)
    brillo(lienzo, HOGAR.center, 100, (240, 130, 70), 60)

    # EL OTRO MUNDO YA SE ESTA APAGANDO: SE LE QUITA UN POCO DE COLOR
    gris = pygame.transform.grayscale(lienzo)
    gris.set_alpha(70)
    lienzo.blit(gris, (0, 0))


def dibujar_fuego(lienzo: pygame.Surface, tiempo: float) -> None:

    """LLAMAS QUE BAILAN EN EL HOGAR."""

    base = HOGAR.bottom - 5
    for i in range(6):
        x = HOGAR.x + 8 + i * 8
        alto = 10 + int((math.sin(tiempo * 9 + i * 1.7) + 1) * 5)
        pygame.draw.polygon(lienzo, (230, 120, 50), [(x - 5, base), (x + 5, base), (x, base - alto)])
        pygame.draw.polygon(lienzo, (255, 210, 120), [(x - 2, base), (x + 2, base), (x, base - alto // 2)])
    pygame.draw.rect(lienzo, (60, 34, 26), (HOGAR.x + 6, base, HOGAR.width - 12, 4))


def dibujar_bola_nieve(lienzo: pygame.Surface, centro: tuple, radio: int, tiempo: float, con_papas: bool = True) -> None:

    """LA BOLA DE NIEVE: BASE DE MADERA, DOS FIGURITAS (LOS PAPAS) Y COPOS QUE CAEN DESPACIO.

    Con con_papas = False la bola ya esta vacia (cap. 12): la nieve cae sobre nada.
    """

    x, y = centro
    r = radio

    # BASE
    base = pygame.Rect(x - r * 3 // 4, y + r - r // 4, r * 3 // 2, r // 2)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, base.inflate(2, 2))
    pygame.draw.rect(lienzo, (96, 60, 40), base)
    pygame.draw.line(lienzo, (140, 96, 60), base.topleft, base.topright)

    # EL VIDRIO, CON EL AGUA AZULOSA ADENTRO
    vidrio = pygame.Surface((r * 2 + 2, r * 2 + 2), pygame.SRCALPHA)
    pygame.draw.circle(vidrio, (180, 210, 230, 120), (r + 1, r + 1), r)
    lienzo.blit(vidrio, (x - r - 1, y - r - 1))

    # EL PISITO DE NIEVE Y LAS DOS FIGURITAS: PAPA (MAS ALTO) Y MAMA
    pygame.draw.ellipse(lienzo, (240, 244, 250), (x - r + 3, y + r // 3, r * 2 - 6, r // 2))
    escala = max(1, r // 12)
    pies = y + r // 3 + 2
    figuritas = [(-r // 4, 9, (80, 90, 140), (130, 74, 40)), (r // 4, 8, (150, 80, 90), (40, 30, 30))]
    if not con_papas:
        figuritas = []
    for dx, alto, color, pelo in figuritas:
        fx = x + dx
        pygame.draw.rect(lienzo, color, (fx - escala, pies - alto * escala, escala * 2 + 1, alto * escala - 3 * escala))
        pygame.draw.circle(lienzo, (236, 190, 150), (fx, pies - alto * escala - escala), escala * 2)
        pygame.draw.rect(lienzo, pelo, (fx - escala * 2, pies - alto * escala - escala * 3, escala * 4, escala * 2))
        # MANITAS LEVANTADAS PIDIENDO AYUDA
        brazo = int(math.sin(tiempo * 3 + dx) * escala)
        lienzo.set_at((fx - escala * 2, pies - alto * escala + brazo), (236, 190, 150))
        lienzo.set_at((fx + escala * 2, pies - alto * escala - brazo), (236, 190, 150))

    # COPOS QUE CAEN DENTRO DEL VIDRIO
    for k in range(10):
        cx = x - r + 4 + (k * 7) % (r * 2 - 8) + int(math.sin(tiempo + k) * 2)
        cy = y - r + 4 + int((tiempo * 6 + k * 9) % (r * 4 // 3))
        if math.dist((cx, cy), centro) < r - 2:
            lienzo.set_at((cx, cy), (255, 255, 255))

    # ORILLA Y REFLEJO DEL VIDRIO
    pygame.draw.circle(lienzo, COLOR_CONTORNO, centro, r + 1, 1)
    pygame.draw.circle(lienzo, (230, 240, 250), centro, r, 1)
    pygame.draw.arc(lienzo, (255, 255, 255), (x - r + 3, y - r + 3, r, r), 1.7, 2.9, 2)


def dibujar_brillo_bola(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA BOLA BRILLA UN POQUITO CADA TANTO: ALGO IMPORTANTE HAY AHI."""

    late = (math.sin(tiempo * 1.6) + 1) / 2
    if late > 0.7:
        brillo(lienzo, BOLA, 16, (220, 240, 255), int((late - 0.7) * 300))


def dibujar_bola_en_repisa(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA BOLA DE NIEVE CHIQUITA, EN SU LUGAR SOBRE LA REPISA."""

    dibujar_brillo_bola(lienzo, tiempo)
    dibujar_bola_nieve(lienzo, (BOLA[0], REPISA.y - 12), 10, tiempo)


def dibujar_coraline_con_gato(lienzo: pygame.Surface, x: int, tiempo: float, mira_derecha: bool = True) -> None:

    """CORALINE CHICA CON EL GATO EN BRAZOS, PARADA EN EL PISO DEL SALON."""

    personajes.dibujar_coraline_chica(lienzo, x, Y_PISO, mira_derecha)
    personajes.dibujar_gato_en_brazos(lienzo, x, Y_PISO, mira_derecha, tiempo)
