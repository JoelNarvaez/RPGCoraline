"""FONDO DIBUJADO CON CODIGO: UNA MANO HELADA TOMA LA DE CORALINE.

Muy de cerca, en lo oscuro del hueco detras del espejo: la mano de Coraline
(manga amarilla, guante azul sin dedos) y una mano palida de nino,
transparente, que sale de la oscuridad y la aprieta con mucho cuidado. Se usa
en cap07_r07.

La escena se dibuja a la mitad (320 x 180) y se agranda al doble, para que
los pixeles midan lo mismo que en las otras escenas de cerca del capitulo 7.

Lo que se mueve: la mano palida llega, aprieta un momento y se suelta (ciclo
de 7 s); su luz fria late, y salen chispitas de escarcha donde se tocan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, pegar_con_contorno
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

MITAD = (ANCHO // 2, ALTO // 2)
TOQUE = (250, 120)                  # donde se juntan las manos (en la mitad)

CICLO = 7.0

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    """TABLAS DEL HUECO, CASI NEGRAS, CON LA LUZ FRIA DEL VIDRIO ENTRANDO POR LA DERECHA."""

    fondo = pygame.Surface(MITAD)
    fondo.fill(hueco_espejo.COLOR_NEGRO)

    tabla = (26, 20, 26)
    junta = (14, 10, 16)

    for y in range(0, MITAD[1], 22):
        pygame.draw.rect(fondo, tabla, (0, y, MITAD[0], 21))
        pygame.draw.line(fondo, junta, (0, y + 21), (MITAD[0], y + 21))
        x = (y * 37) % 120 + 30
        pygame.draw.line(fondo, junta, (x, y), (x, y + 21))
        pygame.draw.line(fondo, junta, (x + 150, y), (x + 150, y + 21))

    detalles_ramas.luz(fondo, (MITAD[0], 90), 140, (90, 110, 160), 50)
    detalles_ramas.luz(fondo, TOQUE, 60, (150, 170, 220), 24)

    return fondo


def dibujar_mano_coraline(capa: pygame.Surface) -> None:

    """LA MANGA ENTRA DESDE ABAJO A LA IZQUIERDA; EL GUANTE ABIERTO CON LOS DEDOS HACIA ARRIBA."""

    pygame.draw.polygon(capa, personajes.AMARILLO, [(138, 182), (196, 182), (246, 140), (228, 124)])
    pygame.draw.line(capa, personajes.AMARILLO_SOMBRA, (186, 182), (240, 136), 4)
    pygame.draw.line(capa, personajes.AMARILLO_CLARO, (150, 180), (226, 128), 2)
    pygame.draw.polygon(capa, personajes.AMARILLO_SOMBRA, [(224, 122), (230, 118), (252, 138), (246, 142)])   # el puno

    # GUANTE AZUL MARINO
    pygame.draw.ellipse(capa, personajes.AZUL_OSCURO, (230, 108, 26, 28))
    pygame.draw.line(capa, personajes.AZUL, (236, 114), (250, 110), 2)

    # DEDOS DE PIEL QUE SALEN DEL GUANTE Y EL PULGAR
    for i in range(4):
        dedo = pygame.Rect(240 + i * 5, 96 + abs(i - 1) * 2, 5, 14)
        pygame.draw.rect(capa, personajes.PIEL_CHIBI, dedo, border_radius=2)
        pygame.draw.line(capa, personajes.PIEL_CHIBI_SOMBRA, (dedo.right - 1, dedo.y + 3), (dedo.right - 1, dedo.bottom - 1))
    pygame.draw.ellipse(capa, personajes.PIEL_CHIBI, (226, 108, 9, 16))


def mano_palida(apretar: int) -> pygame.Surface:

    """LA MANO DEL FANTASMA: BRAZO DELGADO DESDE ARRIBA A LA DERECHA Y DEDOS LARGOS QUE ABRAZAN LOS DE CORALINE."""

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    color = hueco_espejo.COLOR_FANTASMA
    sombra = hueco_espejo.COLOR_FANTASMA_SOMBRA

    pygame.draw.polygon(capa, sombra, [(322, 54), (322, 74), (276, 108), (268, 98)])
    pygame.draw.line(capa, color, (320, 60), (272, 100), 3)
    pygame.draw.ellipse(capa, color, (254 - apretar, 92, 22, 16))

    # CUATRO DEDOS LARGOS QUE CAEN SOBRE LOS DE CORALINE, Y EL PULGAR POR DETRAS
    for i in range(4):
        x = 256 - apretar - i * 2
        y = 98 + i * 4
        pygame.draw.line(capa, color, (x, y), (x - 14 + apretar, y + 6 + i), 3)
        pygame.draw.line(capa, sombra, (x, y + 2), (x - 14 + apretar, y + 8 + i))
    pygame.draw.line(capa, color, (262 - apretar, 108), (252 - apretar, 118), 3)

    # COMO TODOS LOS FANTASMAS, ES MEDIO TRANSPARENTE Y SE PIERDE HACIA EL BRAZO
    for y in range(MITAD[1]):
        for x in range(270, MITAD[0]):
            r, g, b, a = tuple(capa.get_at((x, y)))
            if a:
                capa.set_at((x, y), (r, g, b, int(a * max(0.0, 1 - (x - 270) / 50))))

    return capa


def crear_capas() -> None:

    fondo = crear_fondo()

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    dibujar_mano_coraline(capa)

    con_orilla = pygame.Surface(MITAD, pygame.SRCALPHA)
    pegar_con_contorno(con_orilla, capa)
    fondo.blit(con_orilla, (0, 0))

    CAPAS["fijo"] = fondo
    CAPAS["palida"] = [mano_palida(0), mano_palida(1), mano_palida(2)]


def presencia(tiempo: float) -> float:

    """QUE TANTO SE VE LA MANO PALIDA: LLEGA, SE QUEDA, SE VA Y TARDA EN VOLVER."""

    fase = tiempo % CICLO

    if fase < 1.5:
        return fase / 1.5
    if fase < 4.5:
        return 1.0
    if fase < 6:
        return 1 - (fase - 4.5) / 1.5

    return 0.0


def dibujar_palida(lienzo: pygame.Surface, tiempo: float) -> None:

    cuanto = presencia(tiempo)

    if cuanto <= 0:
        return

    fase = tiempo % CICLO
    apretar = 0
    if 2 < fase < 4:
        apretar = 2 if math.sin((fase - 2) * math.pi) > 0.5 else 1

    # LLEGA DESDE ARRIBA A LA DERECHA Y SE RETIRA POR AHI MISMO
    dx = int((1 - cuanto) * 22)
    dy = -int((1 - cuanto) * 16)

    mano = CAPAS["palida"][apretar].copy()
    mano.set_alpha(int(60 + cuanto * 130 + math.sin(tiempo * 3) * 15))
    lienzo.blit(mano, (dx, dy))

    detalles_ramas.luz(lienzo, (TOQUE[0] + 6, TOQUE[1] - 14), 30, (200, 216, 255), int(cuanto * 36))


def dibujar_escarcha(lienzo: pygame.Surface, tiempo: float) -> None:

    cuanto = presencia(tiempo)

    if cuanto > 0.6:
        partes_ramas.chispas(lienzo, (TOQUE[0] + 4, TOQUE[1] - 12), 22, tiempo, (220, 236, 255), 9)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000

    mitad = CAPAS["fijo"].copy()

    dibujar_palida(mitad, tiempo)
    dibujar_escarcha(mitad, tiempo)

    lienzo = pygame.transform.scale(mitad, (ANCHO, ALTO))
    partes_ramas.orillas(lienzo)

    # UN TINTE FRIO SOBRE TODO, MAS FUERTE CUANDO LA MANO ESTA AHI
    frio = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    frio.fill((*mezclar((0, 0, 0), (60, 80, 140), 1), int(presencia(tiempo) * 26)))
    lienzo.blit(frio, (0, 0))

    mostrar(ventana, lienzo)
