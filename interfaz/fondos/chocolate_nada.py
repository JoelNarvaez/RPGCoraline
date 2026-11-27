"""FONDO DIBUJADO CON CODIGO: EL CHOCOLATE QUE SABE A NADA.

Un acercamiento todavia mas cerca de Coraline y el perro de junto (la escena
de butaca_aplausos.py). Coraline tiene un chocolate en la mano que se le
deshace en motitas antes de tocarle la lengua. El perro la mira muy atento,
con los ojitos brillando, esperando algo. La luz del escenario se enfria.
Se usa en cap04_r14.

Lo que se mueve: el chocolate se deshace en motitas que suben y se borran,
el globo con "?" de Coraline y los puntitos del perro que espera.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import butaca_aplausos
from interfaz.fondos import teatro_ramas
from interfaz.fondos import detalles_ramas

CAMARA = (420, 214, 210)

CAPAS = {}


def a_pantalla(x: float, y: float) -> tuple:

    escala = ANCHO / CAMARA[2]
    return (int((x - CAMARA[0]) * escala), int((y - CAMARA[1]) * escala))


def crear_fijo() -> pygame.Surface:

    lienzo, x_coraline = butaca_aplausos.crear_escena()
    CAPAS["x_coraline"] = x_coraline

    teatro_ramas.ambiente(lienzo, (20, 30, 70, 60))

    return lienzo


def dibujar_chocolate(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL CHOCOLATE EN LA MANO, CERCA DE LA BOCA, QUE SE VA DESHACIENDO EN MOTITAS."""

    mano = a_pantalla(CAPAS["x_coraline"] + 10, teatro_ramas.Y_FILA_DELANTE - 52)
    queda = 1 - (tiempo % 4) / 4

    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, mano, 8)
    pygame.draw.circle(lienzo, (236, 196, 168), mano, 7)

    radio = max(int(7 * queda), 1)
    pygame.draw.circle(lienzo, (70, 36, 28), (mano[0] + 4, mano[1] - 8), radio)
    pygame.draw.rect(lienzo, (150, 96, 70), (mano[0] + 2, mano[1] - 11, 2, 2))

    for i in range(10):
        fase = (tiempo * 0.9 + i / 10) % 1
        x = mano[0] + 4 + int(math.sin(i * 2.3 + tiempo) * 8)
        y = mano[1] - 12 - int(fase * 40)
        color = (110, 70, 56) if fase < 0.5 else (210, 190, 200)
        if fase < 0.85:
            pygame.draw.rect(lienzo, color, (x, y, 3, 3))


def dibujar_espera(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL PERRO NO LE QUITA LA VISTA: OJOS CON DESTELLO Y UN GLOBITO DE PUNTOS QUE SE LLENA."""

    ojo = a_pantalla(butaca_aplausos.X_PERRO + 35, butaca_aplausos.Y_PERRO - 20)
    pygame.draw.rect(lienzo, (255, 255, 240), (ojo[0] - 2, ojo[1] - 4, 4, 4))

    x, y = ojo[0] + 4, ojo[1] - 60
    rect = pygame.Rect(x, y, 40, 22)
    detalles_ramas.burbuja(lienzo, rect, (ojo[0] + 4, ojo[1] - 14))

    for i in range(int(tiempo * 2) % 4):
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x + 8 + i * 9, y + 9, 4, 4))


def dibujar_duda(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE CON UN GLOBO DE "?" (SABE DELICIOSO... Y LUEGO A NADA)."""

    if tiempo % 4 < 1.5:
        return

    cabeza = a_pantalla(CAPAS["x_coraline"], teatro_ramas.Y_FILA_DELANTE - 92)
    rect = pygame.Rect(cabeza[0] + 44, cabeza[1] - 6, 26, 26)
    detalles_ramas.burbuja(lienzo, rect, (cabeza[0] + 30, cabeza[1] + 30))
    detalles_ramas.letras(lienzo, "?", rect.x + 7, rect.y + 6, detalles_ramas.COLOR_TINTA, 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_ramas.perro_hacia_derecha(lienzo, butaca_aplausos.X_PERRO, butaca_aplausos.Y_PERRO, tiempo, 0.5)
    teatro_ramas.respaldo(lienzo, butaca_aplausos.BUTACA_PERRO)
    teatro_ramas.dibujar_bolsita(lienzo, *butaca_aplausos.BOLSITA)

    lienzo = detalles_ramas.camara(lienzo, *CAMARA)

    dibujar_chocolate(lienzo, tiempo)
    dibujar_espera(lienzo, tiempo)
    dibujar_duda(lienzo, tiempo)
    detalles_ramas.luz(lienzo, (ANCHO // 2, ALTO // 3), 200, (140, 160, 230), 16)

    mostrar(ventana, lienzo)
