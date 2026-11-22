"""FONDO DIBUJADO CON CODIGO: LAS RATAS CORREN POR TODO EL ATICO.

El atico del otro mundo (atico_otro.py) visto de cerca y a oscuras: las ratas
negras corren por el piso, por las vigas y por encima del baul. En el
minijuego cap10_m01 todo se ve negro y solo por el agujero de la piedra se
alcanza a ver este fondo, asi que aqui no sale Coraline: es lo que ella ve.

Lo que se mueve: muchas ratas que cruzan en varias filas y a varias
velocidades, una que se asoma por la trampilla, ojos rojos y la neblina.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro

Y_PISO = atico_otro.Y_PISO

# (y donde pisan, velocidad, cuantas, desfase). VELOCIDAD NEGATIVA = VAN A LA IZQUIERDA
CARRILES = [
    (Y_PISO, 150, 4, 0),
    (Y_PISO + 22, -190, 3, 90),
    (Y_PISO + 44, 120, 3, 40),
    (Y_PISO - 30, -90, 2, 300),          # encima del baul y las cajas
]

# LAS QUE CORREN POR LA VIGA INCLINADA DEL TECHO
VIGA = ((0, 150), (ANCHO, 30))

OJOS = [(48, 190), (210, 170), (380, 120), (520, 200), (606, 160)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = atico_otro.crear_cuarto().copy()
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_ratas_viga(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS RATAS QUE BAJAN CORRIENDO POR LA VIGA INCLINADA DEL TECHO."""

    (x1, y1), (x2, y2) = VIGA

    for i in range(2):
        avance = (tiempo * 0.18 + i * 0.5) % 1
        x = int(x2 + (x1 - x2) * avance)
        y = int(y2 + (y1 - y2) * avance) - 2
        personajes.dibujar_rata_negra(lienzo, x, y, False, tiempo + i)


def dibujar_rata_trampilla(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA RATA SE ASOMA POR LA TRAMPILLA, MIRA Y SE ESCONDE."""

    fase = tiempo % 4
    if fase > 2:
        return

    asomada = min(fase, 2 - fase, 0.4) / 0.4
    trampilla = atico_otro.TRAMPILLA
    recorte = lienzo.subsurface(pygame.Rect(trampilla.x, trampilla.y - 20, trampilla.width, 20 + trampilla.height))
    personajes.dibujar_rata_negra(recorte, trampilla.width // 2, 20 + trampilla.height - int(asomada * 10),
                                  True, tiempo)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    dibujar_rata_trampilla(lienzo, tiempo)
    dibujar_ratas_viga(lienzo, tiempo)
    atico_otro.dibujar_ratas_corriendo(lienzo, tiempo, CARRILES)
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, OJOS)
    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
