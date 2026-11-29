"""PARTES COMPARTIDAS POR LOS FONDOS DE LAS RAMAS DEL CAPITULO 12.

Ya es el mundo de verdad: casi todo se arma con cuartos que ya existen
(despertar_sillon.py, algo_bajo_muebles.py, valentia_gato.py,
recamara_papas.py, cocina_sola.py). Aqui solo esta lo que hacia falta:

- El papa de verdad de cuerpo entero (en los otros capitulos solo salia de
  espaldas, en el espejo o en la cama): sueter verde, pelo cafe y lentes,
  con los colores de espejo_padres.py. Poses: "normal", "brazos_cruzados"
  (se hace el ofendido) y "levanta" (levanta algo a la luz). Tambien
  agachado con la linterna.
- salon_tarde(), salon_noche() y cuarto_noche(): los cuartos ya pintados,
  sin personajes, para reacomodarlos en cada rama.
- trampa(): una ratonera de madera (armada, cerrada o volteada).
- coraline_en_sillon(): Coraline sentada en el sillon de la abuela, despierta.

Lo que ya existia no cambio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, capa_vacia, pegar_con_contorno
from interfaz.fondos import personajes
from interfaz.fondos import espejo_padres
from interfaz.fondos import despertar_sillon
from interfaz.fondos import algo_bajo_muebles
from interfaz.fondos import salon_puerta
from interfaz.fondos import valentia_gato
from interfaz.fondos import escalera_otra
from interfaz.fondos import detalles_ramas

PAPA_PELO = espejo_padres.PAPA_PELO
PAPA_SUETER = espejo_padres.PAPA_SUETER
PAPA_SUETER_LUZ = espejo_padres.PAPA_SUETER_LUZ
PAPA_PIEL = espejo_padres.PAPA_PIEL
PAPA_PIEL_SOMBRA = espejo_padres.PAPA_PIEL_SOMBRA
PAPA_PANTALON = (92, 70, 54)
PAPA_PANTALON_SOMBRA = (70, 52, 40)
PAPA_ZAPATOS = (40, 30, 30)
LENTES = (40, 36, 40)

ANCHO_PAPA = 52
ALTO_PAPA = 160

SPRITES = {}
CAPAS = {}


# --------------------------------------------------
# EL PAPA DE VERDAD
# --------------------------------------------------

def armar_papa(pose: str) -> pygame.Surface:

    """EL PAPA DE PERFIL MIRANDO A LA DERECHA, SIN CONTORNO (SE LE PONE DESPUES)."""

    s = pygame.Surface((ANCHO_PAPA, ALTO_PAPA), pygame.SRCALPHA)
    cx = 24

    # ZAPATOS Y PANTALON CAFE
    pygame.draw.rect(s, PAPA_ZAPATOS, (cx - 11, 150, 13, 8), border_top_right_radius=4)
    pygame.draw.rect(s, PAPA_ZAPATOS, (cx + 1, 151, 15, 7), border_top_right_radius=4)
    pygame.draw.rect(s, PAPA_PANTALON_SOMBRA, (cx - 10, 96, 10, 55))
    pygame.draw.rect(s, PAPA_PANTALON, (cx + 1, 96, 11, 56))
    pygame.draw.rect(s, PAPA_PANTALON, (cx - 11, 92, 23, 18))
    pygame.draw.line(s, (60, 44, 34), (cx - 10, 95), (cx + 11, 95))                      # cinturon

    # SUETER VERDE CON RAYITAS DE TEJIDO
    pygame.draw.rect(s, PAPA_SUETER, (cx - 13, 36, 27, 60), border_top_left_radius=9, border_top_right_radius=9)
    pygame.draw.rect(s, PAPA_SUETER_LUZ, (cx + 4, 42, 5, 48))
    for y in range(46, 94, 6):
        pygame.draw.line(s, mezclar(PAPA_SUETER, (0, 0, 0), 0.15), (cx - 11, y), (cx + 12, y))
    pygame.draw.rect(s, mezclar(PAPA_SUETER, (0, 0, 0), 0.25), (cx - 6, 92, 20, 4))       # orilla del sueter

    # BRAZO (EL DE ADELANTE)
    if pose == "brazos_cruzados":
        pygame.draw.line(s, PAPA_SUETER_LUZ, (cx + 4, 44), (cx + 12, 60), 7)
        pygame.draw.line(s, PAPA_SUETER_LUZ, (cx + 12, 60), (cx - 10, 62), 7)
        pygame.draw.circle(s, PAPA_PIEL, (cx - 10, 60), 3)
    elif pose == "levanta":
        pygame.draw.line(s, PAPA_SUETER_LUZ, (cx + 4, 42), (cx + 16, 26), 7)
        pygame.draw.line(s, PAPA_SUETER_LUZ, (cx + 16, 26), (cx + 22, 8), 6)
        pygame.draw.circle(s, PAPA_PIEL, (cx + 22, 5), 4)
    else:
        pygame.draw.line(s, PAPA_SUETER_LUZ, (cx + 3, 42), (cx + 8, 86), 7)
        pygame.draw.circle(s, PAPA_PIEL, (cx + 8, 88), 4)

    # CUELLO Y CABEZA DE PERFIL
    pygame.draw.rect(s, PAPA_PIEL_SOMBRA, (cx - 3, 28, 8, 10))
    pygame.draw.rect(s, mezclar(PAPA_SUETER, (0, 0, 0), 0.25), (cx - 6, 34, 15, 5), border_radius=2)
    pygame.draw.ellipse(s, PAPA_PIEL, (cx - 10, 4, 22, 28))
    pygame.draw.rect(s, PAPA_PIEL, (cx + 10, 15, 3, 5))                                   # nariz
    pygame.draw.ellipse(s, PAPA_PIEL_SOMBRA, (cx - 5, 14, 5, 7))                           # oreja

    # PELO CAFE CORTO Y DESPEINADO
    pygame.draw.ellipse(s, PAPA_PELO, (cx - 12, 0, 24, 13))
    pygame.draw.rect(s, PAPA_PELO, (cx - 12, 6, 7, 16))
    pygame.draw.line(s, mezclar(PAPA_PELO, (255, 255, 255), 0.2), (cx - 6, 2), (cx + 4, 1))
    s.set_at((cx + 6, 0), PAPA_PELO)
    s.set_at((cx + 7, 1), PAPA_PELO)

    # LENTES, OJO Y BOCA
    pygame.draw.rect(s, LENTES, (cx + 3, 13, 8, 6), 1)
    pygame.draw.line(s, LENTES, (cx - 3, 15), (cx + 3, 15))
    pygame.draw.rect(s, (40, 30, 30), (cx + 7, 15, 2, 2))
    pygame.draw.line(s, (120, 70, 60), (cx + 6, 25), (cx + 10, 24))

    return s


def sprite_papa(mira_derecha: bool, pose: str = "normal") -> pygame.Surface:

    """EL PAPA CON CONTORNO, ARMADO UNA SOLA VEZ POR LADO Y POSE."""

    clave = (mira_derecha, pose)
    if clave not in SPRITES:
        sprite = personajes.con_contorno(armar_papa(pose))
        if not mira_derecha:
            sprite = pygame.transform.flip(sprite, True, False)
        SPRITES[clave] = sprite
    return SPRITES[clave]


def dibujar_papa(lienzo: pygame.Surface, x: int, y_piso: int, mira_derecha: bool, pose: str = "normal") -> None:

    """EL PAPA PARADO CON SU SOMBRA. x ES EL CENTRO DE SUS PIES."""

    sprite = sprite_papa(mira_derecha, pose)
    sombra = pygame.Surface((sprite.get_width(), 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 100), sombra.get_rect())
    lienzo.blit(sombra, (x - sombra.get_width() // 2, y_piso - 4))
    lienzo.blit(sprite, (x - sprite.get_width() // 2, y_piso - sprite.get_height()))


def mano_papa(x: int, y_piso: int, mira_derecha: bool, pose: str = "normal") -> tuple:

    """DONDE QUEDA LA MANO DE ADELANTE DEL PAPA (PARA DIBUJAR LO QUE SOSTIENE)."""

    mano = {"levanta": (46, 5), "brazos_cruzados": (14, 60)}.get(pose, (32, 88))
    izquierda = x - (ANCHO_PAPA + 2) // 2
    mx = mano[0] + 1 if mira_derecha else ANCHO_PAPA + 1 - (mano[0] + 1)
    return (izquierda + mx, y_piso - (ALTO_PAPA + 2) + mano[1] + 1)


def cabeza_papa(x: int, y_piso: int) -> tuple:

    """EL CENTRO DE LA CABEZA DEL PAPA PARADO (PARA LAS MARCAS Y LOS GLOBOS)."""

    return (x, y_piso - ALTO_PAPA + 16)


def dibujar_papa_agachado(lienzo: pygame.Surface, x: int, y_piso: int, mira_derecha: bool) -> tuple:

    """EL PAPA EN CUATRO PATAS, CON LA CABEZA CASI EN EL PISO. REGRESA DONDE TIENE LA MANO DE ADELANTE."""

    d = 1 if mira_derecha else -1
    capa = capa_vacia()

    # PIERNAS DOBLADAS (RODILLAS EN EL PISO) Y ZAPATOS ATRAS
    pygame.draw.rect(capa, PAPA_PANTALON_SOMBRA, (x - d * 30 - 9, y_piso - 14, 30, 12))
    pygame.draw.polygon(capa, PAPA_PANTALON, [(x - d * 36, y_piso - 40), (x - d * 12, y_piso - 36),
                                              (x - d * 10, y_piso - 4), (x - d * 34, y_piso - 4)])
    pygame.draw.rect(capa, PAPA_ZAPATOS, (x - d * 44 - 6, y_piso - 8, 12, 7))

    # LA ESPALDA CON EL SUETER, INCLINADA HACIA ADELANTE
    pygame.draw.polygon(capa, PAPA_SUETER, [(x - d * 36, y_piso - 46), (x - d * 6, y_piso - 52),
                                            (x + d * 22, y_piso - 30), (x + d * 12, y_piso - 18), (x - d * 30, y_piso - 30)])
    pygame.draw.line(capa, PAPA_SUETER_LUZ, (x - d * 30, y_piso - 46), (x + d * 14, y_piso - 34), 3)

    # BRAZO QUE APOYA EN EL PISO
    pygame.draw.line(capa, PAPA_SUETER_LUZ, (x + d * 14, y_piso - 30), (x + d * 22, y_piso - 4), 6)
    pygame.draw.circle(capa, PAPA_PIEL, (x + d * 24, y_piso - 3), 3)

    # CABEZA AGACHADA, CON LENTES
    cabeza = (x + d * 30, y_piso - 22)
    pygame.draw.circle(capa, PAPA_PIEL, cabeza, 10)
    pygame.draw.ellipse(capa, PAPA_PELO, (cabeza[0] - 10 - d * 4, cabeza[1] - 12, 18, 12))
    pygame.draw.rect(capa, LENTES, (cabeza[0] + d * 3 - 3, cabeza[1] - 2, 7, 5), 1)

    pegar_con_contorno(lienzo, capa)

    return (x + d * 40, y_piso - 12)


# --------------------------------------------------
# LOS CUARTOS YA PINTADOS
# --------------------------------------------------

def salon_tarde() -> dict:

    """EL SALON DE TARDE CON EL SILLON DE LA ABUELA (despertar_sillon.py), SIN CORALINE NI LA MAMA.

    Regresa las capas: "atras" (cuarto y respaldo), "frente" (asiento), "rayo" y "orillas".
    """

    if not despertar_sillon.CAPAS:
        despertar_sillon.crear_fijo()
    return despertar_sillon.CAPAS


def salon_noche(sofa_dx: int = 0) -> pygame.Surface:

    """EL SALON DE NOCHE CON EL SOFA Y LA LAMPARA (algo_bajo_muebles.py), SIN CORALINE.
    sofa_dx corre el sofa, el tapete y la lampara a la derecha (para que no queden detras del texto)."""

    clave = ("salon_noche", sofa_dx)
    if clave not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        salon_puerta.dibujar_pared(lienzo)
        salon_puerta.dibujar_piso(lienzo)
        salon_puerta.dibujar_cocina(lienzo, False)
        salon_puerta.dibujar_puerta(lienzo)

        lampara = (algo_bajo_muebles.LAMPARA[0] + sofa_dx, algo_bajo_muebles.LAMPARA[1])
        y_piso = algo_bajo_muebles.Y_PISO
        pygame.draw.line(lienzo, (40, 34, 30), (lampara[0], y_piso), lampara, 2)
        pygame.draw.line(lienzo, (40, 34, 30), (lampara[0] - 9, y_piso), (lampara[0] + 9, y_piso), 2)
        pygame.draw.polygon(lienzo, (230, 200, 150), [(lampara[0] - 12, lampara[1]), (lampara[0] + 12, lampara[1]),
                                                      (lampara[0] + 7, lampara[1] - 20), (lampara[0] - 7, lampara[1] - 20)])
        lienzo.fill((120, 130, 160), special_flags=pygame.BLEND_MULT)
        capa = pygame.Surface((ANCHO, ALTO))
        brillo(capa, lampara, 160, (110, 80, 40), 255)
        lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

        tapete = algo_bajo_muebles.TAPETE.move(sofa_dx // 3, 0)
        pygame.draw.ellipse(lienzo, (120, 70, 60), tapete)
        pygame.draw.ellipse(lienzo, (160, 110, 80), tapete.inflate(-14, -8), 2)
        detalles_ramas.desplazado(lienzo, algo_bajo_muebles.dibujar_sofa, sofa_dx)
        CAPAS[clave] = lienzo

    return CAPAS[clave].copy()


def salon_manana(sofa_dx: int = 0) -> pygame.Surface:

    """EL MISMO SALON CON EL SOFA, PERO DE MANANA: LUZ FRIA Y CLARA QUE ENTRA DE LA COCINA."""

    clave = ("salon_manana", sofa_dx)
    if clave not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        salon_puerta.dibujar_pared(lienzo)
        salon_puerta.dibujar_piso(lienzo)
        salon_puerta.dibujar_cocina(lienzo, False)
        salon_puerta.dibujar_puerta(lienzo)
        tapete = algo_bajo_muebles.TAPETE.move(sofa_dx // 3, 0)
        pygame.draw.ellipse(lienzo, (150, 96, 80), tapete)
        pygame.draw.ellipse(lienzo, (190, 140, 100), tapete.inflate(-14, -8), 2)
        detalles_ramas.desplazado(lienzo, algo_bajo_muebles.dibujar_sofa, sofa_dx)
        capa = pygame.Surface((ANCHO, ALTO))
        capa.fill((20, 24, 22))
        lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
        brillo(lienzo, salon_puerta.COCINA.center, 180, (255, 250, 220), 60)
        CAPAS[clave] = lienzo

    return CAPAS[clave].copy()


def cuarto_noche(oscuro: bool = True) -> pygame.Surface:

    """EL CUARTO DE CORALINE DE NOCHE (valentia_gato.py), CON LA CAMA VACIA Y EL BURO."""

    clave = ("cuarto", oscuro)
    if clave not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        valentia_gato.dibujar_cuarto(lienzo)
        valentia_gato.dibujar_luz_de_luna(lienzo)
        valentia_gato.dibujar_cama(lienzo)
        valentia_gato.dibujar_buro(lienzo)
        if oscuro:
            lienzo.fill((170, 176, 210), special_flags=pygame.BLEND_MULT)
        CAPAS[clave] = lienzo

    return CAPAS[clave].copy()


# --------------------------------------------------
# COSITAS
# --------------------------------------------------

def trampa(lienzo: pygame.Surface, x: int, y_piso: int, como: str, tamano: int = 1, queso: bool = True) -> None:

    """UNA RATONERA DE MADERA. como: "armada" (con su quesito), "cerrada" (el resorte abajo y nada
    adentro) o "volteada" (boca abajo, bien acomodada). x ES EL CENTRO Y y_piso DONDE SE APOYA."""

    s = pygame.Surface((30, 16), pygame.SRCALPHA)
    madera = (196, 156, 100)
    madera_oscura = (150, 110, 70)
    metal = (180, 184, 190)

    if como == "volteada":
        pygame.draw.rect(s, madera_oscura, (2, 8, 26, 6))
        pygame.draw.line(s, mezclar(madera_oscura, (0, 0, 0), 0.2), (4, 10), (26, 10))
        for k in range(3):
            s.set_at((6 + k * 8, 12), mezclar(madera_oscura, (0, 0, 0), 0.3))
        pygame.draw.line(s, metal, (4, 14), (26, 14))
        if queso:
            pygame.draw.polygon(s, (250, 210, 80), [(11, 8), (19, 8), (15, 3)])
            s.set_at((15, 6), (210, 170, 50))
    else:
        pygame.draw.rect(s, madera, (2, 9, 26, 5))
        pygame.draw.line(s, madera_oscura, (2, 13), (27, 13))
        if como == "armada":
            pygame.draw.lines(s, metal, False, [(6, 9), (6, 2), (14, 2), (14, 9)], 1)
            if queso:
                pygame.draw.polygon(s, (250, 210, 80), [(18, 9), (25, 9), (21, 5)])
        else:
            pygame.draw.lines(s, metal, False, [(6, 9), (6, 7), (24, 7), (24, 9)], 1)

    s = personajes.con_contorno(s)
    if tamano != 1:
        s = pygame.transform.scale(s, (s.get_width() * tamano, s.get_height() * tamano))
    lienzo.blit(s, (x - s.get_width() // 2, y_piso - s.get_height() + tamano))


def coraline_en_sillon(lienzo: pygame.Surface, ojos_cerrados: bool = False) -> None:

    """CORALINE SENTADA EN EL SILLON DE LA ABUELA (EL RESPALDO Y EL ASIENTO VAN APARTE)."""

    escalera_otra.dibujar_coraline_sentada(lienzo, despertar_sillon.X_CORALINE, despertar_sillon.Y_ASIENTO, ojos_cerrados)


def golpe_risa(lienzo: pygame.Surface, x: int, y: int, tiempo: float, desfase: float = 0, color: tuple = (250, 240, 220)) -> None:

    """"JA" QUE SUBEN Y SE BORRAN JUNTO A ALGUIEN QUE SE RIE. (x, y) ES DONDE EMPIEZAN."""

    for i in range(2):
        fase = (tiempo * 0.9 + desfase + i * 0.5) % 1
        capa = pygame.Surface((detalles_ramas.ancho_letras("JA", 2) + 2, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "JA", 1, 1, (*color, 255), 2)
        capa.set_alpha(int(255 * (1 - fase)))
        lienzo.blit(capa, (x + int(math.sin(fase * 6 + i) * 3) + i * 12, y - int(fase * 22)))


# --------------------------------------------------
# EL PRADO DEL SUENO
# --------------------------------------------------

def prado(atardecer: bool = False) -> pygame.Surface:

    """EL PRADO DEL PICNIC (picnic_prado.py) SIN CORALINE: PAISAJE, MANTEL Y LA BRUMA CLARA DEL SUENO.

    Con atardecer = True el cielo y el pasto se pintan de naranja y morado.
    """

    from interfaz.fondos import picnic_prado

    clave = ("prado", atardecer)
    if clave not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        picnic_prado.dibujar_paisaje(lienzo)
        picnic_prado.dibujar_picnic(lienzo)

        if atardecer:
            lienzo.fill((255, 190, 170), special_flags=pygame.BLEND_MULT)
            capa = pygame.Surface((ANCHO, ALTO))
            capa.fill((40, 10, 20))
            lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

        bruma = pygame.Surface((160, 90), pygame.SRCALPHA)
        for y in range(90):
            for x in range(160):
                d = math.sqrt(((x - 80) / 80) ** 2 * 0.7 + ((y - 45) / 45) ** 2 * 0.5)
                color = (255, 220, 200) if atardecer else (255, 250, 240)
                bruma.set_at((x, y), (*color, min(160, int(max(0.0, d - 0.5) * 300))))
        lienzo.blit(pygame.transform.smoothscale(bruma, (ANCHO, ALTO)), (0, 0))
        CAPAS[clave] = lienzo

    return CAPAS[clave].copy()


def nino(lienzo: pygame.Surface, quien: str, x: int, y_cabeza: int, tiempo: float, alfa: int = 255) -> None:

    """UNO DE LOS TRES NINOS YA LIBRES (CON COLOR, COMO EN picnic_prado.py), FLOTANDO."""

    from interfaz.fondos import picnic_prado

    color = {n[0]: n[3] for n in picnic_prado.NINOS}[quien]
    sprite = picnic_prado.sprite_nino(quien, color)
    if alfa < 255:
        sprite = sprite.copy()
        sprite.set_alpha(alfa)
    flota = int(math.sin(tiempo * 1.6 + x * 0.1) * 3)
    lienzo.blit(sprite, (x - sprite.get_width() // 2, y_cabeza + flota))
