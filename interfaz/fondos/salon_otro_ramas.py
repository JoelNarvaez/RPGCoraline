"""PARTES COMPARTIDAS POR LOS FONDOS DE LAS RAMAS DEL CAPITULO 11.

Todo se arma con lo que ya existe (salon_otro.py, aranazo_huida.py,
manos_fantasma.py, personajes.py, detalles_ramas.py y partes_ramas.py); aqui
solo estan las piezas que se repiten en varias ramas del ultimo truco:

- salon(): el salon de la otra madre ya pintado (cerrada, ladrillos o
  pasillo), guardado para no volver a pintarlo.
- mano_larga(): el brazo y la mano de la otra madre con los dedos largos y
  las unas rojas (tamborilea, agarra o se abre).
- gato_volando(): el gato negro en pleno salto, con las patas y las unas
  por delante.
- otra_madre_insecto(): la otra madre como es de verdad al final:
  altisima, flaca como insecto y con el pelo que se mueve solo.
- canica(): una de las tres almas (la canica de bolsillos_vacios.py).
- cara_de_cerca(): un personaje que ya existe, agrandado para un recuadro.
- recuadro(): el marco de un recuadro de acercamiento (como en las
  historietas).

Lo que ya existia no cambio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, capa_vacia, pegar_con_contorno
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import bolsillos_vacios
from interfaz.fondos import detalles_ramas

PIEL = personajes.OTRA_PIEL
PIEL_SOMBRA = personajes.OTRA_PIEL_SOMBRA
UNAS = personajes.OTRA_ROJO

ALMAS = [(120, 170, 220), (220, 120, 110), (130, 200, 150)]   # los colores de las tres canicas

CAPAS = {}


# --------------------------------------------------
# EL SALON YA PINTADO
# --------------------------------------------------

def salon(puerta: str) -> pygame.Surface:

    """UNA COPIA DEL SALON DE LA OTRA MADRE SIN PERSONAJES (SE PINTA UNA SOLA VEZ POR PUERTA)."""

    if puerta not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        salon_otro.dibujar_salon(lienzo, puerta)
        CAPAS[puerta] = lienzo

    return CAPAS[puerta].copy()


# --------------------------------------------------
# LA MANO DE DEDOS LARGOS
# --------------------------------------------------

def mano_larga(lienzo: pygame.Surface, hombro: tuple, mano: tuple, tiempo: float,
               abierta: float = 0.0, tamborilea: bool = False,
               grueso: int = 3) -> None:

    """EL BRAZO Y LA MANO DE LA OTRA MADRE CON CINCO DEDOS LARGOS."""

    capa = capa_vacia()

    # COLORES DE LA MANO
    piel = PIEL
    sombra = PIEL_SOMBRA
    tinta = COLOR_CONTORNO

    # DIRECCION DEL BRAZO
    dx = mano[0] - hombro[0]
    dy = mano[1] - hombro[1]

    distancia = math.sqrt(dx * dx + dy * dy)

    direccion_x = dx / distancia
    direccion_y = dy / distancia

    # DIRECCION PARA SEPARAR LOS DEDOS
    lado_x = -direccion_y
    lado_y = direccion_x

    # ANCHO DEL BRAZO
    ancho_brazo = max(7, grueso + 5)

    # BRAZO CON CONTORNO
    pygame.draw.line(
        capa,
        tinta,
        hombro,
        mano,
        ancho_brazo + 3
    )

    pygame.draw.line(
        capa,
        sombra,
        hombro,
        mano,
        ancho_brazo
    )

    pygame.draw.line(
        capa,
        piel,
        (hombro[0] - 1, hombro[1] - 1),
        (mano[0] - 1, mano[1] - 1),
        max(3, ancho_brazo - 3)
    )

    # POSICION DE LA PALMA
    centro_x = mano[0] + int(direccion_x * 13)
    centro_y = mano[1] + int(direccion_y * 13)

    # TAMANO DE LA PALMA
    ancho_palma = max(19, grueso * 2 + 9)
    largo_palma = max(29, grueso * 3 + 12)

    # ESQUINAS DE LA PALMA
    palma = [
        (
            centro_x - int(direccion_x * largo_palma / 2)
            - int(lado_x * ancho_palma / 2),
            centro_y - int(direccion_y * largo_palma / 2)
            - int(lado_y * ancho_palma / 2)
        ),
        (
            centro_x - int(direccion_x * largo_palma / 2)
            + int(lado_x * ancho_palma / 2),
            centro_y - int(direccion_y * largo_palma / 2)
            + int(lado_y * ancho_palma / 2)
        ),
        (
            centro_x + int(direccion_x * largo_palma / 2)
            + int(lado_x * ancho_palma / 2),
            centro_y + int(direccion_y * largo_palma / 2)
            + int(lado_y * ancho_palma / 2)
        ),
        (
            centro_x + int(direccion_x * largo_palma / 2)
            - int(lado_x * ancho_palma / 2),
            centro_y + int(direccion_y * largo_palma / 2)
            - int(lado_y * ancho_palma / 2)
        )
    ]

    # DIBUJAR LA PALMA
    pygame.draw.polygon(capa, tinta, palma)
    pygame.draw.polygon(capa, piel, palma, 0)

    # CENTRO DE LOS DEDOS
    base_x = centro_x + int(direccion_x * largo_palma * 0.35)
    base_y = centro_y + int(direccion_y * largo_palma * 0.35)

    # CUATRO DEDOS PRINCIPALES
    largos = [37, 48, 52, 43]

    for i in range(4):

        separacion = (i - 1.5) * (0.38 + abierta * 0.35)

        # POSICION DE CADA DEDO
        inicio_x = base_x + int(lado_x * separacion * 10)
        inicio_y = base_y + int(lado_y * separacion * 10)

        largo = largos[i]

        # MOVIMIENTO INDIVIDUAL DE CADA DEDO
        movimiento = 0

        if tamborilea:
            if math.sin(tiempo * 14 - i * 1.2) < -0.3:
                movimiento = 7

        # PUNTA DEL DEDO
        punta_x = (
            inicio_x
            + int(direccion_x * largo)
            + int(dy / distancia * movimiento)
        )

        punta_y = (
            inicio_y
            + int(direccion_y * largo)
            - int(dx / distancia * movimiento)
        )

        # ARTICULACION DEL DEDO
        medio_x = inicio_x + int(direccion_x * largo * 0.55)
        medio_y = inicio_y + int(direccion_y * largo * 0.55)

        # PEQUEÑA CURVATURA
        nudillo_x = medio_x + int(lado_x * separacion * 2)
        nudillo_y = medio_y + int(lado_y * separacion * 2)

        puntos = [
            (inicio_x, inicio_y),
            (nudillo_x, nudillo_y),
            (punta_x, punta_y)
        ]

        # CONTORNO DEL DEDO
        pygame.draw.lines(
            capa,
            tinta,
            False,
            puntos,
            10
        )

        # DEDO
        pygame.draw.lines(
            capa,
            piel,
            False,
            puntos,
            7
        )

        # ARTICULACION
        pygame.draw.circle(
            capa,
            sombra,
            (nudillo_x, nudillo_y),
            3
        )

        # UÑA ROJA Y PUNTIAGUDA
        punta_uña = (
            punta_x + int(direccion_x * 7),
            punta_y + int(direccion_y * 7)
        )

        uña = [
            (punta_x - int(lado_x * 4), punta_y - int(lado_y * 4)),
            (punta_x + int(lado_x * 4), punta_y + int(lado_y * 4)),
            punta_uña
        ]

        pygame.draw.polygon(capa, tinta, uña)
        pygame.draw.polygon(capa, UNAS, uña)

    # PULGAR: SALE DE UN COSTADO DE LA PALMA
    pulgar_inicio = (
        centro_x - int(direccion_x * 3) + int(lado_x * ancho_palma * 0.4),
        centro_y - int(direccion_y * 3) + int(lado_y * ancho_palma * 0.4)
    )

    pulgar_medio = (
        pulgar_inicio[0] + int(direccion_x * 12) + int(lado_x * 13),
        pulgar_inicio[1] + int(direccion_y * 12) + int(lado_y * 13)
    )

    pulgar_punta = (
        pulgar_medio[0] + int(direccion_x * 17),
        pulgar_medio[1] + int(direccion_y * 17)
    )

    pygame.draw.lines(
        capa,
        tinta,
        False,
        [pulgar_inicio, pulgar_medio, pulgar_punta],
        10
    )

    pygame.draw.lines(
        capa,
        piel,
        False,
        [pulgar_inicio, pulgar_medio, pulgar_punta],
        7
    )

    # UÑA DEL PULGAR
    pygame.draw.circle(
        capa,
        UNAS,
        pulgar_punta,
        4
    )

    # UNIR LA MANO CON EL RESTO DEL DIBUJO
    pegar_con_contorno(lienzo, capa)

# --------------------------------------------------
# EL GATO EN PLENO SALTO
# --------------------------------------------------

def gato_volando(lienzo: pygame.Surface, centro: tuple, hacia_derecha: bool, tiempo: float, tamano: int = 1) -> None:

    """EL GATO ESTIRADO EN EL AIRE: PATAS DE ADELANTE CON LAS UNAS FUERA Y LA COLA HACIA ATRAS."""

    negro = personajes.GATO_COLORES["N"]
    luz = personajes.GATO_COLORES["L"]
    capa = pygame.Surface((64, 34), pygame.SRCALPHA)

    # CUERPO LARGO Y ARQUEADO
    pygame.draw.ellipse(capa, negro, (14, 12, 32, 13))
    pygame.draw.line(capa, luz, (20, 13), (40, 13))

    # CABEZA CON OREJAS PARADAS Y LOS OJOS AZULES MUY ABIERTOS
    pygame.draw.circle(capa, negro, (49, 15), 7)
    pygame.draw.polygon(capa, negro, [(44, 11), (45, 3), (49, 9)])
    pygame.draw.polygon(capa, negro, [(50, 9), (55, 3), (55, 11)])
    pygame.draw.rect(capa, personajes.COLORES_OJO_GATO["B"], (50, 13, 3, 2))
    capa.set_at((51, 13), (250, 250, 255))
    pygame.draw.line(capa, (230, 220, 230), (55, 17), (61, 15))
    pygame.draw.line(capa, (230, 220, 230), (55, 18), (61, 19))

    # PATAS DE ADELANTE ESTIRADAS, CON LAS UNAS BLANCAS
    for dy in (0, 4):
        pygame.draw.line(capa, negro, (44, 20 + dy), (58, 24 + dy), 3)
        for k in range(3):
            capa.set_at((60, 22 + dy + k), (250, 250, 250))

    # PATAS DE ATRAS Y LA COLA QUE SE MUEVE
    pygame.draw.line(capa, negro, (17, 21), (6, 28), 3)
    pygame.draw.line(capa, negro, (21, 22), (11, 31), 3)
    cola = int(math.sin(tiempo * 10) * 4)
    pygame.draw.lines(capa, negro, False, [(15, 15), (7, 11 + cola), (1, 6 + cola)], 3)

    capa = personajes.con_contorno(capa)

    if not hacia_derecha:
        capa = pygame.transform.flip(capa, True, False)

    if tamano != 1:
        capa = pygame.transform.scale(capa, (capa.get_width() * tamano, capa.get_height() * tamano))

    lienzo.blit(capa, (centro[0] - capa.get_width() // 2, centro[1] - capa.get_height() // 2))


# --------------------------------------------------
# LA OTRA MADRE COMO ES DE VERDAD
# --------------------------------------------------

def otra_madre_insecto(lienzo: pygame.Surface, x: int, y_piso: int, alto: int, tiempo: float,
                       con_botones: bool = True, brazos: float = 0.0) -> None:

    """ALTISIMA Y FLACA COMO UN INSECTO: CUERPO COMO CAPARAZON, PIERNAS Y BRAZOS COMO PATAS,
    LA CARA LARGA Y PALIDA Y EL PELO NEGRO QUE SE MUEVE SOLO. x ES EL CENTRO DE SUS PIES.

    brazos: 0 = colgando, 1 = estirados hacia la izquierda (se lanza).
    """

    capa = capa_vacia()
    piel = mezclar(PIEL, (214, 218, 224), 0.55)          # ya casi sin color
    sombra = mezclar(piel, (60, 50, 70), 0.3)
    vestido = personajes.OTRA_VESTIDO

    arriba = y_piso - alto
    cabeza = pygame.Rect(x - 11, arriba + 6, 22, 30)
    hombros = arriba + 46
    cintura = y_piso - int(alto * 0.48)
    cadera = cintura + 18

    # PIERNAS COMO PATAS: RODILLA HACIA AFUERA Y TACON ROJO DE PUNTA
    for lado in (-1, 1):
        rodilla = (x + lado * 16, y_piso - int(alto * 0.24))
        pie = (x + lado * 7, y_piso - 2)
        pygame.draw.lines(capa, piel, False, [(x + lado * 4, cadera - 4), rodilla, pie], 3)
        pygame.draw.circle(capa, sombra, rodilla, 2)
        pygame.draw.polygon(capa, UNAS, [(pie[0] - 3, pie[1] - 2), (pie[0] + 3 * lado + 6 * lado, pie[1] + 2), (pie[0] - 3, pie[1] + 2)])

    # EL CUERPO: UN VESTIDO ANGOSTO Y DURO COMO CAPARAZON DE ESCARABAJO
    cuerpo = [(x - 15, hombros), (x + 15, hombros), (x + 7, cintura), (x + 13, cadera), (x - 13, cadera), (x - 7, cintura)]
    pygame.draw.polygon(capa, vestido, cuerpo)
    pygame.draw.line(capa, mezclar(vestido, (255, 255, 255), 0.18), (x, hombros + 4), (x, cadera - 2))
    pygame.draw.polygon(capa, personajes.OTRA_CUELLO_FORRO, [(x - 15, hombros), (x - 4, hombros), (x - 18, hombros - 10)])
    pygame.draw.polygon(capa, personajes.OTRA_CUELLO_FORRO, [(x + 15, hombros), (x + 4, hombros), (x + 18, hombros - 10)])
    for yy in range(hombros + 6, cadera - 2, 6):
        capa.set_at((x - 5, yy), personajes.OTRA_PUNTITOS)
        capa.set_at((x + 5, yy + 3), personajes.OTRA_PUNTITOS)

    # BRAZOS LARGUISIMOS, CON CODO Y NUDILLOS MARCADOS
    for lado in (-1, 1):
        hombro = (x + lado * 13, hombros + 3)
        if brazos > 0:
            codo = (hombro[0] - int(34 * brazos) + lado * 4, hombro[1] + 26 - int(12 * brazos))
            mano = (hombro[0] - int(86 * brazos) + lado * 4, hombro[1] + 34 + lado * 12)
        else:
            codo = (hombro[0] + lado * 18, hombro[1] + 44)
            mano = (hombro[0] + lado * 12, hombro[1] + 92)
        pygame.draw.lines(capa, piel, False, [hombro, codo, mano], 3)
        pygame.draw.circle(capa, sombra, codo, 2)
        angulo = math.atan2(mano[1] - codo[1], mano[0] - codo[0])
        for i in range(4):
            abre = (i - 1.5) * 0.28
            punta = (mano[0] + int(math.cos(angulo + abre) * 16), mano[1] + int(math.sin(angulo + abre) * 16))
            pygame.draw.line(capa, piel, mano, punta, 2)
            pygame.draw.circle(capa, UNAS, punta, 1)

    # CUELLO Y CARA LARGA, CON LAS MEJILLAS HUNDIDAS Y UNA SONRISA FINA Y LARGUISIMA
    pygame.draw.rect(capa, sombra, (x - 3, cabeza.bottom - 4, 6, hombros - cabeza.bottom + 6))
    pygame.draw.ellipse(capa, piel, cabeza)
    pygame.draw.line(capa, sombra, (cabeza.x + 3, cabeza.y + 16), (cabeza.x + 5, cabeza.bottom - 7), 2)
    pygame.draw.line(capa, sombra, (cabeza.right - 4, cabeza.y + 16), (cabeza.right - 6, cabeza.bottom - 7), 2)
    pygame.draw.arc(capa, UNAS, (cabeza.x + 3, cabeza.y + 14, cabeza.width - 6, 10), math.pi + 0.2, 2 * math.pi - 0.2, 1)

    pegar_con_contorno(lienzo, capa)

    # EL PELO: UNA MATA NEGRA DE LA QUE SALEN MECHONES QUE SE MUEVEN SOLOS, COMO TENTACULOS
    pelo = personajes.OTRA_PELO
    pygame.draw.ellipse(lienzo, pelo, (cabeza.x - 4, cabeza.y - 6, cabeza.width + 8, 16))
    pygame.draw.rect(lienzo, pelo, (cabeza.x - 3, cabeza.y + 2, 5, 18))
    pygame.draw.rect(lienzo, pelo, (cabeza.right - 2, cabeza.y + 2, 5, 18))
    for i in range(11):
        base = (cabeza.x - 2 + i * 2 + (i % 2), cabeza.y - 2)
        puntos = [base]
        largo = 22 + (i * 7) % 16
        for k in range(1, 6):
            onda = math.sin(tiempo * 3 + i * 0.9 + k * 0.8) * (2 + k * 2)
            puntos.append((base[0] + int(onda) + (i - 5) * k * 2, base[1] - int(largo * k / 5)))
        pygame.draw.lines(lienzo, pelo, False, puntos, 3 if k < 4 else 2)
        lienzo.set_at(puntos[-1], personajes.OTRA_PELO_BRILLO)

    if con_botones:
        personajes.dibujar_botones(lienzo, [(x - 5, cabeza.y + 12), (x + 5, cabeza.y + 12)], tiempo, False, True)


# --------------------------------------------------
# COSITAS
# --------------------------------------------------

def canica(lienzo: pygame.Surface, centro: tuple, cual: int, tiempo: float) -> None:

    """UNA DE LAS TRES ALMAS (cual: 0, 1 O 2), CON SU BRILLITO."""

    detalles_ramas.luz(lienzo, centro, 18, ALMAS[cual], 70 + int(math.sin(tiempo * 3 + cual) * 30))
    bolsillos_vacios.dibujar_canica(lienzo, centro, ALMAS[cual], tiempo)


def cara_de_cerca(dibujo, recorte: pygame.Rect, factor: int) -> pygame.Surface:

    """UN PEDAZO DE PERSONAJES QUE YA EXISTEN (dibujo(capa)), CON CONTORNO, AGRANDADO factor VECES."""

    return detalles_ramas.acercar(dibujo, recorte, factor)


def recuadro(lienzo: pygame.Surface, imagen: pygame.Surface, x: int, y: int, fondo: tuple = (30, 20, 26)) -> pygame.Rect:

    """PEGA imagen DENTRO DE UN RECUADRO CON MARCO CLARO Y CONTORNO, COMO VINETA DE HISTORIETA."""

    rect = pygame.Rect(x, y, imagen.get_width(), imagen.get_height())
    pygame.draw.rect(lienzo, COLOR_CONTORNO, rect.inflate(6, 6))
    pygame.draw.rect(lienzo, (236, 226, 214), rect.inflate(4, 4))
    pygame.draw.rect(lienzo, fondo, rect)
    lienzo.blit(imagen, rect.topleft)

    return rect
