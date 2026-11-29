# Black Museum — propuesta de historia y árbol de decisiones

Este documento explica la historia completa del juego, sus reglas internas y cómo está armado el árbol. Los diálogos y todas las decisiones están en `historia/`; aquí está el mapa para entenderlos.

| Archivo | Para qué sirve |
|---|---|
| `docs/propuesta_historia.md` | Este documento: la historia explicada de principio a fin |
| `historia/00_museo.md` | Entrada al museo, vestíbulo entre salas, sala final y los tres finales del juego |
| `historia/01_rescate.md` | Capítulo 1, *El rescate* (The National Anthem) |
| `historia/02_llamada.md` | Capítulo 2, *La llamada* (Smithereens) |
| `historia/03_numero.md` | Capítulo 3, *Número desconocido* (Shut Up and Dance) |
| `arbol_de_decisiones.html` | Visor del árbol: se abre con doble clic en cualquier navegador, funciona sin internet |
| `historia/historia.json` | El mismo árbol en JSON, que es lo que va a leer el juego en Python |
| `herramientas/arbol.py` | Valida el árbol y regenera el JSON y el visor (`python3 herramientas/arbol.py`) |

Los `.md` de `historia/` se leen en cualquier editor o directamente en GitHub. El formato está en el apéndice A.

---

## 1. La historia en un párrafo

Alguien que te conoce te manda una invitación a un museo que solo abre de noche, instalado en una vieja central telefónica. Con una audioguía puesta, recorres tres exhibiciones «¿y si...?» basadas en tres episodios de Black Mirror y decides por sus protagonistas: el primer ministro al que le exigen tener sexo con un cerdo en directo, el conductor que secuestra a un becario para que el dueño de una red social lo escuche, el chico al que chantajean con un video. Al terminar descubres en la última sala que nunca fuiste ellos: cada decisión que tomaste quedó programada como un mensaje a sus teléfonos, y todo lo que viste todavía no ha pasado. Empieza a las 04:12. Tu cara quedó grabada mientras elegías, y ese registro es ahora tu secreto. Lo que hagas con él decide si expones a la organización, si te vas y te conviertes en su siguiente víctima, o si ocupas el lugar de la voz que te dio la bienvenida.

## 2. Lo que cree el jugador y lo que está pasando

| Lo que cree el jugador | Lo que está pasando |
|---|---|
| Es un juego dentro de un museo: «a partir de ahora, eres él» | Nunca fue ellos. Cada decisión es una orden que llega al teléfono del protagonista |
| Las exhibiciones recrean episodios del pasado | Son una simulación del día siguiente, hecha con los datos de cada persona. Las órdenes salen a las 04:12 |
| «SUJETO PERDIDO» es un *game over* con reintento | Cada fallo arrastra a una persona real como sujeto de respaldo. Algunos «fallos» eran gente soltando el teléfono |
| Las estrellas miden si juega bien o mal | Miden cuánto confiaban en su voz las personas a las que daba órdenes |
| Inés es otra visitante con miedo | Esa noche operaba el otro lado: Bloom, Jaden y el hombre del bosque. Lleva un año atrapada en el ciclo |
| La línea original es la versión «real» de cada episodio | Es el guion de la organización: lo que elige casi todo el mundo |
| La audioguía solo habla | Tiene cámara. Grabó su cara en cada decisión y midió cuánto tardaba |
| Alguien dirige todo esto | Nadie. Son los visitantes anteriores, un rato cada uno. El curador fue visitante hace un año |

## 3. Las reglas del mundo

La lógica interna es lo que más se va a revisar, así que estas son las reglas que la historia respeta en todas sus ramas.

1. **La organización no tiene jefe.** Es una cadena: cada visitante que termina el recorrido queda atrapado por su propio registro. Unos se van y luego los obligan a volver como «el otro lado» (Inés). Otro, uno al año, se queda como curador. Lo que la mantiene viva es el silencio de todos: **cállate y baila**.
2. **Por qué obedecen los protagonistas.** Cada uno tiene algo que perder y alguien se lo dejó claro antes de que empezara el día:
   - Callow recibe una foto de la princesa: «Si alguien se entera de que existe este número, ella muere».
   - A Chris le escribieron durante un mes: «Sabemos lo que mirabas a las 18:41 del 12 de marzo», que es el minuto del choque donde murió Tamsin.
   - A Kenny lo grabó la cámara de su laptop.
