# Black Museum — Reporte técnico

**Proyecto final · Programación en Python**

| | |
|---|---|
| **Integrantes** | Emiliano Alejandro Santos González · Julián Emmanuel Hernández · _(agregar al resto del equipo)_ |
| **Grupo** | _(llenar)_ |
| **Modalidad** | En equipo (mínimo 300 decisiones) |
| **Lenguaje** | Python 3.10 o más nuevo |
| **Repositorio** | https://github.com/santosEmiliano/Python-BlackMirror-Narrative-Game |
| **Fecha de entrega** | 30 de noviembre de 2026 |

## 1. De qué trata el juego

*Black Museum* es un juego narrativo de decisiones basado en tres episodios de *Black Mirror*. El jugador recibe una invitación anónima a un museo que solo abre de noche. Con una audioguía puesta recorre tres exhibiciones y decide por sus protagonistas: el primer ministro al que le exigen algo humillante en televisión (*El rescate*), el conductor que secuestra a un empleado de una red social (*La llamada*) y el chico al que chantajean con un video (*Número desconocido*).

Al terminar las tres salas descubre que nunca fue ellos: cada decisión quedó programada como un mensaje a sus teléfonos, para el día siguiente. Lo que haga con eso en la última sala decide uno de los tres finales del juego.

**Inicio del juego (criterio 2.1).** La primera pantalla (nodo `M000`) muestra un aviso de contenido, presenta la situación (la invitación que llegó a las 03:12 a un teléfono que nunca le das a nadie) y le pide su nombre al jugador, que es el protagonista: el visitante del museo. Antes de cada sala, el curador presenta a quien el jugador va a guiar y su problema.

## 2. Cómo se ejecuta

```
pip install -r requirements.txt     (solo para la ventana; es opcional)
python jugar.py
```

No hace falta un ejecutable: el juego se corre con Python. Si `pygame-ce` está instalado se abre una ventana con ilustraciones, sonido y cinemáticas; si no, se juega completo en la terminal. Todos los pasos, controles y problemas comunes están en `INSTRUCCIONES.txt`.

## 3. Estructura del proyecto

| Ruta | Qué contiene |
|---|---|
| `jugar.py` | Punto de entrada: lee los argumentos y elige ventana o terminal |
| `juego/motor.py` | Las reglas: recorre el árbol, muestra nodos, pide decisiones y aplica consecuencias |
| `juego/partida.py` | El estado del jugador: karma, marcas, decisiones tomadas y puntos de control |
| `juego/historia.py` | Carga el árbol (`historia.json`) y evalúa las condiciones de cada opción |
| `juego/interfaz.py` | Clase abstracta con lo que el motor necesita de una pantalla |
| `juego/terminal.py` | Interfaz de terminal, con cuenta regresiva real y validación de entradas |
| `juego/grafica/` | Interfaz en ventana (pygame): menú, escenas, cinemáticas, sonidos |
| `juego/reportes.py` | Informes de capítulo, registro de órdenes, noticias y recorrido |
| `juego/progreso.py` | Lo que se recuerda entre partidas: finales descubiertos y partidas terminadas |
| `historia/*.md` | La historia escrita: un archivo por capítulo, con todos los nodos y opciones |
| `historia/historia.json` | El árbol que lee el juego, generado a partir de los `.md` |
| `herramientas/arbol.py` | Valida el árbol, cuenta decisiones y genera el JSON y el visor HTML |
| `herramientas/demo_rutas.py` | Juega tres partidas solo, con estilos distintos, y compara los resultados |
| `arbol_de_decisiones.html` | Visor interactivo del árbol completo |
| `tests/test_motor.py` | 34 pruebas automáticas del motor sobre la historia real |

## 4. Cómo funciona

### 4.1 La historia como datos

La historia no está escrita dentro de `if`s: vive en archivos de texto (`historia/*.md`) con un formato sencillo. Cada **nodo** es una escena con un ID, una hora y un lugar; cada línea que empieza con `>` es una **opción**, con su destino, el cambio de karma, la consecuencia y sus condiciones:

