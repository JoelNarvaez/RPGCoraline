"""FONDO DIBUJADO CON CODIGO: LAS MANOS LE TIEMBLAN Y NO ATINA CON LA LLAVE.

Muy de cerca, del lado del pasillo: la madera gris de la puerta pequena con
su cerradura de metal. La mano de Coraline (guante azul) tiembla con la llave
negra y no atina al agujero. Sobre la madera crece una sombra alta, de dedos
larguisimos: alguien se acerca sin prisa (pasos "TAP... TAP"). Y el estomago
le gruñe. Se usa en cap03_r20 (escena volteada: las letras van al reves).

La escena se dibuja a la mitad (320 x 180) y se agranda al doble.

Lo que se mueve: la llave que tiembla y se pasa del agujero, la sombra que
crece y se encoge, los pasos y el "GRR".
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas

MITAD = (ANCHO // 2, ALTO // 2)
CERRADURA = (250, 110)

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    fondo = pygame.Surface(MITAD)
    degradado(fondo, pygame.Rect(0, 0, MITAD[0], MITAD[1]), (70, 66, 70), (46, 42, 48), 6)
    for x in range(0, MITAD[0], 22):
        pygame.draw.line(fondo, (40, 36, 40), (x, 0), (x, MITAD[1]), 2)
        for y in range(10 + x % 30, MITAD[1], 46):
            pygame.draw.arc(fondo, (56, 52, 58), (x + 4, y, 10, 20), 1.0, 4.0)
    pygame.draw.ellipse(fondo, (150, 140, 120), (CERRADURA[0] - 12, CERRADURA[1] - 18, 24, 40))
    pygame.draw.ellipse(fondo, (110, 100, 86), (CERRADURA[0] - 12, CERRADURA[1] - 18, 24, 40), 2)
    pygame.draw.circle(fondo, (8, 6, 10), (CERRADURA[0], CERRADURA[1] - 4), 4)
    pygame.draw.polygon(fondo, (8, 6, 10), [(CERRADURA[0] - 2, CERRADURA[1] - 2), (CERRADURA[0] + 2, CERRADURA[1] - 2),
                                            (CERRADURA[0] + 3, CERRADURA[1] + 8), (CERRADURA[0] - 3, CERRADURA[1] + 8)])

    return fondo


def dibujar_sombra(mitad: pygame.Surface, tiempo: float) -> None:

    """LA SOMBRA DE LA OTRA MADRE: CABEZA, CUELLO LARGO Y UNA MANO DE DEDOS LARGOS, QUE CRECE."""

    crece = (math.sin(tiempo * 0.7) + 1) / 2
    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    x = 60 + int(crece * 40)
    alto = 0.6 + crece * 0.4
    sombra = (0, 0, 0, 110)
    pygame.draw.circle(capa, sombra, (x, int(40 * alto)), int(22 * alto))
    pygame.draw.rect(capa, sombra, (x - 6, int(60 * alto), 12, int(40 * alto)))
    pygame.draw.polygon(capa, sombra, [(x - 30, int(100 * alto)), (x + 30, int(100 * alto)), (x + 50, MITAD[1]), (x - 50, MITAD[1])])
    for i in range(4):
        pygame.draw.line(capa, sombra, (x + 40, 100), (x + 70 + i * 6, 70 + i * 8), 3)
    mitad.blit(capa, (0, 0))


def dibujar_mano(mitad: pygame.Surface, tiempo: float) -> None:

    tiembla = (int(math.sin(tiempo * 23) * 5), int(math.cos(tiempo * 19) * 4))
    punta = (CERRADURA[0] - 6 + tiembla[0], CERRADURA[1] + 2 + tiembla[1])

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    pygame.draw.line(capa, (30, 26, 34), (punta[0] - 18, punta[1] + 4), punta, 3)
    pygame.draw.circle(capa, (30, 26, 34), (punta[0] - 22, punta[1] + 5), 5, 2)
    pygame.draw.ellipse(capa, personajes.AZUL_OSCURO, (punta[0] - 40, punta[1] - 4, 22, 20))
    pygame.draw.polygon(capa, personajes.AMARILLO, [(punta[0] - 40, punta[1] + 6), (punta[0] - 28, punta[1] + 16),
                                                     (punta[0] - 70, MITAD[1] + 4), (punta[0] - 100, MITAD[1] + 4)])
    con_orilla = pygame.Surface(MITAD, pygame.SRCALPHA)
    pegar_con_contorno(con_orilla, capa)
    mitad.blit(con_orilla, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()

    tiempo = pygame.time.get_ticks() / 1000

    mitad = CAPAS["fondo"].copy()
    dibujar_sombra(mitad, tiempo)
    dibujar_mano(mitad, tiempo)

    if tiempo % 2 < 0.5:
        partes_ramas.letras_al_reves(mitad, "TAP", 216, 20 + int(tiempo / 2) % 2 * 10, (200, 196, 200))
    if math.sin(tiempo * 1.7) > 0.5:
        partes_ramas.letras_al_reves(mitad, "GRR", 170, 150, (240, 200, 120), 2)

    lienzo = pygame.transform.scale(mitad, (ANCHO, ALTO))
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