3. **Por qué necesitan visitantes, si pueden predecir a cualquiera.** También simulan al visitante. La revelación más fría de la sala final es «tu copia eligió lo mismo que tú casi siempre, y casi siempre más rápido. No te necesitábamos para saber qué harías. Te necesitábamos para que lo hicieras tú». La organización no fabrica predicciones. Fabrica cómplices.
4. **Por qué dejan que el jugador salve a la gente.** «No nos importa lo que elijas. Nos importa que elijas». Cualquier resultado les sirve: lo que buscan es el registro del visitante.
5. **La simulación.** Todo lo que ve el jugador es el día siguiente. Lo único que ya ocurrió es el secuestro de la princesa (a la una de la madrugada); por eso la cuarta pantalla de la sala final la muestra despierta. Por la misma razón, la cláusula 7 de los términos dice que las elecciones «no tienen efecto retroactivo»: tienen efecto hacia delante.
6. **Dos visitantes por noche.** Uno opera a los protagonistas y el otro opera el lado contrario. Esa noche el otro lado fue Inés. Lo peor que pasa en cada sala lo deciden dos desconocidos que no se lo dicen.
7. **Mayúsculas y minúsculas.** La organización escribe en MAYÚSCULAS; los visitantes, en minúsculas. Inés termina cada orden con «perdón». Esa firma aparece en el teléfono de Bloom, en el de Jaden, en lo que dice el hombre del bosque y en el último mensaje que recibió la hija de Hayley, que fue la primera víctima de Inés.
8. **Las tres operaciones son el mismo día.** Las tres se cruzan a las 16:00: mientras el país mira lo del primer ministro, nadie mira un banco de Didcot ni un auto en un campo de Hertfordshire. Las referencias cruzadas entre capítulos son neutrales o dependen de lo que el jugador ya decidió en el otro capítulo.
9. **La regla de la princesa.** El plan de Bloom (operado por Inés) es soltarla a las 15:30 en el puente del Milenio, como en el episodio. Solo cambia si el primer ministro **dice en voz alta que se niega** antes de esa hora. Entonces le llega a Bloom «cambio de planes. perdón» y la princesa muere, salvo que la policía tenga ya el teléfono de Bloom o que alguien la encuentre antes. Es la regla de «cállate» llevada a una decisión: hablar mata y callar salva.

## 4. Estructura de una partida

```
Invitación → Puerta del museo → Taquilla (Vera) → Términos → La pregunta del curador → Inés
        ↓
   VESTÍBULO ──► El rescate ──────────┐  (estas dos, en cualquier orden; al terminar cada una:
       ▲     ──► La llamada ──────────┤   informe, «Mensaje enviado: PALABRA» y vuelta al vestíbulo)
       │     ──► Número desconocido ──┤  (solo se abre al terminar las otras dos; antes: SIN SEÑAL)
       └──── Inés cambia tras cada sala ◄┘
        ↓ (después de las tres)
   La banca vacía, la audioguía de Inés con TU nombre
        ↓
   Cuarta puerta: CÁLLATE · Y · BAILA
        ↓
   SALA DE CONMUTACIÓN: revelaciones → dos últimos mensajes → veredicto por karma
        ↓
   Exposición (★ 3.5–5) · Salida (★ 1.5–3.4) · Ascenso (★ 0–1.4)
```

Una partida completa son entre 60 y 105 decisiones: la línea original de los tres capítulos es la más larga. Recorrer el árbol entero exige muchas partidas.

## 5. El museo

**Personajes**
- **El curador.** Voz de hombre, cálida, sin edad, siempre en el oído. En el final Ascenso se revela que el micrófono transforma la voz, y que puede ser cualquiera, también «alguien que te conoce». En Exposición resulta ser una maestra de química jubilada.
- **Vera, la taquillera.** Le vibra el teléfono debajo del mostrador y no lo mira. Es uno de los posibles sujetos que el jugador puede elegir en Ascenso.
- **Inés, la mujer del abrigo verde.** Le dice al jugador que no reintente nomás porque puede, y después de cada sala está peor. Tras la tercera desaparece; su audioguía queda en la banca con el mensaje «SUJETO PERDIDO. Asignando uno nuevo…» y el nombre del jugador.

**Decisiones de la entrada que pagan después:**

| Decisión | Dónde regresa |
|---|---|
| Leer los términos (cláusula 7) | Inés la menciona, y la sala final explica «no tenían efecto retroactivo» |
| La pregunta «¿Has visto algo terrible y no has apartado la mirada?» | Cuando el jugador aparta la vista de los mensajes en la sala final |
| Intentar irse en la puerta o en la taquilla | «Intentaste irte antes de entrar. Volviste» |
| Hablar con Inés, preguntarle si está bien, decirle lo del teléfono | Cambia lo que el curador cuenta de ella |
| Agarrar la audioguía de Inés | Vibra toda la tarde en el bolsillo en el final Salida |

