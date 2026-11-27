"""FONDO DIBUJADO CON CODIGO: "VOY POR USTEDES", ESCRITO EN EL VAHO DEL ESPEJO.

Muy de cerca, el espejo del pasillo (el de espejo_pasillo.py) ocupa casi
toda la pantalla: marco de madera y vidrio oscuro. Coraline echo vaho y con
el dedo escribio VOY POR USTEDES. Las letras se van borrando solas, muy
despacio, de la ultima a la primera, como si alguien del otro lado las
leyera. Se usa en cap05_r16.

Aqui tambien estan las partes del vidrio de cerca que usan
reflejo_coraline.py (cap05_r04) y corazon_vaho.py (cap05_r25):
crear_vidrio_cerca() y dibujar_vaho().

Lo que se mueve: el vaho respira, las letras se borran una por una (ciclo de
10 s) y un brillo cruza el vidrio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, degradado, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import detalles_ramas

MARCO = pygame.Rect(410, 10, 220, 332)
VIDRIO = MARCO.inflate(-28, -30).move(0, 4)
VAHO = pygame.Rect(VIDRIO.x + 14, 110, VIDRIO.width - 28, 120)

RENGLONES = ["VOY POR", "USTEDES"]
ESCALA_LETRAS = 4

CAPAS = {}


# --------------------------------------------------
# PARTES COMPARTIDAS
# --------------------------------------------------

def crear_vidrio_cerca() -> pygame.Surface:

    """LA PARED DEL PASILLO DE CERCA Y EL ESPEJO GRANDE: MARCO TALLADO Y VIDRIO OSCURO."""

    pared = pygame.Surface((ANCHO, ALTO))
    espejo_pasillo.dibujar_pasillo(pared)
    lienzo = detalles_ramas.camara(pared, 300, 60, 260)

    color = espejo_pasillo.COLOR_MARCO
    luz = espejo_pasillo.COLOR_MARCO_LUZ

    pygame.draw.rect(lienzo, COLOR_CONTORNO, MARCO.inflate(4, 4), border_radius=10)
    pygame.draw.rect(lienzo, color, MARCO, border_radius=10)
    pygame.draw.rect(lienzo, luz, MARCO.inflate(-8, -8), 3, border_radius=8)
    pygame.draw.ellipse(lienzo, luz, (MARCO.centerx - 14, MARCO.y - 6, 28, 14))
    pygame.draw.ellipse(lienzo, color, (MARCO.centerx - 10, MARCO.y - 4, 20, 10))

    degradado(lienzo, VIDRIO, espejo_pasillo.COLOR_VIDRIO_ARRIBA, espejo_pasillo.COLOR_VIDRIO_ABAJO, 10)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, VIDRIO, 2)

    # RAYAS DE REFLEJO EN DIAGONAL
    capa = pygame.Surface(VIDRIO.size, pygame.SRCALPHA)
    for x in (20, 30, 120):
        pygame.draw.line(capa, (255, 255, 255, 36), (x, 0), (x - 60, VIDRIO.height), 6)
    lienzo.blit(capa, VIDRIO.topleft)

    return lienzo


def dibujar_vaho(lienzo: pygame.Surface, rect: pygame.Rect, tiempo: float, fuerza: float) -> None:

    """UNA MANCHA DE VAHO BLANQUIZCO EN EL VIDRIO, HECHA DE MUCHOS CIRCULOS QUE RESPIRAN."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    respiro = math.sin(tiempo * 1.2) * 3

    for i in range(26):
        x = rect.x + (i * 37) % rect.width
        y = rect.y + (i * 23) % rect.height
        radio = 16 + (i * 7) % 14 + int(respiro)
        pygame.draw.circle(capa, (230, 236, 244, int(26 * fuerza)), (x, y), radio)

    lienzo.blit(capa, (0, 0))


def destello(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA FRANJA DE LUZ QUE CRUZA EL VIDRIO CADA 6 SEGUNDOS."""

    fase = tiempo % 6

    if fase > 1.2:
        return

    capa = pygame.Surface(VIDRIO.size, pygame.SRCALPHA)
    x = int(-60 + fase / 1.2 * (VIDRIO.width + 120))
    pygame.draw.polygon(capa, (255, 255, 255, 40), [(x, 0), (x + 20, 0), (x - 40, VIDRIO.height), (x - 60, VIDRIO.height)])
    lienzo.blit(capa, VIDRIO.topleft)


# --------------------------------------------------
# ESTA ESCENA
# --------------------------------------------------

def dibujar_letras(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS LETRAS LIMPIAS EN EL VAHO. SE BORRAN DE LA ULTIMA A LA PRIMERA."""

    total = sum(len(r.replace(" ", "")) for r in RENGLONES)
    fase = tiempo % 10
    borradas = 0 if fase < 3 else min(int((fase - 3) / 0.45), total)

    cuenta = 0
    for fila, renglon in enumerate(RENGLONES):

        ancho = detalles_ramas.ancho_letras(renglon, ESCALA_LETRAS)
        x = VIDRIO.centerx - ancho // 2
        y = VAHO.y + 22 + fila * 38

        for letra in renglon:
            if letra != " ":
                cuenta = cuenta + 1
                if cuenta <= total - borradas:
                    # EL DEDO LIMPIA EL VAHO: SE VE EL VIDRIO OSCURO, CON GOTITAS QUE ESCURREN
                    detalles_ramas.letras(lienzo, letra, x, y, (52, 64, 80), ESCALA_LETRAS)
                    lienzo.set_at((x + 5, y + 21), (180, 200, 220))
                    lienzo.set_at((x + 5, y + 22), (180, 200, 220))
            x = x + 4 * ESCALA_LETRAS


def crear_fijo() -> pygame.Surface:

    lienzo = crear_vidrio_cerca()
    orillas_oscuras(lienzo)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_vaho(lienzo, VAHO, tiempo, 1.0)
    dibujar_letras(lienzo, tiempo)
    destello(lienzo, tiempo)

    mostrar(ventana, lienzo)
