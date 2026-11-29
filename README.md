# coraline-rpg

RPG de texto en Python con **pygame** basado en *Coraline* de Neil Gaiman: 300 decisiones, una ruta canónica de 70, bifurcaciones que regresan a la historia principal, inventario, estadísticas, varios finales, guardado de partida y animaciones (texto que se escribe solo, fundidos entre escenas).

Proyecto escolar con fines académicos. *Coraline* es obra de Neil Gaiman. Este proyecto no es oficial.

## Requisitos

- Python 3.10 o superior
- pygame-ce (se instala con `requirements.txt`)

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

## Cómo jugar

```bash
python main.py
```

| Tecla | Acción |
|---|---|
| Clic o 1-4 | Elegir opción |
| Clic o Espacio | Mostrar el texto completo |
| G | Guardar partida |
| I | Inventario y estadísticas |
| Esc | Volver al menú |
| Mouse / Espacio | Jugar los minijuegos |
| F11 | Cambiar entre pantalla completa y ventana |

El juego abre en pantalla completa: se dibuja en 1280×720 y se agranda a la pantalla sin deformarse. Para que abra en ventana, poner `PANTALLA_COMPLETA = False` en `config.py`.

## Cómo verificar la historia

```bash
python -m herramientas.verificador
```

También revisa que el texto de cada escena quepa en su diseño.

## Cómo probar una escena sin jugar desde el inicio

```bash
python -m herramientas.vista_previa cap08_n03             # abre el juego en esa escena
python -m herramientas.vista_previa cap08_n03 --captura   # guarda capturas/cap08_n03.png
```

## Diseños de escena

Cada escena elige cómo se ve con `"diseno"` en su nodo (por defecto `pink_palace`). Hoy existen `pink_palace`, `exploracion`, `exploracion_derecha` (los paneles a la derecha; con `"espejo": true` el fondo se voltea para que la acción quede a la izquierda; así están las escenas del fin del mundo y el estudio del cap. 6, todo el cap. 7, la cocina del cap. 8, la casa torcida y el mundo gris del cap. 9, el gato con la canica del cap. 10 y la bola de nieve del cap. 11), `libreta` (hoja de cuaderno, cap01_n03 y cap01_m01) y `puerta` (puerta tallada, cap01_n04 y cap01_n05). Cada diseño es un archivo en `interfaz/disenos/` y se arma con las piezas de `interfaz/piezas.py`: paneles que se ajustan solos al texto, opciones y barra de controles. Para crear uno nuevo, ver las instrucciones en `interfaz/disenos/__init__.py`. Cada diseño tiene un dueño y se edita solo; `piezas.py` es compartido, así que si se cambia hay que avisar.

## Escenas del capítulo 5

Todas usan el diseño `exploracion` y un fondo en pixel art de `interfaz/fondos/`, igual que los capítulos 1 al 4. Reutilizan a Coraline (impermeable y pijama), el gato, las vecinas, la mamá y la otra madre de `personajes.py`, y los cuartos de `cocina_sola`, `regreso_niebla`, `sala_actrices` y `despedida_otros`.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap05_n01` | `cena_sola` | La cocina de noche, Coraline en pijama cenando sola bajo el foco |
| `cap05_r01` | `jardin_noche` | La casona de noche, con viento; solo las ventanas de Coraline prendidas |
| `cap05_n02` | `recortes_vecinas` | Las vecinas con su álbum y recortes de periódico; nadie le hace caso a Coraline |
| `cap05_r02` | `te_actrices` | (reutilizado del cap. 2) El té con las vecinas |
| `cap05_n03`, `cap05_r03`, `cap05_r04` | `espejo_pasillo` | El pasillo de la casa y el gato sentado frente al espejo |
| `cap05_n04` | `espejo_padres` | Los papás pálidos dentro del espejo; el papá escribe AYÚDANOS con el dedo |
| `cap05_n05` | `valentia_gato` | El cuarto de noche, el teléfono, el gato en la cama y el recuerdo de las avispas |
| `cap05_n06`, `cap05_r05` | `bienvenida_otra_madre` | La otra madre con los brazos abiertos; el gato le susurra desde el rincón |

En `personajes.py` se agregó la pose `"brazos_abiertos"` de la otra madre; las poses que ya existían no cambiaron.

## Escenas del capítulo 6

Igual que el capítulo 5: diseño `exploracion` y un fondo en pixel art de `interfaz/fondos/`. Cada rama usa el fondo de su escena canónica.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap06_n01`, `cap06_r01` | `cuarto_manana` | El otro cuarto de mañana: sol por la ventana, cama deshecha y el armario abierto con la ropa nueva; Coraline en pijama |
| `cap06_n02`, `cap06_r02` | `fin_del_mundo` | Detrás de la casa rosa los árboles se vuelven dibujos a medio hacer y todo se borra en blanco; Coraline y el gato |
| `cap06_n03`, `cap06_r03` | `estudio_otro_padre` | El otro padre sentado detrás de un escritorio vacío, susurrando; libros sin título y una ventana que solo muestra blanco |
| `cap06_n04`, `cap06_r04` | `espejo_otra_madre` | Pasillo lila con un espejo de cuerpo entero; la otra madre ofrece juegos (avión, rompecabezas, pelota) en una burbuja |
| `cap06_n05`, `cap06_r05` | `escarabajo_espejo` | El mismo pasillo con luz rojiza: la otra madre se come un escarabajo y el espejo está abierto como puerta a un hueco negro |

En `personajes.py` se agregaron la pose `"escarabajo"` de la otra madre (con `mano_escarabajo`) y la pose `"quieto"` del otro padre; las poses que ya existían no cambiaron.

## Escenas de las ramas de los capítulos 4, 5 y 6

