"""FONDO DIBUJADO CON CODIGO: "CORALINE... NO TENGAS MIEDO... TODAVIA".

El sotano de sotano.py. Coraline se queda quieta en la escalera, sin respirar. La masa blanca, a medio levantar, tambien se
queda quieta. Despues de un rato, de ella sale una voz rota: el globo dice
"...TODAVIA". Las orillas laten como un corazon asustado. Se usa en
cap09_r11.

Lo que se mueve: el latido de las orillas (cada vez mas rapido), el globo
que aparece letra por letra, el foco que se mece y la gota.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sotano
from interfaz.fondos import partes_ramas

Y_PISO = sotano.Y_PISO
PIE = sotano.punto_escalera(3 / sotano.ESCALONES)
X_CORALINE = PIE[0]
X_MASA = sotano.X_CORTINAS + 8
FRASE = "...TODAVÍA"

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sotano.dibujar_sotano(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, PIE[1], False)

    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_latido(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS ORILLAS SE OSCURECEN EN DOS GOLPES (PUM-PUM), MAS SEGUIDO CONFORME PASA EL TIEMPO."""

    rapidez = 1 + (tiempo % 8) / 8
    fase = (tiempo * rapidez) % 1
    golpe = max(0.0, 1 - abs(fase - 0.1) * 10) + max(0.0, 1 - abs(fase - 0.3) * 10) * 0.7

    if golpe <= 0:
        return

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    grueso = 30
    for i in range(grueso):
        alfa = int(golpe * 90 * (1 - i / grueso))
        pygame.draw.rect(capa, (60, 0, 10, alfa), capa.get_rect().inflate(-i * 2, -i * 2), 1)
    lienzo.blit(capa, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 8

    lienzo = CAPAS["fijo"].copy()

    sotano.dibujar_foco(lienzo, tiempo)
    sotano.dibujar_padre_derretido(lienzo, X_MASA, Y_PISO, 0, 55, False, 2)
    sotano.dibujar_gota(lienzo, tiempo)

    # LA VOZ ROTA: EL GLOBO SALE A LOS 3 s Y LAS LETRAS VAN APARECIENDO
    if fase > 3:
        letras = min(len(FRASE), int((fase - 3) * 4) + 1)
        partes_ramas.globo_con_letras(lienzo, (470, 176), FRASE[:letras], (X_MASA + 4, Y_PISO - 66),
                                      False, (226, 222, 214), (60, 50, 60), 2)

    dibujar_latido(lienzo, tiempo)

    mostrar(ventana, lienzo)
