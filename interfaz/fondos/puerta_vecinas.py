"""FONDO DIBUJADO CON CODIGO: AFUERA DE LA PUERTA DE LAS ACTRICES.

El pasillo de la planta baja, frente al departamento de las senoritas Spink
y Forcible: pared crema con lambrin, la escalera que sube a la izquierda y la
puerta verde con su placa dorada y un tapete de bienvenida. Coraline pega la
oreja a la puerta. Adentro murmuran, y los perros olfatean por debajo. Se
usa en cap02_r03 y cap02_r16.

Lo que se mueve: los murmullos (rayitas que salen por la orilla de la
puerta), la nariz de un perro que se asoma por la rendija y la luz de
adentro.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos.pintura import tablas_de_madera
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes

Y_PISO = 300
PUERTA = pygame.Rect(540, 156, 56, Y_PISO - 156)
X_CORALINE = 521

COLOR_PARED = (196, 182, 150)
COLOR_PUERTA = (52, 92, 70)

CAPAS = {}


def dibujar_pasillo(lienzo: pygame.Surface) -> None:

    """PARED CREMA, LAMBRIN DE MADERA, PISO Y LA ESCALERA QUE SUBE A LA IZQUIERDA."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), mezclar(COLOR_PARED, (0, 0, 0), 0.55), COLOR_PARED, 20)

    pygame.draw.rect(lienzo, (92, 62, 46), (0, 240, ANCHO, Y_PISO - 240))
    pygame.draw.line(lienzo, (130, 92, 64), (0, 240), (ANCHO, 240), 2)

    for x in range(6, ANCHO, 40):
        pygame.draw.rect(lienzo, (76, 50, 38), (x, 248, 32, Y_PISO - 256), 1)

    tablas_de_madera(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (104, 72, 52), 9)

    # ESCALERA QUE SUBE HACIA LA IZQUIERDA: ESCALONES Y BARANDAL
    capa = capa_vacia()

    for k in range(7):
        alto = (k + 1) * 14
        pygame.draw.rect(capa, (120, 84, 60), (480 - k * 12, Y_PISO - alto, 14, alto))
        pygame.draw.line(capa, (150, 110, 80), (480 - k * 12, Y_PISO - alto), (493 - k * 12, Y_PISO - alto))

    pygame.draw.line(capa, (90, 60, 44), (420, 180), (494, 250), 5)
    pygame.draw.rect(capa, (90, 60, 44), (490, 240, 8, Y_PISO - 240))
    pygame.draw.circle(capa, (130, 92, 64), (494, 238), 5)

    pegar_con_contorno(lienzo, capa)


def dibujar_puerta(lienzo: pygame.Surface) -> None:

    """PUERTA VERDE CON TABLEROS, PLACA DORADA, PERILLA, MIRILLA Y TAPETE."""

    capa = capa_vacia()

    pygame.draw.rect(capa, (70, 48, 36), PUERTA.inflate(10, 6).move(0, -3))
    pygame.draw.rect(capa, COLOR_PUERTA, PUERTA)

    for y, alto in [(PUERTA.y + 8, 52), (PUERTA.y + 70, 60)]:
        tablero = pygame.Rect(PUERTA.x + 8, y, PUERTA.width - 16, alto)
        pygame.draw.rect(capa, mezclar(COLOR_PUERTA, (0, 0, 0), 0.25), tablero, 2)
        pygame.draw.line(capa, mezclar(COLOR_PUERTA, (255, 255, 255), 0.15), tablero.topleft, tablero.topright)

    # PLACA DORADA CON LOS NOMBRES (DOS RAYITAS)
    placa = pygame.Rect(PUERTA.centerx - 12, PUERTA.y + 24, 24, 10)
    pygame.draw.rect(capa, sala_actrices.COLOR_DORADO, placa)
    pygame.draw.line(capa, (120, 90, 40), (placa.x + 3, placa.y + 3), (placa.right - 4, placa.y + 3))
    pygame.draw.line(capa, (120, 90, 40), (placa.x + 3, placa.y + 6), (placa.right - 6, placa.y + 6))

    pygame.draw.circle(capa, sala_actrices.COLOR_DORADO, (PUERTA.x + 8, PUERTA.centery + 8), 3)
    pygame.draw.circle(capa, (30, 30, 36), (PUERTA.centerx, PUERTA.y + 16), 2)

    # TAPETE DE BIENVENIDA CON UN HUESITO DIBUJADO
    tapete = pygame.Rect(PUERTA.x - 6, Y_PISO + 2, PUERTA.width + 12, 10)
    pygame.draw.rect(capa, (150, 80, 70), tapete)
    pygame.draw.rect(capa, (236, 220, 200), (tapete.centerx - 6, tapete.y + 4, 12, 2))

    pegar_con_contorno(lienzo, capa)

    pygame.draw.rect(lienzo, (20, 14, 10), (PUERTA.x, PUERTA.bottom - 3, PUERTA.width, 3))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_pasillo(lienzo)
    dibujar_puerta(lienzo)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 2, True)

    # FOQUITO DEL PASILLO
    pygame.draw.line(lienzo, (40, 34, 30), (470, 0), (470, 34))
    pygame.draw.circle(lienzo, (255, 230, 170), (470, 38), 4)
    brillo(lienzo, (470, 60), 110, (255, 210, 140), 60)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_luz_rendija(lienzo: pygame.Surface) -> None:

    """LUZ CALIDA DE LA SALA POR DEBAJO DE LA PUERTA."""

    pygame.draw.rect(lienzo, sala_actrices.COLOR_LUZ_CALIDA, (PUERTA.x + 1, PUERTA.bottom - 2, PUERTA.width - 2, 2))

    if "luz" not in CAPAS:
        CAPAS["luz"] = pygame.Surface((100, 30), pygame.SRCALPHA)
        brillo(CAPAS["luz"], (50, 15), 40, sala_actrices.COLOR_LUZ_CALIDA, 60)

    lienzo.blit(CAPAS["luz"], (PUERTA.centerx - 50, PUERTA.bottom - 12))


def dibujar_nariz(lienzo: pygame.Surface, tiempo: float) -> None:

    """CICLO DE 4 SEGUNDOS: LA NARIZ NEGRA DE UN PERRO SE ASOMA POR LA RENDIJA Y OLFATEA."""

    fase = tiempo % 4

    if fase < 2.2:
        x = PUERTA.x + 34 + int(math.sin(tiempo * 9) * 1)
        pygame.draw.rect(lienzo, (16, 14, 18), (x, PUERTA.bottom - 2, 6, 3))
        lienzo.set_at((x + 1, PUERTA.bottom - 2), (90, 90, 100))


def dibujar_murmullos(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS ONDULADAS QUE SALEN POR LA ORILLA DE LA PUERTA HACIA LA OREJA DE CORALINE."""

    for k in range(3):

        fase = (tiempo * 0.6 + k / 3) % 1
        x = PUERTA.x - 2 - int(fase * 14)
        y = PUERTA.y + 50 + k * 12
        color = mezclar((250, 240, 220), COLOR_PARED, fase)

        for i in range(6):
            lienzo.set_at((x - i, y + int(math.sin(i * 1.4 + tiempo * 6) * 2)), color)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_luz_rendija(lienzo)
    dibujar_nariz(lienzo, tiempo)
    dibujar_murmullos(lienzo, tiempo)

    mostrar(ventana, lienzo)