Antes, las ramas de estos capítulos repetían el fondo de su escena canónica (por ejemplo, las cuatro ramas del jardín usaban `exterior_gato`). Ahora cada rama tiene su propia puesta en escena. Cuando la rama pasa en el mismo lugar que la canónica, se reutiliza ese cuarto con otra composición (otra luz, otras posiciones, un acercamiento o un detalle nuevo); cuando pasa en otro lugar, el fondo es nuevo. Todos usan el diseño `exploracion` y los personajes de `personajes.py`, igual que los capítulos 1 al 6. En los JSON solo cambió el campo `"fondo"` de esas ramas: los textos, opciones, destinos, `diseno` y `espejo` siguen igual. `cap05_r01` (`jardin_noche`) y `cap05_r02` (`te_actrices`) ya tenían un fondo que les corresponde y se quedaron así.

Partes compartidas (nuevas, no cambian nada de lo que ya existía):

| Archivo | Qué tiene |
|---|---|
| `detalles_ramas.py` | Globos de diálogo y de pensamiento, letras de pixel de 3 × 5, marcas (enojo, sorpresa, gotita, aplausos, ondas, corazón), acercamientos (`camara`, `acercar`), desenfoque, `luz()` (la de `pintura.brillo` guardada para lo que se mueve), Coraline en bata y la silueta punteada del gato |
| `teatro_ramas.py` | Los perros del teatro (todos juntos, con ojos que brillan o volteados) y Coraline sentada en una butaca |
| `mundo_blanco.py` | El cielo, el pasto, la blancura y la casa rosa completa para las ramas del fin del mundo |
| `estudio_ramas.py` | El estudio del otro padre armado para sus ramas |

Las ramas del fin del mundo y del estudio usan `"espejo": true` (como `cap06_n02` y `cap06_n03`): se dibujan con la acción a la derecha y no llevan letras, porque se voltean.

### Capítulo 4

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap04_r01` | `jardin_pintado` | La casa de `exterior_gato` más brillante, como recién pintada; Coraline sigue de largo y el gato brinca por el muro |
| `cap04_r07` | `orilla_jardin` | Flores con ojitos que voltean a verla; al fondo el jardín se desenfoca como dibujo sin terminar y el gato espera en la orilla |
| `cap04_r09` | `mano_nada` | Acercamiento: la mano de Coraline entra a lo borroso y se deshace; el gato la mira con lástima |
| `cap04_r08` | `gato_modales` | El gato en un pilar alto del muro dice «¡QUÉ MODALES!»; Coraline abajo, con la boca abierta |
| `cap04_r02` | `gato_nombres` | El gato le da la espalda y se aleja por el muro; nube con una etiqueta de nombre tachada |
| `cap04_r10` | `gato_advertencia` | La noche se enfría; el gato se lame la pata y en su nube la otra madre abraza un corazón que se parte |
| `cap04_r11` | `camino_teatro` | La entrada del departamento de las vecinas con su marquesina SPINK Y FORCIBLE; el gato trota junto a Coraline |
| `cap04_r03` | `escenario_coraline` | Coraline sola bajo un reflector en el escenario; los perros gruñen al mismo tiempo, con ojos rojos |
| `cap04_r12` | `escenario_aplausos` | Las actrices la toman de las manos de porcelana; los perros aplauden |
| `cap04_r13` | `escenario_sin_linea` | Sala a oscuras, globo vacío con un cursor, un perro tose «COF» |
| `cap04_r04` | `butaca_aplausos` | Acercamiento a las butacas: Coraline aplaude sin parar y el perro de junto le ofrece chocolates |
| `cap04_r14` | `chocolate_nada` | Más cerca: el chocolate se deshace en motitas; el perro espera |
| `cap04_r15` | `funcion_eterna` | Una flecha gira sin fin alrededor del escenario; el perro dice PARA SIEMPRE y Coraline va hacia la SALIDA |
| `cap04_r16` | `perros_miran` | Todos los perros voltean hacia la puerta de atrás; en una butaca, la silueta punteada del gato que no está |
| `cap04_r05` | `cena_botones` | La otra madre le acaricia el pelo; en la mesa, la cena y la cajita de botones abierta |
| `cap04_r17` | `aguja_cerca` | De cerca: la mano de Coraline con la aguja, el «pinchazo» y la cajita sobre el mantel |
| `cap04_r19` | `cajita_completa` | La mano sale vacía del bolsillo; la cajita vuelve a estar completa y brilla |
| `cap04_r23` | `cocina_todo_vuelve` | La cocina roja, la sombra enorme de la otra madre en la pared, «TÚ TAMBIÉN» y Coraline corriendo |
| `cap04_r18` | `cajita_acerca` | La cara de la otra madre de cerca, «¿DOLER?», y la cajita que se acerca a la pantalla |
| `cap04_r06` | `ladrillos_palido` | El salón de verdad de noche; detrás de la puerta, ladrillos y unos dedos pálidos que se asoman |
| `cap04_r20` | `rayitas_ladrillo` | De cerca: cuatro rayitas en un ladrillo y la mano con la llave negra |
| `cap04_r21` | `taza_fria` | La cocina de verdad al anochecer; la taza de café fría y Coraline llamando «¿MAMÁ?» «¿PAPÁ?» |
| `cap04_r22` | `computadora_papa` | La computadora del papá con «CORALINE, ¿YA VISTE DÓNDE...» y el cursor parpadeando |

### Capítulo 5

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap05_r07` | `pozo_noche` | El prado de `jardin_pozo` de noche, el pozo negrísimo y una lechuza que ulula |
| `cap05_r22` | `pozo_sin_eco` | El pozo visto desde arriba; los nombres MAMÁ y PAPÁ bajan, se encogen y no regresan |
| `cap05_r08` | `spink_bata` | La señorita Spink en bata y gorro de dormir; detrás, los perros gruñen |
| `cap05_r09` | `spink_bostezo` | Spink bosteza con la mano en la perilla y se imagina a los papás en el cine |
| `cap05_r23` | `galleta_escalera` | La puerta cerrada con naricitas de perro abajo; Coraline sube sola con la galleta dura |
| `cap05_r10` | `lectura_recorte` | Coraline lee el recorte en voz alta; las vecinas aplauden y lloran |
| `cap05_r12` | `segunda_taza` | Coraline deja la taza y se va; las vecinas siguen platicando entre ellas |
| `cap05_r11` | `te_advertencia` | La lámpara titubea, Spink advierte el peligro y Forcible sirve más té |
| `cap05_r13` | `taza_volteada` | Forcible, pálida, con la taza boca abajo (en un círculo de acercamiento) y palmaditas en la mano |
| `cap05_r03` | `escoba_gato` | Coraline con la escoba; las huellitas del gato que volvió al espejo |
| `cap05_r14` | `gato_mira_espejo` | El gato grande voltea al espejo y luego a Coraline |
| `cap05_r15` | `espejo_sabana` | El espejo tapado con una sábana; «TOC» desde adentro |
| `cap05_r24` | `sabana_jalon` | La sábana cae y en el vidrio aparece «CORALINE...» |
| `cap05_r04` | `reflejo_coraline` | El espejo de cerca: solo su reflejo, despeinada y con los ojos rojos; nudillos rojos |
| `cap05_r16` | `vaho_espejo` | «VOY POR USTEDES» escrito en el vaho, que se borra letra por letra |
| `cap05_r25` | `corazon_vaho` | Un corazoncito se dibuja en el vaho y se borra |
| `cap05_r17` | `abrigo_bolsa` | El abrigo del papá en el perchero y la bolsa de la mamá en una silla |
| `cap05_r18` | `lista_super` | La lista con la letra de la mamá: LECHE, PAN, GUANTES VERDES |
| `cap05_r05` | `madre_burla` | La otra madre se ríe tapándose la boca; en su nube, los papás se van con maletas |
| `cap05_r19` | `puerta_cuarto_sola` | La sonrisa enorme de la otra madre y la puerta del otro cuarto que se abre sola |
| `cap05_r21` | `encerrada_cuarto` | El otro cuarto de noche, Coraline tapada en la cama y el «CLIC» de la llave |
| `cap05_r20` | `gato_sombra` | Sobre un ropero, solo los ojos del gato que dicen que no; nube: juegos sí, gritos no |

