"""FONDO DIBUJADO CON CODIGO: CORALINE DESPIERTA EN EL SILLON DE SU ABUELA.

Ya es su casa de verdad: el salon verde azulado de salon_puerta.py (cap. 1),
con la puerta pequena cerrada y la cocina iluminada al fondo. Es de tarde y
entra un rayo de sol calido. Coraline esta hecha bolita en el sillon de la
abuela (de flores, con su carpetita tejida), todavia con los ojos cerrados, y
su mama se agacha y la sacude con carino: la estaban buscando por toda la
casa. Se usa en cap12_n01 y en su rama cap12_r01.

Coraline sentada es la de escalera_otra.py (abrazandose las rodillas) y la
mama es la de personajes.py.

Lo que se mueve: las "z" del sueno que se van, la sacudidita, el polvo que
brilla en el rayo de sol y un corazon que sube de la mama.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_puerta
from interfaz.fondos import escalera_otra

Y_PISO = salon_puerta.Y_PISO
SILLON = pygame.Rect(384, Y_PISO - 74, 78, 74)
X_CORALINE = SILLON.centerx - 4
Y_ASIENTO = Y_PISO - 26
X_MAMA = 500

COLOR_SILLON = (176, 110, 110)
COLOR_SILLON_SOMBRA = (130, 76, 82)
COLOR_FLORES = (236, 204, 150)

CAPAS = {}


def dibujar_sillon_atras(lienzo: pygame.Surface) -> None:

    """EL RESPALDO ALTO CON OREJAS Y LA CARPETITA TEJIDA (VA DETRAS DE CORALINE)."""

    capa = capa_vacia()
    respaldo = pygame.Rect(SILLON.x + 8, SILLON.y, SILLON.width - 16, 52)
    pygame.draw.rect(capa, COLOR_SILLON, respaldo, border_top_left_radius=16, border_top_right_radius=16)
    pygame.draw.ellipse(capa, COLOR_SILLON_SOMBRA, (SILLON.x, SILLON.y + 6, 18, 34))
    pygame.draw.ellipse(capa, COLOR_SILLON_SOMBRA, (SILLON.right - 18, SILLON.y + 6, 18, 34))

    # FLORECITAS DEL TAPIZ
    for k in range(14):
        x = respaldo.x + 6 + (k * 17) % (respaldo.width - 10)
        y = respaldo.y + 8 + (k * 11) % 36
        pygame.draw.circle(capa, COLOR_FLORES, (x, y), 1)
        capa.set_at((x + 1, y + 1), (120, 160, 100))

    # CARPETITA TEJIDA ARRIBA DEL RESPALDO
    carpeta = pygame.Rect(respaldo.centerx - 16, respaldo.y - 2, 32, 12)
    pygame.draw.ellipse(capa, (246, 242, 230), carpeta)
    for k in range(8):
        capa.set_at((carpeta.x + 3 + k * 4, carpeta.bottom - 1), (246, 242, 230))
        capa.set_at((carpeta.x + 4 + k * 4, carpeta.bottom), (210, 204, 190))

    pegar_con_contorno(lienzo, capa)


def dibujar_sillon_frente(lienzo: pygame.Surface) -> None:

    """EL ASIENTO, LOS BRAZOS ACOLCHADOS Y LAS PATITAS DE MADERA (VA DELANTE DE CORALINE)."""

    capa = capa_vacia()
    asiento = pygame.Rect(SILLON.x + 4, Y_ASIENTO - 2, SILLON.width - 8, 20)
    pygame.draw.rect(capa, COLOR_SILLON, asiento, border_radius=5)
    pygame.draw.rect(capa, COLOR_SILLON_SOMBRA, (SILLON.x, Y_ASIENTO - 14, 14, 32), border_radius=6)
    pygame.draw.rect(capa, COLOR_SILLON_SOMBRA, (SILLON.right - 14, Y_ASIENTO - 14, 14, 32), border_radius=6)
    pygame.draw.line(capa, mezclar(COLOR_SILLON, (255, 255, 255), 0.25), (asiento.x + 4, asiento.y + 2),
                     (asiento.right - 4, asiento.y + 2))
    for x in [SILLON.x + 6, SILLON.right - 8]:
        pygame.draw.rect(capa, (96, 62, 44), (x, Y_PISO - 8, 3, 8))
    for k in range(6):
        pygame.draw.circle(capa, COLOR_FLORES, (asiento.x + 8 + k * 11, asiento.y + 11), 1)

    pegar_con_contorno(lienzo, capa)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    salon_puerta.dibujar_puerta(lienzo)

    # TAPETE Y UNA MESITA CON UNA PLANTA
    pygame.draw.ellipse(lienzo, (150, 120, 90), (360, Y_PISO + 6, 200, 26))
    pygame.draw.ellipse(lienzo, (180, 150, 110), (380, Y_PISO + 10, 160, 18), 2)
    pygame.draw.rect(lienzo, (110, 76, 54), (330, Y_PISO - 30, 30, 4))
    pygame.draw.line(lienzo, (90, 60, 44), (334, Y_PISO - 26), (334, Y_PISO), 2)
    pygame.draw.line(lienzo, (90, 60, 44), (356, Y_PISO - 26), (356, Y_PISO), 2)
    pygame.draw.rect(lienzo, (170, 90, 60), (339, Y_PISO - 42, 12, 12))
    for dx, dy in [(-6, -10), (0, -16), (6, -11), (-3, -13), (4, -18)]:
        pygame.draw.line(lienzo, (80, 140, 80), (345, Y_PISO - 42), (345 + dx, Y_PISO - 42 + dy), 2)

    # TODO SE VE MAS CALIDO: ES LA TARDE EN CASA
    lienzo.fill((255, 236, 210), special_flags=pygame.BLEND_MULT)
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((26, 16, 4))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

    dibujar_sillon_atras(lienzo)
    CAPAS["atras"] = lienzo.copy()

    # EL RAYO DE SOL QUE ENTRA DE ARRIBA A LA DERECHA
    rayo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(rayo, (255, 230, 170, 34), [(560, 0), (640, 0), (500, Y_PISO + 40), (360, Y_PISO + 40)])
    CAPAS["rayo"] = rayo

    # LA MAMA, AGACHADITA HACIA CORALINE
    mama = capa_vacia()
    personajes.dibujar_mama(mama, X_MAMA, Y_PISO, False, 1)
    CAPAS["mama"] = mama

    orillas = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    orillas_oscuras(orillas)
    CAPAS["orillas"] = orillas

    frente = capa_vacia()
    dibujar_sillon_frente(frente)
    CAPAS["frente"] = frente

    return lienzo


def dibujar_zetas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS "Z" DEL SUENO QUE SUBEN Y SE DESHACEN: YA SE ESTA DESPERTANDO."""

    for k in range(3):
        fase = (tiempo * 0.4 + k / 3) % 1
        x = X_CORALINE - 10 - int(fase * 20)
        y = Y_ASIENTO - 74 - int(fase * 26)
        t = 2 + k
        color = mezclar((240, 240, 250), (120, 150, 150), fase)
        pygame.draw.lines(lienzo, color, False, [(x, y), (x + t * 2, y), (x, y + t * 2), (x + t * 2, y + t * 2)])