```
## L001B | 11:24 | Auto, frente a las oficinas de Smithereen
@tiempo 10
...
> Cargarla -> L002 | -0.5 | Cárgala. | =g Cargaste la pistola. ... | canon
> Dejarla descargada -> L002 | +0.25 | Déjala descargada. | =g ... | +pistola_vacia
> Cerrar la guantera sin tocar nada -> L002 | 0 | … | =m ... | silencio +pistola_vacia
```

`herramientas/arbol.py` lee esos archivos, comprueba que no haya destinos rotos, nodos sin salida ni nodos inalcanzables, y genera `historia.json`. Así se pudieron escribir 340 decisiones sin tocar el código del motor.

### 4.2 El ciclo principal

`Motor.jugar()` (`juego/motor.py:40`) es un `while True` que toma el nodo actual, lo procesa y salta al siguiente hasta llegar a un final del juego. `_procesar()` (`juego/motor.py:49`) hace, en orden:

1. Guarda una "foto" del estado si el nodo tiene opciones, para poder reintentar desde ahí.
2. Muestra el texto. Cada línea puede tener una condición, así que la misma escena cambia según lo que el jugador hizo antes.
3. Si el nodo es un fallo («SUJETO PERDIDO»), registra el costo y regresa al último punto de control.
4. Si es un final, cierra el capítulo o el juego.
5. Si no, filtra las opciones cuya condición se cumple y le pide al jugador que elija.

### 4.3 Estado del jugador

`Partida` (`juego/partida.py:50`) guarda todo lo que se acumula:

- **`karma`** (0 a 5 estrellas): cuánto confían en el jugador las personas a las que guía. Decide el final del juego.
- **`marcas`**: un conjunto con decisiones previas (`pistola_vacia`, `jane_sabe`, `fin_rescate`…). Las condiciones como `si:!pistola_vacia&k<=1.4` las revisan horas después.
- **`decisiones`**: el registro de cada elección, con el tiempo que tardó el jugador. Se usa en los informes y en la sala final.
- **`fotos`**: puntos de control para los reintentos.

### 4.4 Una interfaz, dos pantallas

El motor no sabe si está en una ventana o en una terminal: solo llama métodos de la clase abstracta `Interfaz` (`juego/interfaz.py`). `InterfazTerminal` y `InterfazGrafica` la implementan. Por eso el mismo juego corre igual en los dos modos y las pruebas usan una interfaz falsa que elige sola.

### 4.5 Estructuras de programación usadas

| Estructura | Dónde | Para qué |
|---|---|---|
| Variables de estado | `juego/partida.py:50-65` (`karma`, `marcas`, `decisiones`, `fotos`) | Guardar lo que decidió el jugador y usarlo después |
| `if / elif / else` | `juego/motor.py:64-88` (`_procesar`), `juego/historia.py:18-31` (`cumple`) | Decidir qué pasa en cada nodo y si una opción está disponible |
| `match-case` | `juego/motor.py:144-153` (`_pedir_entrada`) | Elegir qué dato pedir: nombre, invitado o contraseña |
| `elif` encadenado | `juego/grafica/menu.py:140-158` (opciones), `juego/grafica/interfaz_grafica.py:351-363` (alertas) | Menús y tipos de mensaje |
| `while` | `juego/motor.py:42` (ciclo del juego), `juego/terminal.py:163` (repetir hasta opción válida), `juego/grafica/__init__.py:20` (volver a jugar) | Repetir el juego, los menús y la validación |
| `for` | `juego/motor.py:83` (saltos), `juego/reportes.py:23-33` (registro de órdenes) | Recorrer opciones, líneas y decisiones |
| Funciones y clases | `Motor`, `Partida`, `Historia`, `Progreso`, `InterfazTerminal`, `InterfazGrafica`, `Menu` | Separar reglas, estado, datos y pantallas |
| Manejo de errores | `jugar.py:50` (`KeyboardInterrupt`, `EOFError`), `juego/progreso.py:20-26` (archivo dañado) | Que el juego no se rompa |
| Diccionarios y conjuntos | `juego/historia.py:41-42`, `juego/reportes.py:76` (`BLOQUES`) | Buscar nodos por ID y despachar bloques de texto |

### 4.6 Validación de datos

