"""FONDO DIBUJADO CON CODIGO: LA MANO SE AFERRA AL CORDEL Y CASI ARRASTRA A CORALINE.

El pozo de cerca (mano_cae.py), con la boca negra abierta: el mantel y las
tacitas ya se cayeron. La mano de la otra madre cuelga sobre el agujero,
aferrada al cordel con todos sus dedos, junto a la llave. Coraline jala
del otro lado, echada para atras, con los talones clavados en el pasto que
se arranca; las unas rojas le dejaron rayitas en la mano y el cordel se le
resbala. Se usa en cap13_r03.

Lo que se mueve: la mano que se sacude colgando, el cordel tenso que
vibra, Coraline que forcejea, los pedacitos de pasto y las gotitas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import mano_cae
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = mano_cae.Y_PISO
POZO = mano_cae.POZO
X_CORALINE = 452
MANO_CORALINE = (X_CORALINE + 22, Y_PISO - 50)
COLGANDO = (POZO[0], POZO[1] - 34)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    pygame.draw.rect(lienzo, (106, 146, 70), (0, 268, ANCHO, ALTO - 268))
    for k in range(60):
        x = (k * 47) % ANCHO
        y = 272 + (k * 31) % 80
        pygame.draw.line(lienzo, (84, 120, 58), (x, y), (x + 1, y - 6))
    jardin_pozo.dibujar_pozo(lienzo, POZO, mano_cae.ANCHO_POZO, "abierto")

    # SURCOS EN EL PASTO DONDE SE RESBALAN SUS BOTAS
    for k in range(3):
        pygame.draw.line(lienzo, (90, 70, 50), (X_CORALINE - 30 + k * 6, Y_PISO + 2), (X_CORALINE + 2 + k * 6, Y_PISO - 1), 2)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    jalon = int(math.sin(tiempo * 10) * 2)
    sprite = pygame.transform.rotate(personajes.sprite_coraline_chica(True), 16)
    detalles_ramas.dibujar_sprite(lienzo, sprite, X_CORALINE + jalon, Y_PISO)
    mano = (MANO_CORALINE[0] + jalon, MANO_CORALINE[1])
    pygame.draw.line(lienzo, COLOR_CONTORNO, (X_CORALINE + jalon - 2, Y_PISO - 56), mano, 6)
    pygame.draw.line(lienzo, personajes.CORALINE_COLORES["B"], (X_CORALINE + jalon - 2, Y_PISO - 56), mano, 4)
    pygame.draw.circle(lienzo, personajes.CORALINE_COLORES["E"], mano, 3)
    for k in range(3):
        pygame.draw.line(lienzo, (220, 40, 50), (mano[0] - 3 + k * 2, mano[1] + 3), (mano[0] - 1 + k * 2, mano[1] + 6))

    # EL CORDEL TENSO QUE VIBRA, LA MANO COLGANDO Y LA LLAVE
    vibra = int(math.sin(tiempo * 40))
    colgando = (COLGANDO[0] + int(math.sin(tiempo * 4) * 4), COLGANDO[1])
    medio = ((mano[0] + colgando[0]) // 2, (mano[1] + colgando[1]) // 2 + vibra)
    pygame.draw.lines(lienzo, (236, 226, 206), False, [mano, medio, colgando], 2)
    pozo_ramas.llave(lienzo, (colgando[0] + 6, colgando[1] + 2), math.pi / 2, 14)
    personajes.dibujar_mano_otra_madre(lienzo, colgando[0], colgando[1] + 10, True, tiempo * 3, 2)

    for k in range(4):
        fase = (tiempo * 1.5 + k / 4) % 1
        lienzo.set_at((X_CORALINE - 26 - int(fase * 20) + k * 4, Y_PISO - int(math.sin(fase * 3) * 10)), (110, 160, 80))

    if (tiempo % 1.5) < 0.9:
        detalles_ramas.gotita(lienzo, X_CORALINE - 16, Y_PISO - 92)

    mostrar(ventana, lienzo)
