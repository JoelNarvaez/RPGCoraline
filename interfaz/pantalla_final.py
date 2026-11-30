"""Pantalla de final, en dos partes, como el cierre de una película."""

import math

import pygame

import config
from juego import motor
from juego import partida
from juego import inventario
from juego import recuerdos
from juego import estadisticas
from interfaz import dibujo
from interfaz import animaciones
from interfaz import piezas

PANEL = pygame.Rect(40, 92, 600, 536)
MARGEN_TEXTO: int = 34
ALTO_FRANJA: int = 46
COLOR_PANEL_FINAL: tuple = (10, 8, 22, 205)   # oscuro y translúcido, para leer sobre cualquier escena

TITULOS: dict = {
    "canonico": "FINAL CANÓNICO",
    "bueno": "FINAL BUENO",
    "agridulce": "FINAL AGRIDULCE",
    "malo": "FINAL MALO",
}
COLORES: dict = {
    "canonico": config.COLOR_ACENTO,
    "bueno": config.COLOR_FINAL_BUENO,
    "agridulce": config.COLOR_FINAL_AGRIDULCE,
    "malo": config.COLOR_FINAL_MALO,
}


# PREPARAR

def preparar(contexto: dict) -> None:
    """Se llama solo una vez por final: registra el final como descubierto y prepara el texto."""
    nombre: str = contexto["estado"]["nodo_actual"]
    if contexto.get("final_preparado") == nombre:
        return
    contexto["final_preparado"] = nombre
    contexto["fase_final"] = "historia"
    contexto["tiempo_final"] = 0.0
    contexto["descubiertos"] = partida.registrar_final(nombre, config.RUTA_FINALES)

    nodo: dict = motor.nodo_actual(contexto["estado"], contexto["nodos"])
    texto: str = recuerdos.texto_del_nodo(nodo, contexto["estado"])
    contexto["lineas"] = dibujo.dividir_en_lineas(texto, contexto["fuentes"]["narracion"],
                                                  PANEL.width - 2 * MARGEN_TEXTO)
    contexto["total_letras"] = dibujo.contar_letras(contexto["lineas"])
    animaciones.reiniciar(contexto)


def todos_los_finales(nodos: dict) -> list:
    """Los nombres de todos los finales de la historia, en el orden de finales.json."""
    finales: list = []
    for nombre in nodos:
        if motor.es_final(nodos[nombre]):
            finales.append(nombre)
    return finales


# EVENTOS Y ANIMACION

def manejar_evento(evento: pygame.event.Event, contexto: dict) -> str:
    """Enter o clic: completa el texto, luego pasa al resumen y luego vuelve al menú."""
    presiono: bool = False
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        presiono = True
    elif evento.type == pygame.KEYDOWN and evento.key in [pygame.K_RETURN, pygame.K_SPACE]:
        presiono = True

    if not presiono:
        return ""
    preparar(contexto)
    if not animaciones.texto_terminado(contexto, contexto["total_letras"]):
        animaciones.completar_texto(contexto, contexto["total_letras"])
        return ""
    if contexto["fase_final"] == "historia":
        contexto["fase_final"] = "resumen"
        contexto["tiempo_resumen"] = 0.0
        return ""
    # La partida terminó: "Continuar" en el menú ya no debe regresar aquí
    contexto["estado"] = None
    contexto["final_preparado"] = None
    return "menu"


def actualizar(contexto: dict, dt: float) -> None:
    preparar(contexto)
    contexto["tiempo_final"] = contexto["tiempo_final"] + dt
    if contexto["fase_final"] == "resumen":
        contexto["tiempo_resumen"] = contexto["tiempo_resumen"] + dt
    # EL TEXTO EMPIEZA A ESCRIBIRSE CUANDO YA SE VIO EL TITULO
    if contexto["tiempo_final"] > 1.6:
        animaciones.avanzar_maquina_escribir(contexto, dt, contexto["total_letras"])
    animaciones.avanzar_desvanecer(contexto, dt)


def suave(x: float) -> float:
    """De 0 a 1 con arranque y llegada suaves."""
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


# DIBUJO

def dibujar_particulas(ventana: pygame.Surface, tipo: str, tiempo: float) -> None:
    """Brillos dorados que suben en los finales buenos; ceniza que cae en los malos; motas lilas en el agridulce."""
    for k in range(36):
        x: int = int((k * 97 + math.sin(tiempo * 0.6 + k) * 30) % config.ANCHO)
        if tipo == "malo":
            y: int = int((tiempo * (18 + k % 5 * 6) + k * 53) % config.ALTO)
            color: tuple = (120, 110, 120)
        else:
            y = config.ALTO - int((tiempo * (14 + k % 5 * 5) + k * 53) % config.ALTO)
            color = COLORES.get(tipo, config.COLOR_ACENTO)
        brillo: float = (math.sin(tiempo * 2.5 + k * 1.3) + 1) / 2
        radio: int = 1 + (k % 3 == 0)
        capa = pygame.Surface((radio * 4, radio * 4), pygame.SRCALPHA)
        pygame.draw.circle(capa, (color[0], color[1], color[2], int(60 + brillo * 140)), (radio * 2, radio * 2), radio)
        ventana.blit(capa, (x, y))


