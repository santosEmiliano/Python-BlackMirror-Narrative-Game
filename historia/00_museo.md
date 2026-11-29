# Black Museum
@capitulo museo
@episodio Marco del juego (museo, vestíbulo y sala final)
@sujeto El visitante (el jugador)
@dia hoy
@inicio M000

<!--
Flujo:
  Entrada         M000-M006  invitación, taquilla, términos, la pregunta del curador, Inés
  Vestíbulo       M010       elegir exhibición (vuelve aquí tras cada capítulo)
  Entre salas     M020-M026  Inés cambia después de cada exhibición; tras la tercera, desaparece
  Sala final      F001-F042  revelaciones, los dos últimos mensajes, el veredicto
  Finales         FX1 Exposición (karma alto) · FX2 Salida (medio) · FX3 Ascenso (bajo)

Marcas que pone el motor (ninguna opción las pone):
  fin_rescate, fin_llamada, fin_numero   al terminar cada capítulo
  vio_liberacion                         si el jugador pasó por algún fallo marcado con @liberacion
  sin_fallos                             si no hubo ningún «SUJETO PERDIDO»
  todo_canon                             si en los tres capítulos siguió la línea original completa
  segunda_partida                        si ya terminó el juego alguna vez en esta computadora
Bloques especiales (@mostrar): registro, guion, perdidos, camara, noticias. Ver docs/propuesta_historia.md.
-->

## M000 | 22:47 | Una calle sin tráfico
@entrada nombre
@ir M001
AVISO DE CONTENIDO. Esta historia incluye violencia gráfica, suicidio, abuso sexual infantil mencionado sin descripciones y una exigencia sexual humillante que no se describe. Si necesitas parar, para.

La invitación te llegó esta madrugada, a las 03:12, a un teléfono que nunca le das a nadie:

«Alguien que te conoce pensó que te gustaría. BLACK MUSEUM. Hoy, 22:45. Entrada para una persona».

No recuerdas haberte registrado en ningún lugar. Pero la invitación tenía tu nombre completo.

¿Cómo te llamas?

## M001 | 22:47 | Puerta del museo
El edificio es más viejo que la calle. Sobre la puerta, en piedra, todavía se lee: CENTRAL TELEFÓNICA · 1931. Debajo, una placa nueva, negra: BLACK MUSEUM.

Hay una sola ventana encendida.

> Entrar -> M002 | 0 | —
> Tomarle una foto a la fachada y mandársela a alguien -> M001B | 0 | —
> Dar media vuelta -> M001C | 0 | —

## M001B | 22:48 | Puerta del museo
@ir M002
Tomas la foto. La foto sale bien. El mensaje no sale: «Sin servicio».

Tienes señal completa.

## M001C | 22:48 | Una calle sin tráfico
@ir M002
@marca intento_irse
Das tres pasos. Tu teléfono vibra.

«La puerta está abierta, {nombre}».

Te das la vuelta. Está abierta.

## M002 | 22:49 | Taquilla
Una mujer joven en la taquilla. Su gafete dice VERA. No levanta la vista del mostrador.

Te entrega una audioguía: un aparato negro, pesado, con audífonos y una pantalla pequeña.

—Una sola regla —dice—. No te la quites hasta el final.

> «¿Hasta el final de qué?» -> M003 | 0 | — | +pregunto_vera
> Ponértela sin decir nada -> M003 | 0 | — | silencio
> «¿Qué era antes este edificio?» -> M003 | 0 | — | +pregunto_edificio

## M003 | 22:50 | Taquilla
[si:pregunto_vera] —Del recorrido —dice Vera. Lo dice como quien recita.
[si:pregunto_edificio] —Una central telefónica —dice Vera—. Aquí se conectaban las llamadas a mano. Alguien escuchaba y decidía con quién hablabas.

La pantalla de la audioguía se enciende: «Para continuar, acepta los términos y condiciones».

Debajo, un botón grande: ACEPTAR. Y un enlace pequeño: «Leer».

> Leer los términos -> M003B | 0 | — | +leyo_terminos
> Aceptar sin leer -> M004 | 0 | —
> Preguntarle a Vera si hay que aceptar -> M003C | 0 | —

## M003B | 22:52 | Taquilla
Son once pantallas. Nadie las lee nunca. Tú sí.

Casi todo es lo de siempre: objetos perdidos, fotografías, menores de edad. En la séptima hay dos frases que no entiendes:

