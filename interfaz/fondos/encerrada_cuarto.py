"""FONDO DIBUJADO CON CODIGO: BAJO LLAVE EN EL OTRO CUARTO.

El otro cuarto (otro_cuarto.py) de noche, con la luz apagada y la puerta ya
cerrada. Se acaba de oir la llave: "CLIC". Coraline esta acostada en la otra
cama (la de cuarto_manana.py), tapada con la cobija hasta la nariz, y piensa
(una nube con un foquito y signos de pregunta). Se usa en cap05_r21.

Lo que se mueve: el "CLIC" de la cerradura al principio de cada ciclo, el
foquito de la nube que se prende y se apaga, y la luz del pasillo por debajo
de la puerta.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import otro_cuarto
from interfaz.fondos import cuarto_manana
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = otro_cuarto.Y_PISO
PUERTA = otro_cuarto.PUERTA
DX_CAMA = 70                        # la cama de cuarto_manana.py, mas a la derecha
CAMA = cuarto_manana.CAMA.move(DX_CAMA, 0)
NUBE = pygame.Rect(470, 132, 90, 60)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    otro_cuarto.dibujar_cuarto(lienzo, False)

    # LA PUERTA CERRADA, CON SU CERRADURA
    pygame.draw.rect(lienzo, (120, 80, 60), PUERTA)
    pygame.draw.rect(lienzo, (90, 60, 46), PUERTA.inflate(-12, -30).move(0, -4), 2)
    pygame.draw.circle(lienzo, (220, 180, 90), (PUERTA.x + 8, PUERTA.centery + 10), 3)
    pygame.draw.rect(lienzo, (30, 20, 20), (PUERTA.x + 7, PUERTA.centery + 15, 2, 4))

    detalles_ramas.desplazado(lienzo, cuarto_manana.dibujar_cama, DX_CAMA)

    # CORALINE TAPADA: SOLO SE ASOMA SU CABEZA SOBRE LA ALMOHADA
    cabeza = personajes.sprite_coraline_chica(True).subsurface(pygame.Rect(0, 0, 38, 30)).copy()
    cabeza = pygame.transform.rotate(cabeza, 90)
    lienzo.blit(cabeza, (CAMA.x + 2, CAMA.y - 8))

    # LA COBIJA HASTA LA NARIZ
    capa = capa_vacia()
    pygame.draw.rect(capa, (200, 90, 110), (CAMA.x + 22, CAMA.y + 2, CAMA.width - 24, 22), border_radius=6)
    for i in range(4):
        pygame.draw.line(capa, (170, 70, 90), (CAMA.x + 30 + i * 14, CAMA.y + 4), (CAMA.x + 26 + i * 14, CAMA.y + 22))
    pegar_con_contorno(lienzo, capa)

    detalles_ramas.oscurecer(lienzo, (8, 10, 40, 160))
    brillo(lienzo, (CAMA.x + 20, CAMA.y), 50, (120, 140, 220), 30)

    detalles_ramas.nube(lienzo, NUBE, (CAMA.x + 16, CAMA.y - 10))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_clic(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL "CLIC" DE LA LLAVE EN LA CERRADURA, CON UN DESTELLO (AL EMPEZAR CADA CICLO DE 6 s)."""

    fase = tiempo % 6

    if fase > 1.2:
        return

    x, y = PUERTA.x + 8, PUERTA.centery + 15
    detalles_ramas.luz(lienzo, (x, y), 16, (255, 230, 150), int(120 * (1 - fase / 1.2)))
    detalles_ramas.letras(lienzo, "CLIC", x - 34, y - 26, (255, 236, 180), 2)


def dibujar_pensamiento(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LA NUBE: UN FOQUITO QUE PRENDE Y APAGA ENTRE DOS SIGNOS DE PREGUNTA."""

    cx, cy = NUBE.centerx, NUBE.centery - 2
    prendido = (tiempo * 0.8) % 1 < 0.5

    if prendido:
        detalles_ramas.luz(lienzo, (cx, cy), 18, (255, 240, 160), 90)

    pygame.draw.circle(lienzo, (255, 236, 140) if prendido else (200, 196, 180), (cx, cy - 2), 7)
    pygame.draw.rect(lienzo, (150, 150, 160), (cx - 3, cy + 5, 7, 5))
    detalles_ramas.letras(lienzo, "?", cx - 28, cy - 6, detalles_ramas.COLOR_TINTA, 2)
    detalles_ramas.letras(lienzo, "?", cx + 20, cy - 6, detalles_ramas.COLOR_TINTA, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    capa = pygame.Surface((PUERTA.width, 3), pygame.SRCALPHA)
    capa.fill((255, 210, 150, 120 + int(math.sin(tiempo * 3) * 40)))
    lienzo.blit(capa, (PUERTA.x, Y_PISO - 2))

    dibujar_clic(lienzo, tiempo)
    dibujar_pensamiento(lienzo, tiempo)

    mostrar(ventana, lienzo)