def dibujar_franjas(ventana: pygame.Surface, tiempo: float) -> None:
    """Las franjas negras de cine que entran desde arriba y desde abajo."""
    alto: int = int(ALTO_FRANJA * suave(tiempo / 0.9))
    pygame.draw.rect(ventana, (0, 0, 0), (0, 0, config.ANCHO, alto))
    pygame.draw.rect(ventana, (0, 0, 0), (0, config.ALTO - alto, config.ANCHO, alto))


def titulo_con_brillo(fuentes: dict, texto: str, color: tuple, alto: int) -> pygame.Surface:
    """El nombre del final con la letra del título del juego y un halo de su color."""
    letras: pygame.Surface = fuentes["titulo_intro"].render(texto, True, color)
    escala: float = alto / letras.get_height()
    ancho: int = int(letras.get_width() * escala)
    if ancho > PANEL.width - 2 * MARGEN_TEXTO:
        ancho = PANEL.width - 2 * MARGEN_TEXTO
        escala = ancho / letras.get_width()
    letras = pygame.transform.smoothscale(letras, (ancho, int(letras.get_height() * escala)))
    halo: pygame.Surface = pygame.transform.smoothscale(letras, (max(1, ancho // 8), max(1, letras.get_height() // 8)))
    halo = pygame.transform.smoothscale(halo, (ancho + 16, letras.get_height() + 16))
    final = pygame.Surface((ancho + 16, letras.get_height() + 16), pygame.SRCALPHA)
    halo.set_alpha(150)
    final.blit(halo, (0, 0))
    final.blit(letras, (8, 8))
    return final


def dibujar_encabezado(ventana: pygame.Surface, contexto: dict, nodo: dict, tiempo: float) -> int:
    """El tipo de final y su nombre, que aparecen subiendo. Regresa dónde termina."""
    fuentes: dict = contexto["fuentes"]
    tipo: str = nodo["final"]
    color: tuple = COLORES.get(tipo, config.COLOR_TEXTO)
    x: int = PANEL.x + MARGEN_TEXTO
    y: int = PANEL.y + 26

    aparece: float = suave((tiempo - 0.5) / 0.7)
    etiqueta: pygame.Surface = fuentes["pequena"].render(TITULOS.get(tipo, "FINAL"), True, color)
    etiqueta.set_alpha(int(255 * aparece))
    ventana.blit(etiqueta, (x, y + int((1 - aparece) * 10)))
    pygame.draw.line(ventana, color, (x, y + 24), (x + int(80 * aparece), y + 24), 2)

    if "titulo" not in contexto or contexto.get("titulo_de") != nodo["titulo_final"]:
        contexto["titulo"] = titulo_con_brillo(fuentes, nodo["titulo_final"], color, 52)
        contexto["titulo_de"] = nodo["titulo_final"]
    titulo: pygame.Surface = contexto["titulo"]
    aparece = suave((tiempo - 0.9) / 0.8)
    titulo.set_alpha(int(255 * aparece))
    ventana.blit(titulo, (x - 8, y + 34 + int((1 - aparece) * 14)))
    return y + 34 + titulo.get_height() + 8


def dibujar_historia(ventana: pygame.Surface, contexto: dict, nodo: dict, tiempo: float) -> None:
    fuentes: dict = contexto["fuentes"]
    y: int = dibujar_encabezado(ventana, contexto, nodo, tiempo)
    visibles: list = dibujo.recortar_lineas(contexto["lineas"], int(contexto["letras_visibles"]))
    dibujo.dibujar_parrafo(ventana, visibles, fuentes["narracion"], (236, 230, 220), PANEL.x + MARGEN_TEXTO, y + 6)

    if animaciones.texto_terminado(contexto, contexto["total_letras"]):
        parpadeo: int = int(160 + 95 * math.sin(tiempo * 3))
        aviso: pygame.Surface = fuentes["pequena"].render("Enter para ver tu resumen", True, (parpadeo, parpadeo, parpadeo))
        ventana.blit(aviso, (PANEL.right - MARGEN_TEXTO - aviso.get_width(), PANEL.bottom - 40))


def dibujar_barra(ventana: pygame.Surface, fuente: pygame.font.Font, nombre: str, valor: int, x: int, y: int,
                  avance: float) -> None:
    """Una estadística con su barra, que se llena al aparecer."""
    dibujo.dibujar_texto(ventana, inventario.nombre_para_mostrar(nombre), fuente, config.COLOR_TEXTO, x, y)
    fondo = pygame.Rect(x + 190, y + 4, 300, 12)
    pygame.draw.rect(ventana, (40, 36, 60), fondo, border_radius=6)
    lleno: int = int(fondo.width * valor / estadisticas.VALOR_MAXIMO * avance)
    if lleno > 0:
        pygame.draw.rect(ventana, config.COLOR_ACENTO, (fondo.x, fondo.y, lleno, fondo.height), border_radius=6)
    dibujo.dibujar_texto(ventana, str(valor), fuente, config.COLOR_TEXTO, fondo.right + 12, y)


def dibujar_resumen(ventana: pygame.Surface, contexto: dict, tiempo: float) -> None:
    fuentes: dict = contexto["fuentes"]
    estado: dict = contexto["estado"]
    x: int = PANEL.x + MARGEN_TEXTO
    ancho: int = PANEL.width - 2 * MARGEN_TEXTO
    y: int = PANEL.y + 26
    avance: float = suave(tiempo / 1.2)

    nombre: str = estado.get("jugador", "")
    if nombre == "":
        nombre = "viajero"
    dibujo.dibujar_texto(ventana, "Tu historia, " + nombre, fuentes["titulo_palace"], (240, 226, 190), x, y)
    y = y + 58

    for nombre_estadistica in estado["estadisticas"]:
        dibujar_barra(ventana, fuentes["opcion"], nombre_estadistica, estado["estadisticas"][nombre_estadistica], x, y, avance)
        y = y + 28

    y = y + 14
    dibujo.dibujar_texto(ventana, "LO QUE CAMBIARON TUS DECISIONES", fuentes["pequena"], config.COLOR_ACENTO, x, y)
    y = y + 26
    epilogo: list = recuerdos.lineas_del_epilogo(estado)
    if len(epilogo) == 0:
        epilogo = ["Seguiste la historia tal como pasa en el libro."]
    for frase in epilogo:
        for linea in dibujo.dividir_en_lineas("·  " + frase, fuentes["pequena"], ancho):
            dibujo.dibujar_texto(ventana, linea, fuentes["pequena"], config.COLOR_TEXTO, x, y)
            y = y + 20
        y = y + 4

    # FINALES DESCUBIERTOS: UN CUADRITO POR FINAL, DE SU COLOR SI YA LO VIO
    finales: list = todos_los_finales(contexto["nodos"])
    descubiertos: list = contexto["descubiertos"]
    cuantos: int = 0
    for final in finales:
        if final in descubiertos:
            cuantos = cuantos + 1
    y = PANEL.bottom - 96
    dibujo.dibujar_texto(ventana, "FINALES DESCUBIERTOS: " + str(cuantos) + " DE " + str(len(finales)),
                         fuentes["pequena"], config.COLOR_ACENTO, x, y)
    for i in range(len(finales)):
        cuadro = pygame.Rect(x + i * 34, y + 26, 26, 26)
        if finales[i] in descubiertos:
            color: tuple = COLORES.get(contexto["nodos"][finales[i]]["final"], config.COLOR_ACENTO)
            pygame.draw.rect(ventana, color, cuadro, border_radius=6)
            if finales[i] == estado["nodo_actual"]:
                pygame.draw.rect(ventana, (255, 255, 255), cuadro.inflate(6, 6), 2, border_radius=8)
        else:
            pygame.draw.rect(ventana, (60, 56, 80), cuadro, 2, border_radius=6)

    parpadeo: int = int(160 + 95 * math.sin(tiempo * 3))
    aviso: pygame.Surface = fuentes["pequena"].render("Enter para volver al menú", True, (parpadeo, parpadeo, parpadeo))
    ventana.blit(aviso, (PANEL.right - MARGEN_TEXTO - aviso.get_width(), PANEL.bottom - 40))


def dibujar(ventana: pygame.Surface, contexto: dict) -> None:
    preparar(contexto)
    nodo: dict = motor.nodo_actual(contexto["estado"], contexto["nodos"])
    tiempo: float = contexto["tiempo_final"]

    piezas.fondo(ventana, nodo)
    dibujar_particulas(ventana, nodo["final"], tiempo)

    # EL PANEL ENTRA DESDE LA IZQUIERDA
    entra: float = suave((tiempo - 0.3) / 0.6)
    panel = PANEL.move(-int((1 - entra) * 80), 0)
    capa = pygame.Surface(panel.size, pygame.SRCALPHA)
    pygame.draw.rect(capa, (COLOR_PANEL_FINAL[0], COLOR_PANEL_FINAL[1], COLOR_PANEL_FINAL[2],
                            int(COLOR_PANEL_FINAL[3] * entra)), capa.get_rect(), border_radius=16)
    ventana.blit(capa, panel.topleft)
    color: tuple = COLORES.get(nodo["final"], config.COLOR_ACENTO)
    pygame.draw.rect(ventana, color, panel, 1, border_radius=16)

    if entra >= 1:
        if contexto["fase_final"] == "historia":
            dibujar_historia(ventana, contexto, nodo, tiempo)
        else:
            dibujar_resumen(ventana, contexto, contexto["tiempo_resumen"])

    dibujar_franjas(ventana, tiempo)
    animaciones.dibujar_desvanecer(ventana, contexto["transparencia"])
