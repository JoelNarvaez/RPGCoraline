"""FONDO DIBUJADO CON CODIGO: LA ESCALERA DE LA CASA, CUANDO LA RATA SE ESCAPA.

La escalera de adentro de la otra casa, la que baja del atico. El otro mundo
ya se esta gastando: las paredes son lilas y deslavadas, el barandal parece
dibujado a lapiz y los cuadros de la pared estan en blanco. Arriba a la
derecha hay un descanso; la escalera baja hacia la izquierda y se pierde en
lo oscuro.

Coraline se sienta en el escalon de arriba abrazandose las rodillas, con los
ojos cerrados: siente que les fallo a todos. La rata baja corriendo con la
canica brillando entre los dientes y desaparece abajo. Al final del ciclo,
en la sombra del descanso, se prenden dos ojos azules y se oye una tos: "cof".
Se usa en cap10_n03 y en su rama cap10_r03.

Tambien la usa gato_canica.py (cap10_n04): dibujar_escalera() arma el lugar
sin personajes y punto_escalon() dice donde queda cada escalon.

Lo que se mueve: la rata que baja, la nubecita gris de tristeza sobre
Coraline, el polvo, y los ojos del gato con su "cof".
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes

Y_DESCANSO = 250                 # el piso del descanso de arriba
X_DESCANSO = 470                 # donde empieza el descanso (el primer escalon)
ESCALONES = 12
ALTO_ESCALON = 11
ANCHO_ESCALON = 22

X_CORALINE = 486
OJOS_GATO = (604, 214)

COLOR_PARED = (150, 136, 168)
COLOR_PARED_OSCURA = (96, 84, 116)
COLOR_MADERA = (104, 80, 92)
COLOR_MADERA_OSCURA = (66, 50, 62)
COLOR_LAPIZ = (52, 44, 64)

CAPAS = {}


def punto_escalon(i: int) -> tuple:

    """DONDE SE PISA EL ESCALON i (0 = EL DE ARRIBA, JUNTO AL DESCANSO). REGRESA (x CENTRO, y)."""

    return (X_DESCANSO - ANCHO_ESCALON // 2 - i * ANCHO_ESCALON, Y_DESCANSO + i * ALTO_ESCALON)


# --------------------------------------------------
# PARTE FIJA
# --------------------------------------------------

def dibujar_pared(lienzo: pygame.Surface) -> None:

    """PARED LILA DESLAVADA, CON MOLDURA DIAGONAL Y CUADROS QUE SE QUEDARON EN BLANCO."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, ALTO), (120, 108, 140), COLOR_PARED, 10)

    # RAYAS DEL PAPEL TAPIZ, CHUECAS COMO SI ALGUIEN LAS HUBIERA DIBUJADO A MANO
    for x in range(6, ANCHO, 18):
        chueco = (x * 7) % 5 - 2
        pygame.draw.line(lienzo, mezclar(COLOR_PARED, COLOR_LAPIZ, 0.18), (x, 0), (x + chueco, ALTO))

    # CUADROS VACIOS SIGUIENDO LA ESCALERA
    for i, (x, y) in enumerate([(300, 120), (390, 84), (540, 70)]):
        marco = pygame.Rect(x, y, 34 + i * 4, 44)
        pygame.draw.rect(lienzo, (226, 222, 230), marco)
        pygame.draw.rect(lienzo, COLOR_MADERA, marco, 3)
        pygame.draw.rect(lienzo, COLOR_LAPIZ, marco.inflate(2, 2), 1)
        # UN SOLO TRAZO DE LAPIZ ADENTRO: ALGUIEN EMPEZO A DIBUJAR Y SE CANSO
        pygame.draw.arc(lienzo, (170, 166, 180), marco.inflate(-14, -18), 0.4, 2.4)