«7. Las elecciones del visitante no tienen efecto retroactivo. La organización podrá registrar la imagen del visitante y conservarla sin límite de tiempo».

> Aceptar de todos modos -> M004 | 0 | —
> Preguntarle a Vera qué significa la cláusula siete -> M003C | 0 | —

## M003C | 22:53 | Taquilla
Vera por fin te mira. Tiene los ojos de alguien que no duerme bien desde hace mucho.

—Todo el mundo acepta —dice.

Le vibra el teléfono debajo del mostrador. No lo mira.

> Aceptar -> M004 | 0 | —
> Irte -> M001C | 0 | — | +intento_irse

## M004 | 22:55 | Vestíbulo
Te pones los audífonos. Una voz de hombre, cálida, sin edad, muy cerca:

—Te damos la bienvenida al Black Museum, {nombre}. Antes de empezar, una pregunta.

Una pausa.

—¿Alguna vez has visto algo terrible… y no has apartado la mirada?

> «Sí.» -> M005 | 0 | — | +mirada_si
> «No.» -> M005 | 0 | — | +mirada_no
> No contestar -> M005 | 0 | — | silencio +mirada_silencio

## M005 | 22:56 | Vestíbulo
[si:mirada_si] —Bien —dice la voz—. Esta noche vas a volver a hacerlo.
[si:mirada_no] —Esta noche no vas a poder apartarla —dice la voz.
[si:mirada_silencio] —El silencio también es una respuesta —dice la voz—. Recuérdalo.

—Hay tres exhibiciones. Cada una es una historia que quizá conozcas. En cada una te preguntaremos: ¿y si hubieras estado ahí para decidir? A partir de ahora, en cada sala, eres ellos.

El vestíbulo es redondo, con tres puertas negras. En la banca del centro hay una mujer con un abrigo verde y una audioguía igual a la tuya, que sujeta con las dos manos.

> Acercarte a ella -> M006 | 0 | — | +hablo_ines
> Ignorarla e ir a las puertas -> M010 | 0 | —
> Preguntarle al curador quién es -> M005B | 0 | —

## M005B | 22:57 | Vestíbulo
—Otra visitante —dice el curador—. Esta noche son dos. Siempre son dos.

La mujer levanta la vista, como si lo hubiera oído.

> Acercarte a ella -> M006 | 0 | — | +hablo_ines
> Ir a las puertas -> M010 | 0 | —

## M006 | 22:58 | Vestíbulo
—¿Primera vez? —pregunta. Se llama Inés. Tiene una voz más joven que su cara.

—Un consejo. Si algo sale mal ahí dentro, no reintentes nomás porque puedes. Piénsalo antes.

> «¿Por qué?» -> M006B | 0 | —
> «¿Cuántas veces has venido?» -> M006C | 0 | —
> Darle las gracias e ir a las puertas -> M010 | 0 | —

## M006B | 22:59 | Vestíbulo
@ir M010
Inés abre la boca. En su audioguía se enciende una luz roja. La cierra.

—Ya lo vas a ver —dice—. Perdón.

## M006C | 22:59 | Vestíbulo
@ir M010
—Es la primera —dice Inés—. Igual que tú.

No sabes por qué, pero no le crees.

## M010 | | Vestíbulo
Tres puertas negras. Sobre cada una, una placa iluminada.

[si:fin_rescate] La placa de la primera puerta está apagada.
[si:fin_llamada] La placa de la segunda puerta está apagada.
[si:fin_numero] La placa de la tercera puerta está apagada.
[si:!fin_rescate] La tercera puerta no tiene manija. Su placa parpadea: SIN SEÑAL.
[si:fin_rescate&!fin_llamada] La tercera puerta no tiene manija. Su placa parpadea: SIN SEÑAL.

> «El rescate». ¿Cedes a una exigencia humillante o arriesgas la vida de la princesa? -> R000 | 0 | — | si:!fin_rescate
> «La llamada». ¿Liberas a tu rehén, sigues adelante o cuentas tu verdad? -> L000 | 0 | — | si:!fin_llamada
> «Número desconocido». ¿Obedeces, confiesas tu secreto o arrastras a otra persona? -> N000 | 0 | — | si:!fin_numero&fin_rescate&fin_llamada
> Empujar la tercera puerta -> M010B | 0 | — | si:!fin_rescate
> Empujar la tercera puerta -> M010B | 0 | — | si:fin_rescate&!fin_llamada
> Acercar el oído a la tercera puerta antes de entrar -> M010C | 0 | — | si:fin_rescate&fin_llamada&!fin_numero

