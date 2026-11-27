"""FONDO DIBUJADO CON CODIGO: NADIE CONTESTA EN LA CASA.

La cocina de verdad (cocina_sola.py) al anochecer, con la luz apagada. Sobre
la barra quedo la taza de cafe de la mamá, a la mitad y fria (ya no echa
vapor). Coraline llama a sus papás y nadie contesta: su globo dice ¿MAMÁ? y
luego ¿PAPÁ?, y el eco se pierde. Se usa en cap04_r21.

Lo que se mueve: el globo cambia de MAMÁ a PAPÁ, unas rayitas azules de frio
salen de la taza y el reloj de la pared sigue andando.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cocina_sola
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas

Y_PISO = cocina_sola.Y_PISO
X_CORALINE = 452
TAZA = (586, 230)                 # donde se apoya la taza en la barra

CAPAS = {}


def dibujar_taza(lienzo: pygame.Surface) -> None:

    """TAZA BLANCA CON UNA RAYITA ROJA, A LA MITAD DE CAFE, Y UNA CUCHARITA."""

    x, y = TAZA
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 8, y - 15, 16, 15))
    pygame.draw.rect(lienzo, (240, 236, 228), (x - 7, y - 14, 14, 13))
    pygame.draw.rect(lienzo, (190, 60, 60), (x - 7, y - 9, 14, 2))
    pygame.draw.arc(lienzo, detalles_ramas.COLOR_CONTORNO, (x + 5, y - 12, 8, 8), -1.6, 1.6, 2)
    pygame.draw.ellipse(lienzo, (90, 56, 40), (x - 6, y - 15, 12, 4))       # cafe frio, sin vapor
    pygame.draw.line(lienzo, (180, 180, 190), (x - 3, y - 18), (x + 1, y - 13), 1)
    pygame.draw.ellipse(lienzo, (200, 196, 190), (x - 11, y - 2, 22, 4))    # platito


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    cocina_sola.dibujar_cocina(lienzo)
    dibujar_taza(lienzo)

    # LA LUZ APAGADA: AZUL DE ANOCHECER QUE ENTRA POR LA VENTANA
    detalles_ramas.oscurecer(lienzo, (16, 22, 60, 130))
    brillo(lienzo, (431, 140), 100, (150, 170, 220), 40)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_llamado(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DE CORALINE: ¿MAMÁ? (3 s), ¿PAPÁ? (3 s) Y UN RATO DE SILENCIO."""

    fase = tiempo % 8

    if fase > 6:
        return

    texto = "¿MAMÁ?" if fase < 3 else "¿PAPÁ?"
    ancho = detalles_ramas.ancho_letras(texto, 2) + 14
    rect = pygame.Rect(X_CORALINE + 10, Y_PISO - 132, ancho, 20)

    detalles_ramas.burbuja(lienzo, rect, (X_CORALINE + 12, Y_PISO - 94))
    detalles_ramas.letras(lienzo, texto, rect.x + 7, rect.y + 6, detalles_ramas.COLOR_TINTA, 2)

    detalles_ramas.ondas(lienzo, (rect.right + 4, rect.centery), tiempo, (200, 210, 240), True)


def dibujar_frio(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES RAYITAS ONDULADAS AZULES SOBRE LA TAZA: YA ESTA FRIA."""

    x, y = TAZA[0], TAZA[1] - 22

    for i in range(3):
        dy = int(math.sin(tiempo * 2 + i) * 2)
        puntos = [(x - 6 + i * 5 + int(math.sin(k) * 1.5), y - k * 2 + dy) for k in range(5)]
        pygame.draw.lines(lienzo, (150, 200, 250), False, puntos, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cocina_sola.dibujar_reloj(lienzo, tiempo)
    dibujar_frio(lienzo, tiempo)
    dibujar_llamado(lienzo, tiempo)

    mostrar(ventana, lienzo)
