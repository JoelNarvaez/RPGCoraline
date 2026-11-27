"""FONDO DIBUJADO CON CODIGO: EL POZO SE TRAGA LOS NOMBRES (SIN ECO).

El pozo visto desde arriba, como lo ve Coraline asomada: el aro de piedras,
el pasto oscuro alrededor y la boca negrisima en medio. Las manos de Coraline
se agarran de la orilla. Los nombres que grita ("MAMÁ", "PAPÁ") bajan y se
hacen chiquitos hasta desaparecer en lo negro, y no regresa nada.
Se usa en cap05_r22.

Lo que se mueve: cada nombre baja girando y se borra (ciclo de 8 s, con un
rato de silencio al final) y unas hojitas caen al pozo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas

CENTRO = (504, 180)
RADIO_AFUERA = 128
RADIO_BOCA = 88

CAPAS = {}


def dibujar_aro(lienzo: pygame.Surface) -> None:

    """PIEDRAS ACOMODADAS EN CIRCULO, CON LA BOCA NEGRA QUE SE HACE MAS NEGRA HACIA EL CENTRO."""

    pygame.draw.circle(lienzo, jardin_pozo.COLOR_PIEDRA_OSCURA, CENTRO, RADIO_AFUERA)

    for anillo, radio in enumerate([RADIO_AFUERA - 12, RADIO_BOCA + 12]):
        cuantas = 26 if anillo == 0 else 20
        for i in range(cuantas):
            angulo = (i + anillo * 0.5) / cuantas * math.pi * 2
            x = CENTRO[0] + int(math.cos(angulo) * radio)
            y = CENTRO[1] + int(math.sin(angulo) * radio)
            pygame.draw.circle(lienzo, jardin_pozo.COLOR_PIEDRA, (x, y), 11 - anillo * 2)
            pygame.draw.circle(lienzo, mezclar(jardin_pozo.COLOR_PIEDRA, (255, 255, 255), 0.2), (x - 3, y - 3), 3)

    for paso in range(8):
        radio = RADIO_BOCA - paso * 10
        color = mezclar((24, 22, 30), (0, 0, 0), paso / 7)
        pygame.draw.circle(lienzo, color, CENTRO, max(radio, 2))


def dibujar_manos(lienzo: pygame.Surface) -> None:

    """LAS MANOS DE CORALINE AGARRADAS DE LA ORILLA DE ABAJO, CON LAS MANGAS AMARILLAS."""

    for x in (CENTRO[0] - 60, CENTRO[0] + 60):
        y = CENTRO[1] + RADIO_AFUERA - 30                 # sobre las piedras de enfrente
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 15, y + 18, 30, ALTO - y))
        pygame.draw.rect(lienzo, (232, 190, 52), (x - 13, y + 20, 26, ALTO - y))
        pygame.draw.rect(lienzo, (186, 140, 30), (x + 5, y + 20, 8, ALTO - y))
        pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 13, y, 26, 24))
        pygame.draw.ellipse(lienzo, (236, 196, 168), (x - 11, y + 2, 22, 20))
        for i in range(4):
            pygame.draw.line(lienzo, (204, 160, 140), (x - 8 + i * 5, y + 2), (x - 8 + i * 5, y + 8))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    lienzo.fill((26, 40, 34))

    for i in range(260):
        x = (i * 53) % ANCHO
        y = (i * 29) % ALTO
        pygame.draw.line(lienzo, (40, 62, 50), (x, y), (x + 1, y - 4))

    dibujar_aro(lienzo)
    dibujar_manos(lienzo)

    detalles_ramas.oscurecer(lienzo, (4, 8, 30, 90))
    brillo(lienzo, (CENTRO[0] - 60, CENTRO[1] - 100), 120, (160, 170, 230), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_nombre(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL NOMBRE BAJA AL FONDO: SE ACHICA, GIRA UN POCO Y SE APAGA. NO REGRESA NINGUN ECO."""

    fase = tiempo % 8

    if fase > 6:
        return

    texto = "MAMÁ" if fase < 3 else "PAPÁ"
    avance = (fase % 3) / 3

    letrero = pygame.Surface((detalles_ramas.ancho_letras(texto, 4) + 4, 30), pygame.SRCALPHA)
    detalles_ramas.letras(letrero, texto, 2, 8, (240, 236, 250, 255), 4)

    escala = 1 - avance * 0.9
    chico = pygame.transform.smoothscale(letrero, (max(int(letrero.get_width() * escala), 1),
                                                   max(int(letrero.get_height() * escala), 1)))
    chico = pygame.transform.rotate(chico, avance * 40)
    chico.set_alpha(int(255 * (1 - avance) ** 0.7))

    x = CENTRO[0] - chico.get_width() // 2
    y = int(CENTRO[1] + 70 * (1 - avance)) - chico.get_height() // 2
    lienzo.blit(chico, (x, y))


def dibujar_hojitas(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES HOJITAS QUE CAEN GIRANDO HACIA LA BOCA DEL POZO."""

    for i in range(3):
        fase = (tiempo * 0.2 + i / 3) % 1
        angulo = fase * 6 + i
        radio = int((RADIO_AFUERA + 10) * (1 - fase))
        x = CENTRO[0] + int(math.cos(angulo) * radio)
        y = CENTRO[1] + int(math.sin(angulo) * radio * 0.8)
        color = mezclar((150, 110, 60), (20, 20, 26), fase)
        pygame.draw.ellipse(lienzo, color, (x - 3, y - 2, 6, 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_hojitas(lienzo, tiempo)
    dibujar_nombre(lienzo, tiempo)

    mostrar(ventana, lienzo)