def dibujar_sacudida(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS CURVAS JUNTO AL HOMBRO DE CORALINE CUANDO LA MAMA LA MUEVE."""

    if (tiempo % 2.4) > 0.7:
        return
    x, y = X_CORALINE + 22, Y_ASIENTO - 44
    for k in range(2):
        pygame.draw.arc(lienzo, (250, 246, 236), (x + k * 4, y - 6, 8, 12), -1.0, 1.0)


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    """MOTITAS DORADAS QUE FLOTAN EN EL RAYO DE SOL."""

    for k in range(16):
        avance = (tiempo * 0.05 + k / 16) % 1
        x = int(600 - avance * 200) + int(math.sin(tiempo + k) * 6)
        y = int(avance * (Y_PISO + 20)) + (k * 7) % 20
        lienzo.set_at((x, y), (255, 236, 180))


def dibujar_corazon(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN CORAZONCITO QUE SUBE DE LA MAMA: ESTA ALIVIADA DE ENCONTRARLA."""

    fase = (tiempo * 0.3) % 1
    x = X_MAMA - 14 + int(math.sin(tiempo * 2) * 3)
    y = Y_PISO - 160 - int(fase * 30)
    color = mezclar((236, 100, 120), (200, 150, 150), fase)
    pygame.draw.circle(lienzo, color, (x - 2, y), 2)
    pygame.draw.circle(lienzo, color, (x + 2, y), 2)
    pygame.draw.polygon(lienzo, color, [(x - 4, y + 1), (x + 4, y + 1), (x, y + 5)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "atras" not in CAPAS:
        crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["atras"].copy()

    sacude = int(math.sin(tiempo * 30)) if (tiempo % 2.4) < 0.5 else 0
    escalera_otra.dibujar_coraline_sentada(lienzo, X_CORALINE + sacude, Y_ASIENTO)
    lienzo.blit(CAPAS["frente"], (0, 0))
    lienzo.blit(CAPAS["mama"], (0, 0))
    lienzo.blit(CAPAS["rayo"], (0, 0))

    dibujar_polvo(lienzo, tiempo)
    dibujar_zetas(lienzo, tiempo)
    dibujar_sacudida(lienzo, tiempo)
    dibujar_corazon(lienzo, tiempo)
    lienzo.blit(CAPAS["orillas"], (0, 0))

    mostrar(ventana, lienzo)