- **Terminal:** `_indice_valido()` (`juego/terminal.py:156`) solo acepta un número dentro del rango. Si el jugador escribe letras, nada o un número fuera de rango, `_elegir_sin_tiempo()` (`juego/terminal.py:162`) muestra «Opción no válida. Escribe un número del 1 al N.» y vuelve a pedirlo. Con cuenta regresiva, las teclas que no son números se ignoran.
- **Nombre:** `_pedir_no_vacio()` (`juego/motor.py:155`) no deja avanzar con el nombre vacío.
- **Contraseña:** `_pedir_contrasena()` (`juego/motor.py:162`) acepta «cállate y baila» sin importar acentos ni mayúsculas, y a los tres intentos fallidos da una pista.
- **Sí/no:** `pregunta()` (`juego/terminal.py:137`) repite la pregunta hasta recibir una respuesta válida.
- **Ventana:** solo se puede elegir con clic sobre un botón o con las teclas 1 a 9 que tengan opción.
- **Archivos guardados:** si el progreso o las opciones están dañados, se ignoran y el juego empieza limpio.

Prueba hecha en la terminal: al escribir `abc`, `99` y `-1` en un menú de 3 opciones, el juego mostró el aviso tres veces y siguió esperando sin fallar.

## 5. Árbol de decisiones y rutas

| Parte | Decisiones | Opciones | Finales | Fallos |
|---|---|---|---|---|
| Museo y sala final | 34 | 101 | 3 | 0 |
| El rescate | 98 | 271 | 15 | 9 |
| La llamada | 100 | 266 | 22 | 5 |
| Número desconocido | 108 | 297 | 19 | 11 |
| **Total** | **340** | **935** | **59** | **25** |

Una **decisión** es un momento en que el jugador elige entre dos o más opciones. El conteo lo hace `python herramientas/arbol.py` cada vez que se ejecuta. Todas las decisiones muestran al menos dos opciones, y se verificó con 500 partidas al azar que nunca aparece un menú con una sola opción.

**Dónde ver el árbol:**

- `arbol_de_decisiones.html`: el árbol completo, nodo por nodo, con el texto y las opciones de cada uno. Se abre con doble clic y funciona sin internet. El botón «Línea original» resalta el camino del episodio.
- `docs/esquema/`: el esquema en imágenes, una general y una por capítulo con sus rutas y finales.

### Esquema general

![Esquema general](esquema/0_general.png)

### Capítulo 1 · El rescate

![El rescate](esquema/1_rescate.png)

### Capítulo 2 · La llamada

![La llamada](esquema/2_llamada.png)

### Capítulo 3 · Número desconocido

![Número desconocido](esquema/3_numero.png)

### Visor del árbol completo

![Visor del árbol](esquema/4_visor_arbol.png)

## 6. Demostración de rutas

`python herramientas/demo_rutas.py` juega tres partidas completas sin intervención, cada una con un estilo, y compara los resultados. Salida real (también en `docs/demostracion_rutas.txt`):

| | Seguir la serie | Siempre amable | Siempre cruel |
|---|---|---|---|
| Decisiones tomadas | 105 | 71 | 67 |
| Final de *El rescate* | El himno nacional | La calle | Cuatro minutos |
| Final de *La llamada* | Smithereens | Nadie llamó a nadie | La cajuela |
| Final de *Número desconocido* | Shut Up and Dance | Antes que ellos | En tu lugar |
| Karma en la sala final | 2.50 | 5.00 | 0.00 |
| **Final del juego** | **Salida** | **Exposición** | **Ascenso** |

De los 122 nodos que recorre la partida que sigue la serie, la partida amable solo comparte 59: la historia que se cuenta es otra, con otros lugares, personajes y desenlaces.

### Ejemplo de consecuencia a largo plazo (Ruta A contra Ruta B)

En *La llamada*, a las 11:24 (nodo `L001B`), Chris abre la guantera y encuentra la pistola:

- **Ruta A — «Cargarla»:** a las 14:45 (nodo `L022`), con karma bajo aparecen opciones como disparar al suelo o dispararle a Jaden. A las 16:12 (nodo `L037`), si Jaden no confía en Chris, toma la pistola y el capítulo termina en **«Dispara»**.
- **Ruta B — «Dejarla descargada»:** se pone la marca `pistola_vacia` y esas opciones de disparo ya no aparecen. Cinco horas después, en el mismo nodo `L037`, el salto `@ir LE05B si:pistola_vacia` lleva al final **«Clic»**: la pistola no dispara. En la ruta del secuestro fingido, la opción «Enséñale que está vacía» solo existe en esta ruta.