## M010B | | Vestíbulo
@ir M010
Empujas. No cede. No hay manija, ni cerradura, ni bisagras a la vista.

La placa deja de parpadear un segundo y vuelve: SIN SEÑAL.

—Todavía no —dice el curador—. Esa puerta se abre sola cuando sea su turno.

## M010C | | Vestíbulo
@ir M010
Pegas la oreja a la madera. Del otro lado, un teléfono vibra sobre una mesa. Una vez. Dos. Nadie contesta.

Luego, muy bajo, alguien teclea.

<!-- ============================ ENTRE SALAS ============================ -->

## M020 | | Vestíbulo
@ir M021 si:!visita1
@ir M022 si:!visita2
@ir M023
Sales al vestíbulo. Te zumban los oídos. Alguien bajó la luz un poco.

## M021 | 00:10 | Vestíbulo
@marca visita1
[si:k>=3.5] —Interesante —dice el curador—. Te hicieron más caso del que esperábamos.
[si:k<=1.4] —Interesante —dice el curador—. No te tembló el pulso.
[si:k>1.4&k<3.5] —Interesante —dice el curador. No dice nada más.

Inés sale por la misma puerta que tú, un minuto después. Se sienta en la banca.

—¿Tú también estabas en esa? —pregunta—. Qué raro. No te vi.

> «¿Qué elegiste tú?» -> M024 | 0 | —
> «¿Estás bien?» -> M024 | 0 | — | +cuido_ines
> No contestarle -> M010 | 0 | — | silencio

## M024 | 00:12 | Vestíbulo
[si:cuido_ines] —No —dice Inés—. Pero gracias por preguntar. Aquí nadie pregunta.

—No sé si elegí yo —dice—. ¿No te parece que reaccionan demasiado rápido? Como si estuvieran esperando el mensaje.

Te mira las manos. Tienes la audioguía agarrada igual que ella, con las dos.

> «Yo también lo noté. El teléfono vibra cada vez que elijo.» -> M010 | 0 | — | +confio_ines
> «Es un juego. Están programados así.» -> M010 | 0 | —

## M022 | 01:40 | Vestíbulo
@marca visita2
Inés está en la banca. Le tiemblan las manos. Trae el abrigo abierto aunque hace frío.

—¿Te ha pasado que eliges algo… y la persona hace otra cosa? —pregunta—. Como si se negara. Como si tuviera voluntad.

> «Sí.» -> M025 | 0 | —
> «No.» -> M025 | 0 | —
> «Vámonos de aquí. Tú y yo. Ahora.» -> M022B | +0.25 | —

## M022B | 01:41 | Vestíbulo
Inés niega despacio.

[si:leyo_terminos] —Leíste los términos, ¿verdad? —dice—. La cláusula siete. Yo tampoco la entendí la primera vez.
[si:!leyo_terminos] —No se puede —dice—. Lee la cláusula siete de los términos. Yo tampoco la entendí la primera vez.

—La primera vez —repites.

> Insistir -> M025 | 0 | — | +insistio_ines
> Dejarlo -> M025 | 0 | — | silencio

## M025 | 01:43 | Vestíbulo
La voz del curador, de pronto, en los dos audífonos a la vez:

—Les recuerdo que no está permitido hablar de las exhibiciones con otros visitantes.

Inés se calla de golpe.

> Obedecer y alejarte de ella -> M010 | 0 | — | silencio
> Seguir hablando con ella -> M010 | +0.25 | —
> Preguntarle al curador: «¿Por qué no?» -> M025B | 0 | —

## M025B | 01:44 | Vestíbulo
@ir M010
—Porque arruina la experiencia —dice el curador—. Cada quien tiene que llegar solo a la última sala.

Inés se levanta y entra por una puerta. Es la misma que vas a elegir tú.

## M023 | 03:30 | Vestíbulo
La banca está vacía. Inés no está.

Su audioguía sí. Está en la banca, boca arriba, con la pantalla encendida. Vibra cada pocos segundos contra la madera, como un animal pequeño.

Al fondo del vestíbulo, en una cuarta puerta que hasta ahora no habías visto, se encendieron tres casillas vacías.