### Capítulo 6

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap06_r01` | `bata_piedra` | El cuarto de mañana; Coraline con su bata verde y la piedra en la mano |
| `cap06_r06` | `armario_piedra` | La ropa nueva vista por la piedra: trapos grises con agujeros |
| `cap06_r08` | `cajita_baul` | El baúl visto por la piedra: juguetes grises y una cajita con candadito |
| `cap06_r07` | `desayuno_una` | La otra cocina vacía con el desayuno servido para una y el jugo helado |
| `cap06_r09` | `plato_limpio` | El plato demasiado limpio y la cara de Coraline con un sabor raro |
| `cap06_r02` | `gato_se_borra` | El gato camina solo hacia la blancura y se borra |
| `cap06_r10` | `gato_vuelta` | Una isla de mundo con la casa; el gato se asoma por la otra esquina |
| `cap06_r11` | `gato_lamiendo` | El gato se lame la pata; en su nube, la puerta cerrada con un botón |
| `cap06_r23` | `regreso_casa_gato` | Coraline y el gato regresan juntos hacia la casa |
| `cap06_r03` | `padre_llora` | El otro padre se tapa la cara; sus botones brillan como lágrimas |
| `cap06_r12` | `padre_disco` | Su voz como disco rayado; luego un ojo cerrado y una flecha al rincón |
| `cap06_r14` | `padre_sin_cuerda` | El otro padre gris, con una llave de cuerda que se detiene |
| `cap06_r13` | `padre_hecho` | Costuras en el otro padre; en su nube, una aguja lo cose |
| `cap06_r04` | `escondidas` | Coraline detrás de un sillón; la otra madre cuenta 8, 9, 10 justo detrás de ella |
| `cap06_r15` | `madre_juegos` | Los juegos giran alrededor de la otra madre, con una coronita |
| `cap06_r16` | `adivinanzas` | La otra madre contesta antes de que Coraline termine; venita de enojo |
| `cap06_r17` | `pared_lisa` | Pared lisa donde estaba la puerta; «¡DIEZ!» y una sombra larga |
| `cap06_r05` | `dedos_largos` | Los dedos largos agarran la manga; en un círculo, la patita de escarabajo |
| `cap06_r18` | `mordida_cera` | Coraline muerde la mano, que suelta polvito |
| `cap06_r19` | `llamar_gato` | Coraline grita al gato; solo está su silueta punteada |
| `cap06_r20` | `espejo_puerta` | El espejo abierto como puerta, el hueco húmedo y la mano en la espalda |

## Escenas del capítulo 7

Todo pasa en el hueco detrás del espejo. `hueco_espejo.py` tiene las partes que comparten las cinco escenas: el hueco (`dibujar_hueco`) y los tres niños fantasma (`dibujar_fantasma`: `"capa"`, `"cofia"` y `"pequeno"`). Cada rama usa el fondo de su escena canónica.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap07_n01`, `cap07_r01` | `hueco_espejo` | Coraline encerrada en un hueco de tablas con una pared de vidrio; una mano pálida le roza la mano y del otro lado pasa la sombra de la otra madre |
| `cap07_n02`, `cap07_r02` | `ninos_fantasma` | Los tres niños fantasma flotan alrededor de Coraline y su luz llena la oscuridad |
| `cap07_n03`, `cap07_r03` | `almas_perdidas` | El fantasma de capa piensa en sus almas: tres canicas de vidrio en una nube |
| `cap07_n04`, `cap07_r04` | `advertencia_fantasmas` | Los fantasmas se apagan y se prenden; Coraline recuerda a su papá y las avispas (la nube de `valentia_gato`) |
| `cap07_n05`, `cap07_r05` | `beso_fantasma` | Coraline dormida sobre su suéter con la piedra tibia en la mano; el fantasma pequeño le da un beso y le susurra que mire por la piedra |

## Escenas del capítulo 8

