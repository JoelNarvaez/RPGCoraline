"""PARTES COMPARTIDAS POR LOS FONDOS DE LAS RAMAS DE LOS CAPITULOS 4, 5 Y 6.

Aqui solo hay cosas chiquitas que se repiten en muchas escenas de las ramas,
para no copiarlas en cada archivo:

- burbuja() y nube(): globos de dialogo y de pensamiento con contorno.
- letras(): letras de pixel de 3 x 5 (para listas, pantallas y letreros).
- luz(): la luz redonda de pintura.py, guardada para lo que se mueve.
- marcas de manga: enojo, sorpresa, gotita de nervios, lineas de movimiento,
  ondas de sonido, corazoncito y aplausos.
- acercar(): dibuja a un personaje que ya existe en personajes.py y lo agranda
  para las escenas de cerca, sin dibujarlo de nuevo.
- sprite_bata(): Coraline con su bata vieja (la pijama de pasillo_noche.py
  con otros colores).
- dibujar_sprite() y coraline_corre(): para poner sprites con su sombra.
- silueta_punteada(): la orilla punteada de alguien que no esta (el gato).
- camara(), borroso() y desplazado(): acercamientos, desenfoque y mover
  algo que se dibuja en un lugar fijo.

Lo que ya existia no cambio: todo se arma con personajes.py, pintura.py y
pasillo_noche.py.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, brillo
from interfaz.fondos import personajes
from interfaz.fondos import pasillo_noche

COLOR_BURBUJA = (246, 242, 236)
COLOR_TINTA = (60, 50, 70)
COLOR_ENOJO = (200, 50, 60)

SPRITES = {}


# --------------------------------------------------
# GLOBOS
# --------------------------------------------------

def burbuja(lienzo: pygame.Surface, rect: pygame.Rect, punta: tuple, color: tuple = COLOR_BURBUJA) -> None:

    """GLOBO DE DIALOGO REDONDEADO CON SU PIQUITO HACIA punta (LA BOCA DE QUIEN HABLA)."""

    rect = pygame.Rect(rect)
    capa = capa_vacia()

    pygame.draw.rect(capa, color, rect, border_radius=min(rect.height // 2, 8))

    # EL PIQUITO SALE DE LA ORILLA DE ABAJO (O DE ARRIBA) MAS CERCANA A LA PUNTA
    base_y = rect.bottom - 2 if punta[1] > rect.centery else rect.y + 2
    base_x = max(rect.x + 6, min(rect.right - 6, punta[0]))
    pygame.draw.polygon(capa, color, [(base_x - 4, base_y), (base_x + 3, base_y), punta])

    pegar_con_contorno(lienzo, capa)


def nube(lienzo: pygame.Surface, rect: pygame.Rect, hacia: tuple, color: tuple = COLOR_BURBUJA) -> None:

    """NUBE DE PENSAMIENTO HECHA DE CIRCULOS, CON BOLITAS QUE BAJAN HACIA hacia (LA CABEZA)."""

    rect = pygame.Rect(rect)
    capa = capa_vacia()

    radio = rect.height // 3

    # CIRCULOS ALREDEDOR DE LA ORILLA Y UNO GRANDE EN MEDIO
    for i in range(8):
        angulo = i / 8 * math.pi * 2
        cx = rect.centerx + int(math.cos(angulo) * (rect.width / 2 - radio * 0.8))
        cy = rect.centery + int(math.sin(angulo) * (rect.height / 2 - radio * 0.8))
        pygame.draw.circle(capa, color, (cx, cy), radio)

    pygame.draw.ellipse(capa, color, rect.inflate(-radio, -radio // 2))

    # BOLITAS DE LA NUBE HACIA LA CABEZA
    inicio = (rect.centerx + (hacia[0] - rect.centerx) * 0.35, rect.bottom - 2)

    for i, r in enumerate([5, 4, 3]):
        k = (i + 1) / 4
        cx = int(inicio[0] + (hacia[0] - inicio[0]) * k)
        cy = int(inicio[1] + (hacia[1] - inicio[1]) * k)
        pygame.draw.circle(capa, color, (cx, cy), r)

    pegar_con_contorno(lienzo, capa)


# --------------------------------------------------
# LETRAS DE PIXEL (3 x 5)
# --------------------------------------------------

LETRAS = {
    "A": ["###", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": ["###", "#..", "#..", "#..", "###"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "G": ["###", "#..", "#.#", "#.#", "###"], "H": ["#.#", "#.#", "###", "#.#", "#.#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"], "J": ["..#", "..#", "..#", "#.#", "###"],
    "K": ["#.#", "#.#", "##.", "#.#", "#.#"], "L": ["#..", "#..", "#..", "#..", "###"],
    "M": ["#.#", "###", "###", "#.#", "#.#"], "N": ["##.", "#.#", "#.#", "#.#", "#.#"],
    "Ñ": ["###", "...", "##.", "#.#", "#.#"], "O": ["###", "#.#", "#.#", "#.#", "###"],
    "P": ["###", "#.#", "###", "#..", "#.."], "Q": ["###", "#.#", "#.#", "###", "..#"],
    "R": ["##.", "#.#", "##.", "#.#", "#.#"], "S": ["###", "#..", "###", "..#", "###"],
    "T": ["###", ".#.", ".#.", ".#.", ".#."], "U": ["#.#", "#.#", "#.#", "#.#", "###"],
    "V": ["#.#", "#.#", "#.#", "#.#", ".#."], "W": ["#.#", "#.#", "###", "###", "#.#"],
    "X": ["#.#", "#.#", ".#.", "#.#", "#.#"], "Y": ["#.#", "#.#", ".#.", ".#.", ".#."],
    "Z": ["###", "..#", ".#.", "#..", "###"],
    "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["###", "..#", "###", "#..", "###"], "3": ["###", "..#", ".##", "..#", "###"],
    "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "###", "..#", "###"],
    "6": ["###", "#..", "###", "#.#", "###"], "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "###"],
    ".": ["...", "...", "...", "...", ".#."], ",": ["...", "...", "...", ".#.", "#.."],
    "!": [".#.", ".#.", ".#.", "...", ".#."], "¡": [".#.", "...", ".#.", ".#.", ".#."],
    "?": ["###", "..#", ".##", "...", ".#."], "¿": [".#.", "...", "##.", "#..", "###"],
    "-": ["...", "...", "###", "...", "..."], ":": ["...", ".#.", "...", ".#.", "..."],
    "«": ["...", "..#", "#..", "..#", "..."], "»": ["...", "#..", "..#", "#..", "..."],
    "'": [".#.", ".#.", "...", "...", "..."], " ": ["...", "...", "...", "...", "..."],
}

ACENTOS = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ü": "U"}


def ancho_letras(texto: str, escala: int = 1) -> int:

    """CUANTO MIDE DE ANCHO UN TEXTO ESCRITO CON letras()."""

    return max(len(texto) * 4 - 1, 0) * escala


def letras(lienzo: pygame.Surface, texto: str, x: int, y: int, color: tuple, escala: int = 1) -> int:

    """ESCRIBE texto CON LETRAS DE PIXEL DE 3 x 5 (CADA PIXEL MIDE escala). REGRESA DONDE TERMINO.

    Las vocales con acento llevan una rayita arriba. Lo que no se conoce se deja en blanco.
    """

    for letra in texto.upper():

        acento = letra in ACENTOS
        forma = LETRAS.get(ACENTOS.get(letra, letra), LETRAS[" "])

        for fila in range(5):
            for columna in range(3):
                if forma[fila][columna] == "#":
                    pygame.draw.rect(lienzo, color, (x + columna * escala, y + fila * escala, escala, escala))

        if acento:
            pygame.draw.rect(lienzo, color, (x + escala, y - 2 * escala, escala * 2, escala))

        x = x + 4 * escala

    return x


# --------------------------------------------------
# MARCAS DE MOVIMIENTO Y DE EMOCION
# --------------------------------------------------

def marca_enojo(lienzo: pygame.Surface, x: int, y: int, color: tuple = COLOR_ENOJO) -> None:

    """LA CRUZ DE VENITAS DE ENOJO (COMO EN LAS CARICATURAS). (x, y) ES EL CENTRO."""

    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        rect = pygame.Rect(x + dx * 3 - 3, y + dy * 3 - 3, 6, 6)
        inicio = {(-1, -1): 4.7, (1, -1): 3.1, (-1, 1): 0.0, (1, 1): 1.6}[(dx, dy)]
        pygame.draw.arc(lienzo, color, rect, inicio, inicio + 1.6, 2)


def marca_sorpresa(lienzo: pygame.Surface, x: int, y: int, color: tuple = (250, 240, 210)) -> None:

    """TRES RAYITAS QUE SALEN DE LA CABEZA (SORPRESA O SUSTO). (x, y) ES EL CENTRO DE ABAJO."""

    pygame.draw.line(lienzo, color, (x - 8, y - 2), (x - 13, y - 7), 2)
    pygame.draw.line(lienzo, color, (x, y - 4), (x, y - 11), 2)
    pygame.draw.line(lienzo, color, (x + 8, y - 2), (x + 13, y - 7), 2)


def gotita(lienzo: pygame.Surface, x: int, y: int) -> None:

    """GOTITA AZUL DE NERVIOS EN LA SIEN."""

    pygame.draw.polygon(lienzo, (150, 200, 240), [(x, y), (x - 3, y + 6), (x + 3, y + 6)])
    pygame.draw.circle(lienzo, (150, 200, 240), (x, y + 6), 3)
    pygame.draw.rect(lienzo, (240, 250, 255), (x - 1, y + 5, 1, 2))


def lineas_movimiento(lienzo: pygame.Surface, x: int, y: int, alto: int, hacia_izquierda: bool, color: tuple) -> None:

    """RAYAS HORIZONTALES DETRAS DE ALGO QUE VA RAPIDO. (x, y) ES DONDE EMPIEZAN, ARRIBA."""

    sentido = 1 if hacia_izquierda else -1

    for i in range(4):
        yy = y + i * alto // 4 + (i % 2) * 3
        largo = 10 + (i * 7) % 12
        pygame.draw.line(lienzo, color, (x, yy), (x + sentido * largo, yy))


def ondas(lienzo: pygame.Surface, centro: tuple, tiempo: float, color: tuple, hacia_derecha: bool,
          cuantas: int = 3, abiertas: float = 0.9) -> None:

    """ONDAS DE SONIDO QUE SALEN DE centro Y SE ALEJAN (GRITOS, SUSURROS, TOQUIDOS)."""

    for i in range(cuantas):

        fase = (tiempo * 0.8 + i / cuantas) % 1
        radio = 4 + int(fase * 22)
        alfa = int(255 * (1 - fase))

        capa = pygame.Surface((radio * 2 + 2, radio * 2 + 2), pygame.SRCALPHA)

        if hacia_derecha:
            pygame.draw.arc(capa, (*color, alfa), capa.get_rect(), -abiertas, abiertas, 1)
        else:
            pygame.draw.arc(capa, (*color, alfa), capa.get_rect(), math.pi - abiertas, math.pi + abiertas, 1)

        lienzo.blit(capa, (centro[0] - radio - 1, centro[1] - radio - 1))


def corazon(lienzo: pygame.Surface, x: int, y: int, color: tuple, tamano: int = 1) -> None:

    """CORAZONCITO DE PIXEL DE 7 x 6. (x, y) ES LA ESQUINA DE ARRIBA A LA IZQUIERDA."""

    forma = [".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."]

    for fila in range(len(forma)):
        for columna in range(7):
            if forma[fila][columna] == "#":
                pygame.draw.rect(lienzo, color, (x + columna * tamano, y + fila * tamano, tamano, tamano))


def aplauso(lienzo: pygame.Surface, x: int, y: int, tiempo: float, desfase: float, color: tuple) -> None:

    """DOS ARQUITOS QUE APARECEN Y DESAPARECEN SOBRE UNAS MANOS QUE APLAUDEN."""

    if abs(math.sin(tiempo * 7 + desfase)) > 0.45:
        pygame.draw.arc(lienzo, color, (x - 7, y - 9, 12, 12), 0.3, 2.4, 2)
        pygame.draw.arc(lienzo, color, (x + 2, y - 9, 12, 12), 0.7, 2.8, 2)


LUCES = {}


def luz(lienzo: pygame.Surface, centro: tuple, radio: int, color: tuple, fuerza: int) -> None:

    """LO MISMO QUE brillo() DE pintura.py, PERO LA LUZ SE CALCULA UNA SOLA VEZ Y SE GUARDA.

    brillo() pinta pixel por pixel; para lo que se mueve en cada cuadro es mejor
    usar esta. La fuerza se redondea de 4 en 4 para no guardar demasiadas.
    """

    if radio <= 0 or fuerza <= 0:
        return

    fuerza = max(4, int(fuerza) // 4 * 4)
    clave = (radio, tuple(color), fuerza)

    if clave not in LUCES:
        capa = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)
        brillo(capa, (radio, radio), radio, color, fuerza)
        LUCES[clave] = capa

    lienzo.blit(LUCES[clave], (centro[0] - radio, centro[1] - radio))


def oscurecer(lienzo: pygame.Surface, color: tuple) -> None:

    """CUBRE TODO CON UN COLOR MEDIO TRANSPARENTE (color LLEVA SU ALFA)."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill(color)
    lienzo.blit(capa, (0, 0))


