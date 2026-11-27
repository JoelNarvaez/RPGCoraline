"""FONDO DIBUJADO CON CODIGO: EL POZO DE NOCHE, UN CIRCULO MAS NEGRO QUE LA NOCHE.

El prado de atras de la casa (jardin_pozo.py), pero de noche: cielo azul
marino con estrellas y luna, el pasto oscuro y el pozo viejo abierto. Su boca
es lo mas negro de todo. Coraline se acerca y no se atreve a gritar. En la
rama de un arbol seco, una lechuza la mira. Se usa en cap05_r07.

pozo_sin_eco.py (cap05_r22) usa crear_noche() para el cielo y el pasto.

Lo que se mueve: la lechuza parpadea y ulula ("UUU" que se borra), el pasto
alto se mece y las estrellas titilan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import jardin_pozo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = jardin_pozo.Y_PISO
POZO = (556, 302)
ANCHO_POZO = 104
X_CORALINE = 474
LECHUZA = (610, 92)

ESTRELLAS = [(420, 30), (470, 60), (520, 24), (580, 44), (630, 70), (450, 110), (540, 90), (600, 130), (410, 150)]

CAPAS = {}


def crear_noche() -> pygame.Surface:

    """CIELO DE NOCHE, LUNA Y EL PRADO DE jardin_pozo.py OSCURECIDO."""

    lienzo = pygame.Surface((ANCHO, ALTO))

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (8, 10, 30), (40, 44, 80), 12)

    brillo(lienzo, (480, 60), 60, (220, 220, 255), 40)
    pygame.draw.circle(lienzo, (230, 230, 240), (480, 60), 12)
    pygame.draw.circle(lienzo, (22, 26, 58), (486, 55), 11)

    jardin_pozo.dibujar_prado(lienzo, "atardecer")

    return lienzo


def dibujar_arbol(capa: pygame.Surface) -> None:

    """UN ARBOL SECO A LA DERECHA CON UNA RAMA LARGA DONDE SE PARA LA LECHUZA."""

    oscuro = (24, 20, 26)
    pygame.draw.polygon(capa, oscuro, [(624, Y_PISO), (640, Y_PISO), (640, 60), (630, 60)])
    pygame.draw.line(capa, oscuro, (632, 110), (586, 100), 4)
    pygame.draw.line(capa, oscuro, (600, 102), (590, 86), 2)
    pygame.draw.line(capa, oscuro, (634, 160), (604, 176), 3)


def dibujar_lechuza(capa: pygame.Surface) -> None:

    """LECHUZA CAFE CON PECHO CLARO Y OREJITAS. LOS OJOS VAN APARTE (PARPADEAN)."""

    x, y = LECHUZA
    pygame.draw.ellipse(capa, (110, 80, 60), (x - 9, y - 6, 18, 22))
    pygame.draw.ellipse(capa, (190, 170, 140), (x - 5, y + 2, 10, 12))
    pygame.draw.circle(capa, (120, 90, 66), (x, y - 6), 8)
    pygame.draw.polygon(capa, (110, 80, 60), [(x - 7, y - 12), (x - 5, y - 18), (x - 2, y - 12)])
    pygame.draw.polygon(capa, (110, 80, 60), [(x + 2, y - 12), (x + 5, y - 18), (x + 7, y - 12)])
    pygame.draw.polygon(capa, (230, 180, 80), [(x - 1, y - 4), (x + 1, y - 4), (x, y - 1)])


def crear_fijo() -> pygame.Surface:

    lienzo = crear_noche()

    capa = capa_vacia()
    dibujar_arbol(capa)
    dibujar_lechuza(capa)
    pegar_con_contorno(lienzo, capa)

    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")

    # TODO SE OSCURECE DE NOCHE; LUEGO LA BOCA DEL POZO SE VUELVE A PINTAR NEGRISIMA
    detalles_ramas.oscurecer(lienzo, (6, 10, 34, 150))
    boca = pygame.Rect(POZO[0] - ANCHO_POZO // 2, POZO[1] - ANCHO_POZO // 6, ANCHO_POZO, ANCHO_POZO // 3).inflate(-10, -6)
    pygame.draw.ellipse(lienzo, (0, 0, 2), boca)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)

    # LA LUNA ALUMBRA UN POCO A CORALINE; LA BOCA DEL POZO SE QUEDA NEGRA
    brillo(lienzo, (X_CORALINE, Y_PISO - 50), 60, (150, 160, 220), 24)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_ojos_lechuza(lienzo: pygame.Surface, tiempo: float) -> None:

    """OJOTES AMARILLOS QUE PARPADEAN CADA 3 SEGUNDOS."""

    x, y = LECHUZA

    if tiempo % 3 < 0.2:
        pygame.draw.line(lienzo, (40, 30, 30), (x - 6, y - 7), (x - 2, y - 7))
        pygame.draw.line(lienzo, (40, 30, 30), (x + 2, y - 7), (x + 6, y - 7))
        return

    for dx in (-4, 4):
        pygame.draw.circle(lienzo, (250, 210, 80), (x + dx, y - 7), 3)
        pygame.draw.rect(lienzo, (20, 16, 20), (x + dx - 1, y - 8, 2, 2))


def dibujar_ululato(lienzo: pygame.Surface, tiempo: float) -> None:

    """"UUU" QUE SALE DE LA LECHUZA, SUBE Y SE BORRA (CADA 5 SEGUNDOS)."""

    fase = (tiempo % 5) / 2

    if fase > 1:
        return

    capa = pygame.Surface((40, 12), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "UUU", 1, 1, (220, 220, 250, 255), 2)
    capa.set_alpha(int(220 * (1 - fase)))
    lienzo.blit(capa, (LECHUZA[0] - 40, LECHUZA[1] - 30 - int(fase * 14)))


def dibujar_estrellas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i, (x, y) in enumerate(ESTRELLAS):
        if math.sin(tiempo * 2 + i * 1.3) > -0.2:
            pygame.draw.rect(lienzo, (220, 220, 250), (x, y, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_estrellas(lienzo, tiempo)
    dibujar_ojos_lechuza(lienzo, tiempo)
    dibujar_ululato(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 400, ANCHO, ALTO, (40, 56, 50))

    if tiempo % 4 < 2.5:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO + 4 - 84)

    mostrar(ventana, lienzo)
