"""FONDO DIBUJADO CON CODIGO: LA PUERTA YA NO ESTA, SOLO PARED LISA.

La entrada de la otra casa (despedida_otros.py), pero donde estaba la puerta
al jardin ahora hay pared lisa, del mismo lila que todo lo demas: apenas se
adivina la forma de la puerta, como un fantasma. Coraline la toca con la
mano. Desde la derecha, fuera de la escena, llega la voz de la otra madre
terminando de contar: ¡DIEZ!, y su sombra larga se estira por el piso.
Se usa en cap06_r17.

Lo que se mueve: la sombra que avanza por el piso, el globo de "¡DIEZ!" que
late y la forma de la puerta que se borra y aparece.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, degradado, orillas_oscuras, mostrar
from interfaz.fondos import despedida_otros
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = despedida_otros.Y_PISO
PUERTA = despedida_otros.PUERTA
X_CORALINE = 480

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    despedida_otros.dibujar_entrada(lienzo)

    # LA PARED LISA TAPA LA PUERTA (Y SU HOJA ABIERTA): MISMO DEGRADADO QUE LA PARED
    hueco = PUERTA.inflate(40, 10).move(8, -4)
    pared = pygame.Surface((ANCHO, ALTO))
    degradado(pared, pygame.Rect(0, 0, ANCHO, Y_PISO), (90, 60, 96), despedida_otros.COLOR_PARED, 14)
    lienzo.blit(pared, hueco.topleft, hueco)
    pygame.draw.rect(lienzo, (110, 76, 110), (hueco.x, 220, hueco.width, 4))

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)

    # LA MANO DE CORALINE TOCANDO LA PARED
    pygame.draw.line(lienzo, (232, 190, 52), (X_CORALINE - 10, Y_PISO - 46), (PUERTA.right + 4, Y_PISO - 56), 4)
    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (PUERTA.right + 4, Y_PISO - 56), 4)
    pygame.draw.circle(lienzo, (236, 196, 168), (PUERTA.right + 4, Y_PISO - 56), 3)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_fantasma_puerta(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA ORILLA DE LA PUERTA QUE YA NO ESTA: UNA LINEA PUNTEADA QUE APARECE Y SE BORRA."""

    fuerza = (math.sin(tiempo * 1.3) + 1) / 2
    color = mezclar(despedida_otros.COLOR_PARED, (230, 210, 240), fuerza * 0.6)

    for y in range(PUERTA.y, PUERTA.bottom, 4):
        lienzo.set_at((PUERTA.x, y), color)
        lienzo.set_at((PUERTA.right, y), color)
    for x in range(PUERTA.x, PUERTA.right, 4):
        lienzo.set_at((x, PUERTA.y), color)


def dibujar_sombra(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA SOMBRA LARGUISIMA DE LA OTRA MADRE QUE ENTRA POR LA DERECHA SOBRE EL PISO."""

    avance = (math.sin(tiempo * 0.7) + 1) / 2
    punta = ANCHO - 60 - int(avance * 70)

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(capa, (20, 6, 20, 120), [(ANCHO, Y_PISO + 4), (punta, Y_PISO + 14), (punta - 6, Y_PISO + 24),
                                                 (ANCHO, Y_PISO + 40)])
    pygame.draw.circle(capa, (20, 6, 20, 120), (punta, Y_PISO + 18), 10)
    lienzo.blit(capa, (0, 0))


def dibujar_diez(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GRITO "¡DIEZ!" QUE LLEGA DESDE LA DERECHA."""

    tamano = 3 if (tiempo * 2) % 1 < 0.5 else 2
    texto = "¡DIEZ!"
    ancho = detalles_ramas.ancho_letras(texto, tamano) + 14
    rect = pygame.Rect(ANCHO - ancho - 14, 72, ancho, tamano * 5 + 12)

    detalles_ramas.burbuja(lienzo, rect, (ANCHO + 4, 120))
    detalles_ramas.letras(lienzo, texto, rect.x + 7, rect.y + 6, (170, 20, 50), tamano)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_fantasma_puerta(lienzo, tiempo)
    dibujar_sombra(lienzo, tiempo)
    dibujar_diez(lienzo, tiempo)

    if tiempo % 2 < 1.3:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO - 92)

    mostrar(ventana, lienzo)