Otros ejemplos: la puerta de *Número desconocido* no se abre hasta terminar los otros dos capítulos; el karma acumulado en las tres salas decide cuál de los tres finales se puede elegir; y en la segunda partida Kenny recibe como SMS las órdenes que el jugador dio en la primera.

## 7. Pruebas

`python -m unittest` ejecuta 34 pruebas sobre la historia real. Entre otras cosas comprueban que:

- Las tres líneas originales llegan a su final del episodio.
- 300 partidas al azar siempre terminan, el karma nunca se sale de 0 a 5 y se alcanzan los tres finales del juego.
- Los fallos regresan al punto de control y guardan su costo.
- Si se acaba el tiempo, se aplica la opción de silencio.
- La terminal ignora las entradas inválidas.
- Un archivo de progreso dañado no rompe el juego.

Resultado actual: `Ran 34 tests ... OK`.

## 8. Autoevaluación con la lista de cotejo

| No. | Criterio | Pts | Evidencia |
|---|---|---|---|
| 1.1 | Acceso al repositorio o archivo | 5 | ZIP en el Aula Virtual con el proyecto completo; repositorio en GitHub |
| 1.2 | Juego y código fuente completos | 5 | Código completo en `juego/`, `jugar.py`; instrucciones en `INSTRUCCIONES.txt` (el profesor confirmó que no se requiere ejecutable) |
| 1.3 | Esquema de rutas | 5 | `arbol_de_decisiones.html` (árbol completo) y `docs/esquema/*.png` (esquema general y por capítulo) |
| 2.1 | Introducción y contexto | 5 | Nodo `M000`: aviso, invitación, nombre del jugador; el curador presenta cada sala |
| 2.2 | Coherencia narrativa | 5 | Tres capítulos con informe al final de cada uno, sala final con revelaciones y tres finales; validado por `arbol.py` (sin nodos sin salida) |
| 2.3 | Claridad en opciones | 5 | Opciones numeradas 1 a N en la terminal; botones numerados en la ventana; aviso ante una opción inválida |
| 2.4 | Demostración y explicación técnica | 5 | Este reporte (sección 4), `herramientas/demo_rutas.py`, `docs/demostracion_rutas.txt`, código comentado |
| 3.1 | Mínimo 300 decisiones | 12 | **340 decisiones**, 935 opciones (`python herramientas/arbol.py`) |
| 3.2 | Al menos 2 opciones por decisión | 6 | Ninguna decisión tiene menos de 2 opciones visibles (verificado en 500 partidas) |
| 3.3 | Consecuencias reales | 6 | Sección 6: pistola cargada vs descargada (`L001B` → `L037`), tres partidas con finales distintos |
| 3.4 | Múltiples finales | 6 | 59 finales en total: 56 de capítulo y 3 del juego (Exposición, Salida, Ascenso) |
| 4.1 | Variables de estado | 6 | `juego/partida.py:50-65`: `karma`, `marcas`, `decisiones`, `fotos` |
| 4.2 | `if / elif / else` | 6 | `juego/motor.py:64-88`, `juego/historia.py:18-31` |
| 4.3 | Selección múltiple | 6 | `match-case` en `juego/motor.py:145`; `elif` encadenado en `juego/grafica/menu.py:140-158` |
| 4.4 | Funciones | 6 | `Motor._procesar`, `_decidir`, `_aplicar`, `_cerrar`; `reportes.informe_capitulo`; `Historia.cargar`… |
| 4.5 | Ciclos | 5 | `while True` en `juego/motor.py:42` y `juego/terminal.py:163`; volver a jugar en `juego/grafica/__init__.py:20` |
| 4.6 | Validación de datos | 6 | `juego/terminal.py:156-167`; probado con `abc`, `99` y `-1` |
| Extra | Multimedia | +5 | Ventana pygame con 52 ilustraciones (`assets/fondos/`), cinemáticas, sonidos sintetizados y menú |
