"""FONDO DIBUJADO CON CODIGO: LA COBIJA DE CORALINE, DE NOCHE, VISTA DESDE ARRIBA.

Es el fondo del minijuego cap12_m01: la mano trepa por la cobija buscando la
llave. Es la misma colcha de parches de bolsillos_vacios.py, pero a oscuras y
azul, con la sombra de la ventana (una cruz) que dibuja la luna encima. La
mano y a Coraline los dibuja el minijuego; aqui se ve la llave negra en su
cordel, en medio, brillando, y las arrugas de la cobija que se mueven cuando
Coraline respira.

Lo que se mueve: la luz de la luna que tiembla (una nube pasa), el destello
de la llave y la respiracion de la cobija.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import bolsillos_vacios

LLAVE = (330, 196)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    bolsillos_vacios.dibujar_colcha(lienzo)
    lienzo.fill((70, 80, 130), special_flags=pygame.BLEND_MULT)

    # LA LUZ DE LA LUNA ENTRA POR LA VENTANA Y DEJA UNA CRUZ DE SOMBRA EN LA COBIJA
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (150, 170, 230, 50), [(180, 40), (520, 70), (480, 330), (140, 300)])
    pygame.draw.line(luz, (0, 0, 20, 90), (350, 55), (310, 315), 8)
    pygame.draw.line(luz, (0, 0, 20, 90), (160, 170), (500, 200), 8)
    lienzo.blit(luz, (0, 0))

    # EL CORDEL QUE SUBE HACIA EL CUELLO DE CORALINE (FUERA DE LA PANTALLA)
    pygame.draw.lines(lienzo, (190, 186, 200), False, [(LLAVE[0] - 22, LLAVE[1]), (LLAVE[0] - 40, LLAVE[1] - 30),
                                                       (LLAVE[0] - 30, LLAVE[1] - 80), (LLAVE[0] - 50, -2)])
    bolsillos_vacios.dibujar_llave(lienzo, LLAVE, 1.0)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # UNA NUBE TAPA LA LUNA DE VEZ EN CUANDO: TODO SE OSCURECE UN POCO
    nube = (math.sin(tiempo * 0.5) + 1) / 2
    if nube > 0.6:
        sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        sombra.fill((0, 0, 10, int((nube - 0.6) * 150)))
        lienzo.blit(sombra, (0, 0))

    # LA COBIJA RESPIRA: UNA ARRUGA QUE SUBE Y BAJA
    sube = int(math.sin(tiempo * 1.3) * 2)
    pygame.draw.arc(lienzo, (40, 40, 70), (380, 250 + sube, 180, 40), 0.3, 2.8, 2)

    # DESTELLO DE LA LLAVE
    if (tiempo % 2) < 0.3:
        x, y = LLAVE
        pygame.draw.line(lienzo, (255, 255, 240), (x + 2, y - 8), (x + 2, y - 2))
        pygame.draw.line(lienzo, (255, 255, 240), (x - 1, y - 5), (x + 5, y - 5))

    mostrar(ventana, lienzo)
