# Formato de un nodo

Cada capítulo vive en `historia/capXX.json`. Los finales viven en `historia/finales.json`.

```json
{
  "capitulo": 1,
  "titulo": "",
  "responsable": "Persona A",
  "nodos": {
    "cap01_n01": { ... },
    "cap01_r01": { ... }
  }
}
```

## Nombres de nodos

| Tipo | Formato | Ejemplo |
|---|---|---|
| Ruta canónica | `capXX_nYY` | `cap03_n05` |
| Rama | `capXX_rYY` | `cap03_r02` |
| Final | `final_<nombre>` | `final_ojos_de_boton` |
| Minijuego | `capXX_mYY` | `cap03_m01` |
| Revisión (no se muestra) | `capXX_eYY` | `cap10_e01` |

Una rama puede regresar a la ruta canónica apuntando su `destino` a un nodo `capXX_nYY`, incluso de otro capítulo.

## Campos de un nodo

| Campo | Obligatorio | Descripción |
|---|---|---|
| `texto` | Sí | Lo que se le muestra al jugador. Donde diga `{jugador}` se pone el nombre que escribió al empezar (el verificador mide el texto con el nombre más largo, 12 letras) |
| `canonico` | Sí | `true` si el nodo es parte de la historia del libro |
| `opciones` | Sí | Lista de opciones. Vacía solo si es un final |
| `final` | Solo en finales | `"canonico"`, `"bueno"`, `"agridulce"` o `"malo"` |
| `titulo_final` | Solo en finales | El nombre del final que sale grande en la pantalla final (ej. `"La hija perfecta"`) |
| `imagen` | No | Imagen de fondo, de `recursos/imagenes/` (ej. `"sotano.png"`). Si no tiene, se usa `casarosa.webp` |
| `fondo` | No | Fondo dibujado con código y animado, de `interfaz/fondos/` (ej. `"estudio_lluvioso"`). Si lo tiene, se usa en lugar de `imagen` |
| `espejo` | No | `true` voltea de izquierda a derecha el `fondo` dibujado. Se usa con el diseño `exploracion_derecha` para que la acción quede a la izquierda y el texto a la derecha |
| `diseno` | No | Cómo se ve la escena: un archivo de `interfaz/disenos/` (`"pink_palace"`, `"exploracion"`, `"exploracion_derecha"`, `"libreta"`, `"puerta"`). Si no tiene, `pink_palace` |
| `titulo_escena` | No | Título arriba del texto. Si no tiene, se usa el título del capítulo |
| `pregunta` | No | Lo que dice arriba de las opciones, acorde a la escena (ej. `"¿CÓMO LA ABRES?"`). Si no tiene, `"¿QUE DECIDES HACER?"` |
| `variantes` | No | Textos que reemplazan a `texto` si el jugador tiene un recuerdo: `[{"recuerdo": "conto_a_mama", "texto": "..."}]`. Se usa la primera que cumpla |
| `musica` | No | Pista de fondo de la escena: `"menu"`, `"aburrido"`, `"alegria"`, `"misterio"`, `"suspenso"`, `"peligro"`, `"triste"` u `"otro_mundo"`. Si no tiene, se usa la de su capítulo (`POR_CAPITULO` en `interfaz/musica.py`) |
| `mostrar_personaje` | No | `false` para ocultar a Coraline (solo en los diseños que la dibujan). Por defecto `true` |

### Límites para que quepa en pantalla

- Máximo **4 opciones** por nodo (`MAXIMO_OPCIONES` en `config.py`).
- Máximo **600 letras** de `texto` por nodo (`MAXIMO_LETRAS_TEXTO`). Si una escena es más larga, se parte en dos nodos con una sola opción "Continuar".
- El texto debe caber en los **renglones de su diseño** (unos 10 con 4 opciones). Depende del ancho de cada diseño, por eso el verificador lo mide con la fuente real.
- Todo nodo que no sea final debe tener **al menos una opción sin `requiere`**, para que el jugador nunca se quede atorado.

