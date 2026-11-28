"""FONDO DIBUJADO CON CODIGO: ENTRE LOS CHILLIDOS, ALGUIEN SUSURRA SU NOMBRE.

La puerta del atico (puerta_atico.py). Coraline pega la oreja a la madera.
Por la rendija salen chillidos (rayitas) y, entre ellos, muy palido, se
forma "...CORALINE..." como un susurro que se borra. Coraline se aparta de
golpe (signos de susto). Por la ventanita de la escalera empiezan a caer las
primeras gotas. Se usa en cap01_r14.

Lo que se mueve (ciclo de 6 s): los chillidos, el susurro con su nombre que
aparece y se desvanece, el susto, y las gotas de la ventana.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import puerta_atico
from interfaz.fondos import detalles_ramas

PUERTA = puerta_atico.PUERTA
X_CORALINE = puerta_atico.X_CORALINE
Y_PISO = puerta_atico.Y_PISO

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = puerta_atico.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    puerta_atico.dibujar_gotas(lienzo, tiempo)
    puerta_atico.dibujar_rendija(lienzo, tiempo)

    # CHILLIDOS: RAYITAS QUE SALEN DE LA RENDIJA
    if int(tiempo * 10) % 2:
        for i in range(3):
            y = PUERTA.y + 30 + i * 30
            pygame.draw.line(lienzo, (230, 220, 200), (PUERTA.right + 2, y), (PUERTA.right + 6, y - 2))

    # EL SUSURRO: SU NOMBRE, PALIDO, QUE SALE DE LA PUERTA Y SE BORRA
    if 1 < fase < 4:
        alfa = int(math.sin((fase - 1) / 3 * math.pi) * 200)
        capa = pygame.Surface((detalles_ramas.ancho_letras("...CORALINE...", 2) + 2, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "...CORALINE...", 1, 1, (210, 220, 240, 255), 2)
        capa.set_alpha(alfa)
        lienzo.blit(capa, (PUERTA.x - 70, PUERTA.y - 20 - int((fase - 1) * 4)))

    if fase > 3.6:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 92)
        detalles_ramas.lineas_movimiento(lienzo, X_CORALINE - 22, Y_PISO - 80, 30, True, (230, 220, 210))

    mostrar(ventana, lienzo)
