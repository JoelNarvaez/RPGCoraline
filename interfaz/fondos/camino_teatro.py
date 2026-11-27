"""FONDO DIBUJADO CON CODIGO: CORALINE Y EL GATO VAN AL DEPARTAMENTO DE LAS VECINAS.

La entrada del departamento de abajo, en la otra casa: la pared rosa de
tablitas (la misma de exterior_gato), una puerta roja de teatro con su
marquesina de focos que dice SPINK y FORCIBLE, dos carteles viejos de la
funcion y un tapete. Coraline camina hacia la puerta y el gato trota a su
lado, aunque dice que el no ayuda a nadie. Se usa en cap04_r11.

Lo que se mueve: los focos de la marquesina se prenden en cadena, el gato y
Coraline caminan en su lugar y una lucecita sale por debajo de la puerta.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = 300
PUERTA = pygame.Rect(560, 176, 50, Y_PISO - 176)
LETRERO = pygame.Rect(528, 118, 112, 46)
X_CORALINE = 470
X_GATO = 512

COLOR_PARED = (232, 146, 170)
COLOR_PARED_SOMBRA = (196, 112, 140)
COLOR_PUERTA = (150, 38, 58)
COLOR_DORADO = (220, 170, 90)

CAPAS = {}


def dibujar_pared(lienzo: pygame.Surface) -> None:

    """CIELO DE NOCHE ARRIBA Y LA PARED ROSA DE TABLITAS, CON SU ZOCLO DE PIEDRA."""

    exterior_gato.dibujar_cielo(lienzo)

    pygame.draw.rect(lienzo, COLOR_PARED, (360, 70, ANCHO - 360, Y_PISO - 70))
    pygame.draw.polygon(lienzo, (110, 50, 52), [(340, 74), (ANCHO, 54), (ANCHO, 74), (360, 86)])

    for y in range(90, Y_PISO - 20, 10):
        pygame.draw.line(lienzo, COLOR_PARED_SOMBRA, (360, y), (ANCHO, y))

    pygame.draw.rect(lienzo, (77, 65, 76), (360, Y_PISO - 20, ANCHO - 360, 20))
    for x in range(360, ANCHO, 26):
        pygame.draw.line(lienzo, (55, 47, 59), (x, Y_PISO - 20), (x, Y_PISO))

    # EL PISO DE PIEDRAS
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (92, 84, 96), (52, 46, 60), 4)
    for i in range(16):
        x = (i * 47) % ANCHO
        y = Y_PISO + 8 + (i * 19) % 50
        pygame.draw.ellipse(lienzo, (110, 100, 112), (x, y, 26, 8))


def dibujar_cartel(capa: pygame.Surface, x: int, color: tuple) -> None:

    """CARTEL DE LA FUNCION: UNA ESTRELLA DORADA Y UNA ACTRIZ CON LOS BRAZOS ARRIBA."""

    pygame.draw.rect(capa, (70, 40, 40), (x, 150, 36, 52))
    pygame.draw.rect(capa, color, (x + 3, 153, 30, 46))
    pygame.draw.circle(capa, (244, 230, 200), (x + 18, 168), 5)
    pygame.draw.line(capa, (244, 230, 200), (x + 18, 173), (x + 18, 188), 3)
    pygame.draw.line(capa, (244, 230, 200), (x + 18, 176), (x + 10, 166), 2)
    pygame.draw.line(capa, (244, 230, 200), (x + 18, 176), (x + 26, 166), 2)
    pygame.draw.line(capa, (244, 230, 200), (x + 18, 188), (x + 12, 196), 2)
    pygame.draw.line(capa, (244, 230, 200), (x + 18, 188), (x + 24, 196), 2)
    detalles_ramas.letras(capa, "HOY", x + 7, 156, COLOR_DORADO)


def dibujar_entrada(capa: pygame.Surface) -> None:

    """PUERTA ROJA CON MARCO DORADO, MARQUESINA, CARTELES Y TAPETE."""

    pygame.draw.rect(capa, (90, 30, 40), PUERTA.inflate(10, 6).move(0, 3))
    pygame.draw.rect(capa, COLOR_PUERTA, PUERTA)
    pygame.draw.rect(capa, mezclar(COLOR_PUERTA, (0, 0, 0), 0.25), PUERTA.inflate(-14, -20).move(0, -4), 2)
    pygame.draw.circle(capa, COLOR_DORADO, (PUERTA.right - 9, PUERTA.centery + 6), 3)
    pygame.draw.circle(capa, (250, 230, 180), (PUERTA.centerx, PUERTA.y + 20), 5)      # mirilla con luz

    # MARQUESINA
    pygame.draw.rect(capa, (60, 28, 36), LETRERO)
    pygame.draw.rect(capa, COLOR_DORADO, LETRERO, 2)
    pygame.draw.line(capa, (60, 28, 36), (LETRERO.x + 20, LETRERO.bottom), (LETRERO.x + 20, PUERTA.y - 6), 2)
    pygame.draw.line(capa, (60, 28, 36), (LETRERO.right - 20, LETRERO.bottom), (LETRERO.right - 20, PUERTA.y - 6), 2)

    for texto, y in [("SPINK", LETRERO.y + 10), ("Y FORCIBLE", LETRERO.y + 26)]:
        ancho = detalles_ramas.ancho_letras(texto, 1)
        detalles_ramas.letras(capa, texto, LETRERO.centerx - ancho // 2, y, (255, 226, 160))

    dibujar_cartel(capa, 404, (90, 120, 100))
    dibujar_cartel(capa, 456, (130, 70, 110))

    # TAPETE
    pygame.draw.rect(capa, (120, 40, 50), (PUERTA.x - 8, Y_PISO + 2, PUERTA.width + 16, 8))


def focos_marquesina() -> list:

    """DONDE VA CADA FOCO ALREDEDOR DEL LETRERO (EN ORDEN, PARA QUE PRENDAN EN CADENA)."""

    focos = []

    for x in range(LETRERO.x + 4, LETRERO.right, 9):
        focos.append((x, LETRERO.y - 1))

    for y in range(LETRERO.y + 8, LETRERO.bottom, 9):
        focos.append((LETRERO.right, y))

    for x in range(LETRERO.right - 4, LETRERO.x, -9):
        focos.append((x, LETRERO.bottom))

    return focos


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_pared(lienzo)

    capa = capa_vacia()
    dibujar_entrada(capa)
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, LETRERO.center, 110, (255, 190, 120), 50)
    brillo(lienzo, (PUERTA.centerx, Y_PISO), 60, (255, 170, 110), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_focos(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS FOCOS SE PRENDEN UNO TRAS OTRO, COMO LETRERO DE TEATRO."""

    focos = focos_marquesina()
    actual = int(tiempo * 10) % len(focos)

    for i, (x, y) in enumerate(focos):
        prendido = (i - actual) % 3 == 0
        pygame.draw.rect(lienzo, (255, 230, 150) if prendido else (150, 96, 70), (x - 1, y - 1, 3, 3))


def dibujar_rendija(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ QUE SALE POR DEBAJO DE LA PUERTA Y TIEMBLA, COMO SI ADENTRO HUBIERA FUNCION."""

    fuerza = 150 + int(math.sin(tiempo * 7) * 60)
    capa = pygame.Surface((PUERTA.width, 3), pygame.SRCALPHA)
    capa.fill((255, 200, 130, fuerza))
    lienzo.blit(capa, (PUERTA.x, Y_PISO - 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_focos(lienzo, tiempo)
    dibujar_rendija(lienzo, tiempo)

    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4 - rebote, True)

    trote = int(abs(math.sin(tiempo * 7)) * 3)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 6 - trote, True, tiempo)

    mostrar(ventana, lienzo)