> Agarrar su audioguía -> M026 | 0 | — | +audioguia_ines
> Dejarla donde está -> M027 | 0 | — | silencio
> Llamarla en voz alta: «¿Inés?» -> M023B | 0 | —

## M023B | 03:31 | Vestíbulo
Tu voz rebota en las cuatro puertas. Nadie contesta. Desde la taquilla, Vera te mira sin expresión.

—Se fue —dice—. A veces se van.

> Agarrar la audioguía de Inés -> M026 | 0 | — | +audioguia_ines
> Ir a la cuarta puerta -> M027 | 0 | —

## M026 | 03:32 | Vestíbulo
En la pantalla de la audioguía de Inés hay un texto que conoces:

SUJETO PERDIDO.
Asignando uno nuevo…

La barra de carga se llena. Abajo aparece un nombre.

Es el tuyo.

> Guardártela en el bolsillo -> M027 | 0 | — | +guardo_audioguia_ines
> Dejarla en la banca -> M027 | 0 | — | silencio

## M027 | 03:39 | Cuarta puerta
@entrada contrasena
@ir F001
La cuarta puerta no tiene manija. Tiene tres casillas, una por cada palabra que oíste al salir de cada sala. Junto a cada casilla, en letra pequeña: «Mensaje enviado».

Escribe las tres palabras en el orden de las puertas.

<!-- ============================ SALA FINAL ============================ -->

## F001 | 03:41 | Sala de conmutación
La puerta da a una sala que no debería caber en el edificio. Paredes enteras de clavijas y cables viejos, de cuando las llamadas se conectaban a mano. Entre los cables, pantallas.

En las más grandes, cuatro habitaciones a oscuras.

Un hombre duerme junto a una mujer; en su buró hay dos teléfonos.
Otro hombre duerme vestido, encima de la colcha.
Un muchacho duerme con la cara hacia la pared; en su escritorio, una laptop abierta con una lucecita verde encendida.
Una mujer atada a una silla, en un lugar sin ventanas. Ella sí está despierta.

La voz del curador ya no sale de la audioguía. Sale de la sala.

—Puedes quitártela. Ya no la necesitas.

> Quitarte la audioguía -> F002 | 0 | — | +audioguia_fuera
> Dejártela puesta -> F002 | 0 | — | silencio
> «¿Quién es ella?» -> F002 | 0 | — | +pregunto_princesa

## F002 | 03:42 | Sala de conmutación
[si:pregunto_princesa] —La princesa Susannah. La trajeron a la una de la madrugada. Eso ya pasó.

—Casi nada ha pasado todavía, {nombre}. Lo que viste ahí dentro no era el pasado. Era hoy. Empieza a las 04:12.

—Conocemos a esas personas mejor que sus madres: sus mensajes, sus búsquedas, sus cámaras, cómo respiran cuando tienen miedo. Sabemos qué hará cada una con cada orden. Lo único que no podíamos saber era qué órdenes daría alguien como tú.

[si:leyo_terminos] —Lo leíste en la cláusula siete: tus elecciones no tenían efecto retroactivo. Tenían efecto hacia delante.

> «Eso es imposible.» -> F003 | 0 | —
> «Entonces todavía se puede parar.» -> F003 | 0 | — | +quiere_parar
> No decir nada -> F003 | 0 | — | silencio

## F003 | 03:43 | Sala de conmutación
@mostrar registro
—Mira sus teléfonos.

En cada buró, en cada colcha, junto a cada laptop, una pantalla se enciende sin sonido. Una fila de mensajes programados, uno debajo de otro, cada uno con su hora.

Son las frases que elegiste. Todas.

—En la entrada te dije que eras ellos. Te mentí. Era la única forma de que eligieras de verdad: nadie da órdenes con cuidado cuando sabe que alguien va a obedecerlas.

> Leerlos uno por uno -> F004 | 0 | —
> Apartar la vista -> F004 | 0 | — | +aparto_vista
> «¿Ellos saben que soy yo?» -> F004 | 0 | — | +pregunto_si_saben

## F004 | 03:45 | Sala de conmutación
@mostrar guion
[si:aparto_vista&mirada_no] —En la entrada me dijiste que siempre apartas la mirada —dice el curador—. Ahí dentro no la apartaste ni una vez.
[si:aparto_vista&!mirada_no] —En la entrada me dijiste otra cosa —dice el curador—. Da igual. Ya lo viste todo ahí dentro.
[si:pregunto_si_saben] —Saben que hay alguien. Nunca saben quién. Igual que tú.

