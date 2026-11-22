"""FONDO DIBUJADO CON CODIGO: CORALINE ARMA SU PLAN EN LA COCINA.

La cocina de verdad (la de cocina_sola.py, cap. 3), pero ahora de dia y con
sol: ya no se siente vacia. La mama le da a Coraline un mantel viejo de
cuadros para el "picnic de sus munecas". Coraline carga una charolita con
las tacitas de juguete; en la mesa la esperan dos munecas, un carrete de
cordel y unas tijeras. Sobre su cabeza, una nube de pensamiento muestra el
plan de verdad: el pozo, el mantel encima y la llave colgando. Se usa en
cap13_n01 y en su rama cap13_r01.

Lo que se mueve: el mantel que se mece en las manos de la mama, el dibujito
del plan (la llave se balancea y el mantel parpadea), el polvo en la luz de
la ventana y el reloj.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import cocina_sola
from interfaz.fondos import te_pozo
from interfaz.fondos import jardin_pozo

Y_PISO = cocina_sola.Y_PISO
X_CORALINE = 470
X_MAMA = 548
MESA = pygame.Rect(318, Y_PISO - 40, 92, 6)
NUBE = pygame.Rect(406, 104, 96, 66)

CAPAS = {}


def dibujar_mesa(lienzo: pygame.Surface) -> None:

    """MESITA CON DOS MUNECAS SENTADAS, EL CARRETE DE CORDEL Y LAS TIJERAS."""

    pygame.draw.rect(lienzo, (130, 90, 60), MESA)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, MESA, 1)
    for x in [MESA.x + 4, MESA.right - 7]:
        pygame.draw.rect(lienzo, (110, 76, 50), (x, MESA.bottom, 3, Y_PISO - MESA.bottom))

    te_pozo.dibujar_muneca(lienzo, MESA.x + 20, MESA.y, (120, 150, 210), (150, 90, 50))
    te_pozo.dibujar_muneca(lienzo, MESA.x + 42, MESA.y, (230, 160, 90), (240, 200, 90))

    # CARRETE DE CORDEL
    carrete = pygame.Rect(MESA.x + 60, MESA.y - 10, 10, 10)
    pygame.draw.rect(lienzo, (150, 110, 70), carrete)
    pygame.draw.rect(lienzo, (236, 228, 210), carrete.inflate(-2, -4))
    pygame.draw.line(lienzo, (236, 228, 210), (carrete.right, carrete.centery), (carrete.right + 10, MESA.y))

    # TIJERAS
    x = MESA.x + 80
    pygame.draw.circle(lienzo, (200, 60, 60), (x, MESA.y - 2), 2, 1)
    pygame.draw.circle(lienzo, (200, 60, 60), (x + 4, MESA.y - 2), 2, 1)
    pygame.draw.line(lienzo, (190, 190, 200), (x + 1, MESA.y - 3), (x + 8, MESA.y - 8))
    pygame.draw.line(lienzo, (190, 190, 200), (x + 3, MESA.y - 3), (x + 6, MESA.y - 9))


def dibujar_charola(lienzo: pygame.Surface) -> None:

    """LA CHAROLITA CON TRES TACITAS EN LAS MANOS DE CORALINE."""

    charola = pygame.Rect(X_CORALINE + 4, Y_PISO - 46, 26, 4)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, charola.inflate(2, 2))
    pygame.draw.rect(lienzo, (200, 200, 210), charola)
    for k, color in enumerate([(120, 160, 220), (230, 150, 170), (240, 210, 110)]):
        jardin_pozo.dibujar_tacita(lienzo, charola.x + 5 + k * 8, charola.y, color)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    cocina_sola.dibujar_cocina(lienzo)

    # AHORA ES DE DIA Y HAY SOL: MAS CALIDA Y MAS CLARA
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((30, 22, 6))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
    degradado_ventana = pygame.Rect(408, 108, 46, 62)
    pygame.draw.rect(lienzo, (200, 226, 246), degradado_ventana)
    pygame.draw.line(lienzo, (90, 80, 66), degradado_ventana.midtop, degradado_ventana.midbottom, 2)
    pygame.draw.line(lienzo, (90, 80, 66), degradado_ventana.midleft, degradado_ventana.midright, 2)
    brillo(lienzo, degradado_ventana.center, 120, (255, 236, 180), 60)

    # LA LUZ DE LA VENTANA CAE EN EL PISO
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (255, 240, 200, 40), [(408, 170), (454, 170), (520, Y_PISO + 40), (440, Y_PISO + 40)])
    lienzo.blit(luz, (0, 0))

    dibujar_mesa(lienzo)

    mama = capa_vacia()
    personajes.dibujar_mama(mama, X_MAMA, Y_PISO, False, 1)
    lienzo.blit(mama, (0, 0))

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    dibujar_charola(lienzo)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_mantel(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL MANTEL VIEJO DE CUADROS COLGANDO DE LAS MANOS DE LA MAMA: SE MECE COMO TELA."""

    mano = personajes.manos_mama(X_MAMA, Y_PISO, False, 1)
    mece = int(math.sin(tiempo * 1.8) * 3)
    arriba_izq = (mano[0] - 14, mano[1])
    arriba_der = (mano[0] + 6, mano[1])
    abajo_der = (mano[0] + 4 + mece, mano[1] + 34)
    abajo_izq = (mano[0] - 18 + mece, mano[1] + 36)

    tela = [arriba_izq, arriba_der, abajo_der, abajo_izq]
    pygame.draw.polygon(lienzo, jardin_pozo.COLOR_MANTEL, tela)
    for k in range(5):
        t = k / 4
        a = (int(arriba_izq[0] + (arriba_der[0] - arriba_izq[0]) * t), arriba_izq[1])
        b = (int(abajo_izq[0] + (abajo_der[0] - abajo_izq[0]) * t), abajo_izq[1] - int(t * 2))
        pygame.draw.line(lienzo, jardin_pozo.COLOR_CUADRO, a, b, 2)
    for k in range(1, 5):
        y = arriba_izq[1] + k * 7
        pygame.draw.line(lienzo, mezclar(jardin_pozo.COLOR_CUADRO, jardin_pozo.COLOR_MANTEL, 0.4),
                         (arriba_izq[0] + mece * k // 5, y), (arriba_der[0] + mece * k // 5, y), 2)
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, tela, 1)

    # UN HOYITO EN EL MANTEL (ES VIEJO)
    lienzo.set_at((mano[0] - 6 + mece // 2, mano[1] + 20), (110, 100, 90))


def dibujar_plan(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NUBE DE PENSAMIENTO CON EL PLAN: EL POZO TAPADO CON EL MANTEL Y LA LLAVE COLGANDO ENCIMA."""

    for k, (dx, dy, r) in enumerate([(-30, 8, 18), (-8, -6, 22), (18, -2, 20), (32, 10, 16), (0, 14, 22)]):
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (NUBE.centerx + dx, NUBE.centery + dy), r + 1)
    for k, (dx, dy, r) in enumerate([(-30, 8, 18), (-8, -6, 22), (18, -2, 20), (32, 10, 16), (0, 14, 22)]):
        pygame.draw.circle(lienzo, (250, 246, 236), (NUBE.centerx + dx, NUBE.centery + dy), r)
    for k, r in enumerate([4, 3, 2]):
        punto = (X_CORALINE + 4 - k * 6, NUBE.bottom + 12 + k * 9)
        pygame.draw.circle(lienzo, COLOR_CONTORNO, punto, r + 1)
        pygame.draw.circle(lienzo, (250, 246, 236), punto, r)

    # EL POZO CHIQUITO CON EL MANTEL ENCIMA (EL MANTEL PARPADEA: "AHI VA")
    cx, cy = NUBE.centerx, NUBE.centery + 14
    pygame.draw.rect(lienzo, (140, 136, 130), (cx - 14, cy, 28, 8))
    pygame.draw.ellipse(lienzo, (150, 146, 140), (cx - 15, cy - 4, 30, 9))
    if (tiempo % 1.6) < 1.1:
        pygame.draw.ellipse(lienzo, jardin_pozo.COLOR_MANTEL, (cx - 13, cy - 3, 26, 7))
        for k in range(-10, 12, 5):
            pygame.draw.line(lienzo, jardin_pozo.COLOR_CUADRO, (cx + k, cy - 2), (cx + k, cy + 2))
    else:
        pygame.draw.ellipse(lienzo, (10, 10, 14), (cx - 12, cy - 3, 24, 6))

    # LA LLAVE COLGANDO DEL CORDEL, MECIENDOSE ARRIBA DEL MANTEL
    mece = int(math.sin(tiempo * 2.5) * 4)
    pygame.draw.line(lienzo, (150, 140, 120), (cx - 6, NUBE.y + 6), (cx + mece, cy - 12))
    pygame.draw.circle(lienzo, (24, 22, 28), (cx + mece, cy - 12), 2, 1)
    pygame.draw.line(lienzo, (24, 22, 28), (cx + mece, cy - 10), (cx + mece, cy - 5), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cocina_sola.dibujar_reloj(lienzo, tiempo)
    cocina_sola.dibujar_polvo(lienzo, tiempo)
    dibujar_mantel(lienzo, tiempo)
    dibujar_plan(lienzo, tiempo)

    mostrar(ventana, lienzo)
