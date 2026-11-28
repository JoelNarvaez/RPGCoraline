"""PARTES DE LA COCINA DE LA OTRA MADRE PARA LAS RAMAS DEL CAPITULO 8.

Las escenas del desayuno y del trato (cap08_r01 a r11) pasan en la cocina de
otra_cocina.py con la mesa de desayuno_otra_madre.py. Aqui esta lo que se
repite en todas:

- crear_base(pose, con_brazo): cocina, otra madre en su pose, mesa del
  desayuno y Coraline sentada a la mesa, con luces y orillas oscuras.
- globo_dibujo(): un globo de dialogo de la otra madre con un dibujito
  adentro (en lugar de letras), para que se lea igual aunque la escena este
  volteada.
- vista_por_la_piedra(): la cocina agrandada al doble con la piedra con
  agujero recorriendola; por el agujero se ve "la verdad" (gris, vieja). La
  usan las ramas de la cocina vista por la piedra (cap08_r03, r12 y r13).
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import brillo
from interfaz.fondos import personajes
from interfaz.fondos import otra_cocina
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import piedra
from interfaz.fondos import vista_piedra

Y_PISO = otra_cocina.Y_PISO
X_CORALINE = desayuno_otra_madre.X_CORALINE
X_MESA = desayuno_otra_madre.X_MESA
X_MADRE = desayuno_otra_madre.X_MADRE
OJOS_MADRE = personajes.ojos_otra_madre(X_MADRE)
BOCA_MADRE = (X_MADRE - 2, 158)
CABEZA_CORALINE = (X_CORALINE + 4, Y_PISO - 92)

REFRI = pygame.Rect(604, 150, 36, Y_PISO - 150)          # el refrigerador que se agrega en las ramas de la piedra

RADIO_AGUJERO = vista_piedra.RADIO_AGUJERO
BORDE_PIEDRA = vista_piedra.BORDE_PIEDRA

SPRITES = {}


# --------------------------------------------------
# LA ESCENA DEL DESAYUNO
# --------------------------------------------------

def crear_base(pose: str, con_brazo: bool = False, con_coraline: bool = True, con_orillas: bool = True) -> pygame.Surface:

    """LA COCINA CON LA OTRA MADRE (pose DE personajes.py), LA MESA DEL DESAYUNO Y CORALINE."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    otra_cocina.dibujar_cocina(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, pose)
    pegar_con_contorno(lienzo, capa)

    if con_brazo:
        personajes.dibujar_brazo_saludo(lienzo, X_MADRE, "madre", 0)

    desayuno_otra_madre.dibujar_mesa_desayuno(lienzo)

    if con_coraline:
        sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    brillo(lienzo, (447, 104), 120, (255, 220, 160), 50)

    # SIN ORILLAS CUANDO LA ESCENA SE VA A AGRANDAR (LAS PONE partes_ramas.acercar)
    if con_orillas:
        partes_ramas.orillas(lienzo)

    return lienzo


def botones(lienzo: pygame.Surface, tiempo: float) -> None:

    personajes.dibujar_botones(lienzo, OJOS_MADRE, tiempo, False, True)