—A Chris le escribieron treinta visitantes antes que tú, uno por noche. A Carlton Bloom, noventa. A ti te tocó el último día de cada uno.

—Las mayúsculas son nuestras. Las minúsculas, de gente como tú.

[si:todo_canon] —Y seguiste el guion entero, de principio a fin. Como casi todos.

> «¿Quién escribía del otro lado?» -> F005 | 0 | —
> «¿Cuánto tiempo lleva esto?» -> F005 | 0 | — | +pregunto_tiempo
> No decir nada -> F005 | 0 | — | silencio

## F005 | 03:47 | Sala de conmutación
[si:pregunto_tiempo] —Dos visitantes por noche desde antes de que tú tuvieras teléfono. Haz la cuenta.

[si:hablo_ines] —La mujer del abrigo verde se llama Inés.
[si:!hablo_ines] —La mujer de la banca del vestíbulo se llama Inés.

—Esta noche escribía del otro lado. A Carlton Bloom. A Jaden, el becario. Al hombre del bosque. Ella decidió a qué hora se soltaba a la princesa, qué hacía Jaden cada vez que le vibraba el teléfono, a quién mandaba a pelear contra Kenny.

—Siempre terminaba sus órdenes con «perdón». Seguro lo notaste.

[si:password_hayley] —La hija de Hayley también recibía mensajes que terminaban así. Hace un año. Fue la primera noche de Inés.

[si:hablo_ines] —Lo peor que viste esta noche lo decidieron dos personas que se sentaron en la misma banca y no se lo dijeron.
[si:!hablo_ines] —Lo peor que viste esta noche lo decidieron dos personas que nunca se miraron a la cara.

> «¿Dónde está?» -> F005B | 0 | —
> «¿Ella sabía que era yo?» -> F005C | 0 | —
> No decir nada -> F006 | 0 | — | silencio

## F005B | 03:48 | Sala de conmutación
@ir F006
—Hace un año estaba sentada donde estás tú —dice el curador—. Eligió irse. Desde entonces la hacemos volver, del otro lado, cada vez que la necesitamos. Esta noche dejó la audioguía en la banca y salió a la calle.

[si:audioguia_ines] —Ya viste qué nombre salió en su pantalla.
[si:insistio_ines] —Le pediste que se fuera contigo. Te dijo que era la primera vez. Era la número ciento doce.

## F005C | 03:48 | Sala de conmutación
@ir F006
—Tanto como tú sabías que era ella —dice el curador.

[si:confio_ines] —Le dijiste que el teléfono vibraba cada vez que elegías. Ella ya lo sabía. Te lo preguntó para no sentirse sola.

## F006 | 03:49 | Sala de conmutación
@mostrar perdidos
—Cada «SUJETO PERDIDO» era un aviso: esa persona se puede romper. Así que, por si acaso, asignamos otra de respaldo. Personas reales. Ya están recibiendo mensajes.

[si:vio_liberacion&!no_reintento] —Viste a alguien soltar el teléfono y elegiste reintentar. Nosotros a eso le decimos «perdido». Tú le dijiste «reintentar».
[si:no_reintento] —Una vez no reintentaste. Esa persona mañana no va a recibir nada. Otra sí.
[si:sin_fallos] —Tú no perdiste a nadie. Pocos lo logran.

> «Suéltenlos.» -> F007 | 0 | —
> «Yo no sabía.» -> F007 | 0 | — | +no_sabia
> No decir nada -> F007 | 0 | — | silencio

## F007 | 03:51 | Sala de conmutación
@mostrar camara
[si:no_sabia] —Nadie sabe —dice el curador—. Por eso funciona.

—La audioguía tiene una cámara, junto al altavoz. Como la de la laptop de Kenny. Grabamos tu cara en cada decisión. Medimos cuánto tardabas.

[si:audioguia_fuera] —La dejaste en la mesa hace diez minutos. Siguió grabando.

—También te simulamos a ti. Tu copia eligió lo mismo que tú casi siempre, y casi siempre más rápido. No te necesitábamos para saber qué harías. Te necesitábamos para que lo hicieras tú.

> Mirar a la cámara -> F008 | 0 | —
> Taparla con el pulgar -> F008 | 0 | —
> Arrancarla y pisarla -> F008 | 0 | — | +rompio_camara