Cada rama usa el fondo de su escena canónica. La cocina es la de `otra_cocina` (cap. 3), el cuarto el de `otro_cuarto` (cap. 3) y el teatro el de `teatro_vecinas` (cap. 4).

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap08_n01`, `cap08_r01` | `desayuno_otra_madre` | El desayuno increíble (hot cakes, chocolate, jugo); a la otra madre le brillan los botones de emoción |
| `cap08_n02`, `cap08_r02` | `trato_juego` | La otra madre jura con la mano en alto; en una nube, una balanza: los papás y las almas contra dos botones, aguja e hilo |
| `cap08_m01` | `caja_juguetes` | Coraline voltea la caja de juguetes: las canicas salen rodando por el tapete y la piedra se mece colgada de su cordón |
| `cap08_n03`, `cap08_r03` | `vista_piedra` | Desde los ojos de Coraline: el tapete de cerca y la piedra en su mano. Por el agujero todo se ve gris (como es de verdad) menos la canica, que arde como brasa; la piedra recorre el tapete hasta encontrarla |
| `cap08_n04` | `telarana_canica` | De cerca y a oscuras: la mano de Coraline se acerca a la canica de la telaraña, duda y vuelve; detrás se asoma la criatura y su brazo también va por la canica. La telaraña tiembla, las orillas laten como corazón y al final se le abren los ojos a la criatura (ciclo de 10 s) |
| `cap08_r04` | `teatro_abandonado` | El teatro oscuro y con telarañas; la segunda canica pegada en una telaraña enorme y una criatura pálida de dos cuerpos en el escenario |
| `cap08_n05`, `cap08_r05` | `huida_teatro` | Coraline corre con las dos canicas; los perros la miran con ojos rojos y una voz fantasma le grita que huya |

## Escenas del capítulo 9

Cada rama usa el fondo de su escena canónica. `sotano.py` tiene las partes que comparten las escenas del sótano y el minijuego: el cuarto, la escalera (`punto_escalera`) y lo que queda del otro padre (`dibujar_padre_derretido`).

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap09_n01`, `cap09_r01` | `casa_torcida` | La casa rosa (la de `exterior_gato`) medio destenida y ondulando; la otra madre con los brazos cruzados ofrece una pista con corazoncitos |
| `cap09_n02`, `cap09_r02` | `pasillo_sotano` | El pasillo lila vacío; Coraline silba (notitas chuecas) y al fondo la puerta del sótano entreabierta |
| `cap09_n03`, `cap09_r03` | `sotano` | Sótano de piedra húmeda con botellas rotas, pan con moho y un foco que se mece; un montón de cortinas que respira y un pie pálido |
| `cap09_n04`, `cap09_r04` | `padre_derretido` | El otro padre hecho una masa blanca; Coraline le acaricia la cabeza y se le cae un botón |
| `cap09_m01` | `sotano_cazando` | La masa de pie, tanteando a ciegas; Coraline quieta a media escalera |
| `cap09_n05`, `cap09_r05` | `mundo_gris` | Afuera todo es gris, con árboles de papel; lo único con color es la lucecita de valor en el pecho de Coraline |

En `personajes.py` se agregó la pose `"brazos_cruzados"` de la otra madre.

## Escenas del capítulo 10

Cada rama usa el fondo de su escena canónica. `atico_otro.py` tiene las partes que comparten las escenas del ático: el ático del cap. 2 (`atico_ratones`) teñido de morado, con papel despegado, telarañas, cachivaches y la trampilla (`crear_cuarto`), la neblina verdosa de especias podridas, los ojos rojos y las ratas que corren. `escalera_otra.py` tiene la escalera de la otra casa (`dibujar_escalera`) y a Coraline sentada abrazándose las rodillas (`dibujar_coraline_sentada`), que también se usa en los caps. 12 y 13.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap10_n01`, `cap10_r01` | `atico_voz` | Coraline acaba de subir por la trampilla; desde lo oscuro una voz susurra (rizos pálidos) y le ofrece burbujas con mundos nuevos amarradas con hilitos; ojos rojos en la oscuridad |
| `cap10_m01` | `atico_ratas` | El ático a oscuras lleno de ratas que corren por el piso, las cajas y la viga (lo que se ve por la piedra en el minijuego `buscar`) |
| `cap10_n02`, `cap10_r02` | `hombre_ratas` | El otro anciano hecho de ratas, con ojos de botón y bigote de colas: se desarma y se vuelve a armar. Coraline con la piedra en el ojo; en un círculo, lo que ve por la piedra: la rata grande junto a la puerta con la canica que brilla como estrella |
| `cap10_n03`, `cap10_r03` | `escalera_otra` | La escalera lila de la otra casa: la rata baja corriendo con la canica, Coraline sentada con los ojos cerrados y una nubecita de tristeza; al final, dos ojos azules y un "cof" |
| `cap10_n04`, `cap10_r04` | `gato_canica` (con `espejo`) | El descanso de la escalera alumbrado por la canica a los pies de Coraline; el gato satisfecho con la rata colgando de la boca; corazoncitos |
| `cap10_n05` | `casa_carboncillo` | La casa rosa convertida en un dibujo a carboncillo que "hierve"; solo Coraline, con el gato en brazos, tiene color y empuja la puerta dibujada |

## Escenas del capítulo 11

`salon_otro.py` tiene el salón de la otra madre (papel color vino, chimenea con repisa, la puerta pequeña cerrada, con ladrillos o con el pasillo), el fuego, la bola de nieve con los papás (`dibujar_bola_nieve`) y a Coraline con el gato en brazos.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap11_n01`, `cap11_r01` | `salon_reclamo` | La otra madre de brazos cruzados, molesta: un bicho tachado en su burbuja y marcas de enojo; el gato le bufa |
| `cap11_n02`, `cap11_r02` | `bola_nieve` (con `espejo`) | La chimenea de cerca y la bola de nieve con los papás que agitan las manos; Coraline le da la espalda y mira la puerta con ladrillos, con una gotita de nervios |
| `cap11_n03`, `cap11_r03` | `puerta_pasillo` | La otra madre con la llave colgando de los dedos junto a la puerta abierta al pasillo oscuro; sale aire frío; Coraline con el gato y una chispa de "ahora o nunca" |
| `cap11_m01` | `salon_gato` | El salón con la puerta abierta y la luz que tiembla (la otra madre y el gato los dibuja el minijuego `arrastrar`) |
| `cap11_n04`, `cap11_r04` | `aranazo_huida` | El pasillo frío visto de lado: al fondo la otra madre con el gato en la cara (rayones y grito en zigzag); Coraline corre con la bola de nieve y echa vaho |
| `cap11_m02` | `puerta_empuje` | El salón de verdad (`salon_puerta`, cap. 1) de noche, con luz fría en el centro, donde el minijuego `presionar` dibuja la puerta |
| `cap11_n05`, `cap11_r05` | `manos_fantasma` | Coraline empuja la puerta; por la rendija se asoman los dedos de la otra madre; los tres niños fantasma (`hueco_espejo`) la atraviesan, la puerta se cierra de golpe y la escena tiembla (ciclo de 6 s) |

