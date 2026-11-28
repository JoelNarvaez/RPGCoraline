"""FONDO DIBUJADO CON CODIGO: LOS PERROS SE ASOMAN POR ENCIMA DE LAS BUTACAS.

El teatro abandonado (teatro_abandonado.crear_base, sin los perros
sentados). Coraline quiso esconderse detras de las butacas, pero los perros
se asoman por encima del respaldo, uno por uno, mirandola sin parpadear con
ojos amarillos. No hay donde esconderse: Coraline corre hacia la salida, a la
izquierda. Se usa en cap08_r18.

Lo que se mueve: cada perro asoma la cabeza a su turno y se queda viendo
(ciclo de 6 s); sus ojos siguen a Coraline, que corre con saltitos y rayas de
velocidad.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import partes_ramas

X_CORALINE = 330
Y_CORALINE = teatro_abandonado.Y_CORALINE
PERROS = teatro_abandonado.PERROS
CICLO = 6.0

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_abandonado.crear_base()
    partes_ramas.orillas(lienzo)

    return lienzo


def cabeza_perro() -> pygame.Surface:

    """LA CABEZA DE UN PERRITO NEGRO (OREJAS CAIDAS Y HOCICO), SIN LOS OJOS."""

    capa = capa_vacia()
    x, y = 20, 20
    pygame.draw.ellipse(capa, (46, 38, 54), (x - 8, y - 7, 16, 14))
    pygame.draw.ellipse(capa, (46, 38, 54), (x - 12, y - 6, 6, 11))
    pygame.draw.ellipse(capa, (46, 38, 54), (x + 6, y - 6, 6, 11))
    pygame.draw.ellipse(capa, (70, 60, 78), (x - 4, y + 2, 8, 6))
    pygame.draw.rect(capa, (10, 8, 12), (x - 1, y + 3, 2, 2))
    pygame.draw.line(capa, (90, 80, 100), (x - 5, y - 6), (x + 3, y - 6))           # brillo arriba de la cabeza

    con_orilla = capa_vacia()
    pegar_con_contorno(con_orilla, capa)

    return con_orilla.subsurface(pygame.Rect(0, 0, 40, 40)).copy()


def asomado(i: int, tiempo: float) -> float:

    """CADA PERRO SALE A SU TURNO (0.5 s DESPUES DEL ANTERIOR) Y SE QUEDA HASTA QUE EMPIEZA OTRA VUELTA."""

    fase = tiempo % CICLO - i * 0.5

    if fase < 0:
        return 0.0

    return min(1.0, fase / 0.4)


def dibujar_perros(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(len(PERROS)):

        x, y = PERROS[i]
        cuanto = asomado(i, tiempo)

        if cuanto <= 0:
            continue

        # SE ASOMA POR ENCIMA DEL RESPALDO: SOLO SE VE LO QUE QUEDA ARRIBA DE LA BUTACA
        x = x - 36
        respaldo = y - 30
        cabeza_y = respaldo + 8 - int(cuanto * 22)

        vieja = lienzo.get_clip()
        lienzo.set_clip(pygame.Rect(0, 0, lienzo.get_width(), respaldo + 2))
        lienzo.blit(CAPAS["cabeza"], (x - 20, cabeza_y - 20))

        # LOS OJOS MIRAN HACIA CORALINE Y NO PARPADEAN
        mira = -1 if x > X_CORALINE else 1
        for dx in (-4, 3):
            pygame.draw.rect(lienzo, (240, 220, 120), (x + dx, cabeza_y - 2, 3, 3))
            pygame.draw.rect(lienzo, (20, 10, 10), (x + dx + (1 if mira > 0 else 0), cabeza_y - 1, 2, 2))
        lienzo.set_clip(vieja)


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE CORRE HACIA LA SALIDA (A LA IZQUIERDA) CON SALTITOS."""

    salto = int(abs(math.sin(tiempo * 9)) * 3)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE - salto, False)

    for i in range(3):
        largo = 10 + ((int(tiempo * 10) + i) % 3) * 4
        y = Y_CORALINE - 70 + i * 18 - salto
        pygame.draw.line(lienzo, (200, 196, 210), (X_CORALINE + 22, y), (X_CORALINE + 22 + largo, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["cabeza"] = cabeza_perro()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_abandonado.dibujar_criatura(lienzo, tiempo, 0)
    dibujar_perros(lienzo, tiempo)
    dibujar_coraline(lienzo, tiempo)

    mostrar(ventana, lienzo)
