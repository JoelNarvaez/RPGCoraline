"""FONDO DIBUJADO CON CODIGO: CORALINE SE QUEDA SIN LINEA EN EL ESCENARIO.

La sala esta a oscuras y solo hay un reflector sobre Coraline, en medio del
escenario. Su globo esta vacio: no se acuerda de nada. Las actrices quedan
en la sombra, sonriendo sin moverse; en el publico solo brillan los ojitos
de los perros, esperando. De vez en cuando un perro tose. Se usa en cap04_r13.

Lo que se mueve: el globo vacio con un cursor que parpadea, el "COF" de un
perro (cada 5 segundos) y los ojitos que parpadean.
"""

import pygame

from interfaz.fondos.pintura import brillo, mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_CORALINE = 514
X_SPINK = 440
X_FORCIBLE = 592
Y = teatro_ramas.Y_ESCENARIO
X_PERRO_TOS = 555                  # el perro de la fila de adelante que tose

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_vecinas.crear_fijo().copy()

    personajes.dibujar_spink_joven(lienzo, X_SPINK, Y)
    personajes.dibujar_forcible_joven(lienzo, X_FORCIBLE, Y)
    teatro_ramas.dibujar_perros(lienzo, 0, False)

    # SE APAGA TODO MENOS EL REFLECTOR
    teatro_ramas.ambiente(lienzo, (6, 2, 12, 200))

    detalles_ramas.reflector(lienzo, (X_CORALINE, Y), 64, (255, 240, 210), 150)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y, True)
    brillo(lienzo, (X_CORALINE, Y - 40), 50, (255, 240, 210), 30)

    # LAS SONRISAS PINTADAS DE LAS ACTRICES SE ALCANZAN A VER EN LA SOMBRA
    for x in (X_SPINK, X_FORCIBLE):
        pygame.draw.arc(lienzo, (200, 90, 100), (x - 4, Y - 82, 9, 5), 3.4, 6.0, 1)

    return lienzo


def dibujar_globo_vacio(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DE CORALINE SIN NADA ADENTRO, SOLO UN CURSOR QUE PARPADEA."""

    rect = pygame.Rect(X_CORALINE + 8, Y - 128, 40, 20)
    detalles_ramas.burbuja(lienzo, rect, (X_CORALINE + 10, Y - 92))

    if int(tiempo * 2) % 2 == 0:
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (rect.x + 8, rect.y + 6, 2, 8))


def dibujar_tos(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN PERRO TOSE: "COF" EN UN GLOBITO, MEDIO SEGUNDO CADA 5 SEGUNDOS."""

    if tiempo % 5 > 0.8:
        return

    x = X_PERRO_TOS - 70
    y = teatro_ramas.Y_FILA_DELANTE - 56
    rect = pygame.Rect(x, y, 22, 13)

    detalles_ramas.burbuja(lienzo, rect, (X_PERRO_TOS - 38, teatro_ramas.Y_FILA_DELANTE - 24))
    detalles_ramas.letras(lienzo, "COF", x + 5, y + 4, detalles_ramas.COLOR_TINTA)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_ramas.dibujar_ojos_perros(lienzo, tiempo, (240, 220, 140), False)
    dibujar_globo_vacio(lienzo, tiempo)
    dibujar_tos(lienzo, tiempo)

    mostrar(ventana, lienzo)