## Escenas del capítulo 12

Ya es el mundo de verdad: se reutilizan el salón (`salon_puerta`), el cuarto (`valentia_gato`) y los niños fantasma (`hueco_espejo`), cada uno con otra composición.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap12_n01`, `cap12_r01` | `despertar_sillon` | El salón de tarde con un rayo de sol; Coraline hecha bolita en el sillón de flores de la abuela y la mamá que la despierta |
| `cap12_n02`, `cap12_r02` | `bolsillos_vacios` | Desde arriba, la colcha de parches con las tres canicas, la piedra y la llave negra; las manos de Coraline agitan la bola de nieve vacía |
| `cap12_n03`, `cap12_r03` | `picnic_prado` | El sueño: un prado de verano con picnic y los tres niños, ahora con color y sonriendo; la niña de la cofia advierte con la mano blanca y un "!" |
| `cap12_n04`, `cap12_r04` | `algo_bajo_muebles` | El salón de noche: puntitas de dedos bajo el sofá, "tic tic" en el piso y un bulto que avanza bajo el tapete; Coraline con un signo de pregunta |
| `cap12_n05`, `cap12_r05` | `mano_noche` | El cuarto de noche: Coraline acostada fingiendo dormir, con la llave junto al cuello; la mano corre por el piso, se detiene a escuchar y sigue (ciclo de 8 s) |
| `cap12_m01` | `mano_cobija` | La cobija de noche vista desde arriba, con la sombra de la ventana y la llave en medio (la mano la dibuja el minijuego `esquivar`) |

## Escenas del capítulo 13

`jardin_pozo.py` tiene el prado detrás de la casa (cielo de tarde o de atardecer, la cancha de tenis vieja, un árbol grande, la casa a lo lejos), el pozo (`"abierto"`, `"mantel"` o `"tablas"`), el mantel, las tacitas y el pasto alto que se mece.

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap13_n01`, `cap13_r01` | `plan_picnic` | La cocina de verdad (`cocina_sola`, cap. 3) de día; la mamá le da el mantel viejo, Coraline carga las tacitas, en la mesa las muñecas y el cordel; una nube muestra el plan |
| `cap13_m01` | `pozo_jardin` | El pozo visto desde arriba en el pasto, justo donde el minijuego `arrastrar` espera el mantel |
| `cap13_n02`, `cap13_r02` | `te_pozo` | El mantel sobre el pozo con las tacitas; Coraline sentada con dos muñecas canta (notitas); en el pasto alto brilla una uña roja |
| `cap13_n03`, `cap13_r03` | `mano_cae` | El pozo de cerca: la mano salta desde el pasto hacia la llave que cuelga del cordel, el mantel cede y se hunde con las tacitas (ciclo de 7 s) |
| `cap13_n04`, `cap13_r04` | `pozo_tablas` | Atardecer: el pozo tapado con tablas, el eco "pum" del fondo, luciérnagas y Coraline que vuelve a la casa rosa con las luces prendidas |
| `cap13_n05`, `cap13_r05` | `invitacion_circo` | Mañana de escuela junto a la escalera de afuera: el anciano del ático (`atico_ratones`) levanta la invitación, los ratones desfilan por el barandal con banderitas y Coraline lleva su mochila |

En `personajes.py` se agregaron las ratas negras de ojos rojos (`dibujar_rata_negra`), el gato cargado en brazos (`dibujar_gato_en_brazos`), Coraline con los ojos cerrados (`sprite_coraline_ojos_cerrados`) y la mano de la otra madre (`dibujar_mano_otra_madre`). En `salon_otro.dibujar_bola_nieve` la bola puede ir vacía (`con_papas=False`) y en `escalera_otra.dibujar_coraline_sentada` Coraline puede tener los ojos abiertos. Lo que ya existía no cambió.

## Escenas de las ramas de los capítulos 11, 12 y 13

Igual que en los capítulos anteriores: antes, las ramas repetían el fondo de su escena canónica (por ejemplo, las cuatro ramas del salón usaban `salon_reclamo` y las cuatro del picnic `picnic_prado`), y `cap13_r07` y `cap13_r09` usaban `puerta_vecinas` del cap. 2. Ahora cada una de las 54 ramas tiene su propia puesta en escena: cuando pasa en el mismo lugar que la canónica se reutiliza ese cuarto con otra composición (acercamientos, otra luz, otras posiciones, un detalle nuevo); cuando pasa en otro lugar el fondo es nuevo (la recámara de los papás, la ventana al jardín de noche, la puerta abierta de las vecinas, el patio de la escuela...). En los JSON solo cambió el campo `"fondo"` de esas ramas: textos, opciones, destinos, `diseno` y `espejo` siguen igual. Las ramas con `"espejo": true` (`cap11_r02`, `r09` y `r10`) se dibujan con la acción a la derecha y sin letras, como `cap11_n02`.

Partes compartidas (nuevas, no cambian nada de lo que ya existía):

| Archivo | Qué tiene |
|---|---|
| `salon_otro_ramas.py` | El salón de la otra madre ya pintado, su brazo de dedos larguísimos (agarra, tamborilea o se abre), el gato en pleno salto con las uñas por delante, la otra madre "como es de verdad" (altísima, flaca como insecto, con el pelo que se mueve solo), las canicas y los recuadros de acercamiento |
| `casa_ramas.py` | El papá de verdad de cuerpo entero (suéter verde, lentes; poses `"normal"`, `"brazos_cruzados"`, `"levanta"` y agachado con linterna), el salón de tarde, de noche y de mañana, el cuarto de noche, el prado del sueño (también al atardecer), los niños ya libres, las ratoneras y los "JA" de risa |
| `pozo_ramas.py` | El prado y el claro del pozo tapado a distintas horas (atardecer, anochecer, noche con estrellas), la llave con su cordel, Coraline con el brazo estirado, las compañeras de la escuela (el sprite de Coraline con otro pelo y otro impermeable) y las piedras grandes |

