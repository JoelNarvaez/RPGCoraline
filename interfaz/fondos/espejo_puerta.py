"""FONDO DIBUJADO CON CODIGO: EL ESPEJO SE ABRE COMO UNA PUERTA.

De cerca, el espejo del pasillo lila (espejo_otra_madre.py) con la luz
rojiza de escarabajo_espejo.py: el vidrio esta abierto como una puerta y
adentro hay un hueco oscuro de tablas viejas, que huele a humedad (gotas que
caen y aire frio que sale). Coraline esta en la orilla, a punto de entrar, y
la mano palida de dedos largos de la otra madre (la de dedos_largos.py) se
apoya en su espalda. Se usa en cap06_r20.

Lo que se mueve: las gotas que caen adentro, el aire frio, la oscuridad que
late y los dedos que empujan un poquito.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import escarabajo_espejo
from interfaz.fondos import dedos_largos
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

MARCO = pygame.Rect(470, 6, 160, 348)
HUECO = MARCO.inflate(-24, -28).move(0, 4)
X_CORALINE = 534
Y_CORALINE = 352
FACTOR = 2

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    pared = pygame.Surface((ANCHO, ALTO))
    espejo_otra_madre.dibujar_pasillo(pared)
    lienzo = detalles_ramas.camara(pared, 300, 40, 300)
    escarabajo_espejo.oscurecer(lienzo)

    # EL MARCO DORADO DEL ESPEJO, GRANDE
    pygame.draw.rect(lienzo, COLOR_CONTORNO, MARCO.inflate(4, 4), border_radius=12)
    pygame.draw.rect(lienzo, espejo_otra_madre.COLOR_MARCO, MARCO, border_radius=12)
    pygame.draw.rect(lienzo, espejo_otra_madre.COLOR_MARCO_LUZ, MARCO.inflate(-8, -8), 3, border_radius=10)

    # EL HUECO: TABLAS VIEJAS QUE SE PIERDEN EN LA OSCURIDAD
    degradado(lienzo, HUECO, (30, 22, 24), (8, 6, 10), 8)
    for y in range(HUECO.y + 10, HUECO.bottom, 22):
        pygame.draw.line(lienzo, (44, 32, 30), (HUECO.x, y), (HUECO.right - 1, y), 2)
    for x in (HUECO.x + 30, HUECO.x + 80):
        pygame.draw.line(lienzo, (24, 18, 20), (x, HUECO.y), (x, HUECO.bottom), 1)

    # EL VIDRIO ABIERTO COMO PUERTA, HACIA LA IZQUIERDA
    puerta = [(MARCO.x, MARCO.y + 6), (MARCO.x - 46, MARCO.y + 30), (MARCO.x - 46, MARCO.bottom - 20), (MARCO.x, MARCO.bottom - 4)]
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, puerta)
    pygame.draw.polygon(lienzo, espejo_otra_madre.COLOR_MARCO, [(x + 2, y) for x, y in puerta])
    pygame.draw.polygon(lienzo, (100, 90, 120), [(MARCO.x - 4, MARCO.y + 18), (MARCO.x - 40, MARCO.y + 38),
                                                 (MARCO.x - 40, MARCO.bottom - 28), (MARCO.x - 4, MARCO.bottom - 14)])

    # CORALINE AL DOBLE, EN LA ORILLA, MIRANDO HACIA ADENTRO
    sprite = personajes.sprite_coraline_chica(True)
    grande = pygame.transform.scale(sprite, (sprite.get_width() * FACTOR, sprite.get_height() * FACTOR))
    lienzo.blit(grande, (X_CORALINE - grande.get_width() // 2, Y_CORALINE - grande.get_height()))

    # EL BRAZO OSCURO DE LA OTRA MADRE QUE ENTRA DESDE LA IZQUIERDA
    pygame.draw.line(lienzo, COLOR_CONTORNO, (380, 330), (488, 250), 26)
    pygame.draw.line(lienzo, dedos_largos.VESTIDO, (380, 330), (488, 250), 22)

    brillo(lienzo, (X_CORALINE, 200), 90, (220, 80, 90), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_gotas(lienzo: pygame.Surface, tiempo: float) -> None:

    """GOTAS DE HUMEDAD QUE CAEN DESDE LAS TABLAS DE ARRIBA DEL HUECO."""

    for i in range(4):
        fase = (tiempo * 0.5 + i * 0.27) % 1
        x = HUECO.x + 92 + i * 9
        y = HUECO.y + 8 + int(fase * (HUECO.height - 20))
        pygame.draw.line(lienzo, (130, 150, 170), (x, y), (x, y + 4), 2)
        if fase > 0.94:
            pygame.draw.ellipse(lienzo, (120, 140, 160), (x - 4, HUECO.bottom - 8, 9, 3), 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    tamano = 10 + int((math.sin(tiempo * 1.5) + 1) * 5)
    pygame.draw.rect(lienzo, (0, 0, 0), (HUECO.right - 40 - tamano // 2, HUECO.centery - tamano * 2, tamano, tamano * 4))

    dibujar_gotas(lienzo, tiempo)

    # LOS DEDOS LARGOS EN LA ESPALDA DE CORALINE, EMPUJANDO UN POQUITO
    empuje = (math.sin(tiempo * 1.5) + 1) / 2
    dedos_largos.dibujar_mano(lienzo, (484 + int(empuje * 4), 254), -0.4, 70, 0.2)

    for i in range(4):
        fase = (tiempo * 0.4 + i / 4) % 1
        x = HUECO.x + 40 - int(fase * 90)
        y = HUECO.bottom - 10 - i * 6
        pygame.draw.line(lienzo, (170, 200, 220), (x - 10, y), (x + 8, y - 1))

    mostrar(ventana, lienzo)