## 6. Capítulo 1 · El rescate (*The National Anthem*)

**Sujeto:** Michael Callow, primer ministro. **Palabra final:** CÁLLATE. **98 decisiones, 15 finales, 9 fallos.**

**Arranque:** a las 04:12 suenan a la vez el teléfono rojo oficial y el personal. En el personal, una foto de la princesa Susannah atada y la regla del número. El prólogo decide qué sabe Jane, si se confiscan los teléfonos de la sala COBR y si Callow guarda la prueba de vida (un video con campanas de fondo que sirve en la ruta Caza).

| Ruta | De qué trata | Lo original |
|---|---|---|
| **S · Silencio** (contiene la línea original) | Aviso D, el montaje con Rod Senseless, la filtración, el dedo, la redada señuelo, Malaika, el ultimátum de Cairns | La renuncia: el cargo pasa a Cairns y la exigencia la hereda ella. En el minuto en que tarda en cancelar se ve lo que le habría hecho a Callow. Con el montaje aprobado, Callow «gana» pero queda en manos del número para siempre |
| **V · Verdad** | Hablarle al país, quitarle la audiencia al secuestrador (#ApagaLaTele) o sacar a la gente a buscarla | Usa el giro del episodio: la princesa estaba libre desde las 15:30 y nadie la vio porque todos miraban la tele. Si la gente sale a la calle, alguien la encuentra antes de las cuatro. También hay un linchamiento por error y un «¿lo hará?» en directo que cambia el destino de la princesa |
| **C · Caza** | Encontrar al secuestrador: el dedo era del propio Bloom, su ADN, su estudio | En el estudio de Bloom hay un teléfono con órdenes del **mismo número** que le escribe a Callow. El secuestrador también obedece |

**Finales:** El himno nacional (original) · Cuatro minutos · El doble · La silla vacía · Tenía razón · La primera ministra · La calle · Por si acaso · El artista · La ventana · Un disparo · El hombre que obedecía · La tercera amenaza · Semanas después · Silencio en el bolsillo (liberación).

**Fallos:** cinco son de enseñarle el número a alguien; otros tres son de la adaptación (culpar a otro país, filtrar la dirección y huir del estudio). El texto deja ver que la orden vino del propio número («Lo que te ordena el número no tiene sentido, pero lo haces»), y cada uno arrastra a esa persona como sujeto de respaldo. El sexto es de liberación: Callow rompe su teléfono porque el número se lo ordena, y la organización empieza a escribirle a Jane.

## 7. Capítulo 2 · La llamada (*Smithereens*)

**Sujeto:** Chris Gillhaney, conductor de una aplicación de viajes. **Palabra final:** Y. **100 decisiones, 22 finales, 5 fallos.**

**Arranque:** Chris en su grupo de duelo, frente a Hayley; luego el chat de un mes con el número, la caja de pastelería en la guantera y la decisión de cargar o no la pistola. Ese «¿la cargas?» define varios finales horas después. La capa nueva sobre el episodio es que **por el choque donde murió Tamsin cumple condena otro hombre, Daniel Pike**, y que el registro de Smithereen podría sacarlo.

| Ruta | De qué trata | Lo original |
|---|---|---|
| **E · Empresa** (contiene la línea original) | Penelope Wu, la policía, el negociador, Hayley, la llamada de Billy | La madre de Pike llama a la línea de la policía y pregunta si su hijo dice la verdad. Hayley puede llegar al cordón y pedir la pistola. La hija de Hayley recibía mensajes de un número desconocido que terminaban en «perdón» |
| **D · Directo** | Chris transmite el secuestro en vivo | Los espectadores se vuelven sus vigías, piden cosas y mandan regalos que valen dinero. A las 16:00 la audiencia se desploma porque todos se van a ver lo del primer ministro. La última espectadora es la madre de Tamsin |
| **J · Jaden** | Chris le quita la bolsa al rehén y habla con él | Jaden recibe órdenes **del mismo número**: «sube al auto gris. no preguntes. perdón». Los dos son peones de dos voces distintas. El mejor final es que ambos pongan el teléfono boca abajo |
| **A · Aliado** | Sin pistola: Jaden ayuda, y propone fingir el secuestro | Un secuestro falso con francotiradores reales. Billy sabía que era falso por los datos y llamó igual |

**Finales:** Smithereens (original) · Sin llamada · Manos vacías · La pistola en el trigo · Dispara · Clic · La encuesta · Cambio de canal · El fundador · Los dos teléfonos · Boca abajo · Hoy no · Era de mentira · De mentira · El volantazo · El trato · Hayley · Pantalla compartida · Delante · La cajuela · Nadie llamó a nadie (liberación) · Silencio en el trigo (liberación).

## 8. Capítulo 3 · Número desconocido (*Shut Up and Dance*)

**Sujeto:** Kenny, 19 años, ayudante de mesero. **Palabra final:** BAILA. **108 decisiones, 19 finales, 11 fallos.** Se juega siempre al último.

**Arranque:** el mensaje «TE HEMOS VISTO. ANOCHE.», la laptop, Lindsay pidiéndola prestada (Kenny se niega aunque el jugador le ordene prestarla, y es la primera pista de que esconde algo), el restaurante, la niña de la jirafa. El secreto de Kenny es el del episodio: lo grabaron mientras miraba imágenes de abuso infantil. **Se revela tarde y sin detalle**, y le da otro sentido a todo lo que el jugador hizo por ayudarlo, incluida la orden de la mañana de «borrar todo lo que hay en la laptop».

| Ruta | De qué trata | Lo original |
|---|---|---|
| **O · Obedecer** (contiene la línea original) | El auto de Georgina, Karen en la gasolinera, el banco a las 16:00, el dron, el bosque | Ver a los hijos de Hector por la ventana cuesta dos minutos, y por esos dos minutos le mandan a Penny el secreto de Hector. Al banco nadie lo mira porque todos miran lo del primer ministro |
| **B · Bosque** | Negarse a pelear, decir la verdad, derribar el dron, fingir la pelea | El hombre del bosque también recibe órdenes en minúsculas que terminan en «perdón» (Inés) |
| **P · Policía** | Confesar antes que ellos | La pregunta «¿dónde está la laptop?» castiga al jugador que mandó borrarla en la mañana |
| **A · Alianza** | Hector, Georgina y el hombre del casco confiesan a la vez a las 16:00, para enterrar sus secretos bajo la noticia del día | Si Kenny dice la verdad, la alianza se rompe |
| **R · Arrastrar** | Dar el nombre de otra persona para salir | Si das el nombre de Leah, ella sale corriendo del restaurante a hacer tu día. Al final Kenny recibe la misma invitación que recibió el jugador: «Alguien que te conoce pensó que te gustaría» |
| **K · Karen** | Contarle la verdad a una desconocida | — |

**Finales:** Shut Up and Dance (original) · Antes que ellos · La versión de Kenny · Todos a la vez · La mentira · Invitación · El otro gana · Dos que no · El dron · Ganar · Karen · La pistola en el mostrador · En una parada de autobús · La habitación 412 · En tu lugar · Arrastrar · Confeti (secreto, en dos variantes) · Nadie al otro lado (liberación).

## 9. La sala final

El orden de las revelaciones va de lo general a lo personal. Cada una se muestra antes de explicarse.

| Nodo | Qué pasa | Qué se revela |
|---|---|---|
| F001 | Cuatro pantallas: Callow dormido, Chris dormido, Kenny dormido con la luz de la cámara encendida… y la princesa atada y despierta | Algo no cuadra: duermen |
| F002 | «Casi nada ha pasado todavía. Era hoy. Empieza a las 04:12» | Era una simulación del día siguiente |
| F003 | En cada buró se encienden los mensajes programados: las frases que eligió el jugador (`@mostrar registro`) | Nunca fue ellos. Era la voz en sus teléfonos |
| F004 | «A Chris le escribieron treinta visitantes antes que tú. A ti te tocó el último día». El porcentaje de guion (`@mostrar guion`) | Hay muchos visitantes, y la línea original es el guion |
| F005 | Inés, el otro lado, el «perdón», la hija de Hayley | No estaba solo |
| F006 | La lista de personas arrastradas por cada fallo (`@mostrar perdidos`) | Reintentar tuvo costo |
| F007 | La cámara, sus tiempos reales de respuesta (`@mostrar camara`) y la copia simulada | Lo necesitaban para que lo hiciera él |
| F008 | «Ahora tú también tienes algo que esconder». Solo puede mandar **dos** mensajes más: ¿a quién no le escribe? | Su registro es su correa |
| F012–F014 | Los dos últimos mensajes, escritos sabiendo la verdad | Las decisiones con más peso del juego |
| F015 | «No medían si eras bueno. Medían cuánto confiaban en ti» | El karma era la confianza de los sujetos |

## 10. Los tres finales

- **Exposición (★ 3.5–5).** El curador le enseña a quien tiene karma alto el interruptor A TODOS: manda todo lo que hay en la sala a todos los que aparecen en ella. No existe una versión en la que solo salgan ellos. Si lo baja, nadie es secuestrado ni chantajeado al día siguiente, la princesa aparece a las 05:10 en el puente y lo que se emite a las cuatro es la cara del jugador. Las fotos de Jaden y el secreto de Kenny también salen. Un año después abre una exposición sobre el caso, con una sala con su nombre, y en la fila a alguien le vibra el teléfono. («Exposición» significa las dos cosas a propósito.)
- **Salida (★ 1.5–3.4).** Se va. Al día siguiente ve en las noticias, hora por hora, exactamente lo que decidió (`@mostrar noticias` arma el noticiero con los titulares de sus finales de capítulo). A las 23:58: «Mañana, 22:45. La banca del vestíbulo. En la taquilla hay un abrigo verde para ti». Va a ser la siguiente Inés.
- **Ascenso (★ 0–1.4).** Ocupa el lugar del curador y elige a quién le toca mañana: Inés, Vera o alguien que conozca de verdad (el juego le pide escribir un nombre real). Al día siguiente, a las 22:45, se acerca al micrófono, que convierte su voz en la de un hombre cálido y sin edad, y repite palabra por palabra el discurso con el que empezó el juego.

Con karma alto también se puede elegir Salida, y con karma medio, Ascenso. Hacia un final mejor no se puede subir; hacia uno peor sí se puede caer.

## 11. Pistas para la segunda partida

| Pista | Dónde | Qué significa al final |
|---|---|---|
| CENTRAL TELEFÓNICA · 1931 | Fachada del museo | Aquí se conectan las órdenes |
| «A partir de ahora, eres él» | Antes de cada sala | La mentira que el curador admite en F003 |
| Cláusula 7: «no tienen efecto retroactivo» | Términos (si se leen) | Las decisiones tienen efecto hacia delante |
| «No reintentes nomás porque puedes» | Inés, en la entrada | Reintentar arrastra a otra persona; dejarlo así es posible |
| El teléfono que vibra después de las decisiones | Los tres capítulos | Era la orden del jugador llegando |
| Kenny se niega a prestarle la laptop a Lindsay aunque el jugador lo ordene | N001B | Los sujetos tienen voluntad, y Kenny esconde algo |
| «Esta vez el mensaje no es una orden» | C018 | Hay dos voces en el mismo número |
| «corta. perdón», «16:00: cuélgate. perdón» | El teléfono de Bloom | Las órdenes en minúsculas son de un visitante; el perdón es de Inés |
| «sube al auto gris. no preguntes. perdón» | El teléfono de Jaden | Inés operaba a Jaden |
| «Me escriben en minúsculas y me piden perdón» | El hombre del bosque | Inés operaba al hombre del bosque |
| El último mensaje a la hija de Hayley: «perdón» | Finales de La llamada | La primera víctima de Inés |
| «Algunos mensajes vienen en minúsculas… cada noche, una distinta» | Chat de Chris | Hubo treinta visitantes antes |
| El rastreo de GCHQ: «una antigua central telefónica de 1931» | Ruta Caza | El número sale del museo |
| La invitación de Kenny en el final «Invitación» | Número desconocido | Arrastrar a otros te convierte en visitante |
| La audioguía de Inés con el nombre del jugador | Vestíbulo | El jugador es su reemplazo |
| La fecha en los encabezados (hoy en el museo, mañana en las salas) | El motor | Era el día siguiente |
| Los SMS en minúsculas que recibe Kenny (solo desde la segunda partida) | Número desconocido | Eran las decisiones del jugador |

## 12. Karma, temporizadores y silencio

- **Escala:** de 0 a 5 estrellas, empieza en 2.5. Bandas del PDF: alto 3.5–5, medio 1.5–3.4, bajo 0–1.4.
- **Asimetría:** un acto amable suma +0.25 o +0.5; uno cruel resta −0.5 o −1. La confianza tarda en ganarse y se pierde rápido. Las amabilidades sin costo no suman.
- **Opciones que dependen del karma** (lo pide el PDF): con karma alto aparecen opciones de ayuda (Jane entra al estudio, Jaden va solo por el agua y vuelve, Jaden sale primero pidiendo que no disparen, Leah te cubre, fingir la pelea para el dron…). Con karma bajo aparecen opciones crueles (decir que la periodista iba armada, ofrecer recompensa por Bloom vivo o muerto, disparar al suelo, apuntarle a la mujer del carrito, culpar a Lindsay…). Además, Cairns, Jaden y el curador cambian lo que dicen según el karma.
- **Temporizadores:** 50 decisiones tienen cuenta regresiva, justo donde el texto pone un reloj. Si se acaba el tiempo, se toma la opción marcada `silencio`, que casi siempre es no hacer nada. **El silencio también es una orden** y aparece en el registro como «…».
- **Simulación de 10,000 partidas por estilo** (karma al llegar al veredicto, ver apéndice B):

| Forma de jugar | Final |
|---|---|
| Elegir casi siempre lo más amable | Karma alto (Exposición o Salida, según lo que elija al final) |
| Elegir al azar | 30 % alto · 41 % medio · 28 % bajo |
| Seguir la línea original de los episodios | 54 % medio · 46 % bajo: lo deciden los dos últimos mensajes |
| Elegir casi siempre lo más cruel | Karma bajo: siempre Ascenso |

## 13. Qué cambia respecto al PDF, y por qué

| En el PDF | En la propuesta | Por qué |
|---|---|---|
| «Cada opción fue una orden enviada a sus teléfonos» | Cada opción **quedó programada** para las 04:12 del día siguiente | Las tres historias pasan el mismo día pero se juegan una después de otra; sin el salto temporal el horario no cuadra. Además le da al final algo que todavía se puede impedir |
| «SUJETO PERDIDO» como pista de que alguien controla todo | Además arrastra a una persona real, y en los fallos de liberación el jugador decide si reintenta | Convierte una mecánica de videojuego en un costo moral |
| Finales por karma | Igual, con la opción de caer a un final peor | El jugador sigue decidiendo en la última sala |
| Mapa de ramificaciones | Igual. El jugador ve las suyas y el visor `arbol_de_decisiones.html` muestra todas | — |
| Ventana gráfica como extra | Sin cambios; el árbol no depende de la interfaz | — |

Todo lo demás del PDF se conserva: las tres exhibiciones, la palabra al final de cada una en el orden CÁLLATE · Y · BAILA, la sala final y los tres finales.

## 14. Conteo de decisiones

Una decisión es un momento en que el jugador elige entre dos o más opciones. Lo cuenta `herramientas/arbol.py` cada vez que se ejecuta.

| Parte | Decisiones | Opciones | Finales | Fallos |
|---|---|---|---|---|
| Museo y sala final | 34 | 101 | 3 | 0 |
| El rescate | 98 | 271 | 15 | 9 |
| La llamada | 100 | 266 | 22 | 5 |
| Número desconocido | 108 | 297 | 19 | 11 |
| **Total** | **340** | **935** | **59** | **25** |

El PDF pide 300 (90 por capítulo y 30 entre museo y sala final). Las tres líneas originales están completas y el validador comprueba que cada una llega a su final canónico.

## 15. El motor en Python

El juego no necesita entender la historia: recorre `historia/historia.json` aplicando estas reglas. Está en la carpeta `juego/`, usa solo la biblioteca estándar y se inicia con `python jugar.py`. Las reglas viven en `juego/motor.py`; la terminal, en `juego/terminal.py`. Una ventana gráfica solo tendría que implementar la clase `Interfaz` de `juego/interfaz.py`.

1. **Estado:** nodo actual, karma (empieza en 2.5 y se limita a 0–5), conjunto de marcas, registro de órdenes y fotos del estado para los reintentos.
2. **Mostrar un nodo:** encabezado con la hora y el lugar, más la fecha (la de hoy en el museo y la de mañana en los capítulos, según `@dia`). Después, las líneas de texto cuya condición se cumpla, sustituyendo `{nombre}` e `{invitado}`.
3. **Decidir:** mostrar solo las opciones cuya condición se cumpla. Si el nodo tiene `tiempo`, correr una cuenta regresiva; si se acaba, aplicar la opción `silencio`. Al elegir, sumar el karma, poner las marcas, guardar en el registro `(hora del nodo, sujeto del capítulo, orden, segundos que tardó)` e ir al destino. Antes de entrar a cualquier nodo con opciones, guardar una foto del estado (marcas y karma).
4. **Saltos `ir`:** tomar el primero cuya condición se cumpla.
5. **Fallos (`fallo`):** mostrar «SUJETO PERDIDO. Asignando uno nuevo…» y guardar el `costo`. Si el nodo no tiene opciones, volver al punto de control restaurando su foto. Si tiene opciones (liberación), la opción `reintento` restaura la foto y la otra continúa. Las liberaciones ponen la marca `vio_liberacion`.
6. **Fin de capítulo (`fin` sin `final`):** mostrar el informe (regla 12) y «Mensaje enviado: PALABRA», guardar el título y el `titular`, poner `fin_<capítulo>` e ir a `M020`. Si el karma es de 1.4 o menos, poner también `bajo_<capítulo>`.
7. **`eco segunda_partida`:** si existe el archivo de partidas terminadas, en *Número desconocido* mostrar cada orden como SMS entrante en minúsculas antes del siguiente nodo.
8. **Bloques `@mostrar`** (se insertan donde esté `{bloque}`, o al final del texto):
   - `registro`: las órdenes enviadas, agrupadas por sujeto, con su hora.
   - `guion`: el porcentaje de decisiones que coincidieron con la opción `canon`.
   - `perdidos`: encabezado `SUJETOS PERDIDOS BAJO SU TURNO: N` y el `costo` de cada fallo que ocurrió.
   - `camara`: las tres decisiones más rápidas y la más lenta, con sus segundos.
   - `noticias`: los titulares de los finales de capítulo, ordenados por hora.
9. **Marcas que pone el motor:** `fin_rescate`, `fin_llamada`, `fin_numero`, `bajo_rescate`, `bajo_llamada`, `bajo_numero`, `vio_liberacion`, `sin_fallos`, `todo_canon`, `segunda_partida`.
10. **Entradas de texto (`entrada`):** `nombre` (M000), `contrasena` (M027, se acepta «cállate y baila» sin importar acentos ni mayúsculas) e `invitado` (F042).
11. **Al terminar** (nodo con `final`): escribir el archivo de partidas terminadas.
12. **Informe de capítulo:** usar las decisiones tomadas en ese capítulo. Encabezado `INFORME DEL SUJETO: <sujeto>`, resultado con el título del final y dos grupos: «DECISIONES QUE CAMBIARON TODO» (peso grande) y «LO QUE TAMBIÉN TUVO UN PRECIO» (peso mediano). La pantalla opcional de «ver todas» muestra cada decisión del capítulo, incluidas las pequeñas, con su orden y su consecuencia. Cierra con `CAMINOS NO TOMADOS` (un `???` por cada final de ese capítulo sin descubrir) y el porcentaje de historia descubierta.

## 16. Adaptación de la propuesta de Julián

Esta versión usa como base todo el trabajo de Santos: el marco, los personajes y la estructura se quedan. Encima se agregaron las historias y finales de Julián. Cuando algo ya existía con otro nombre, se conservó el de Santos.

| Propuesta de Julián | Dónde quedó | Tipo |
|---|---|---|
| Línea original en cada capítulo | Etiqueta `canon` de Santos | Ya existía |
| Reintentos como personas perdidas | `@costo` y bloque `perdidos` | Ya existía |
| Himno, Transmitir | «El himno nacional» | Ya existía |
| Himno, Resistir | «Tenía razón»: se agregó la caída del gobierno | Ajustado |
| Himno, Transmisión cancelada | «La calle»: se agregó la foto filtrada del estudio | Ajustado |
| Himno, Engañar | «Semanas después», nuevo, junto a «El doble» | Nuevo |
| Himno, escalera de tres amenazas | Nodos `RA01`, `RA02`, `RA0R` y final «La tercera amenaza» | Nuevo |
| Himno, karma bajo: detener a un inocente | Nodo `S021B` | Nuevo |
| Himno, fallos | `RF07`, `RF08` y `RF09` | Nuevo |
| Smithereens, Disparos | «Smithereens» | Ya existía |
| Smithereens, Silencio | Liberación `LF01` y «Nadie llamó a nadie» | Ajustado |
| Smithereens, La cajuela | Nodos `L007B` a `L007D` y final «La cajuela» | Nuevo |
| Smithereens, Viral | «Cambio de canal»: se agregó el meme y a Margaret Pike | Ajustado |
| Smithereens, Entregarse | «Manos vacías»: se agregó que Smithereen no cambia | Ajustado |
| Smithereens, karma alto: Jaden ayuda | «Delante» | Ya existía |
| Smithereens, karma bajo: herir a Jaden | Nodo `L022H` | Nuevo |
| Kenny, Trollface | «Shut Up and Dance» | Ya existía |
| Kenny, Sin contestar | Liberación `NF05` y «Nadie al otro lado» | Ya existía |
| Kenny, Confesar | «Antes que ellos» | Ya existía |
| Kenny, Sin pelea | «Dos que no» | Ya existía |
| Kenny, Arrastrar a Hector | Nodo `N023H` y final «Arrastrar» | Nuevo |
| Kenny, no llegar a tiempo | Fallo `NF11` | Nuevo |
| Kenny al final, con SIN SEÑAL | Condición en `M010` | Nuevo |
| Pistola con bala y detonador de confeti | `N028C`, `N029R`, `N029V`, `NE18` y `NE19` | Nuevo |
| Informe con las consecuencias | Campo `=g/=m/=p` y regla 12 del motor | Nuevo |
| Aviso de contenido | Inicio de `M000` | Nuevo |

**Regla del clímax de Kenny.** Dispararse, dispararle al otro y no disparar están disponibles en todas las partidas. La pistola solo tiene bala si el jugador terminó «El rescate» y «La llamada» con karma bajo, y sigue con karma bajo al apretar el gatillo. Con bala, el disparo mata: muere quien lo recibe, el detonador solo suelta confeti, arrestan al que sobrevive y el capítulo termina ahí. Sin bala hace clic y sigue la pelea de la serie. Si no dispara, también llega al final de la serie. Quien consigue el confeti va directo a Ascenso.

**Decisiones abiertas de la adaptación:**

- **Curador y Rolo:** se quedó el curador de Santos. Rolo Haynes no aparece, aunque estaba en la idea original.
- **Fidelidad al contexto inicial:** los mensajes secretos desde el arranque y Daniel Pike preso no están en la serie. Falta confirmar con el profesor si esto cumple su regla.

---

## Apéndice A · Formato de los archivos de historia

```
# Título del capítulo
@capitulo rescate          ← metadatos del capítulo, antes del primer nodo
@palabra CÁLLATE
@dia mañana
@inicio R000

## R001 | 04:12 | Dormitorio, Downing Street      ← ID | hora | lugar
@tiempo 12                                         ← cuenta regresiva en segundos
@marca jane_sabe                                   ← marcas que se ponen al entrar
Texto que se muestra siempre.
[si:jane_sabe] Texto que solo se muestra con esa marca.
[si:!dedo&k>=3.5] Sin la marca «dedo» y con karma de 3.5 o más.

> Texto de la opción -> R002 | +0.25 | Orden que recibe el sujeto. | =g Consecuencia para el informe. | canon silencio si:k>=3.5 +marca
```

- Campos de una opción, separados por ` | `: texto y destino, cambio de karma, orden enviada (`—` si no hay ninguna), consecuencia opcional y etiquetas.
- Consecuencia: empieza con `=g` (grande), `=m` (mediana) o `=p` (pequeña), seguida del texto que aparece en el informe. `arbol.py` cuenta cuántas hay en la columna «Informe».
- Etiquetas: `canon` (línea original del episodio), `silencio` (lo que pasa si se acaba el tiempo), `reintento` (vuelve al punto de control restaurando el estado), `si:condición` (la opción solo aparece si se cumple) y `+marca` (pone una marca).
- Atributos de nodo: `@ir DESTINO [si:condición]`, `@fallo PUNTO_DE_CONTROL`, `@liberacion`, `@costo texto`, `@fin Título`, `@titular texto`, `@final exposicion|salida|ascenso`, `@mostrar bloque`, `@entrada nombre|contrasena|invitado`.
- Las condiciones se combinan con `&`; `!` niega y `k` es el karma.

## Apéndice B · Cómo se comprobó

- `python -m unittest` ejecuta las pruebas del motor en `tests/`, sobre la historia real: las tres líneas originales, la puerta de Kenny, el clímax con la pistola, fallos y liberaciones, temporizadores, informes, bloques de la sala final, la segunda partida y 300 partidas completas al azar.
- `herramientas/arbol.py` avisa si una opción de capítulo se queda sin consecuencia para el informe. Las 834 tienen una.
- Tras la adaptación, una simulación de 64,000 partidas con las reglas del motor no encontró callejones sin salida, recorrió todos los nodos y alcanzó todos los finales. Pruebas directas confirmaron la puerta de Kenny y las siete combinaciones del clímax con la pistola. El simulador fue una herramienta temporal y no forma parte del repositorio.
- `python3 herramientas/arbol.py` comprueba que todos los destinos existen, que todos los nodos son alcanzables, que ningún nodo se queda sin salida, que cada temporizador tiene opción de silencio, que cada fallo con opciones tiene su reintento y que cada final de capítulo tiene titular. También recorre las tres líneas originales hasta su final canónico. La versión entregada no tiene errores.
- Una revisión de marcas confirmó que cada marca que se pone se lee en algún lugar y que ninguna condición depende de una marca que nunca se pone.
- La historia pasó por dos revisiones independientes: una de narrativa y lógica, y otra de diseño de decisiones. Sus hallazgos se corrigieron: el horario del día siguiente, la regla de la princesa, los fallos de liberación, la saturación de la sala final, el orden de las palabras, el balance del karma, las marcas sin efecto y los errores de continuidad.