El verificador revisa los cuatro.

## Campos de una opción

| Campo | Obligatorio | Descripción |
|---|---|---|
| `texto` | Sí | Texto de la opción |
| `destino` | Sí | Nombre del nodo al que lleva |
| `canonica` | Sí | `true` si es la elección que sigue el libro |
| `requiere` | No | Condiciones para que la opción aparezca |
| `efectos` | No | Cambios al elegirla |
| `puente` | No | Una frase que se pone al principio del texto de la escena siguiente, para que tome en cuenta lo que eligió (ej. `"El gato bosteza y se aleja sin dejarse tocar."`). Se usa solo cuando el salto se siente brusco. El verificador revisa que la escena siga cabiendo con cada puente |

### `requiere`

```json
"requiere": {
  "objetos": ["piedra_con_agujero"],
  "estadisticas": { "valentia": 3 },
  "recuerdos": ["conto_a_mama"]
}
```

La opción solo aparece si Coraline tiene **todos** los objetos y **cada** estadística es mayor o igual al número indicado.

Si la opción depende de una estadística, su texto empieza con ella entre paréntesis, ej. `"(Gato 9) Mirar al gato y dejar que él ataque"`, para que el jugador vea que la desbloqueó con lo que decidió antes.

### `efectos`

```json
"efectos": {
  "agregar_objetos": ["llave_negra"],
  "quitar_objetos": ["vela"],
  "estadisticas": { "valentia": 1, "cordura": -2 },
  "recordar": ["conto_a_mama"]
}
```

`recordar` guarda un recuerdo en la partida (en pantalla sale "Coraline recordará esto"). Los recuerdos cambian escenas más adelante con `variantes`, abren opciones con `requiere.recuerdos`, cambian la ruta con una revisión (`"recuerdo"` en lugar de `"estadistica"` y `"minimo"`) y aparecen en la pantalla final si están en `recuerdos.EPILOGO`. El verificador avisa si se usa un recuerdo que ninguna opción guarda.

## Nodos con minijuego

Un nodo puede tener `"minijuego"` en lugar de opciones (`"opciones": []`). El jugador lee el texto, presiona "Aceptar el reto" y juega. El resultado lo manda a `exito` o a `fallo`, que tienen la misma forma que una opción (`destino` y `efectos`). Para que pueda volver a intentarlo, `fallo` puede apuntar al mismo nodo.

```json
"cap03_m01": {
  "texto": "La llave negra está helada...",
  "canonico": true,
  "imagen": "salon.jpg",
  "opciones": [],
  "minijuego": {
    "tipo": "arrastrar",
    "instruccion": "Arrastra la llave negra hasta la cerradura y suéltala ahí.",
    "tiempo": 15,
    "objeto": "llave",
    "zona": "cerradura",
    "exito": { "destino": "cap03_n03" },
    "fallo": { "destino": "cap03_m01", "efectos": { "estadisticas": { "cordura": -1 } } }
  }
}
```

| `tipo` | Campos propios |
|---|---|
| `clic` | `figura` (`"puerta"` u `"hoja"`), `cantidad` |
| `arrastrar` | `objeto` (`"llave"`, `"mantel"`, `"gato"`), `zona` (`"cerradura"`, `"pozo"`, `"otra_madre"`), `zona_se_mueve` (opcional) |
| `buscar` | `senuelos` (canicas falsas), `se_mueve` (la lleva una rata) |
| `esquivar` | `enemigo` (`"sombra"`, `"mano"`, `"otro_padre"`), `cantidad`, `persiguen` |
| `presionar` | `empuje` (qué tan fuerte empuja la otra madre) |
| `llave_puerta` | Ninguno. La puerta pequeña del salón de cerca, en pixel art; la llave pesa (sigue al mouse con retraso y se cuelga) y tiembla de frío cerca de la cerradura. Ajustes en `interfaz/minijuegos/llave_puerta.py` (`PESO`, `COLGADA`, `RADIO_CERRADURA`) |
| `taza_te` | Ninguno. La taza vista desde arriba, en pixel art; los 9 grumos de hojas están en `GRUMOS` dentro de `interfaz/minijuegos/taza_te.py` y al encontrarlos forman una mano |
| `recorrido` | Ninguno. Los cuartos, puertas y ventanas están en `CUARTOS` dentro de `interfaz/minijuegos/recorrido.py` (pixel art: cocina, pasillo y cuarto de Coraline; el último cuarto, el salón, solo tiene la puerta tallada sellada) |

