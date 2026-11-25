"""FONDO DIBUJADO CON CODIGO: EL OJO DE LA CERRADURA DE LA PUERTA DEL SALON.

Se ve desde los ojos de Coraline, pegada a la puerta: la madera de la
puerta (la de salon_puerta.py) llena casi toda la pantalla y en medio esta el
hueco de la cerradura. Del otro lado, donde deberia haber ladrillos, todo
esta negro... hasta que, muy lejos, se mueve una lucecita palida, como
alguien que camina con una vela. Se usa en cap03_r16.

Lo que se mueve: la lucecita cruza a lo lejos, titila y se apaga; luego
vuelve a empezar (ciclo de 7 segundos).
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar

CERRADURA = (520, 150)            # centro del circulo de arriba del hueco
COLOR_MADERA = (86, 76, 74)

CAPAS = {}


def forma_del_hueco(superficie: pygame.Surface, color: tuple, crecer: int) -> None:

    """EL HUECO CLASICO DE CERRADURA: UN CIRCULO Y ABAJO UN TRAPECIO."""

    x, y = CERRADURA

    pygame.draw.circle(superficie, color, (x, y), 22 + crecer)
    pygame.draw.polygon(superficie, color, [(x - 10 - crecer, y + 8), (x + 10 + crecer, y + 8),
                                            (x + 20 + crecer, y + 80 + crecer), (x - 20 - crecer, y + 80 + crecer)])


def crear_fijo() -> pygame.Surface:

    """LA MADERA DE LA PUERTA CON SUS VETAS Y EL ESCUDO DE METAL ALREDEDOR DEL HUECO."""

    lienzo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    lienzo.fill(COLOR_MADERA)

    # VETAS LARGAS DE LA MADERA (SIEMPRE IGUALES)
    for i in range(46):
        x = (i * 37) % ANCHO
        y = (i * 53) % ALTO
        largo = 30 + (i * 17) % 60
        pygame.draw.line(lienzo, mezclar(COLOR_MADERA, (0, 0, 0), 0.25), (x, y), (x, y + largo))
        pygame.draw.line(lienzo, mezclar(COLOR_MADERA, (255, 255, 255), 0.08), (x + 2, y + 6), (x + 2, y + largo - 4))

    # ESCUDO DE METAL VIEJO ALREDEDOR DEL HUECO, CON DOS CLAVITOS
    forma_del_hueco(lienzo, (60, 56, 52), 14)
    forma_del_hueco(lienzo, COLOR_CONTORNO, 1)

    for dy in [-30, 110]:
        pygame.draw.circle(lienzo, (120, 112, 100), (CERRADURA[0], CERRADURA[1] + dy), 3)

    # EL HUECO QUEDA TRANSPARENTE PARA VER LO DE ATRAS
    forma_del_hueco(lienzo, (0, 0, 0, 0), 0)

    # LA LUZ DEL SALON PEGA DE LADO EN LA PUERTA Y LAS ORILLAS SE OSCURECEN (LA VISTA ESTA MUY CERCA)
    brillo(lienzo, (ANCHO, 0), 300, (255, 220, 170), 40)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_lucecita(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA LUZ PALIDA QUE CRUZA A LO LEJOS, DE IZQUIERDA A DERECHA, TITILANDO."""

    fase = tiempo % 7

    if fase > 4.5:
        return

    avance = fase / 4.5
    x = CERRADURA[0] - 26 + int(avance * 52)
    y = CERRADURA[1] + 30 + int(math.sin(avance * math.pi) * -6)
    fuerza = math.sin(avance * math.pi) * (0.8 + 0.2 * math.sin(tiempo * 23))

    if "luz" not in CAPAS:
        CAPAS["luz"] = pygame.Surface((60, 60), pygame.SRCALPHA)
        brillo(CAPAS["luz"], (30, 30), 30, (230, 220, 190), 150)

    luz = CAPAS["luz"].copy()
    luz.set_alpha(int(255 * fuerza))
    lienzo.blit(luz, (x - 30, y - 30))

    pygame.draw.rect(lienzo, mezclar((0, 0, 0), (250, 240, 210), fuerza), (x, y, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    # LO QUE HAY DETRAS DEL HUECO: OSCURIDAD Y LA LUCECITA
    lienzo = pygame.Surface((ANCHO, ALTO))
    lienzo.fill((4, 4, 8))
    dibujar_lucecita(lienzo, tiempo)

    lienzo.blit(CAPAS["fijo"], (0, 0))

    mostrar(ventana, lienzo)