## F008 | 03:57 | Sala de conmutación
[si:rompio_camara] —Hay otras doce en esta sala —dice el curador, sin enojarse.

—Ahora tú también tienes algo que esconder: lo que mandaste, tu cara mientras lo mandabas, lo que tardaste. No tuvimos que buscarte un secreto. Lo hiciste aquí dentro.

—¿Quién me invitó? —preguntas.

—Alguien que te conoce. Pensó que te gustaría.

[si:intento_irse] —Intentaste irte antes de entrar. Volviste.

—Son las 03:57. A las 04:12 salen tus mensajes. Antes te dejamos mandar dos más. Dos, no tres. Salen primero, desde el mismo número que todo lo demás.

—¿A quién no le escribes?

> A Michael Callow -> F012R | 0 | — | +no_callow
> A Chris Gillhaney -> F012R | 0 | — | +no_chris
> A Kenny -> F012R | 0 | — | +no_kenny

## F012R | 03:58 | Sala de conmutación
@ir F013R si:no_callow
@ir F012

## F012 | 03:58 | Sala de conmutación
@tiempo 20
En la pantalla, el primer ministro duerme. Escribes:

> «No le hagas caso a este número.» -> F013R | +0.5 | No le hagas caso a este número. | +msg_callow_aviso
> «Despierta a Jane y cuéntaselo todo.» -> F013R | +0.5 | Despierta a Jane y cuéntaselo todo. | +msg_callow_jane
> «Haz lo que te digan.» -> F013R | -0.5 | Haz lo que te digan.
> «BAILA.» -> F013R | -1 | BAILA. | +msg_callow_baila
> No escribir nada -> F013R | 0 | … | silencio

## F013R | 03:59 | Sala de conmutación
@ir F014R si:no_chris
@ir F013

## F013 | 03:59 | Sala de conmutación
@tiempo 20
En la pantalla, Chris duerme vestido. Escribes:

> «Lo de Tamsin no se arregla con una pistola.» -> F014R | +0.5 | Lo de Tamsin no se arregla con una pistola. | +msg_chris_tamsin
> «Vacía la pistola antes de salir de tu casa.» -> F014R | +0.25 | Vacía la pistola antes de salir de tu casa. | +msg_chris_vacia
> «Hazlo.» -> F014R | -1 | Hazlo. | +msg_chris_hazlo
> No escribir nada -> F014R | 0 | … | silencio

## F014R | 04:00 | Sala de conmutación
@ir F015 si:no_kenny
@ir F014

## F014 | 04:00 | Sala de conmutación
@tiempo 20
En la pantalla, Kenny duerme con la cara hacia la pared. La lucecita verde de la laptop sigue encendida. Escribes:

> «Pide ayuda. Hoy, antes que nada.» -> F015 | +0.5 | Pide ayuda. Hoy, antes que nada. | +msg_kenny_ayuda
> «Entrégate antes de que lo hagan ellos.» -> F015 | +0.25 | Entrégate antes de que lo hagan ellos.
> «Corre.» -> F015 | -0.5 | Corre.
> «Cállate y baila.» -> F015 | -1 | Cállate y baila. | +msg_kenny_baila
> No escribir nada -> F015 | 0 | … | silencio

## F015 | 04:01 | Sala de conmutación
@ir F040 si:confeti
@ir F020 si:k>=3.5
@ir F030 si:k>=1.5
@ir F040
Las estrellas de tu audioguía se encienden una por una.

—¿Sabes qué medían? —dice el curador—. No si eras buena persona. Medían cuánto confiaban en ti.

## F020 | 04:02 | Sala de conmutación
@tiempo 20
—Confiaban mucho en ti —dice el curador—. Así que te voy a contar lo que solo le cuento a la gente como tú.

En la pared, entre las clavijas, hay un interruptor de baquelita con una etiqueta escrita a máquina: A TODOS.

—Manda todo lo que hay en esta sala a todas las personas que aparecen en ella. Los secretos de ellos. Los registros de todos los visitantes anteriores. El mío. El tuyo. Si nadie tiene nada que esconder, nadie puede obligar a nadie.

—Nunca lo ha bajado nadie.

> Acercarte al interruptor -> F021 | 0 | —
> «No puedo.» -> F030 | 0 | — | silencio

## F021 | 04:03 | Sala de conmutación
@tiempo 15
Pones la mano encima. La baquelita está tibia, como si alguien la hubiera tocado hace poco.