### Capítulo 11

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap11_r01` | `tiempo_acabado` | Más de cerca: la otra madre golpea el piso con la punta del zapato ("TAP"); en su burbuja, un reloj de arena vacío y un dedo: una sola oportunidad |
| `cap11_r06` | `sin_regalos` | La esquina de la chimenea; la mano de dedos largos tamborilea en la repisa; burbuja con un regalo tachado |
| `cap11_r08` | `junto_bola` | Muy de cerca: los dedos tamborilean junto a la bola de nieve con los papás; en un recuadro, Coraline aparta la vista con una gotita |
| `cap11_r07` | `canica_hambrienta` | Luz rojiza; Coraline levanta una canica que brilla; rayas punteadas de los botones a la canica y "ESAS SON MÍAS" |
| `cap11_r02` | `madre_delante` (con `espejo`) | La otra madre se planta delante de la chimenea con los brazos abiertos; la bola apenas se asoma; sonrisa tensa y Coraline con el brazo a medio levantar |
| `cap11_r09` | `risa_tonteria` (con `espejo`) | Se ríe demasiado fuerte (se sacude, ondas y zigzags); Coraline piensa en la llave entrando en la cerradura |
| `cap11_r10` | `mirada_larga` (con `espejo`) | La cara de la otra madre en grande, dudando ("..."); su sonrisa vuelve y saca la llave; Coraline sonríe en un recuadro |
| `cap11_r03` | `tesoro_brazo` | El brazo larguísimo agarra a Coraline de la muñeca; el gato salta solo hacia la cara de la otra madre; "¿ADÓNDE VAS, TESORO?" |
| `cap11_r11` | `patada_instante` | Acercamiento a las piernas: la patada (estrellita) en la espinilla, los dedos que se abren y el gato que ya va en el aire |
| `cap11_r12` | `unas_por_delante` | Coraline grita "¡GATO!" desde abajo; el gato vuela con las uñas por delante a la cara de la otra madre |
| `cap11_r04` | `como_rayo` | El pasillo frío: el gato pasa como rayo en primer plano; la luz de la puerta se vuelve rojiza y el grito es más oscuro |
| `cap11_r13` | `esa_cara` | La puerta grande al fondo y la otra madre como insecto, encorvada, con el pelo vivo y los botones que buscan |
| `cap11_r14` | `chillido_perdiste` | "¡PERDISTE!"; la otra madre-insecto se lanza con los brazos estirados; el chillido hace temblar la pantalla |
| `cap11_r05` | `rendija_unas` | De cerca: dedos con uñas rojas agarrados de la orilla de la puerta; las manos de los fantasmas empujan con Coraline |
| `cap11_r15` | `abrazo_helado` | Los fantasmas le aprietan los hombros y se desvanecen subiendo; luego un "TOC" del otro lado |
| `cap11_r16` | `oreja_puerta` | Coraline con la oreja en la puerta; rasguitos de muchos dedos que se apagan y luego tres puntitos de silencio |
| `cap11_r17` | `piedra_rendija` | Por la piedra (como `vista_piedra`): la mano gris y seca como hoja y, atrás, solo dos botones flotando; fuera del agujero los dedos se ven blancos |

### Capítulo 12

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap12_r01` | `sueno_raro` | Coraline cuenta todo desde el sillón (puerta, botón, espejo en su nube); los papás se ríen ("JA") y el papá piensa en la pizza congelada |
| `cap12_r06` | `canica_tibia` | El papá levanta una canica al rayo de sol (brilla cálida, ondas de calor); Coraline estira la mano para quitársela |
| `cap12_r07` | `frente_fiebre` | La mamá le toca la frente (termómetro); el papá piensa en cocinar (gorro de chef, olla con corazones); un corazón late sobre Coraline |
| `cap12_r08` | `carcajada` | Luz dorada; el papá ofendido de brazos cruzados ("HMF"); la mamá y Coraline se ríen |
| `cap12_r02` | `unas_madera` | El cuarto de noche; Coraline abre el cajón de su cómoda, donde brilla la llave; "TIC" de uñas por el piso |
| `cap12_r09` | `ningun_lugar` | Tres viñetas (colchón, zapato, libro): en cada una se asoman dedos blancos y una X tacha el escondite |
| `cap12_r10` | `marca_palma` | De mañana, sobre la colcha: la mano de Coraline se abre y tiene marcada la forma de la llave |
| `cap12_r03` | `flor_cofia` | Más de cerca en el prado: la niña de la cofia le pone una flor en el pelo; nube con una balanza chueca |
| `cap12_r11` | `enganala` | El niño de la capa explica: en su nube, la otra madre con guantes de box y Coraline que guiña con la llave escondida |
| `cap12_r12` | `final_prado` | El prado sin mantel hasta el horizonte, que se vuelve luz; los niños, de espaldas, miran hacia allá |
| `cap12_r13` | `transparentes` | El prado al atardecer; los niños suben y se borran ("TEN CUIDADO"); Coraline dice adiós con la mano |
| `cap12_r04` | `linterna_sofa` | El papá en cuatro patas alumbra debajo del sofá: polvo y un calcetín; Coraline piensa en un ratón tachado |
| `cap12_r14` | `trampa_vacia` | La cocina de noche a ras del piso: la ratonera cerrada, vacía y rayada; la notita "FUMIGADOR MAÑANA" |
| `cap12_r15` | `trampa_volteada` | De mañana: la trampa boca abajo con el queso encima, como burla; Coraline con una venita de coraje |
| `cap12_r16` | `soldaditos` | Diez trampas volteadas en fila que "marchan"; Coraline suspira |
| `cap12_r05` | `bajo_cama` | La mano se mete corriendo bajo la cama; entra la luz del pasillo y las sombras de los papás que llegan corriendo |
| `cap12_r17` | `cabecera_papas` | La recámara de los papás (`recamara_papas`, cap. 1): Coraline en medio con los ojos abiertos y dedos que tamborilean en la cabecera ("TAC") |
| `cap12_r18` | `luz_prendida` | La misma recámara con la lámpara prendida: los papás sentados con signos de pregunta; Coraline decidida |