def reflector(lienzo: pygame.Surface, centro_abajo: tuple, ancho_abajo: int, color: tuple, fuerza: int) -> None:

    """CONO DE LUZ QUE BAJA DESDE ARRIBA DE LA PANTALLA Y SE ABRE HACIA centro_abajo."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    x, y = centro_abajo

    for paso in range(6):
        k = 1 - paso / 6
        mitad = int(ancho_abajo / 2 * k)
        pygame.draw.polygon(capa, (*color, fuerza // 6),
                            [(x - mitad // 4, 0), (x + mitad // 4, 0), (x + mitad, y), (x - mitad, y)])

    pygame.draw.ellipse(capa, (*color, fuerza // 2), (x - ancho_abajo // 2, y - 6, ancho_abajo, 12))
    lienzo.blit(capa, (0, 0))


# --------------------------------------------------
# PERSONAJES DE CERCA
# --------------------------------------------------

def acercar(dibujo, recorte: pygame.Rect, factor: int) -> pygame.Surface:

    """LLAMA A dibujo(capa) PARA PINTAR PERSONAJES QUE YA EXISTEN, LES PONE CONTORNO,
    RECORTA EL PEDAZO recorte Y LO AGRANDA factor VECES (PIXELES GRANDES, SIN SUAVIZAR)."""

    capa = capa_vacia()
    dibujo(capa)

    con_orilla = capa_vacia()
    pegar_con_contorno(con_orilla, capa)

    recorte = pygame.Rect(recorte)
    pedazo = con_orilla.subsurface(recorte).copy()

    return pygame.transform.scale(pedazo, (recorte.width * factor, recorte.height * factor))


def camara(lienzo: pygame.Surface, x: int, y: int, ancho: int) -> pygame.Surface:

    """ACERCAMIENTO: RECORTA UN PEDAZO DE LA ESCENA (DE ancho PIXELES, CON LA MISMA FORMA
    QUE LA PANTALLA) Y LO AGRANDA AL TAMANO DEL LIENZO, CON PIXELES GRANDES."""

    alto = ancho * ALTO // ANCHO
    x = max(0, min(ANCHO - ancho, x))
    y = max(0, min(ALTO - alto, y))

    return pygame.transform.scale(lienzo.subsurface(pygame.Rect(x, y, ancho, alto)), (ANCHO, ALTO))


def borroso(lienzo: pygame.Surface, rect: pygame.Rect, cuanto: int) -> None:

    """DESENFOCA UN PEDAZO DE LA ESCENA (SE ACHICA Y SE VUELVE A AGRANDAR SUAVE)."""

    rect = pygame.Rect(rect)
    pedazo = lienzo.subsurface(rect).copy()
    chico = pygame.transform.smoothscale(pedazo, (max(rect.width // cuanto, 1), max(rect.height // cuanto, 1)))
    lienzo.blit(pygame.transform.smoothscale(chico, rect.size), rect.topleft)


def desplazado(lienzo: pygame.Surface, dibujo, dx: int, dy: int = 0) -> None:

    """USA UNA FUNCION QUE DIBUJA EN UN LUGAR FIJO (dibujo(capa)) Y LA PEGA MOVIDA dx, dy."""

    capa = capa_vacia()
    dibujo(capa)
    lienzo.blit(capa, (dx, dy))


def dibujar_sprite(lienzo: pygame.Surface, sprite: pygame.Surface, x: int, y_piso: int) -> None:

    """PEGA UN SPRITE PARADO EN EL PISO, CON SU SOMBRA. x ES EL CENTRO DE SUS PIES."""

    sombra = pygame.Surface((sprite.get_width() + 6, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 100), sombra.get_rect())
    lienzo.blit(sombra, (x - sombra.get_width() // 2, y_piso - 4))

    lienzo.blit(sprite, (x - sprite.get_width() // 2, y_piso - sprite.get_height()))


def coraline_corre(lienzo: pygame.Surface, x: int, y_piso: int, hacia_derecha: bool, tiempo: float,
                   sprite: pygame.Surface = None) -> None:

    """CORALINE CORRIENDO: INCLINADA HACIA ADELANTE, DANDO SALTITOS Y CON RAYAS DETRAS."""

    if sprite is None:
        sprite = personajes.sprite_coraline_chica(hacia_derecha)

    inclinada = pygame.transform.rotate(sprite, -8 if hacia_derecha else 8)
    salto = int(abs(math.sin(tiempo * 9)) * 4)

    sombra = pygame.Surface((sprite.get_width(), 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 90), sombra.get_rect())
    lienzo.blit(sombra, (x - sombra.get_width() // 2, y_piso - 4))

    lienzo.blit(inclinada, (x - inclinada.get_width() // 2, y_piso - inclinada.get_height() - salto))

    detras = x - 26 if hacia_derecha else x + 26
    lineas_movimiento(lienzo, detras, y_piso - 70 - salto, 50, not hacia_derecha, (230, 226, 236))


# --------------------------------------------------
# CORALINE CON SU BATA VIEJA
# --------------------------------------------------

BATA = (150, 170, 120)            # verde seco, muy usada
BATA_SOMBRA = (114, 132, 92)
BATA_CINTA = (196, 150, 110)


def sprite_bata(mira_derecha: bool = True) -> pygame.Surface:

    """LA PIJAMA DE pasillo_noche.py PINTADA COMO BATA VERDE CON CINTA CAFE (SE GUARDA)."""

    clave = ("bata", mira_derecha)

    if clave not in SPRITES:

        pijama = pasillo_noche.sprite_pijama()
        sprite = pijama.copy()

        claro = pasillo_noche.COLORES_PIJAMA["b"][:3]
        oscuro = pasillo_noche.COLORES_PIJAMA["c"][:3]

        for y in range(sprite.get_height()):
            for x in range(sprite.get_width()):
                color = tuple(sprite.get_at((x, y)))
                if color[3] == 0:
                    continue
                if color[:3] == claro:
                    sprite.set_at((x, y), BATA)
                elif color[:3] == oscuro:
                    sprite.set_at((x, y), BATA_SOMBRA)

        # LA CINTA AMARRADA A LA CINTURA
        cintura = pasillo_noche.FILA_CUERPO + 18
        for x in range(sprite.get_width()):
            if tuple(sprite.get_at((x, cintura)))[:3] in (BATA, BATA_SOMBRA):
                sprite.set_at((x, cintura), BATA_CINTA)

        if not mira_derecha:
            sprite = pygame.transform.flip(sprite, True, False)

        SPRITES[clave] = sprite

    return SPRITES[clave]


def sprite_pijama(mira_derecha: bool = True) -> pygame.Surface:

    """LA PIJAMA DE pasillo_noche.py, VOLTEADA SI HACE FALTA (SE GUARDA)."""

    clave = ("pijama", mira_derecha)

    if clave not in SPRITES:
        sprite = pasillo_noche.sprite_pijama()
        SPRITES[clave] = sprite if mira_derecha else pygame.transform.flip(sprite, True, False)

    return SPRITES[clave]


def tenir(sprite: pygame.Surface, color: tuple, cuanto: float) -> pygame.Surface:

    """UNA COPIA DEL SPRITE MEZCLADA CON color (PARA GRIS, PALIDO O SOMBRA). RESPETA LO TRANSPARENTE."""

    nuevo = sprite.copy()

    for y in range(nuevo.get_height()):
        for x in range(nuevo.get_width()):
            r, g, b, a = tuple(nuevo.get_at((x, y)))
            if a:
                nuevo.set_at((x, y), (*mezclar((r, g, b), color, cuanto), a))

    return nuevo


def gris(sprite: pygame.Surface, cuanto: float = 1.0) -> pygame.Surface:

    """UNA COPIA DEL SPRITE SIN COLOR (cuanto 1 = TODO GRIS)."""

    nuevo = sprite.copy()

    for y in range(nuevo.get_height()):
        for x in range(nuevo.get_width()):
            r, g, b, a = tuple(nuevo.get_at((x, y)))
            if a:
                valor = int(r * 0.3 + g * 0.59 + b * 0.11)
                nuevo.set_at((x, y), (*mezclar((r, g, b), (valor, valor, valor), cuanto), a))

    return nuevo


def silueta_punteada(sprite: pygame.Surface, color: tuple) -> pygame.Surface:

    """SOLO LA ORILLA DEL SPRITE, PUNTEADA (PARA ALGUIEN QUE NO ESTA: "AQUI DEBERIA ESTAR")."""

    mascara = pygame.mask.from_surface(sprite, 127)
    orilla = mascara.to_surface(setcolor=(*color, 255), unsetcolor=(0, 0, 0, 0))

    capa = pygame.Surface(sprite.get_size(), pygame.SRCALPHA)
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        capa.blit(orilla, (dx, dy))

    for y in range(capa.get_height()):
        for x in range(capa.get_width()):
            if sprite.get_at((x, y))[3] > 127 or (x + y) % 3 == 0:
                capa.set_at((x, y), (0, 0, 0, 0))

    return capa


def contorno(lienzo: pygame.Surface, dibujo) -> None:

    """DIBUJA ALGO EN UNA CAPA Y LO PEGA CON SU CONTORNO OSCURO DE RPG."""

    capa = capa_vacia()
    dibujo(capa)
    pegar_con_contorno(lienzo, capa)

