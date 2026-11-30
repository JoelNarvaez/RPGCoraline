"""FONDO DIBUJADO CON CODIGO: LA LLEGADA A LA CASA ROSA, EL DIA DE LA MUDANZA."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import degradado, mezclar, orillas_oscuras, mostrar
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno
from interfaz.fondos import exterior_gato
from interfaz.fondos import personajes

Y_PISO = 318
X_CORALINE = 470

# VENTANAS DE LA FACHADA (EN EL LIENZO DE 640x360)
VENTANA_PERRO = pygame.Rect(175, 185, 30, 42)
VENTANA_COMPU = pygame.Rect(507, 181, 29, 46)
VENTANA_ATICO = pygame.Rect(341, 113, 19, 20)

CAPAS = {}


def dibujar_cielo_nublado(lienzo: pygame.Surface) -> None:

    """CIELO GRIS LILA DE TARDE NUBLADA, MAS CLARO HACIA EL HORIZONTE."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, 230), (96, 98, 128), (176, 168, 182), 12)


def dibujar_cajas(lienzo: pygame.Surface) -> None:

    """LAS CAJAS DE CARTON DE LA MUDANZA, APILADAS JUNTO A LA ENTRADA."""

    capa = capa_vacia()
    cajas = [(392, 296, 30, 22), (420, 300, 24, 18), (398, 276, 22, 20), (424, 284, 18, 16)]
    for x, y, ancho, alto in cajas:
        pygame.draw.rect(capa, (186, 140, 92), (x, y, ancho, alto))
        pygame.draw.rect(capa, (150, 108, 68), (x, y + alto - 4, ancho, 4))
        pygame.draw.line(capa, (226, 206, 150), (x + ancho // 2, y), (x + ancho // 2, y + alto - 1), 2)
        pygame.draw.line(capa, (120, 86, 54), (x + 3, y + 4), (x + 10, y + 4))
    pegar_con_contorno(lienzo, capa)


def crear_capas() -> None:

    """SE ARMA UNA SOLA VEZ: EL CIELO, EL FRENTE (CASA, ARBOLES, CAJAS Y CORALINE,
    CON EL CIELO TRANSPARENTE PARA QUE LAS NUBES PASEN DETRAS) Y LOS VELOS DE LUZ."""

    cielo = pygame.Surface((ANCHO, ALTO))
    dibujar_cielo_nublado(cielo)
    CAPAS["cielo"] = cielo

    frente = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    exterior_gato.dibujar_arboles(frente)
    exterior_gato.dibujar_terreno(frente)
    exterior_gato.dibujar_casa(frente)
    dibujar_cajas(frente)
    personajes.dibujar_coraline_chica(frente, X_CORALINE, Y_PISO, False)
    CAPAS["frente"] = frente

    # LUZ GRIS DE DIA NUBLADO (LA FACHADA ESTABA PINTADA DE NOCHE) Y ORILLAS OSCURAS
    velo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    velo.fill((200, 196, 214, 34))
    orillas_oscuras(velo)
    CAPAS["velo"] = velo


def dibujar_nubes(lienzo: pygame.Surface, tiempo: float) -> None:

    """NUBES QUE CRUZAN DESPACIO DE IZQUIERDA A DERECHA, ATRAS DE LA CASA."""

    for k in range(4):
        x = int((tiempo * (4 + k) + k * 190) % (ANCHO + 160)) - 80
        y = 24 + k * 18
        color = mezclar((150, 148, 172), (214, 208, 220), k / 4)
        for dx, dy, r in [(0, 0, 14), (16, -5, 17), (34, 0, 13), (18, 6, 12)]:
            pygame.draw.circle(lienzo, color, (x + dx, y + dy), r)


def dibujar_perro(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN PERRO ESCOCES DE LAS VECINAS QUE SE ASOMA POR LA VENTANA DE ABAJO."""

    asoma = max(0.0, math.sin(tiempo * 0.9))
    y = VENTANA_PERRO.bottom - int(asoma * 16)
    x = VENTANA_PERRO.centerx
    vidrio = lienzo.subsurface(VENTANA_PERRO)
    pygame.draw.ellipse(vidrio, (40, 34, 40), (x - VENTANA_PERRO.x - 8, y - VENTANA_PERRO.y - 6, 16, 14))
    pygame.draw.polygon(vidrio, (40, 34, 40), [(x - VENTANA_PERRO.x - 7, y - VENTANA_PERRO.y - 3),
                                               (x - VENTANA_PERRO.x - 5, y - VENTANA_PERRO.y - 11),
                                               (x - VENTANA_PERRO.x - 2, y - VENTANA_PERRO.y - 4)])
    pygame.draw.polygon(vidrio, (40, 34, 40), [(x - VENTANA_PERRO.x + 7, y - VENTANA_PERRO.y - 3),
                                               (x - VENTANA_PERRO.x + 5, y - VENTANA_PERRO.y - 11),
                                               (x - VENTANA_PERRO.x + 2, y - VENTANA_PERRO.y - 4)])
    if asoma > 0.6:
        vidrio.set_at((x - VENTANA_PERRO.x - 3, y - VENTANA_PERRO.y - 1), (240, 230, 200))
        vidrio.set_at((x - VENTANA_PERRO.x + 3, y - VENTANA_PERRO.y - 1), (240, 230, 200))


def dibujar_compu(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LUZ AZUL DE LA COMPUTADORA DE SUS PAPAS, QUE PARPADEA."""

    intensidad = 70 + int(30 * math.sin(tiempo * 7) * math.sin(tiempo * 2.3))
    luz = pygame.Surface(VENTANA_COMPU.size, pygame.SRCALPHA)
    luz.fill((120, 170, 255, max(0, intensidad)))
    lienzo.blit(luz, VENTANA_COMPU.topleft)
    pygame.draw.rect(lienzo, (30, 40, 70), (VENTANA_COMPU.x + 9, VENTANA_COMPU.bottom - 14, 12, 9))


def dibujar_atico(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ TIBIA EN LA VENTANA DEL ATICO Y, CADA TANTO, UN RATON QUE CRUZA EL MARCO."""

    luz = pygame.Surface(VENTANA_ATICO.size, pygame.SRCALPHA)
    luz.fill((255, 200, 120, 120 + int(20 * math.sin(tiempo * 3))))
    lienzo.blit(luz, VENTANA_ATICO.topleft)
    fase = tiempo % 6
    if fase < 1.5:
        x = VENTANA_ATICO.x + int(fase / 1.5 * (VENTANA_ATICO.width + 6)) - 3
        y = VENTANA_ATICO.bottom - 3
        pygame.draw.ellipse(lienzo, COLOR_CONTORNO, (x - 3, y - 3, 7, 4))
        lienzo.set_at((x + 4, y - 2), COLOR_CONTORNO)
        pygame.draw.line(lienzo, COLOR_CONTORNO, (x - 3, y - 1), (x - 7, y - 3))


def dibujar_hojas(lienzo: pygame.Surface, tiempo: float) -> None:

    """HOJAS SECAS QUE CAEN MECIENDOSE."""

    for k in range(9):
        fase = (tiempo * 0.12 + k * 0.137) % 1
        x = int((k * 83 + fase * 120 + math.sin(tiempo * 1.5 + k) * 10) % ANCHO)
        y = int(fase * (ALTO + 20)) - 10
        color = [(196, 120, 60), (220, 160, 70), (170, 90, 50)][k % 3]
        pygame.draw.rect(lienzo, color, (x, y, 3, 2))
        lienzo.set_at((x + 1 + int(math.sin(tiempo * 4 + k)), y - 1), mezclar(color, (0, 0, 0), 0.3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "frente" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["cielo"].copy()
    dibujar_nubes(lienzo, tiempo)
    lienzo.blit(CAPAS["frente"], (0, 0))

    dibujar_perro(lienzo, tiempo)
    dibujar_compu(lienzo, tiempo)
    dibujar_atico(lienzo, tiempo)
    dibujar_hojas(lienzo, tiempo)
    lienzo.blit(CAPAS["velo"], (0, 0))
    mostrar(ventana, lienzo)