En `casa_ramas.py` se dibujó al papá de verdad de cuerpo entero, porque antes solo salía de espaldas, en el espejo o acostado.

### Capítulo 13

| Nodo | Fondo | Qué se ve |
|---|---|---|
| `cap13_r01` | `tapa_basura` | La cocina de día, de cerca: la tapa del bote de basura se levanta sola ("CRRR") y se asoman dedos |
| `cap13_r06` | `tierra_mueve` | Desde la ventana del cuarto, de noche: junto a los rosales la tierra salta y se asoman dedos; el reflejo de Coraline en el vidrio |
| `cap13_r08` | `llave_perilla` | De mañana: la llave cuelga de la perilla de su cuarto; Coraline dormida en el piso |
| `cap13_r07` | `spink_seria` | La puerta de las vecinas abierta con luz cálida; la señorita Spink, seria: "ESTO NO, LINDA" |
| `cap13_r09` | `lugar_hondo` | La sala de las actrices: la señorita Forcible da su consejo ("MUY HONDO...") y Coraline piensa en el pozo |
| `cap13_r02` | `tacita_pie` | Más de cerca: una tacita se tambalea en la orilla del mantel y un corazón late fuerte |
| `cap13_r10` | `mas_te` | "¿MÁS TÉ?" con un pastelito en alto; en el pasto, una fila que avanza de puntitas |
| `cap13_r11` | `tic_pasto` | Una nube tapa el sol; no se ve nada, pero salen "TIC" del pasto, del lado de la casa |
| `cap13_r12` | `tacita_arma` | De cerca: Coraline levanta una tacita de plástico como espada, con chispitas de valor |
| `cap13_r03` | `cordel_tenso` | La mano cuelga sobre el pozo abierto aferrada al cordel; Coraline jala, echada para atrás |
| `cap13_r13` | `al_borde` | Desde arriba y muy de cerca: el aro de piedras, la oscuridad, la mano allá abajo y los guantes que resbalan |
| `cap13_r14` | `patada_bota` | Coraline tirada en el pasto con la bota en alto; la mano, la llave y las tacitas caen y se encogen en lo oscuro |
| `cap13_r04` | `respira_tranquila` | El claro al anochecer; Coraline sentada junto al pozo tapado, respirando tranquila |
| `cap13_r15` | `tres_piedras` | Dos piedras ya sobre las tablas; Coraline carga la tercera sobre la cabeza |
| `cap13_r16` | `adios_pozo` | "ADIÓS"; del pozo solo salen tres puntitos de silencio |
| `cap13_r17` | `estrellas_piedra` | De noche, con estrellas; en grande, la piedra con agujero muestra una estrella brillante y de verdad |
| `cap13_r05` | `ocho_en_punto` | Coraline de salida con su mochila; el anciano piensa en un reloj a las ocho, la luna y un ratón con banderita |
| `cap13_r18` | `lo_que_saben` | Muy de cerca: el ratón le susurra al anciano; en su nube, Coraline con una estrella y la puerta con candado y corazón |
| `cap13_r19` | `escuela_circo` | El patio de la escuela: Coraline cuenta lo del circo a tres compañeras que no le creen; ella sonríe igual |

## Estructura

```
main.py                 Ventana y ciclo principal de pygame            (Persona A)
config.py               Tamaño de ventana, colores, rutas, límites     (compartido)
juego/                  Lógica, sin pygame
  motor.py              Carga la historia y avanza entre nodos         (Persona A)
  partida.py            Estado de la partida, guardar y cargar         (Persona A)
  inventario.py         Objetos de Coraline                            (Persona B)
  estadisticas.py       Valentía, cordura, confianza del gato          (Persona B)
interfaz/               Todo lo que usa pygame
  dibujo.py             Texto en renglones, botones, imágenes          (Persona B)
  animaciones.py        Máquina de escribir y fundido                  (Persona A)
  pantalla_menu.py      Menú principal                                 (Persona B)
  pantalla_juego.py     Flujo de la escena: clics, teclas, elegir      (Persona A)
  piezas.py             Paneles, texto, opciones y controles           (compartido)
  disenos/              Un archivo por diseño de escena                (cada uno su dueño)
  fondos/               Fondos en pixel art dibujados con código       (cada uno su dueño)
  pantalla_inventario.py  Panel de objetos y estadísticas              (Persona B)
  pantalla_final.py     Pantalla de final                              (Persona B)
  pantalla_minijuego.py Instrucciones, minijuego y resultado           (Persona A)
  figuras.py            Llave, gato, mano... dibujados con código      (Persona B)
  minijuegos/           clic, arrastrar, buscar, esquivar, presionar   (Persona B)
historia/
  cap01.json - cap06.json                                              (Persona A)
  cap07.json - cap13.json                                              (Persona B)
  finales.json                                                         (Persona B)
recursos/               Imágenes, fuentes y sonidos (con licencia libre)
herramientas/
  verificador.py        Cuenta decisiones y busca nodos rotos          (Persona B)
  vista_previa.py       Abre el juego directo en una escena            (compartido)
partidas/               Partidas guardadas (no se suben al repo)
docs/
  formato_nodo.md       Cómo se escribe un nodo de la historia
```

## Minijuegos

En momentos clave de la historia, en lugar de opciones aparece un reto. Ganar o perder cambia lo que pasa después.

