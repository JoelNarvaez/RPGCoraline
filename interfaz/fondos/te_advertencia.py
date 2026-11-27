"""FONDO DIBUJADO CON CODIGO: "YA SE LO HABIAMOS ADVERTIDO".

El te con las vecinas (como te_actrices.py), pero la lampara titubea y la
sala se pone oscura. La señorita Spink, con los brazos cruzados, recuerda el
gran peligro (globo con un "!" rojo). La señorita Forcible ya le esta
sirviendo mas te a Coraline, para cambiar de tema: el chorrito cae de la
tetera a la taza. Coraline se preocupa (gotita). Se usa en cap05_r11.

Lo que se mueve: la luz de la lampara parpadea, el chorrito de te, el globo
de Spink que late y los ojos de las vecinas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = sala_actrices.Y_PISO
X_CORALINE = 432
X_MESA = 476
X_FORCIBLE = 530
X_SPINK = 604
TETERA = (502, 208)                 # la tetera en las manos de Forcible
TAZA = (X_MESA + 6, 240)            # la taza de Coraline en la mesa

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "brazos_cruzados")
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    personajes.dibujar_forcible(capa, X_FORCIBLE, "normal", False)
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    sala_actrices.dibujar_mesa(capa, X_MESA, False)

    # LA TETERA, LEVANTADA E INCLINADA HACIA LA TAZA
    x, y = TETERA
    pygame.draw.ellipse(capa, sala_actrices.COLOR_PORCELANA, (x - 10, y - 8, 22, 18))
    pygame.draw.polygon(capa, sala_actrices.COLOR_PORCELANA, [(x - 10, y + 2), (x - 20, y + 8), (x - 18, y + 10), (x - 8, y + 6)])
    pygame.draw.arc(capa, sala_actrices.COLOR_PORCELANA, (x + 8, y - 4, 10, 12), -1.6, 1.6, 2)
    pygame.draw.circle(capa, (90, 120, 170), (x + 1, y + 1), 3)
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    detalles_ramas.oscurecer(lienzo, (20, 10, 30, 110))
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_lampara(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LAMPARA TITUBEA: A VECES DA LUZ CALIDA Y A VECES CASI SE APAGA."""

    fuerza = 50 if math.sin(tiempo * 9) * math.sin(tiempo * 2.3) > -0.3 else 12
    detalles_ramas.luz(lienzo, sala_actrices.LAMPARA, 90, sala_actrices.COLOR_LUZ_CALIDA, fuerza)


def dibujar_chorrito(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL TE CAE DE LA BOQUILLA A LA TAZA, EN GOTITAS QUE BAJAN."""

    inicio = (TETERA[0] - 19, TETERA[1] + 9)

    for i in range(5):
        fase = (tiempo * 2 + i / 5) % 1
        x = int(inicio[0] + (TAZA[0] + 3 - inicio[0]) * fase)
        y = int(inicio[1] + (TAZA[1] - inicio[1]) * fase)
        pygame.draw.rect(lienzo, (170, 100, 60), (x, y, 2, 3))


def dibujar_peligro(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DE SPINK CON UN "!" ROJO QUE LATE."""

    rect = pygame.Rect(X_SPINK - 50, 98, 28, 28)
    detalles_ramas.burbuja(lienzo, rect, (X_SPINK - 12, 146))

    tamano = 4 if (tiempo * 2) % 1 < 0.5 else 3
    ancho = detalles_ramas.ancho_letras("!", tamano)
    detalles_ramas.letras(lienzo, "!", rect.centerx - ancho // 2, rect.centery - tamano * 5 // 2, (210, 30, 40), tamano)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_lampara(lienzo, tiempo)
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, True)
    personajes.dibujar_ojos_forcible(lienzo, X_FORCIBLE, tiempo, "normal", False)
    dibujar_chorrito(lienzo, tiempo)
    dibujar_peligro(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO - 84)

    mostrar(ventana, lienzo)
