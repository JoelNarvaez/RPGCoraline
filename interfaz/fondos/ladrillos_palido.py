"""FONDO DIBUJADO CON CODIGO: DETRAS DE LA PUERTA SOLO HAY LADRILLOS... CASI.

El salon de verdad (salon_puerta.py) ya de noche: luz azul fria y la cocina
con su foco calido. La puerta chiquita esta abierta y detras solo hay
ladrillos rojos (los de salon_ladrillos.py). Coraline la mira con la llave
negra en la mano. Cada tanto, por un segundo, algo palido se asoma entre los
ladrillos: unos dedos blancos y un brillo de boton. Se usa en cap04_r06.

Lo que se mueve: los dedos palidos (medio segundo cada 6 segundos), el
destello de la llave negra y el polvo del salon.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import salon_puerta
from interfaz.fondos import salon_ladrillos
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

PUERTA = salon_puerta.PUERTA
Y_PISO = salon_puerta.Y_PISO
X_CORALINE = 424
LLAVE = (X_CORALINE + 14, Y_PISO - 22)          # la llave en la mano de Coraline
RENDIJA = (PUERTA.centerx + 4, PUERTA.y + 31)   # entre dos filas de ladrillos

CAPAS = {}


def crear_escena(con_coraline: bool) -> pygame.Surface:

    """EL SALON DE NOCHE CON LA PUERTA DE LADRILLOS (rayitas_ladrillo.py LO USA SIN CORALINE)."""

    lienzo = pygame.Surface((ANCHO, ALTO))

    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    salon_ladrillos.dibujar_ladrillos(lienzo)
    salon_ladrillos.dibujar_hoja_abierta(lienzo)

    # DE NOCHE: TODO AZUL Y OSCURO, MENOS EL FOCO DE LA COCINA
    detalles_ramas.oscurecer(lienzo, (8, 14, 40, 110))
    brillo(lienzo, (salon_puerta.COCINA.x + 20, salon_puerta.COCINA.centery + 30), 110, (255, 196, 120), 60)
    brillo(lienzo, PUERTA.center, 70, (150, 200, 230), 50)

    if con_coraline:

        personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 16, True)

        # LA LLAVE NEGRA EN LA MANO (ARO, VARILLA Y DIENTES)
        x, y = LLAVE
        pygame.draw.circle(lienzo, (20, 18, 24), (x, y), 4, 2)
        pygame.draw.line(lienzo, (20, 18, 24), (x + 3, y), (x + 14, y), 2)
        pygame.draw.rect(lienzo, (20, 18, 24), (x + 10, y, 2, 4))
        pygame.draw.rect(lienzo, (20, 18, 24), (x + 13, y, 2, 3))

    orillas_oscuras(lienzo)

    return lienzo


def crear_fijo() -> pygame.Surface:

    return crear_escena(True)


def dibujar_algo_palido(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNOS DEDOS BLANCOS Y LARGOS QUE SE ASOMAN ENTRE LOS LADRILLOS Y SE ESCONDEN."""

    fase = tiempo % 6

    if fase > 0.7:
        return

    asomo = math.sin(fase / 0.7 * math.pi)         # sale y se mete
    x, y = RENDIJA

    for i in range(3):
        largo = int((5 + i * 2) * asomo)
        pygame.draw.line(lienzo, (236, 232, 236), (x - 6 + i * 4, y), (x - 6 + i * 4 - 1, y + largo), 2)

    detalles_ramas.luz(lienzo, (x, y + 2), 12, (240, 240, 255), int(70 * asomo))
    pygame.draw.rect(lienzo, (30, 24, 30), (x + 8, y - 8, 3, 3))        # un botoncito que brilla
    lienzo.set_at((x + 8, y - 8), (200, 200, 210))


def dibujar_destello_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE NEGRA LE PESA EN LA MANO: UN BRILLITO LENTO."""

    fuerza = (math.sin(tiempo * 1.5) + 1) / 2
    detalles_ramas.luz(lienzo, LLAVE, 10, (200, 210, 255), int(20 + fuerza * 40))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    salon_puerta.dibujar_polvo(lienzo, tiempo)
    dibujar_algo_palido(lienzo, tiempo)
    dibujar_destello_llave(lienzo, tiempo)

    if tiempo % 6 < 1.2:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO + 16 - 92)

    mostrar(ventana, lienzo)
