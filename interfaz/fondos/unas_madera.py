"""FONDO DIBUJADO CON CODIGO: UNAS EN LA MADERA. CORALINE ABRE EL CAJON DE NOCHE.

El cuarto de Coraline de noche (valentia_gato.py), con la cama vacia y la
colcha revuelta: no puede dormir pensando en la llave. Se levanto en
pijama y abre el cajon de su comoda, donde la llave negra brilla. Mientras, por
todo el piso se oye un ruidito de unas en la madera: rasguitos y "TIC" que
aparecen debajo de la cama y junto a la puerta. Se usa en cap12_r02.

Lo que se mueve: el brillo de la llave en el cajon, los rasguitos y los
"TIC" que aparecen en distintos lugares y las orejas atentas de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import valentia_gato
from interfaz.fondos import bolsillos_vacios
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = valentia_gato.Y_PISO
COMODA = pygame.Rect(442, 244, 46, Y_PISO - 244)
CAJON = pygame.Rect(COMODA.right - 6, COMODA.y + 22, 24, 12)
X_CORALINE = 510

LUGARES = [(566, Y_PISO + 14), (604, Y_PISO + 30), (452, Y_PISO + 34), (420, Y_PISO + 12)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.cuarto_noche()

    # LA COLCHA REVUELTA: NO PUDO DORMIR
    pygame.draw.polygon(lienzo, (150, 80, 96), [(560, valentia_gato.Y_CAMA - 4), (600, valentia_gato.Y_CAMA - 12),
                                                (620, valentia_gato.Y_CAMA), (570, valentia_gato.Y_CAMA + 6)])

    # LA COMODA CON EL CAJON ABIERTO (LA LLAVE ADENTRO)
    capa = capa_vacia()
    pygame.draw.rect(capa, (96, 70, 60), COMODA)
    pygame.draw.rect(capa, (120, 90, 76), (COMODA.x - 2, COMODA.y - 3, COMODA.width + 4, 4))
    for y in (COMODA.y + 6, COMODA.y + 36):
        pygame.draw.rect(capa, (80, 58, 50), (COMODA.x + 4, y, COMODA.width - 8, 12), 1)
        pygame.draw.circle(capa, (190, 160, 100), (COMODA.centerx, y + 6), 1)
    pygame.draw.rect(capa, (110, 82, 70), CAJON)
    pygame.draw.rect(capa, (60, 44, 40), CAJON.inflate(-4, -4))
    pegar_con_contorno(lienzo, capa)

    detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(False), X_CORALINE, Y_PISO)

    return lienzo


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE CHIQUITA DENTRO DEL CAJON, CON UN BRILLO QUE LATE."""

    x, y = CAJON.centerx, CAJON.centery
    detalles_ramas.luz(lienzo, (x, y - 2), 18, (190, 200, 255), 60 + int(math.sin(tiempo * 3) * 30))
    pygame.draw.circle(lienzo, (22, 20, 26), (x - 7, y), 3, 1)
    pygame.draw.line(lienzo, (22, 20, 26), (x - 4, y), (x + 7, y), 2)
    pygame.draw.line(lienzo, (22, 20, 26), (x + 5, y), (x + 5, y + 3))
    if (tiempo % 2) < 0.2:
        lienzo.set_at((x, y - 3), (255, 255, 240))


def dibujar_rasguitos(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN UN LUGAR DISTINTO CADA RATO: TRES RAYITAS DE UNAS Y UN "TIC"."""

    for k, (x, y) in enumerate(LUGARES):
        fase = (tiempo * 0.7 + k / len(LUGARES)) % 1
        if fase > 0.45:
            continue
        for i in range(3):
            pygame.draw.line(lienzo, (210, 200, 196), (x + i * 4, y), (x + i * 4 + 3, y + 5))
        capa = pygame.Surface((detalles_ramas.ancho_letras("TIC", 2) + 2, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "TIC", 1, 1, (220, 220, 236, 255), 2)
        capa.set_alpha(int(255 * (1 - fase / 0.45)))
        lienzo.blit(capa, (x - 2, y - 12 - int(fase * 10)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    dibujar_llave(lienzo, tiempo)
    dibujar_rasguitos(lienzo, tiempo)
    if (tiempo % 1.4) < 0.6:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO - 92)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