def globo_dibujo(lienzo: pygame.Surface, centro: tuple, ancho: int, alto: int, dibujo, punta: tuple = BOCA_MADRE) -> None:

    """GLOBO DE DIALOGO CON UN DIBUJO ADENTRO, AL DOBLE PARA QUE SE ALCANCE A VER.

    dibujo(lienzo, x, y) dibuja a tamano normal centrado en (x, y); ancho y
    alto son los del globo a tamano normal (en pantalla mide el doble).
    """

    rect = pygame.Rect(0, 0, ancho * 2, alto * 2)
    rect.center = centro
    detalles_ramas.burbuja(lienzo, rect, punta)

    chico = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    dibujo(chico, ancho // 2, alto // 2)
    lienzo.blit(pygame.transform.scale(chico, rect.size), rect.topleft)


def dibujar_refri(lienzo: pygame.Surface, abierto: bool) -> None:

    """UN REFRIGERADOR VIEJO, CREMA Y REDONDEADO, PEGADO A LA DERECHA. SI abierto, CON PASTELES ADENTRO."""

    capa = capa_vacia()
    pygame.draw.rect(capa, (236, 226, 200), REFRI, border_radius=6)
    pygame.draw.line(capa, (200, 190, 166), (REFRI.x + 2, REFRI.y + 46), (REFRI.right, REFRI.y + 46), 2)
    pygame.draw.rect(capa, (190, 180, 160), (REFRI.x + 4, REFRI.y + 20, 3, 14))

    if abierto:
        adentro = REFRI.inflate(-6, -6)
        pygame.draw.rect(capa, (250, 250, 236), adentro)
        for y in (REFRI.y + 40, REFRI.y + 80, REFRI.y + 116):
            pygame.draw.line(capa, (200, 210, 220), (adentro.x, y), (adentro.right, y))
        # PASTELES: UNO DE FRESA, UNO DE CHOCOLATE Y UNA GELATINA
        pygame.draw.rect(capa, (240, 170, 190), (adentro.x + 4, REFRI.y + 26, 20, 14))
        pygame.draw.rect(capa, (250, 240, 240), (adentro.x + 4, REFRI.y + 24, 20, 3))
        pygame.draw.circle(capa, (220, 40, 60), (adentro.x + 14, REFRI.y + 22), 2)
        pygame.draw.rect(capa, (110, 60, 40), (adentro.x + 2, REFRI.y + 66, 24, 14))
        pygame.draw.ellipse(capa, (230, 80, 90), (adentro.x + 6, REFRI.y + 102, 16, 14))
        # LA PUERTA ABIERTA HACIA LA IZQUIERDA
        pygame.draw.polygon(capa, (226, 216, 190), [(REFRI.x, REFRI.y), (REFRI.x - 16, REFRI.y + 6),
                                                     (REFRI.x - 16, REFRI.bottom - 4), (REFRI.x, REFRI.bottom)])

    pegar_con_contorno(lienzo, capa)


# --------------------------------------------------
# LA COCINA VISTA POR LA PIEDRA (DESDE LOS OJOS DE CORALINE)
# --------------------------------------------------

def preparar_vista(zona: pygame.Rect, normal, verdad) -> dict:

    """ARMA LAS DOS CAPAS YA AGRANDADAS AL DOBLE: normal(lienzo) DIBUJA LA COCINA BONITA Y
    verdad(lienzo) LA MISMA COCINA COMO ES DE VERDAD (DESPUES SE PONE GRIS Y FRIA)."""

    capas = {}

    bonita = pygame.Surface((ANCHO, ALTO))
    normal(bonita)
    afuera = pygame.transform.scale(bonita.subsurface(zona), (ANCHO, ALTO))
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill((176, 166, 190))
    afuera.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    partes_ramas.orillas(afuera)
    capas["afuera"] = afuera

    fea = pygame.Surface((ANCHO, ALTO))
    verdad(fea)
    cerca = pygame.transform.scale(fea.subsurface(zona), (ANCHO, ALTO))
    gris = pygame.transform.grayscale(cerca)
    tinte.fill(vista_piedra.COLOR_VERDAD)
    gris.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    capas["verdad"] = gris

    mascara = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_AGUJERO, RADIO_AGUJERO), RADIO_AGUJERO)
    capas["mascara"] = mascara

    return capas


def recorrido(puntos: list, tiempo: float, cada: float) -> tuple:

    """LA PIEDRA VA DE UN PUNTO A OTRO (SUAVE) Y SE QUEDA UN RATO EN CADA UNO, CON TEMBLORCITO."""

    turno = int(tiempo / cada) % len(puntos)
    fase = (tiempo % cada) / cada
    antes = puntos[turno - 1]
    ahora = puntos[turno]

    avance = min(1.0, fase / 0.35)
    avance = (1 - math.cos(avance * math.pi)) / 2

    x = antes[0] + (ahora[0] - antes[0]) * avance + math.sin(tiempo * 3) * 1.5
    y = antes[1] + (ahora[1] - antes[1]) * avance + math.cos(tiempo * 2.3) * 1.5

    return (int(x), int(y))


def pegar_vista(capas: dict, centro: tuple, verdad: pygame.Surface = None) -> pygame.Surface:

    """LA COCINA DE AFUERA CON EL CIRCULO DE "LA VERDAD" EN EL AGUJERO, LA PIEDRA Y LA MANO."""

    lienzo = capas["afuera"].copy()

    if verdad is None:
        verdad = capas["verdad"]

    vista = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    vista.blit(verdad, (RADIO_AGUJERO - centro[0], RADIO_AGUJERO - centro[1]))
    vista.blit(capas["mascara"], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(vista, (centro[0] - RADIO_AGUJERO, centro[1] - RADIO_AGUJERO))

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE_PIEDRA, 0)
    vista_piedra.dibujar_mano(lienzo, centro)

    return lienzo


def telaranas_y_polvo(lienzo: pygame.Surface, rect: pygame.Rect) -> None:

    """POLVO GRIS ENCIMA DE TODO LO QUE HAY EN rect Y TELARANAS EN LAS ESQUINAS (PARA LA VERDAD)."""

    rect = pygame.Rect(rect)
    polvo = pygame.Surface(rect.size, pygame.SRCALPHA)

    for i in range(rect.width * rect.height // 18):
        x = (i * 37) % rect.width
        y = (i * 53 + (i // rect.width) * 7) % rect.height
        polvo.set_at((x, y), (120, 116, 110, 160))

    lienzo.blit(polvo, rect.topleft)

    for esquina, lado in [(rect.topleft, 1), ((rect.right, rect.y), -1)]:
        for i in range(5):
            largo = 6 + i * 4
            pygame.draw.line(lienzo, (210, 210, 214), esquina, (esquina[0] + lado * largo, esquina[1] + 22 - i * 5))
        for r in (8, 14, 20):
            pygame.draw.arc(lienzo, (190, 190, 196), (esquina[0] - r, esquina[1] - r, r * 2, r * 2),
                            (4.7 if lado == 1 else 3.1), (6.3 if lado == 1 else 4.7))
