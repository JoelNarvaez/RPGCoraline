"""FONDO DIBUJADO CON CODIGO: EL PASILLO OSCURO VISTO POR LA PIEDRA.

Se ve desde los ojos de Coraline, como en vista_piedra.py: la puerta abierta
y el pasillo de pasillo_oscuro.py, de cerca (agrandados x2). Afuera de la
piedra el pasillo se ve como siempre. Por el agujero se ve como es de verdad:
gris, con las paredes que se inflan y desinflan como si respiraran, y al
fondo, donde deberia estar la luz, solo un hueco gris. Se usa en cap03_r04 y
cap03_r19.

Lo que se mueve: la piedra recorre despacio el pasillo hasta el fondo y las
costillas de las paredes laten.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mezclar, orillas_oscuras, mostrar
from interfaz.fondos import pasillo_oscuro
from interfaz.fondos import piedra
from interfaz.fondos import vista_piedra

ZONA = pygame.Rect(320, 110, ANCHO // 2, ALTO // 2)       # el pedazo que se agranda x2 (la puerta y el pasillo)
RADIO_AGUJERO = vista_piedra.RADIO_AGUJERO
BORDE_PIEDRA = vista_piedra.BORDE_PIEDRA

# EL HUECO DE LA PUERTA Y EL FONDO DEL PASILLO, YA AGRANDADOS
HUECO = pygame.Rect((pasillo_oscuro.HUECO.x - ZONA.x) * 2, (pasillo_oscuro.HUECO.y - ZONA.y) * 2,
                    pasillo_oscuro.HUECO.width * 2, pasillo_oscuro.HUECO.height * 2)
FONDO = ((pasillo_oscuro.FONDO_PASILLO.centerx - ZONA.x) * 2, (pasillo_oscuro.FONDO_PASILLO.centery - ZONA.y) * 2)

CAPAS = {}


def crear_capas() -> None:

    """LA VISTA NORMAL (EN LA SOMBRA DE LA PIEDRA) Y LA DE VERDAD (GRIS, SIN LA LUZ DEL FONDO)."""

    cuarto = pygame.Surface((ANCHO, ALTO))
    pasillo_oscuro.dibujar_salon(cuarto)
    pasillo_oscuro.dibujar_pasillo(cuarto)

    cerca = pygame.transform.scale(cuarto.subsurface(ZONA), (ANCHO, ALTO))

    afuera = cerca.copy()
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill((150, 160, 180))
    afuera.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)

    # LA LUZ DEL FONDO SI SE VE AFUERA DE LA PIEDRA
    pygame.draw.rect(afuera, (200, 190, 160), (FONDO[0] - 6, FONDO[1] - 8, 12, 16))
    orillas_oscuras(afuera)
    CAPAS["afuera"] = afuera

    verdad = pygame.transform.grayscale(cerca)
    tinte.fill(vista_piedra.COLOR_VERDAD)
    verdad.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)

    # AL FONDO NO HAY LUZ: HAY UN HUECO GRIS
    pygame.draw.ellipse(verdad, (96, 96, 104), (FONDO[0] - 10, FONDO[1] - 12, 20, 24))
    CAPAS["verdad"] = verdad

    mascara = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_AGUJERO, RADIO_AGUJERO), RADIO_AGUJERO)
    CAPAS["mascara"] = mascara


def dibujar_costillas(superficie: pygame.Surface, tiempo: float) -> None:

    """LINEAS CURVAS EN LAS PAREDES DEL PASILLO QUE SE ABREN Y SE CIERRAN: COMO SI RESPIRARA."""

    respira = math.sin(tiempo * 1.8)

    for i in range(7):

        avance = i / 7
        x_izq = int(HUECO.x + (FONDO[0] - HUECO.x) * avance)
        x_der = int(HUECO.right + (FONDO[0] - HUECO.right) * avance)
        arriba = int(HUECO.y + (FONDO[1] - HUECO.y) * avance)
        abajo = int(HUECO.bottom + (FONDO[1] - HUECO.bottom) * avance)
        inflado = int((1 - avance) * 6 * respira)
        color = mezclar((120, 116, 130), (40, 40, 50), avance)

        pygame.draw.arc(superficie, color, (x_izq - 4 - inflado, arriba, 12 + inflado, abajo - arriba), 1.7, 4.6, 2)
        pygame.draw.arc(superficie, color, (x_der - 8, arriba, 12 + inflado, abajo - arriba), -1.4, 1.4, 2)


def centro_de_la_piedra(tiempo: float) -> tuple:

    """LA PIEDRA VA DE LA ENTRADA DEL PASILLO HASTA EL FONDO Y REGRESA (CICLO DE 10 SEGUNDOS)."""

    ida = (1 - math.cos(tiempo * math.pi / 5)) / 2
    x = HUECO.centerx + (FONDO[0] - HUECO.centerx) * ida
    y = HUECO.centery + (FONDO[1] - HUECO.centery) * ida

    return (int(x + math.sin(tiempo * 7) * 1.2), int(y + math.cos(tiempo * 5) * 1.2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    centro = centro_de_la_piedra(tiempo)

    lienzo = CAPAS["afuera"].copy()

    verdad = CAPAS["verdad"].copy()
    dibujar_costillas(verdad, tiempo)

    vista = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    vista.blit(verdad, (RADIO_AGUJERO - centro[0], RADIO_AGUJERO - centro[1]))
    vista.blit(CAPAS["mascara"], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(vista, (centro[0] - RADIO_AGUJERO, centro[1] - RADIO_AGUJERO))

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE_PIEDRA, 0)
    vista_piedra.dibujar_mano(lienzo, centro)

    mostrar(ventana, lienzo)