| Tipo | Cómo se juega | Dónde |
|---|---|---|
| Recorrer la casa (`recorrido`) | Pixel art: cuarto por cuarto, tocar todas las puertas y ventanas; Coraline camina hacia lo que tocas. Termina en la puerta tallada del salón | Cap. 1 (contar puertas) |
| Abrir la puerta (`llave_puerta`) | Pixel art: la puerta pequeña de cerca; arrastrar la llave helada hasta la cerradura. Pesa (va lenta y se cuelga) y tiembla de frío cerca de la puerta; si se suelta lejos, se cae | Cap. 3 (la llave) |
| Leer las hojas (`taza_te`) | Pixel art: la taza vista desde arriba con el té dando vueltas; encontrar los 9 grumos de hojas entre las motitas. Al final forman una mano | Cap. 2 (hojas de té) |
| Explorar (`clic`) | Encontrar y hacer clic en todas las figuras antes de que se acabe el tiempo | Sin usar por ahora |
| Arrastrar (`arrastrar`) | Llevar un objeto con el mouse hasta su lugar | Cap. 11 (gato), cap. 13 (mantel) |
| Buscar con la piedra (`canicas_piedra`) | Pixel art: el tapete del otro cuarto visto desde arriba, a oscuras. El mouse es la piedra: solo por su agujero hay luz y la canica del alma arde como brasa. Cada canica falsa quita 3 segundos y queda tachada | Cap. 8 |
| Buscar con la piedra (`buscar`) | La pantalla está a oscuras; el mouse es la piedra y solo a través de ella brilla la canica verdadera | Cap. 10 |
| Sube sin que te oiga (`escalera_sotano`) | Pixel art: el sótano. Mantener Espacio o el clic para subir la escalera; cuando el otro padre se detiene a escuchar hay que soltar. Si te oye, se lanza y resbalas (3 vidas) | Cap. 9 |
| Escapar (`esquivar`) | Guiar a Coraline con el mouse esquivando enemigos | Cap. 4 (sombras), cap. 12 (la mano) |
| Rápido (`presionar`) | Presionar Espacio muy rápido para cerrar la puerta | Cap. 11 |

## Créditos de recursos

Toda imagen, fuente o sonido en `recursos/` debe ser propio o de licencia libre, y se anota aquí con su autor y licencia. No se usan imágenes de la película. Las imágenes vienen de Wikimedia Commons; se recortaron a 16:9 y se les aplicó un filtro oscuro con tono morado para que combinen. Las figuras de los minijuegos (llave, gato, mano, etc.) están dibujadas con código en `interfaz/figuras.py`.

| Archivo | Original | Autor | Licencia |
|---|---|---|---|
| `casa.jpg` | [File:Pałac Schoena Muzeum w Sosnowcu Środuli.jpg](https://commons.wikimedia.org/wiki/File:Pa%C5%82ac_Schoena_Muzeum_w_Sosnowcu_%C5%9Aroduli.jpg) | Krzysztof Popławski | CC BY 3.0 |
| `jardin.jpg` | [File:Castle Gerden (Celina Castle) K 08.jpg](https://commons.wikimedia.org/wiki/File:Castle_Gerden_(Celina_Castle)_K_08.jpg) | Mojmir Churavy | CC0 |
| `pozo.jpg` | [File:Old disused well near Myrstigen trail.jpg](https://commons.wikimedia.org/wiki/File:Old_disused_well_near_Myrstigen_trail.jpg) | W.carter | CC BY 4.0 |
| `salon.jpg` | [File:Living room and fireplace LCCN2014712833.jpg](https://commons.wikimedia.org/wiki/File:Living_room_and_fireplace_LCCN2014712833.jpg) | Bain News Service, publisher | Public domain |
| `pasillo.jpg` | [File:Window at the of the dark hallway at the old abandoned building.jpg](https://commons.wikimedia.org/wiki/File:Window_at_the_of_the_dark_hallway_at_the_old_abandoned_building.jpg) | Shixart1985 | CC BY 2.0 |
| `cocina.jpg` | [File:Colonial kitchen inside settler's cottage.jpg](https://commons.wikimedia.org/wiki/File:Colonial_kitchen_inside_settler%27s_cottage.jpg) | Pseudopanax at English Wikipedia | Public domain |
| `cuarto.jpg` | [File:Antique German farm toys (26585407360).jpg](https://commons.wikimedia.org/wiki/File:Antique_German_farm_toys_(26585407360).jpg) | Thomas Quine | CC BY 2.0 |
| `teatro.jpg` | [File:Monte Carlo Casino theatre interior 1878-79 - Leniaud 2003 p78.jpg](https://commons.wikimedia.org/wiki/File:Monte_Carlo_Casino_theatre_interior_1878-79_-_Leniaud_2003_p78.jpg) | Jean Gilletta / Charles Garnier | Public domain |
| `niebla.jpg` | [File:Solitary tree in dense fog.jpg](https://commons.wikimedia.org/wiki/File:Solitary_tree_in_dense_fog.jpg) | Mar Mkrtchyan | CC0 |
| `espejo.jpg` | [File:Salvage One Antique Store (4363928867).jpg](https://commons.wikimedia.org/wiki/File:Salvage_One_Antique_Store_(4363928867).jpg) | David Hilowitz from San Antonio, USA | CC BY 2.0 |
| `sotano.jpg` | [File:Dickensian interior of the wine vault (27496046772).jpg](https://commons.wikimedia.org/wiki/File:Dickensian_interior_of_the_wine_vault_(27496046772).jpg) | shankar s. from Dubai, united arab emirates | CC BY 2.0 |
| `atico.jpg` | [File:Flickr - Infrogmation - AtticRoofBackVent.jpg](https://commons.wikimedia.org/wiki/File:Flickr_-_Infrogmation_-_AtticRoofBackVent.jpg) | Infrogmation of New Orleans from New Orleans | CC BY 2.0 |
| `prado.jpg` | [File:August, 2008. Flower meadow (lousewort, paintbrush, lupine, arnica, etc) (49449297baa2456391697715183f59d1).JPG](https://commons.wikimedia.org/wiki/File:August,_2008._Flower_meadow_(lousewort,_paintbrush,_lupine,_arnica,_etc)_(49449297baa2456391697715183f59d1).JPG) | Steve Redman (MORA) | Public domain |
| `noche.jpg` | [File:Romantic Morning Athmosphere (153899393).jpeg](https://commons.wikimedia.org/wiki/File:Romantic_Morning_Athmosphere_(153899393).jpeg) | Florian S | CC BY 3.0 |
