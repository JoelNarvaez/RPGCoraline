"""FONDO DIBUJADO CON CODIGO: "NO SOY MAS QUE ALGO QUE ELLA HIZO".

El estudio del otro padre (estudio_ramas.py) con la lampara prendida y mas
calida. Por primera vez la mira como si fuera alguien de verdad. En su nube
se ve como lo hicieron: una aguja con hilo cosiendo una figurita con su
copete. Sobre su cuello y sus brazos se notan unas costuras. Coraline siente
lastima, aunque no quiere. Se usa en cap06_r13 ("espejo": true, como
cap06_n03).

Lo que se mueve: la aguja de la nube cose (el hilo avanza puntada por
puntada), la lampara titila y los botones brillan.
"""


import pygame

from interfaz.fondos.pintura import brillo, orillas_oscuras, mostrar
from interfaz.fondos import estudio_otro_padre
from interfaz.fondos import estudio_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_PADRE = estudio_ramas.X_PADRE
X_CORALINE = 486
NUBE = pygame.Rect(452, 34, 108, 74)

# LA FIGURITA QUE SE COSE: PUNTOS DE LA ORILLA, EN ORDEN (CABEZA, CUERPO Y PIERNAS)
FIGURA = [(0, -22), (6, -20), (8, -14), (4, -9), (10, -6), (12, 6), (6, 8), (6, 22), (0, 22), (0, 12),
          (-2, 22), (-8, 22), (-8, 8), (-12, 6), (-10, -6), (-4, -9), (-8, -14), (-6, -20), (0, -22)]

CAPAS = {}


def dibujar_costuras(lienzo: pygame.Surface) -> None:

    """PUNTADAS CLARITAS EN EL CUELLO Y EN LAS MANGAS DEL OTRO PADRE."""

    for x1, y1, x2, y2 in [(X_PADRE - 4, 150, X_PADRE + 4, 150), (X_PADRE - 17, 176, X_PADRE - 19, 198),
                           (X_PADRE + 17, 176, X_PADRE + 19, 198)]:
        pasos = 4
        for i in range(pasos):
            x = x1 + (x2 - x1) * i // pasos
            y = y1 + (y2 - y1) * i // pasos
            pygame.draw.line(lienzo, (250, 236, 210), (x - 1, y - 1), (x + 1, y + 1))


def crear_fijo() -> pygame.Surface:

    lienzo = estudio_ramas.crear_estudio(X_CORALINE, True)
    dibujar_costuras(lienzo)
    brillo(lienzo, (X_PADRE, 150), 70, (255, 210, 160), 30)
    detalles_ramas.nube(lienzo, NUBE, (X_PADRE - 10, 104))
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_costura(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA AGUJA COSE LA FIGURITA: EL HILO NEGRO VA APARECIENDO Y LA AGUJA AVANZA CON EL."""

    cx, cy = NUBE.centerx, NUBE.centery + 2
    puntos = [(cx + dx, cy + dy) for dx, dy in FIGURA]

    avance = (tiempo % 6) / 5
    cuantos = max(2, min(int(avance * len(puntos)), len(puntos)))

    for i in range(cuantos - 1):
        if i % 2 == 0:
            pygame.draw.line(lienzo, (40, 36, 50), puntos[i], puntos[i + 1], 2)
        else:
            pygame.draw.line(lienzo, (120, 110, 130), puntos[i], puntos[i + 1], 1)

    x, y = puntos[cuantos - 1]
    pygame.draw.line(lienzo, (200, 206, 220), (x, y), (x + 14, y - 12), 2)
    pygame.draw.ellipse(lienzo, (90, 90, 110), (x + 11, y - 15, 5, 4), 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    estudio_otro_padre.dibujar_lampara(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), tiempo, True)
    dibujar_costura(lienzo, tiempo)

    mostrar(ventana, lienzo)