def dibujar_escalera(lienzo: pygame.Surface) -> None:

    """EL DESCANSO A LA DERECHA Y LOS ESCALONES QUE BAJAN A LA IZQUIERDA, CON BARANDAL A LAPIZ."""

    dibujar_pared(lienzo)

    # LO QUE HAY DEBAJO DE LA ESCALERA (OSCURO)
    puntos = [(X_DESCANSO, Y_DESCANSO)]
    for i in range(ESCALONES + 1):
        x, y = punto_escalon(i)
        puntos.append((x + ANCHO_ESCALON // 2, y))
        puntos.append((x - ANCHO_ESCALON // 2, y))
    puntos = puntos + [(0, ALTO), (X_DESCANSO, ALTO)]
    pygame.draw.polygon(lienzo, (44, 36, 54), puntos)

    # EL DESCANSO: UNA FRANJA DE PISO DE TABLAS Y, DEBAJO, LA PARED DEL CUBO DE LA ESCALERA
    debajo = pygame.Rect(X_DESCANSO, Y_DESCANSO + 12, ANCHO - X_DESCANSO, ALTO - Y_DESCANSO - 12)
    pygame.draw.rect(lienzo, COLOR_PARED_OSCURA, debajo)
    for x in range(X_DESCANSO + 10, ANCHO, 26):
        pygame.draw.rect(lienzo, mezclar(COLOR_PARED_OSCURA, (0, 0, 0), 0.2), (x, debajo.y + 14, 18, 50), 1)
    pygame.draw.rect(lienzo, COLOR_MADERA, (X_DESCANSO, Y_DESCANSO, ANCHO - X_DESCANSO, 12))
    for x in range(X_DESCANSO + 30, ANCHO, 44):
        pygame.draw.line(lienzo, COLOR_MADERA_OSCURA, (x, Y_DESCANSO + 1), (x, Y_DESCANSO + 8))
    pygame.draw.line(lienzo, mezclar(COLOR_MADERA, (255, 255, 255), 0.2), (X_DESCANSO, Y_DESCANSO), (ANCHO, Y_DESCANSO))
    pygame.draw.rect(lienzo, COLOR_MADERA_OSCURA, (X_DESCANSO, Y_DESCANSO + 8, ANCHO - X_DESCANSO, 4))

    # ESCALONES: HUELLA CLARA Y CONTRAHUELLA OSCURA
    for i in range(ESCALONES):
        x, y = punto_escalon(i)
        huella = pygame.Rect(x - ANCHO_ESCALON // 2, y, ANCHO_ESCALON, 3)
        contra = pygame.Rect(x - ANCHO_ESCALON // 2, y + 3, ANCHO_ESCALON, ALTO_ESCALON - 3)
        pygame.draw.rect(lienzo, mezclar(COLOR_MADERA, (255, 255, 255), 0.12), huella)
        pygame.draw.rect(lienzo, COLOR_MADERA_OSCURA, contra)
        pygame.draw.line(lienzo, COLOR_CONTORNO, huella.topleft, huella.topright)

    # ZOCLO DIAGONAL EN LA PARED
    arriba = punto_escalon(ESCALONES)
    pygame.draw.line(lienzo, COLOR_MADERA_OSCURA, (X_DESCANSO, Y_DESCANSO - 6), (arriba[0], arriba[1] - 6), 4)
    pygame.draw.line(lienzo, COLOR_MADERA_OSCURA, (X_DESCANSO, Y_DESCANSO - 6), (ANCHO, Y_DESCANSO - 6), 4)

    # BARANDAL: PASAMANOS Y BARROTES, CON DOBLE TRAZO COMO DIBUJO A LAPIZ
    for i in range(0, ESCALONES, 1):
        x, y = punto_escalon(i)
        pygame.draw.line(lienzo, COLOR_LAPIZ, (x, y), (x, y - 40), 1)
        pygame.draw.line(lienzo, mezclar(COLOR_LAPIZ, COLOR_PARED, 0.5), (x + 1, y), (x + 2, y - 40), 1)

    inicio = (X_DESCANSO + 4, Y_DESCANSO - 44)
    fin = (punto_escalon(ESCALONES)[0], punto_escalon(ESCALONES)[1] - 40)
    pygame.draw.line(lienzo, COLOR_MADERA_OSCURA, inicio, fin, 4)
    pygame.draw.line(lienzo, COLOR_LAPIZ, (inicio[0], inicio[1] - 3), (fin[0], fin[1] - 3), 1)
    pygame.draw.rect(lienzo, COLOR_MADERA_OSCURA, (X_DESCANSO, Y_DESCANSO - 52, 8, 52))
    pygame.draw.circle(lienzo, COLOR_MADERA_OSCURA, (X_DESCANSO + 4, Y_DESCANSO - 54), 5)

    # ABAJO TODO SE PIERDE EN LO OSCURO
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for i in range(30):
        pygame.draw.rect(sombra, (10, 6, 16, max(0, 200 - i * 7)), (i * 8, 0, 8, ALTO))
    lienzo.blit(sombra, (0, 0))

    # SOMBRA DEL RINCON DEL DESCANSO (AHI ESPERA EL GATO)
    brillo(lienzo, (626, 214), 70, (12, 6, 18), 200)


def dibujar_coraline_sentada(lienzo: pygame.Surface, x: int, y_asiento: int, ojos_cerrados: bool = True) -> None:

    """CORALINE SENTADA, ABRAZANDOSE LAS RODILLAS (CON LOS OJOS CERRADOS O ABIERTOS). MIRA A LA DERECHA."""

    if ojos_cerrados:
        sprite = personajes.sprite_coraline_ojos_cerrados(True)
    else:
        sprite = personajes.sprite_coraline_chica(True)
    arriba = sprite.subsurface(pygame.Rect(0, 0, sprite.get_width(), 60))

    capa = pygame.Surface((70, 80), pygame.SRCALPHA)
    cx = 26

    # PIERNAS DOBLADAS: MEDIAS A RAYAS ROSA Y AZUL, BOTAS AMARILLAS EN EL ESCALON DE ABAJO
    for k in range(10):
        color = (193, 113, 131) if k % 2 == 0 else (20, 40, 99)
        t = k / 9
        px = int(cx + 2 + t * 14)
        py = int(64 - t * 22)
        pygame.draw.rect(capa, color, (px, py, 4, 3))
    for k in range(13):
        color = (193, 113, 131) if k % 2 == 0 else (20, 40, 99)
        pygame.draw.rect(capa, color, (cx + 17, 42 + k * 2, 4, 2))
    pygame.draw.rect(capa, personajes.CORALINE_COLORES["B"], (cx + 16, 68, 10, 8))
    pygame.draw.rect(capa, personajes.CORALINE_COLORES["C"], (cx + 16, 74, 12, 3))

    # EL CUERPO (CABEZA E IMPERMEABLE), UN POCO AGACHADO
    capa.blit(arriba, (cx - 19, 6))

    # FALDA DEL IMPERMEABLE SOBRE EL ESCALON Y EL BRAZO QUE ABRAZA LAS RODILLAS
    pygame.draw.rect(capa, personajes.CORALINE_COLORES["B"], (cx - 14, 60, 22, 8))
    pygame.draw.line(capa, personajes.CORALINE_COLORES["C"], (cx - 2, 46), (cx + 18, 52), 4)
    pygame.draw.rect(capa, personajes.CORALINE_COLORES["E"], (cx + 16, 50, 4, 4))

    capa = personajes.con_contorno(capa)
    lienzo.blit(capa, (x - cx - 1, y_asiento - 69))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    dibujar_escalera(lienzo)
    dibujar_coraline_sentada(lienzo, X_CORALINE, Y_DESCANSO)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

CICLO = 8.0


def dibujar_rata(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA RATA BAJA LOS ESCALONES A SALTITOS CON LA CANICA BRILLANDO Y SE PIERDE EN LO OSCURO."""

    fase = tiempo % CICLO
    if fase > 3.2:
        return

    avance = fase / 3.2 * (ESCALONES + 2)
    i = int(avance)
    x, y = punto_escalon(min(i, ESCALONES))
    x = x + int((avance - i) * -ANCHO_ESCALON)
    salto = int(math.sin((avance - i) * math.pi) * 4)

    personajes.dibujar_rata_negra(lienzo, x, y - salto, False, tiempo)

    # LA CANICA EN LA BOCA: SE APAGA AL IRSE A LO OSCURO
    luz = max(0.0, 1 - avance / (ESCALONES + 2))
    boca = (x - 11, y - salto - 4)
    brillo(lienzo, boca, 8, (255, 230, 150), int(150 * luz))
    lienzo.set_at(boca, mezclar((90, 80, 70), (255, 250, 220), luz))


def dibujar_tristeza(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA NUBECITA GRIS DE GARABATO QUE DA VUELTAS SOBRE LA CABEZA DE CORALINE."""

    cx = X_CORALINE + 2
    cy = Y_DESCANSO - 86 + int(math.sin(tiempo * 1.2) * 2)

    puntos = []
    for k in range(26):
        angulo = k * 0.75 + tiempo * 1.5
        radio = 10 + (k % 3) * 2
        puntos.append((cx + int(math.cos(angulo) * radio), cy + int(math.sin(angulo) * radio * 0.45)))
    pygame.draw.lines(lienzo, (70, 66, 86), False, puntos, 2)

    # GOTITAS QUE CAEN DE LA NUBE
    for k in range(3):
        caida = (tiempo * 0.9 + k / 3) % 1
        lienzo.set_at((cx - 6 + k * 6, cy + 6 + int(caida * 12)), (150, 170, 210))


def dibujar_tos(lienzo: pygame.Surface, tiempo: float) -> None:

    """AL FINAL DEL CICLO SE PRENDEN DOS OJOS AZULES EN EL RINCON Y SALE UN "COF" (EL GATO TOSE)."""

    fase = tiempo % CICLO
    if fase < 5.2:
        return

    x, y = OJOS_GATO
    for lado in [-4, 4]:
        pygame.draw.rect(lienzo, personajes.COLORES_OJO_GATO["B"], (x + lado - 1, y, 3, 2))
        lienzo.set_at((x + lado, y), personajes.COLORES_OJO_GATO["P"])

    # "COF" EN UNA NUBECITA QUE SUBE
    sube = int(min(fase - 5.2, 1.2) * 8)
    nube = pygame.Rect(x - 30, y - 22 - sube, 22, 11)
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, nube.inflate(2, 2))
    pygame.draw.ellipse(lienzo, (232, 228, 238), nube)
    letras = {"c": [(0, 0), (1, 0), (0, 1), (0, 2), (1, 2)],
              "o": [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)],
              "f": [(0, 0), (1, 0), (0, 1), (0, 2)]}
    for k, letra in enumerate("cof"):
        for dx, dy in letras[letra]:
            lienzo.set_at((nube.x + 5 + k * 4 + dx, nube.y + 4 + dy), COLOR_LAPIZ)


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    """MOTITAS DE POLVO QUE BAJAN DESPACIO POR EL HUECO DE LA ESCALERA."""

    for k in range(14):
        x = 280 + (k * 47) % 340 + int(math.sin(tiempo * 0.7 + k) * 5)
        y = int((tiempo * 6 + k * 31) % 260)
        lienzo.set_at((x, y), (210, 200, 220))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_polvo(lienzo, tiempo)
    dibujar_rata(lienzo, tiempo)
    dibujar_tristeza(lienzo, tiempo)
    dibujar_tos(lienzo, tiempo)

    mostrar(ventana, lienzo)
