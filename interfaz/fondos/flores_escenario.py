"""FONDO DIBUJADO CON CODIGO: CUANDO ERA JOVEN, LE AVENTABAN FLORES AL ESCENARIO.

El jardin con niebla con la senorita Spink y sus perros (niebla_spink.py).
La senorita Spink acepta la disculpa y sigue con su historia: en su nube,
ella joven en un escenario con telon rojo y flores que le llueven. Mientras
tanto, los perritos se enredan en las correas y le ladran a la niebla, como
si vieran algo que ellas no (signos de alarma hacia la niebla). Se usa en
cap02_r10.

Lo que se mueve: las flores que caen en la nube, los perros que ladran
("GUAU") hacia la niebla, la niebla y los ojos de Spink.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import niebla_spink
from interfaz.fondos import detalles_ramas

X_SPINK = niebla_spink.X_SPINK
NUBE = pygame.Rect(500, 70, 90, 60)
COLORES = [(240, 120, 150), (250, 220, 90), (160, 140, 230)]

CAPAS = {}


def spink_chiquita() -> pygame.Surface:

    """LA SPINK JOVEN DE personajes.py, ACHICADA PARA QUE QUEPA EN LA NUBE (SE ARMA UNA VEZ)."""

    if "chiquita" not in CAPAS:
        capa = pygame.Surface((200, 200), pygame.SRCALPHA)
        personajes.dibujar_spink_joven(capa, 100, 190, 1)
        caja = capa.get_bounding_rect()
        recorte = capa.subsurface(caja).copy()
        alto = 30
        CAPAS["chiquita"] = pygame.transform.scale(recorte, (max(1, caja.width * alto // caja.height), alto))

    return CAPAS["chiquita"]


def dibujar_recuerdo(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_SPINK, 168))
    x, y = NUBE.centerx, NUBE.centery + 6
    pygame.draw.rect(lienzo, (180, 40, 50), (NUBE.x + 16, NUBE.y + 12, 10, 34))
    pygame.draw.rect(lienzo, (180, 40, 50), (NUBE.right - 26, NUBE.y + 12, 10, 34))
    pygame.draw.rect(lienzo, (140, 90, 60), (NUBE.x + 16, y + 10, NUBE.width - 32, 3))
    chiquita = spink_chiquita()
    lienzo.blit(chiquita, (x - chiquita.get_width() // 2, y + 10 - chiquita.get_height()))

    for i in range(5):
        fase = (tiempo * 0.5 + i / 5) % 1
        fx = NUBE.x + 24 + (i * 11) % (NUBE.width - 48)
        fy = NUBE.y + 10 + int(fase * 30)
        pygame.draw.rect(lienzo, COLORES[i % 3], (fx, fy, 2, 2))
        lienzo.set_at((fx, fy + 2), (90, 150, 80))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = niebla_spink.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    niebla_spink.dibujar_perros(lienzo, tiempo * 2)
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)

    for i, x in enumerate(niebla_spink.PERROS):
        if math.sin(tiempo * 5 + i * 2) > 0.3:
            detalles_ramas.letras(lienzo, "GUAU", x - 40 - i * 6, 252 - i * 8, (240, 240, 244))

    niebla_spink.dibujar_niebla(lienzo, tiempo)
    dibujar_recuerdo(lienzo, tiempo)

    mostrar(ventana, lienzo)
