"""FONDO DIBUJADO CON CODIGO: CORALINE APLAUDE SIN PODER PARAR.

Acercamiento a la fila de adelante del teatro durante la funcion rara (el
escenario de teatro_funcion.py queda al fondo). Coraline esta sentada en una
butaca de la orilla, junto a los perros, aplaudiendo con las palmas rojas. El perro de junto
la mira sonriendo y le ofrece otra bolsita de chocolates. Se usa en cap04_r04.

chocolate_nada.py (cap04_r14) usa crear_escena() con otro acercamiento.

Lo que se mueve: los aplausos de Coraline (muy rapidos), el resplandor del
truco en el escenario y la cola del perro.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_funcion
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

BUTACA = 560                      # la butaca de Coraline (orilla izquierda)
BUTACA_PERRO = 480                # la butaca de junto, con el perro que la mira
X_PERRO = 492                     # cola del perro de junto (esta volteado: mira hacia Coraline)
BOLSITA = (536, 300)
Y_PERRO = 320                     # los perros sentados se asoman sobre el respaldo

CAMARA = (330, 156, 300)          # x, y y ancho del acercamiento

CAPAS = {}


def crear_escena() -> tuple:

    """LA SALA CON CORALINE SENTADA Y EL PERRO DE JUNTO, SIN ACERCAR. REGRESA (lienzo, x de Coraline)."""

    lienzo = teatro_vecinas.crear_fijo().copy()

    teatro_funcion.dibujar_ambiente_inquietante(lienzo)
    teatro_vecinas.dibujar_actrices(lienzo, 0)

    # LOS PERROS DE LA FILA DE ATRAS SE VEN DETRAS DE CORALINE
    for i, x in enumerate(teatro_ramas.PERROS_ATRAS):
        personajes.dibujar_perro(lienzo, x, teatro_ramas.Y_FILA_ATRAS, 0, i * 0.8)

    x_coraline = teatro_ramas.coraline_en_butaca(lienzo, BUTACA)

    # DOS BUTACAS A LA IZQUIERDA, OTRO PERRO QUE MIRA LA FUNCION
    personajes.dibujar_perro(lienzo, BUTACA - 90, Y_PERRO, 0, 0.3)
    teatro_ramas.respaldo(lienzo, BUTACA - 160)

    return lienzo, x_coraline


def crear_fijo() -> pygame.Surface:

    lienzo, x_coraline = crear_escena()
    CAPAS["x_coraline"] = x_coraline

    return lienzo


def acercar(lienzo: pygame.Surface, camara: tuple) -> pygame.Surface:

    return detalles_ramas.camara(lienzo, *camara)


def dibujar_aplausos(lienzo: pygame.Surface, x: int, tiempo: float) -> None:

    """LAS MANOS DE CORALINE CHOCAN UNA CONTRA OTRA MUY RAPIDO, CON LAS PALMAS ROJAS."""

    junta = abs(math.sin(tiempo * 12))
    y = teatro_ramas.Y_FILA_DELANTE - 40

    for lado in (-1, 1):
        mano_x = x + lado * (2 + int(junta * 6))
        pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (mano_x, y), 4)
        pygame.draw.circle(lienzo, (236, 150, 140), (mano_x, y), 3)

    detalles_ramas.aplauso(lienzo, x - 3, y - 4, tiempo, 0, (255, 220, 180))
    detalles_ramas.aplauso(lienzo, x - 3, y - 4, tiempo + 0.2, 1, (255, 220, 180))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_funcion.dibujar_aura_magica(lienzo, tiempo)
    teatro_ramas.perro_hacia_derecha(lienzo, X_PERRO, Y_PERRO, tiempo, 0.5)
    teatro_ramas.respaldo(lienzo, BUTACA_PERRO)
    teatro_ramas.dibujar_bolsita(lienzo, BOLSITA[0], BOLSITA[1] + int(math.sin(tiempo * 3) * 2))
    dibujar_aplausos(lienzo, CAPAS["x_coraline"], tiempo)

    lienzo = acercar(lienzo, CAMARA)
    detalles_ramas.luz(lienzo, (300, 120), 160, (255, 160, 120), 20)

    mostrar(ventana, lienzo)