—Antes de que lo hagas —dice el curador—: no existe una versión en la que solo salgan ellos. Sale tu cara. Salen tus órdenes. Sale lo que tardaste. Sale lo de Kenny, lo de Chris, las fotos de Jaden, lo de cada persona que ha pasado por aquí. Mañana no va a haber nadie en el mundo que no sepa lo que hiciste esta noche.

> Bajar el interruptor -> FX1 | 0 | —
> Quitar la mano -> F030 | 0 | — | silencio

## F030 | 04:04 | Sala de conmutación
—Puedes irte —dice el curador—. Nadie te va a detener. Los mensajes saldrán a las 04:12, como estaba previsto. Mañana lo vas a ver todo en la tele, como todo el mundo.

—Hasta hace veinte minutos eras inocente. Si sales ahora, sales sabiendo.

[si:quiere_parar] —Dijiste que todavía se podía parar. Se puede. Solo que no lo vas a hacer tú.

> Irte -> FX2 | 0 | —
> Arrancar cables de la pared -> F031 | 0 | —
> «¿Y si me quedo?» -> F040 | -0.5 | — | si:k<3.5

## F031 | 04:05 | Sala de conmutación
@ir FX2
Arrancas un puñado de clavijas. Luego otro. Los cables caen como pelo.

—Es un museo —dice el curador, con paciencia—. Eso es decoración.

Te quedas con las manos llenas de cables muertos. Te vas.

## F040 | 04:05 | Sala de conmutación
[si:confeti] Antes de que hables, la sala se llena de una risa que no sale de ninguna parte. —Confeti —dice el curador—. De verdad creíste que era una bomba. Hacía años que nadie llegaba a ese gatillo.

—¿Quién eres? —preguntas.

—El visitante anterior. Hace un año estaba donde estás tú. Antes de mí hubo otro, y antes otro. Nadie dirige esto, {nombre}. Lo hacemos entre todos, un rato cada quien.

—Hay un lugar para ti. El mío. Yo ya cumplí mi año.

Una de las pantallas se apaga y se enciende con un plano que reconoces: el vestíbulo, la banca, las cuatro puertas. Visto desde arriba.

> Aceptar -> F041 | -0.5 | —
> «No.» -> FX2 | 0 | — | si:k>=1.5&!confeti
> No decir nada -> F041 | 0 | — | silencio

## F041 | 04:07 | Sala de conmutación
—Lo primero que hace un curador —dice la voz— es elegir a quién le toca mañana.

En la pantalla aparecen tres opciones.

> Inés -> FX3 | -1 | — | +victima_ines
> Vera, la de la taquilla -> FX3 | -1 | — | +victima_vera
> Alguien que conoces -> F042 | -1 | — | +victima_conocido

## F042 | 04:08 | Sala de conmutación
@entrada invitado
@ir FX3
—Alguien que te conozca —dice el curador—. Alguien que creas que le gustaría.

Escribe su nombre.

<!-- ============================ FINALES DEL JUEGO ============================ -->

## FX1 | 04:03 | Sala de conmutación
@final exposicion
@fin Exposición
Bajas el interruptor.

No pasa nada. Ningún ruido, ninguna luz. Solo una barra que empieza a llenarse en todas las pantallas a la vez.

[si:quiere_parar] A las 03:42 dijiste que todavía se podía parar. Tenías razón.

A las 04:12, en un buró de Downing Street, un teléfono no vibra.
[si:msg_callow_jane] A las 04:15, Michael Callow despierta a Jane y le enseña un mensaje que no entiende. Ella sí lo entiende: ya está en todas las noticias.

A las 05:10, un hombre con la mano vendada deja a una mujer descalza en el puente del Milenio y se va caminando. No hay nadie mirando. Esta vez nadie tiene que mirar.

A las 08:00, la policía toca a la puerta de Kenny. Su madre abre. Kenny ya está despierto, sentado en la cama, vestido.
[si:msg_kenny_ayuda] Les dice que lleva desde las cuatro intentando pedir ayuda y no sabía a quién.
[si:no_kenny] A Kenny no le escribiste. Fue el único que se enteró por la policía.

A las 09:00, Chris Gillhaney está en una comisaría contando lo de Tamsin, palabra por palabra.
[si:msg_chris_vacia] Entregó la pistola vacía.

Las fotos de Jaden llevan seis horas en todas partes. Él también estaba en la sala.

