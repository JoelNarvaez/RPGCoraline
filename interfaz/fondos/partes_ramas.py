"""PARTES COMPARTIDAS POR LOS FONDOS DE LAS RAMAS DE LOS CAPITULOS 7 A 10.

Lo mismo que detalles_ramas.py (caps. 4-6), pero con lo que hace falta en
estos capitulos:

- letras_al_reves() y globo_con_letras(): letras de pixel que se leen bien
  aunque la escena este volteada ("espejo": true en el nodo; todo el cap. 7
  y casi todo el 9 y el 10 lo estan). Se escriben volteadas para que, al
  voltear la pantalla, queden derechas.
- nino_de_verdad(): el nino fantasma con colores de nino vivo (asi lo
  ensena la piedra).
- coraline_sentada(): Coraline abrazando sus rodillas (la de
  escalera_otra.py), con o sin los ojos cerrados.
- lagrimas(), zetas() y vaho(): gotitas que caen, las "z" del sueno y el
  aliento que se ve en el frio.
- desvanecer(): la orilla de un pedazo que se borra en lo negro.
- acercar() y orillas(): la escena al doble (como beso_fantasma.py), para
  que en el hueco del espejo se vea de cerca lo que pasa.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, orillas_oscuras
from interfaz.fondos import detalles_ramas
from interfaz.fondos import hueco_espejo
from interfaz.fondos import escalera_otra

SPRITES = {}


# --------------------------------------------------
# LETRAS QUE SE LEEN BIEN EN UNA ESCENA VOLTEADA
# --------------------------------------------------

def letras_al_reves(lienzo: pygame.Surface, texto: str, x: int, y: int, color: tuple,
                    escala: int = 1, volteada: bool = True) -> None:

    """ESCRIBE texto CON LAS LETRAS DE detalles_ramas.py. (x, y) ES LA ESQUINA DE ARRIBA A LA IZQUIERDA.

    Si volteada es True, el texto se escribe al reves: al voltear la escena
    completa, se lee normal.
    """

    ancho = detalles_ramas.ancho_letras(texto, escala) + 1
    capa = pygame.Surface((ancho, 7 * escala), pygame.SRCALPHA)
    detalles_ramas.letras(capa, texto, 0, 2 * escala, color, escala)

    if volteada:
        capa = pygame.transform.flip(capa, True, False)

    lienzo.blit(capa, (x, y - 2 * escala))


def globo_con_letras(lienzo: pygame.Surface, centro: tuple, texto: str, punta: tuple,
                     volteada: bool = True, color: tuple = detalles_ramas.COLOR_BURBUJA,
                     tinta: tuple = detalles_ramas.COLOR_TINTA, escala: int = 1) -> None:

    """GLOBO DE DIALOGO DEL TAMANO JUSTO PARA texto, CENTRADO EN centro, CON SU PIQUITO A punta.
    escala 2 lo hace al doble (para las escenas que no se ven de cerca)."""

    ancho = detalles_ramas.ancho_letras(texto, escala) + 10 * escala
    rect = pygame.Rect(0, 0, ancho, 13 * escala)
    rect.center = centro

    detalles_ramas.burbuja(lienzo, rect, punta, color)
    letras_al_reves(lienzo, texto, rect.x + 5 * escala, rect.y + 4 * escala, tinta, escala, volteada)


# --------------------------------------------------
# LOS NINOS FANTASMA COMO ERAN DE VERDAD
# --------------------------------------------------

# (ROPA, ROPA EN SOMBRA, LO BLANCO: PELUCA, COFIA O ENCAJE)
COLORES_NINO = {
    "capa": ((60, 70, 140), (36, 40, 92), (246, 240, 226)),
    "cofia": ((150, 70, 80), (104, 44, 56), (250, 246, 236)),
    "pequeno": ((90, 140, 90), (60, 100, 66), (236, 210, 160)),
}


def nino_de_verdad(quien: str) -> pygame.Surface:

    """EL SPRITE DEL FANTASMA (hueco_espejo.py) PINTADO COMO UN NINO VIVO: ROPA DE COLOR,
    CARA DE PIEL, CACHETES ROSAS Y SIN DESVANECERSE TANTO ABAJO."""

    if ("nino", quien) in SPRITES:
        return SPRITES[("nino", quien)]

    ropa, sombra, blanco = COLORES_NINO[quien]
    piel = (238, 196, 164)

    original = hueco_espejo.sprite_fantasma(quien)
    sprite = original.copy()

    for y in range(sprite.get_height()):
        for x in range(sprite.get_width()):

            r, g, b, a = tuple(sprite.get_at((x, y)))

            if a == 0:
                continue

            # EL ALFA SE SUBE: POR LA PIEDRA SE VEN COMPLETOS
            a = min(255, a * 2)

            if (r, g, b) == hueco_espejo.COLOR_FANTASMA:
                color = ropa
            elif (r, g, b) == hueco_espejo.COLOR_FANTASMA_SOMBRA:
                color = sombra
            elif (r, g, b) == hueco_espejo.COLOR_FANTASMA_OJOS:
                color = (50, 34, 30)
            else:
                color = blanco

            sprite.set_at((x, y), (*color, a))

    # LA CARA: PIEL ENCIMA DE LA ROPA, CON LOS OJOS Y LA BOCA QUE YA TENIA
    if quien == "pequeno":
        cara = (20, 40)
    else:
        cara = (20, 15)

    for y in range(cara[1] - 6, cara[1] + 8):
        for x in range(cara[0] - 6, cara[0] + 7):
            if (x - cara[0]) ** 2 / 42 + (y - cara[1]) ** 2 / 50 < 1:
                if tuple(original.get_at((x, y)))[:3] != hueco_espejo.COLOR_FANTASMA_OJOS:
                    sprite.set_at((x, y), (*piel, 255))

    # OJOS ABIERTOS (YA NO HUNDIDOS), CACHETES ROSAS Y SONRISA
    pygame.draw.rect(sprite, (50, 34, 30), (cara[0] - 4, cara[1] - 2, 2, 2))
    pygame.draw.rect(sprite, (50, 34, 30), (cara[0] + 3, cara[1] - 2, 2, 2))
    pygame.draw.rect(sprite, (236, 130, 130), (cara[0] - 6, cara[1] + 2, 3, 2))
    pygame.draw.rect(sprite, (236, 130, 130), (cara[0] + 4, cara[1] + 2, 3, 2))
    pygame.draw.line(sprite, (150, 70, 70), (cara[0] - 1, cara[1] + 5), (cara[0] + 1, cara[1] + 5))

    SPRITES[("nino", quien)] = sprite

    return sprite


# --------------------------------------------------
# CORALINE Y LOS DETALLES QUE SE REPITEN
# --------------------------------------------------

def coraline_sentada(lienzo: pygame.Surface, x: int, y_piso: int, ojos_cerrados: bool,
                     mira_derecha: bool = True) -> None:

    """CORALINE SENTADA EN EL PISO, ABRAZANDO SUS RODILLAS. x ES EL CENTRO DE SU CUERPO."""

    # LA DE escalera_otra.py APOYA LAS BOTAS UN ESCALON MAS ABAJO: AQUI TODO VA EN EL MISMO PISO
    if mira_derecha:
        escalera_otra.dibujar_coraline_sentada(lienzo, x, y_piso - 8, ojos_cerrados)
        return

    # VOLTEADA: SE DIBUJA EN EL LUGAR DEL ESPEJO Y SE VOLTEA TODA LA CAPA
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    escalera_otra.dibujar_coraline_sentada(capa, ANCHO - 1 - x, y_piso - 8, ojos_cerrados)
    lienzo.blit(pygame.transform.flip(capa, True, False), (0, 0))


def lagrimas(lienzo: pygame.Surface, x: int, y: int, tiempo: float, desfase: float = 0) -> None:

    """UNA LAGRIMA QUE BAJA DESDE (x, y) Y SE BORRA (CADA 1.6 SEGUNDOS)."""

    fase = ((tiempo + desfase) % 1.6) / 1.6
    yy = y + int(fase * 16)
    color = mezclar((170, 214, 250), (40, 40, 60), fase)

    pygame.draw.rect(lienzo, color, (x, yy, 2, 3))
    lienzo.set_at((x, yy - 1), color)


def zetas(lienzo: pygame.Surface, x: int, y: int, tiempo: float, volteada: bool,
          color: tuple = (200, 210, 240)) -> None:

    """TRES "Z" QUE SUBEN UNA DETRAS DE OTRA Y SE BORRAN (volteada: PARA ESCENAS CON "espejo")."""

    for i in range(3):

        fase = (tiempo * 0.5 + i / 3) % 1
        escala = 1 if fase < 0.5 else 2
        capa = pygame.Surface((8, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "Z", 0, 0, (*color, 255), escala)
        if volteada:
            capa = pygame.transform.flip(capa, True, False)
        capa.set_alpha(int(255 * (1 - fase)))

        lienzo.blit(capa, (x + int(fase * 14) + int(math.sin(fase * 6) * 2), y - int(fase * 28)))


def vaho(lienzo: pygame.Surface, boca: tuple, tiempo: float, hacia_derecha: bool) -> None:

    """EL ALIENTO QUE SE VE EN EL FRIO: UNA NUBECITA QUE SALE CADA 2.5 SEGUNDOS."""

    fase = (tiempo % 2.5) / 2.5

    if fase > 0.7:
        return

    avance = fase / 0.7
    sentido = 1 if hacia_derecha else -1
    radio = 2 + int(avance * 5)

    capa = pygame.Surface((radio * 2 + 2, radio * 2 + 2), pygame.SRCALPHA)
    pygame.draw.circle(capa, (220, 230, 250, int(120 * (1 - avance))), (radio + 1, radio + 1), radio)

    lienzo.blit(capa, (boca[0] + sentido * int(avance * 14) - radio, boca[1] - int(avance * 6) - radio))


def desvanecer(lienzo: pygame.Surface, rect: pygame.Rect, color: tuple, ancho: int) -> None:

    """LAS ORILLAS DEL PEDAZO rect SE FUNDEN CON color (PARA LAS NUBES DE RECUERDO)."""

    rect = pygame.Rect(rect)
    capa = pygame.Surface(rect.size, pygame.SRCALPHA)

    for i in range(ancho):
        alfa = int(255 * (1 - i / ancho))
        pygame.draw.rect(capa, (*color, alfa), capa.get_rect().inflate(-i * 2, -i * 2), 1)

    lienzo.blit(capa, rect.topleft)


def chispas(lienzo: pygame.Surface, centro: tuple, radio: int, tiempo: float, color: tuple, cuantas: int = 6) -> None:

    """PUNTITOS QUE PRENDEN Y APAGAN ALREDEDOR DE centro (ESCARCHA, MAGIA, ESTRELLITAS)."""

    for i in range(cuantas):

        angulo = i * 2.4 + tiempo * 0.6
        distancia = radio * (0.4 + 0.6 * ((i * 37) % 10) / 10)
        x = centro[0] + int(math.cos(angulo) * distancia)
        y = centro[1] + int(math.sin(angulo) * distancia)

        if math.sin(tiempo * 3 + i * 1.9) > 0.3:
            lienzo.set_at((x, y), color)
            if math.sin(tiempo * 3 + i * 1.9) > 0.85:
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    lienzo.set_at((x + dx, y + dy), mezclar(color, (0, 0, 0), 0.3))


# --------------------------------------------------
# ACERCAMIENTOS
# --------------------------------------------------

def orillas(lienzo: pygame.Surface) -> None:

    """LAS ORILLAS OSCURAS DE pintura.py, PERO LA CAPA SE CALCULA UNA VEZ (SIRVE EN CADA CUADRO)."""

    if "orillas" not in SPRITES:
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        orillas_oscuras(capa)
        SPRITES["orillas"] = capa

    lienzo.blit(SPRITES["orillas"], (0, 0))


def acercar(lienzo: pygame.Surface, x: int, y: int) -> pygame.Surface:

    """LA ESCENA AL DOBLE: EL PEDAZO DE 320 x 180 QUE EMPIEZA EN (x, y) LLENA LA PANTALLA.

    Se dibuja todo a tamano normal (tambien lo que se mueve) y al final se
    agranda, para que los pixeles midan lo mismo en toda la escena. Despues
    van las orillas oscuras.
    """

    grande = detalles_ramas.camara(lienzo, x, y, ANCHO // 2)
    orillas(grande)

    return grande
