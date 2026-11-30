"""PANTALLA PRINCIPAL DEL JUEGO CORALINE."""

import pygame

import config
from juego import motor
from juego import partida
from juego import inventario
from juego import recuerdos
from interfaz import dibujo
from interfaz import animaciones
from interfaz import pantalla_minijuego
from interfaz import disenos
from interfaz import musica


PREGUNTA_POR_DEFECTO = "¿QUE DECIDES HACER?"

# PREPARAR HISTORIA

def lineas_del_nodo(nodo: dict, fuentes: dict, texto: str) -> list:

    """DIVIDE EL TEXTO DE LA ESCENA EN RENGLONES SEGUN EL ANCHO DE SU DISENO.
    EL TEXTO PUEDE SER EL NORMAL O UNA VARIANTE SEGUN LOS RECUERDOS."""

    diseno = disenos.del_nodo(nodo)

    return dibujo.dividir_en_lineas(
        texto,
        fuentes["narracion"],
        diseno.ANCHO_TEXTO
    )


def solo_canonicas(opciones: list) -> list:

    """DEJA SOLO LAS OPCIONES DE LA RUTA DEL LIBRO."""

    canonicas = []

    for opcion in opciones:

        if opcion.get("canonica", False):
            canonicas.append(opcion)

    if len(canonicas) == 0:
        return opciones

    return canonicas


def preparar_nodo(contexto: dict) -> None:

    """PREPARAMOS EL TEXTO Y LAS OPCIONES DEL NODO."""

    nodo = motor.nodo_actual(
        contexto["estado"],
        contexto["nodos"]
    )

    lineas = lineas_del_nodo(
        nodo,
        contexto["fuentes"],
        recuerdos.texto_del_nodo(nodo, contexto["estado"])
    )

    contexto["lineas"] = lineas

    contexto["total_letras"] = dibujo.contar_letras(lineas)

    if motor.es_minijuego(nodo):

        contexto["opciones"] = [
            {
                "texto": "Aceptar el reto",
                "abre_minijuego": True
            }
        ]

    else:

        contexto["opciones"] = motor.opciones_disponibles(
            nodo,
            contexto["estado"]
        )

        if config.SOLO_RUTA_CANONICA:

            contexto["opciones"] = solo_canonicas(
                contexto["opciones"]
            )

    contexto["pregunta"] = nodo.get(
        "pregunta",
        PREGUNTA_POR_DEFECTO
    )

    # LOS BOTONES SE CALCULAN AL DIBUJAR LA ESCENA NUEVA
    contexto["rect_opciones"] = []

    animaciones.reiniciar(contexto)


# SELECCIONAR OPCIONES

def avisar_efectos(contexto: dict, opcion: dict) -> None:

    """MOSTRAMOS ARRIBA A LA DERECHA COMO CAMBIARON LAS ESTADISTICAS (EJ. "+1 Valentia")
    Y SI LA DECISION SE VA A RECORDAR MAS ADELANTE."""

    if "efectos" not in opcion:
        return

    efectos = opcion["efectos"]

    cambios = []

    if "estadisticas" in efectos:

        for nombre in efectos["estadisticas"]:

            cantidad = efectos["estadisticas"][nombre]

            if cantidad > 0:
                signo = "+"
            else:
                signo = ""

            cambios.append(signo + str(cantidad) + " " + inventario.nombre_para_mostrar(nombre))

    if "recordar" in efectos:
        cambios.append("Coraline recordará esto")

    if len(cambios) > 0:
        animaciones.mostrar_mensaje(contexto, "   ".join(cambios))


def avisar_opcion_invalida(contexto: dict) -> None:

    """SI EL JUGADOR ESCRIBE ALGO QUE NO ES UNA OPCION, SE LE AVISA Y SE VUELVE A ESPERAR."""

    total = len(contexto["opciones"])

    animaciones.mostrar_mensaje(
        contexto,
        "Opción no válida: elige un número del 1 al " + str(total)
    )


def elegir(contexto: dict, numero: int) -> str:

    """PROCESAMOS LA OPCION ELEGIDA."""

    opciones = contexto["opciones"]

    if numero < 0 or numero >= len(opciones):
        avisar_opcion_invalida(contexto)
        return ""

    if "abre_minijuego" in opciones[numero]:

        pantalla_minijuego.iniciar(contexto)

        return "minijuego"

    avisar_efectos(contexto, opciones[numero])
    musica.reaccionar(contexto, opciones[numero])

    motor.elegir_opcion(
        opciones[numero],
        contexto["estado"],
        contexto["nodos"]
    )

    preparar_nodo(contexto)

    nodo = motor.nodo_actual(
        contexto["estado"],
        contexto["nodos"]
    )

    if motor.es_final(nodo):
        return "final"

    return ""


def manejar_evento(
    evento: pygame.event.Event,
    contexto: dict
) -> str:

    """RECIBIMOS LAS ACCIONES DEL JUGADOR."""

    terminado = animaciones.texto_terminado(
        contexto,
        contexto["total_letras"]
    )

    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

        if not terminado:

            animaciones.completar_texto(
                contexto,
                contexto["total_letras"]
            )

            return ""

        # EL DISENO NOS DICE DONDE QUEDARON LOS BOTONES
        rectangulos = contexto["rect_opciones"]

        for i in range(len(rectangulos)):

            if rectangulos[i].collidepoint(evento.pos):
                return elegir(contexto, i)

    elif evento.type == pygame.KEYDOWN:

        if evento.key == pygame.K_ESCAPE:
            return "menu"

        if evento.key == pygame.K_i:
            return "inventario"

        if evento.key == pygame.K_g:

            partida.guardar_partida(
                contexto["estado"],
                config.RUTA_PARTIDA
            )

            animaciones.mostrar_mensaje(
                contexto,
                "Partida guardada"
            )

            return ""

        if not terminado:

            if evento.key == pygame.K_SPACE:

                animaciones.completar_texto(
                    contexto,
                    contexto["total_letras"]
                )

            return ""

        if evento.unicode.isdigit():
            return elegir(contexto, int(evento.unicode) - 1)

        if evento.unicode.isalpha():
            avisar_opcion_invalida(contexto)

    return ""


def actualizar(contexto: dict, dt: float) -> None:

    """ACTUALIZAMOS LAS ANIMACIONES."""

    animaciones.avanzar_maquina_escribir(
        contexto,
        dt,
        contexto["total_letras"]
    )

    animaciones.avanzar_desvanecer(
        contexto,
        dt
    )


# DIBUJAR PANTALLA

def dibujar(
    ventana: pygame.Surface,
    contexto: dict
) -> None:

    """DIBUJAMOS LA ESCENA CON EL DISENO QUE PIDA EL NODO."""

    nodo = motor.nodo_actual(
        contexto["estado"],
        contexto["nodos"]
    )

    diseno = disenos.del_nodo(nodo)

    contexto["rect_opciones"] = diseno.dibujar(
        ventana,
        contexto,
        nodo
    )

    animaciones.dibujar_desvanecer(
        ventana,
        contexto["transparencia"]
    )