A las cuatro de la tarde no hay nada que emitir. Lo que sale en todas las pantallas eres tú.

Tu cara, iluminada por una pantalla pequeña. Tus órdenes, una por una, con su hora. Lo que tardaste en cada una. Mil trescientos millones de personas lo ven. La mayoría dice que habría elegido distinto.

La voz cálida, sin edad, resulta ser la de una maestra de química jubilada. Ganó el puesto hace un año, la misma noche que Inés eligió irse.

Un año después, un museo de verdad abre una exposición sobre el caso. La última sala lleva tu nombre. Hay fila para entrar.

En la fila, a alguien le vibra el teléfono.

## FX2 | 04:12 | Tu cocina
@final salida
@fin Salida
@mostrar noticias
Sales a la calle. Vera no levanta la vista cuando pasas por la taquilla.

A las 04:12 estás en tu cocina con la luz apagada. No pasa nada. No puede pasar nada: tú no estás ahí.

A las nueve empiezan las noticias. Ya las conoces.

{bloque}

[si:msg_callow_aviso] Tu aviso le llegó al primer ministro a las 04:11, desde el mismo número que todo lo demás. No le hizo caso. Nadie le hace caso a un número desconocido hasta que manda una foto.
[si:msg_callow_baila] Al primer ministro le llegó a las 04:11 una sola palabra: «BAILA». Esa tarde lo hizo, o no lo hizo, sabiendo que alguien se reía.
[si:msg_chris_tamsin] Chris leyó tu mensaje sobre Tamsin a las 04:10. Lo guardó. Salió de su casa igual.
[si:msg_chris_hazlo] Chris leyó «Hazlo» a las 04:10 y lo entendió como un permiso.
[si:msg_kenny_ayuda] Kenny leyó «Pide ayuda» a las 04:11 y se quedó mirando la pantalla hasta que se hizo de día.
[si:msg_kenny_baila] Kenny leyó «Cállate y baila» a las 04:11. A las 08:05 le llegó el video.

A las cuatro de la tarde, mil trescientos millones de personas miran la misma pantalla. Tú también. Sabes exactamente lo que va a pasar, frase por frase, porque las frases las elegiste tú.

[si:guardo_audioguia_ines] En tu bolsillo, la audioguía de Inés vibra toda la tarde.

A las 23:58 te vibra el teléfono. Número desconocido.

Un video adjunto. En la miniatura, tu cara, iluminada por una pantalla pequeña.

«Mañana, 22:45. La banca del vestíbulo. En la taquilla hay un abrigo verde para ti».

Y abajo:

«CÁLLATE Y BAILA».

## FX3 | 22:45 | Vestíbulo del Black Museum
@final ascenso
@fin Ascenso
@mostrar noticias
Te sientas en una silla que todavía está caliente. A las 04:12 sale el primer mensaje. Lo ves salir.

[si:confeti] Entre las teclas del panel hay un papelito de colores. Alguien lo dejó ahí para ti.

Pasas el día entero en la sala de conmutación viendo cómo hacen exactamente lo que elegiste. Nadie te molesta. Nadie te trae comida. No tienes hambre.

{bloque}

[si:msg_callow_baila] A las 04:11 el primer ministro recibe tu última palabra: «BAILA». Lo ves leerla. Lo ves no entender.
[si:msg_chris_hazlo] A las 11:20, Chris se estaciona frente a las oficinas de Smithereen. Tu último mensaje está abierto en su pantalla.
[si:msg_kenny_baila] Kenny lee tu última frase a las 04:11. En el video del dron, a las cinco de la tarde, la lleva escrita en la mano.

[si:victima_ines] A las seis de la tarde, una audioguía vuelve a escribirle a Inés.
[si:victima_vera] A las seis de la tarde, el teléfono de Vera vibra debajo del mostrador. Esta vez lo mira.
[si:victima_conocido] A las 03:12 de la madrugada siguiente, a {invitado} le llega una invitación: «Alguien que te conoce pensó que te gustaría».

A las 22:45, la puerta del museo se abre. Alguien entra al vestíbulo y se pone los audífonos.

Te acercas al micrófono. El micrófono convierte tu voz en la de un hombre. Cálida. Sin edad.

No necesitas leer nada. Te lo sabes de memoria.

—Te damos la bienvenida al Black Museum. Antes de empezar, una pregunta.

Una pausa.

—¿Alguna vez has visto algo terrible… y no has apartado la mirada?
