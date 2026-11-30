"""FONDO DIBUJADO CON CODIGO: EL JARDIN DE ATRAS, CON LA CANCHA Y EL POZO ESCONDIDO."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mostrar, capa_vacia, pegar_con_contorno
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = jardin_pozo.Y_PISO
POZO = (548, 298)
ANCHO_POZO = 96
X_CORALINE = 462
CANCHA = pygame.Rect(512, 222, 112, 38)
ROSALES = [(612, Y_PISO - 4), (630, Y_PISO - 8)]

CAPAS = {}


def dibujar_cancha(lienzo: pygame.Surface) -> None:

    """LA CANCHA DE TENIS VIEJA: PISO VERDE DESLAVADO, LA RED CAIDA Y LA REJA ROTA."""

    pygame.draw.rect(lienzo, (96, 116, 96), (CANCHA.x, CANCHA.bottom - 10, CANCHA.width, 10))
    pygame.draw.line(lienzo, (190, 196, 180), (CANCHA.x + 4, CANCHA.bottom - 6), (CANCHA.right - 4, CANCHA.bottom - 6))
    # LA RED, CAIDA DE UN LADO
    pygame.draw.line(lienzo, (60, 60, 64), (CANCHA.centerx - 26, CANCHA.bottom - 18), (CANCHA.centerx + 24, CANCHA.bottom - 8), 2)
    for k in range(6):
        x = CANCHA.centerx - 22 + k * 8
        pygame.draw.line(lienzo, (110, 110, 116), (x, CANCHA.bottom - 16 + k * 2 // 2), (x + 2, CANCHA.bottom - 9))
    # POSTES Y ALAMBRE CHUECO, CON UN HUECO ROTO
    for x in range(CANCHA.x, CANCHA.right + 1, 22):
        inclinado = 2 if (x // 22) % 2 == 0 else -1
        pygame.draw.line(lienzo, (70, 72, 78), (x, CANCHA.bottom), (x + inclinado, CANCHA.y))
    for y in range(CANCHA.y + 4, CANCHA.bottom - 10, 5):
        for x in range(CANCHA.x, CANCHA.right, 5):
            if CANCHA.x + 50 < x < CANCHA.x + 72 and y > CANCHA.y + 12:
                continue   # EL HUECO ROTO DE LA REJA
            lienzo.set_at((x + (y // 5) % 2 * 2, y), (130, 134, 140))


def dibujar_rosal(lienzo: pygame.Surface, x: int, y_piso: int) -> None:

    """UN ROSAL SECO: TALLOS CAFES CON ESPINAS Y UNAS ROSAS MARCHITAS."""

    capa = capa_vacia()
    for k, (dx, alto) in enumerate([(-8, 30), (-3, 38), (3, 34), (8, 26), (0, 22)]):
        punta = (x + dx + int(math.sin(k) * 4), y_piso - alto)
        pygame.draw.line(capa, (92, 66, 46), (x + dx // 2, y_piso), punta, 2)
        lado = 1 if k % 2 == 0 else -1
        pygame.draw.line(capa, (92, 66, 46), (x + dx, y_piso - alto // 2), (x + dx + lado * 5, y_piso - alto // 2 - 4))
        if k % 2 == 1:
            pygame.draw.circle(capa, (120, 52, 60), punta, 3)
            capa.set_at((punta[0], punta[1] - 1), (150, 80, 84))
    pegar_con_contorno(lienzo, capa)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    dibujar_cancha(lienzo)
    detalles_ramas.oscurecer(lienzo, (60, 70, 90, 70))
    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")
    for x, y in ROSALES:
        dibujar_rosal(lienzo, x, y)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 6, True)
    partes_ramas.orillas(lienzo)
    return lienzo


def dibujar_cuervos(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS CUERVOS QUE CRUZAN EL CIELO ALETEANDO."""

    for k in range(2):
        fase = (tiempo * 0.07 + k * 0.4) % 1
        x = int(fase * (ANCHO + 60)) - 30
        y = 40 + k * 22 + int(math.sin(tiempo * 1.3 + k) * 6)
        ala = int(math.sin(tiempo * 9 + k * 2) * 3)
        pygame.draw.line(lienzo, COLOR_CONTORNO, (x - 5, y - ala), (x, y), 2)
        pygame.draw.line(lienzo, COLOR_CONTORNO, (x, y), (x + 5, y - ala), 2)


def dibujar_petalos(lienzo: pygame.Surface, tiempo: float) -> None:

    """PETALOS SECOS QUE SE DESPRENDEN DE LOS ROSALES Y SE LOS LLEVA EL AIRE."""

    for k in range(4):
        fase = (tiempo * 0.18 + k * 0.25) % 1
        x0, y0 = ROSALES[k % 2]
        x = x0 - int(fase * 90) + int(math.sin(tiempo * 2 + k) * 5)
        y = y0 - 28 + int(fase * 40)
        lienzo.set_at((x, y), (150, 70, 76))
        lienzo.set_at((x + 1, y), (120, 52, 60))


def dibujar_aire_frio(lienzo: pygame.Surface, tiempo: float) -> None:

    """AIRE FRIO, PALIDO, QUE SUBE DE LA BOCA DEL POZO."""

    for i in range(3):
        sube = (tiempo * 0.35 + i / 3) % 1
        capa = pygame.Surface((22, 10), pygame.SRCALPHA)
        pygame.draw.ellipse(capa, (220, 230, 250, int(90 * (1 - sube))), capa.get_rect())
        lienzo.blit(capa, (POZO[0] - 18 + i * 9 + int(math.sin(sube * 6 + i) * 4), POZO[1] - 18 - int(sube * 34)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()
    dibujar_cuervos(lienzo, tiempo)
    dibujar_aire_frio(lienzo, tiempo)
    dibujar_petalos(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 420, ANCHO, ALTO, (70, 100, 60))
    mostrar(ventana, lienzo)