Todos llevan `tipo`, `instruccion`, `tiempo`, `exito` y `fallo`. Los nodos de minijuego se nombran `capXX_mYY` y no cuentan como decisión.

## Nodos de revisión (consecuencias acumuladas)

Una revisión no se muestra: en cuanto el jugador llega a ella, el motor revisa una estadística y lo manda a un lado o a otro (`motor.resolver_revision`). Sirve para que una decisión arriesgada no dependa solo de ese clic, sino de todo lo que el jugador hizo antes.

```json
"cap10_e01": {
  "texto": "Revisión automática (no se muestra)...",
  "canonico": false,
  "opciones": [],
  "revision": {"estadistica": "confianza_gato", "minimo": 7, "si_cumple": "cap10_r19", "si_no": "final_padres_perdidos"}
}
```

| Revisión | Se llega al elegir | Estadística | Si cumple | Si no |
|---|---|---|---|---|
| `cap05_e01` | Rendirse y esperar | valentía ≥ 6 | `cap05_r26`: no puede quedarse quieta | `final_padres_perdidos` |
| `cap10_e01` | Buscar el pasillo sin sus padres | confianza del gato ≥ 7 | `cap10_r19`: el gato no la deja | `final_padres_perdidos` |
| `cap12_e01` | Perder el minijuego de la mano (-2 cordura) | cordura ≥ 4 | `cap12_r19`: segunda oportunidad | `final_la_mano` |
| `cap13_e01` | Enfrentar a la mano a escobazos | cordura ≥ 7 | `cap13_r20`: la ahuyenta y vuelve al plan | `final_la_mano` |
| `cap06_e01` | Adentrarse sola en la blancura | confianza del gato ≥ 4 | `cap06_r21`: el gato la trae de regreso | `final_niebla` |
| `cap11_e02` | Ganar el minijuego de la puerta | recuerdo `rechazo_a_los_ninos` (cap. 7) | `cap11_r19`: los niños tardan y la mano se cuela | `cap11_n05` (la ruta del libro) |

## Desenlace (final según lo acumulado)

Las opciones del final del cap. 13 llevan al nodo `desenlace` (en `finales.json`, con `"desenlace": true`). El motor elige el final con `motor.elegir_final()`:

| Condición | Final |
|---|---|
| cordura ≤ 2 | `final_pesadillas` (agridulce) |
| recuerdo `rechazo_a_los_ninos` | `final_fantasmas` (agridulce) |
| recuerdo `mama_le_creyo` y cordura ≥ 6 | `final_familia` (bueno) |
| cordura ≥ 8 y confianza del gato ≥ 9 | `final_bueno` |
| recuerdo `pidio_ver_circo` | `final_circo` (bueno) |
| cualquier otro caso | `final_canonico` |

Se revisan en ese orden (`if / elif / else`): el primero que se cumple es el final.

Los umbrales están en `juego/estadisticas.py`. La ruta del libro llega con cordura 6 y confianza del gato 9, así que termina en el final canónico.

## Qué cuenta como decisión

Una **decisión** es un nodo con 2 o más opciones. Una **decisión canónica** es una decisión cuyo nodo tiene `"canonico": true`.

Meta: **al menos 300 decisiones**, de las cuales **70 son canónicas**. No se usan nodos de una sola opción ("Continuar"): cada escena es una decisión. El verificador (`python -m herramientas.verificador`) las cuenta.
