"""FONDO DIBUJADO CON CODIGO: EL GATO HABLA SIN PALABRAS: MIRA EL ESPEJO Y LUEGO A CORALINE.

El pasillo del espejo (espejo_pasillo.py), con el gato enorme en primer
plano (el de personajes.py al doble). No dice nada, porque de este lado los
gatos no hablan: parpadea despacio, voltea hacia el espejo (una linea de
puntitos va de sus ojos al vidrio) y luego vuelve a ver a Coraline, que lo
mira con un signo de pregunta. Se usa en cap05_r14.

Lo que se mueve: el gato voltea cada 2.5 segundos, la linea de puntitos
avanza hacia el espejo y el vidrio brilla.
"""


import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_pasillo.Y_PISO
X_CORALINE = 448
X_GATO = 520

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_pasillo.dibujar_pasillo(lienzo)
    espejo_pasillo.dibujar_marco(lienzo)
    espejo_pasillo.dibujar_vidrio(lienzo)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    brillo(lienzo, espejo_pasillo.VIDRIO.center, 80, (200, 220, 240), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    espejo_pasillo.dibujar_destello(lienzo, tiempo)

    mira_espejo = int(tiempo / 2.5) % 2 == 0
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 40, mira_espejo, tiempo, 2)

    if mira_espejo:
        # PUNTITOS QUE VAN DE LOS OJOS DEL GATO AL VIDRIO
        inicio = (X_GATO + 30, Y_PISO - 60)
        fin = (espejo_pasillo.VIDRIO.centerx + 20, espejo_pasillo.VIDRIO.centery - 20)
        avance = (tiempo % 2.5) / 2.5
        for i in range(int(avance * 8) + 1):
            k = i / 8
            x = int(inicio[0] + (fin[0] - inicio[0]) * k)
            y = int(inicio[1] + (fin[1] - inicio[1]) * k)
            pygame.draw.rect(lienzo, (250, 230, 140), (x, y, 3, 3))
    else:
        rect = pygame.Rect(X_CORALINE + 6, Y_PISO - 136, 22, 24)
        detalles_ramas.burbuja(lienzo, rect, (X_CORALINE + 6, Y_PISO - 96))
        detalles_ramas.letras(lienzo, "?", rect.x + 5, rect.y + 5, detalles_ramas.COLOR_TINTA, 3)

    mostrar(ventana, lienzo)
