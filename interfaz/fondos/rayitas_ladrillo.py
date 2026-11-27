"""FONDO DIBUJADO CON CODIGO: CUATRO RAYITAS EN UN LADRILLO.

Acercamiento a los ladrillos detras de la puerta del salon (la escena de
ladrillos_palido.py). Estan frios y secos, como siempre, pero en uno hay una
marca nueva: cuatro rayitas, como de unas uñas largas. Por la orilla derecha
entra la mano de Coraline con la llave negra, para cerrar con llave.
Se usa en cap04_r20.

Lo que se mueve: un reflejo frio pasa por las rayitas y la llave gira un
poco en la cerradura, como si la fuera a cerrar.
"""

import math

import pygame

from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import ladrillos_palido
from interfaz.fondos import detalles_ramas

CAMARA = (444, 196, 112)           # se agranda casi 6 veces
RAYITAS = [((284, 152), (326, 212)), ((300, 148), (342, 210)), ((316, 146), (356, 206)), ((332, 148), (368, 200))]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = ladrillos_palido.crear_escena(False)
    lienzo = detalles_ramas.camara(lienzo, *CAMARA)

    # LAS CUATRO RAYITAS: UNA LINEA OSCURA Y UNA CLARA AL LADO (PIEDRA RASPADA)
    for inicio, fin in RAYITAS:
        pygame.draw.line(lienzo, (60, 20, 20), inicio, fin, 4)
        pygame.draw.line(lienzo, (230, 190, 170), (inicio[0] + 3, inicio[1]), (fin[0] + 3, fin[1]), 2)

    # POLVITO DE LADRILLO DEBAJO DE LAS RAYAS
    for i in range(14):
        x = 320 + (i * 13) % 60
        y = 214 + (i * 7) % 12
        pygame.draw.rect(lienzo, (170, 90, 70), (x, y, 3, 2))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO CON LA LLAVE NEGRA ENTRA POR LA DERECHA, A LA ALTURA DE LA CERRADURA."""

    giro = math.sin(tiempo * 1.6) * 0.25
    x, y = 560, 290

    # MANGA AMARILLA Y MANO
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (600, y - 22, 44, 48))
    pygame.draw.rect(lienzo, (232, 190, 52), (602, y - 20, 40, 44))
    pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (574, y - 18, 34, 32))
    pygame.draw.ellipse(lienzo, (236, 196, 168), (576, y - 16, 30, 28))

    # LA LLAVE: ARO GRANDE EN LA MANO Y LA VARILLA HACIA LA IZQUIERDA
    punta = (x - int(math.cos(giro) * 50), y - int(math.sin(giro) * 50))
    pygame.draw.line(lienzo, (20, 18, 24), (x + 4, y), punta, 6)
    pygame.draw.circle(lienzo, (20, 18, 24), (x + 12, y), 12, 5)
    pygame.draw.rect(lienzo, (20, 18, 24), (punta[0] + 2, punta[1], 6, 10))
    pygame.draw.rect(lienzo, (20, 18, 24), (punta[0] + 12, punta[1], 6, 7))
    pygame.draw.line(lienzo, (110, 110, 130), (x + 2, y - 2), (punta[0] + 6, punta[1] - 2))


def dibujar_reflejo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN REFLEJO AZULITO QUE BAJA POR LAS RAYITAS, COMO LUZ DE LUNA."""

    fase = (tiempo * 0.4) % 1

    for inicio, fin in RAYITAS:
        x = int(inicio[0] + (fin[0] - inicio[0]) * fase) + 3
        y = int(inicio[1] + (fin[1] - inicio[1]) * fase)
        detalles_ramas.luz(lienzo, (x, y), 10, (190, 220, 255), 60)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_reflejo(lienzo, tiempo)
    dibujar_llave(lienzo, tiempo)

    mostrar(ventana, lienzo)
