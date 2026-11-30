"""DISENOS DE ESCENA."""

from interfaz.disenos import pink_palace
from interfaz.disenos import exploracion
from interfaz.disenos import libreta
from interfaz.disenos import puerta
from interfaz.disenos import exploracion_derecha

DISENOS = {
    "pink_palace": pink_palace,
    "exploracion": exploracion,
    "exploracion_derecha": exploracion_derecha,
    "libreta": libreta,
    "puerta": puerta,
}

POR_DEFECTO = "pink_palace"


def del_nodo(nodo: dict):

    """REGRESA EL MODULO DEL DISENO QUE USA ESTE NODO."""

    nombre = nodo.get("diseno", POR_DEFECTO)

    return DISENOS[nombre]
