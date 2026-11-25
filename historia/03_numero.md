# Número desconocido
@capitulo numero
@episodio Shut Up and Dance (Black Mirror, T3E3, 2016)
@sujeto Kenny, 19 años, ayudante de mesero
@palabra BAILA
@dia mañana
@eco segunda_partida
@inicio N000

<!--
@eco segunda_partida: a partir de la segunda partida, el motor muestra cada orden del jugador como un SMS
entrante de «Número desconocido», en minúsculas, justo antes del siguiente nodo. Las MAYÚSCULAS de la
narración son las órdenes de la organización. La sala final revela que las minúsculas eran del jugador.

Rutas:
  Prólogo   N001-N015  la mañana, el restaurante, el pastel, el hotel
  Ruta O    N016-N039  «Obedecer»: el auto, Karen, el banco, el bosque. Contiene la línea original.
  Ruta B    N080-N089  «Bosque»: negarse a pelear, decir la verdad, el dron
  Ruta P    N040-N049  «Policía»: confesar antes que ellos
  Ruta A    N050-N059  «Alianza»: Hector, Georgina y los demás chantajeados confiesan a la vez
  Ruta R    N060-N069  «Arrastrar»: dar el nombre de otra persona para salir
  Ruta K    N070-N074  «Karen»: meter a una desconocida en la historia
  Ruta C    N090-N094  «Casa»: volver a casa a borrar el portátil
El secreto de Kenny (canon): lo grabaron mientras miraba imágenes de abuso infantil.
Se revela tarde y sin detalle explícito. La marca secreto_revelado evita repetirlo en los finales.
El hombre del bosque recibe órdenes de la otra visitante del museo, Inés.
-->

## N000 | | Vestíbulo, frente a la tercera puerta
@ir N001
EXHIBICIÓN 3 · NÚMERO DESCONOCIDO

La placa dice: «Un chico, una cámara, un mensaje».

Debajo, en letra más pequeña: «¿Y si hubieras estado ahí para decidir?».

La voz del curador:

—Esta es la más sencilla. Solo hay que hacer lo que dice el teléfono. A partir de ahora, eres él.

## N001 | 08:05 | Habitación de Kenny
Te despierta el teléfono: un número desconocido, todo en mayúsculas.

«TE VIMOS. ANOCHE. TENEMOS EL VIDEO».

Trae un archivo adjunto con una miniatura oscura. No necesitas abrirlo para saber qué es. Sobre el escritorio, la laptop sigue abierta, con la lucecita verde de la cámara apagada.

Alguien toca la puerta. Es Lindsay, tu hermana.

—Kenny, ¿me prestas la laptop? La mía se murió otra vez.

> Decirle que no -> N002 | 0 | dile que no | =p Le dijiste a Lindsay que no. Fue la primera pista de lo que había en esa laptop. | canon
> Prestársela -> N001B | -0.5 | préstasela | =p Quisiste prestarle la laptop a Lindsay. Kenny no pudo: fue la primera orden que no obedeció.
> Ponerle seguro a la puerta sin contestar -> N002 | 0 | ponle seguro | =p Le pusiste seguro a la puerta. Lindsay se quedó del otro lado. | silencio

## N001B | 08:06 | Habitación de Kenny
@ir N002
Abres la boca para decir que sí. Ya tienes la mano en la laptop.

Por primera vez, no haces lo que dice el teléfono.

—No —le dices a Lindsay, demasiado alto—. Ahora no. Vete.

La oyes quedarse quieta al otro lado de la puerta y luego irse.

## N002 | 08:10 | Habitación de Kenny
La laptop te mira desde el escritorio. Anoche se llenó de ventanas emergentes y descargaste un antivirus gratis para limpiarla. Ahora sabes qué descargaste en realidad.

> Tapar la cámara con cinta -> N003 | 0 | tapa la cámara | =p Tapaste la cámara con cinta. Ya te había visto.
> Borrar todo lo que hay en la laptop -> N003 | 0 | bórralo todo | =m Borraste la laptop. La policía lo llama destrucción de pruebas. | +borro_portatil
> Apagarla y meterla en un cajón -> N003 | 0 | apágala. al cajón | =p Apagaste la laptop y la metiste en un cajón. La prueba se quedó intacta. | canon

## N003 | 08:30 | Cocina
Tu madre le unta mantequilla al pan tostado. Lindsay finge no mirarte.

—Estás pálido —dice tu madre—. ¿Dormiste?

> «Estoy bien.» -> N004 | 0 | dile que estás bien | =p «Estoy bien», le dijiste a tu madre. Ella siguió untando el pan. | canon
> «Mamá, si alguna vez ves algo mío en internet… no lo abras.» -> N004 | 0 | avísale | =m Le pediste a tu madre que no abriera nada tuyo en internet. Se quedó con esa frase todo el día.
> Decir que estás enfermo y volver a tu cuarto -> N003B | 0 | di que estás enfermo. vuelve al cuarto | =p Dijiste que estabas enfermo. El número te contestó antes de que llegaras a la cama.

## N003B | 08:40 | Habitación de Kenny
El teléfono vibra antes de que llegues a la cama.

«VE A TRABAJAR. NORMAL. TODO NORMAL».

Debajo, una captura de pantalla de tu lista de contactos. Hasta arriba, «Mamá».

> Ir a trabajar -> N004 | 0 | ve a trabajar | =p Fuiste a trabajar. Todo normal, como pedían.
> Apagar el teléfono -> NF05 | +0.25 | apágalo | =g Apagaste el teléfono. A las 9:10, tu madre gritó tu nombre.

## NF05 | 08:45 | Habitación de Kenny
@fallo N003B
@liberacion
@costo Tu madre. Desde esa mañana, también ella recibe mensajes.
Por primera vez desde anoche, el número te dice algo que no es una amenaza: «apágalo». Le haces caso.

Mantienes el botón apretado hasta que la pantalla se pone negra. Te acuestas en la cama vestido.

A las 9:10, en la cocina, tu madre grita tu nombre. No como grita cuando se le quema algo.

> Reintentar -> N003B | 0 | — | =g Reintentaste. Tu madre sigue recibiendo mensajes. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Lo publicaron de todos modos, y tu madre fue la primera en verlo. | +no_reintento +lib_apagar

## N004 | 08:55 | Puerta de casa
Lindsay sale contigo; la escuela le queda de camino. Te mira de reojo.

—¿Te metiste en algún problema? Pareces fantasma.

> Abrazarla -> N005 | 0 | abrázala | =p Abrazaste a Lindsay. No entendió por qué.
> Hacer una broma -> N005 | 0 | haz una broma | =p Hiciste una broma. Lindsay dejó de preguntar. | canon
> Adelantarte sin contestar -> N005 | 0 | adelántate | =p Te adelantaste sin contestarle a Lindsay. | silencio

## N005 | 13:40 | Restaurante
Mediodía. Recoges platos. En la mesa del fondo, una niña de cinco años deja caer una jirafa de plástico debajo de la silla. Su madre no se da cuenta.

> Recogérsela -> N005B | 0 | recógesela | =m Le recogiste la jirafa a la niña. Más tarde ya no pudiste ver ese gesto igual. | canon +jirafa
> Avisarle a la madre -> N005B | 0 | avísale a la madre | =p Le avisaste a la madre de la niña. Ella recogió la jirafa.
> Seguir trabajando -> N005B | 0 | sigue trabajando | =p Seguiste trabajando. La jirafa se quedó debajo de la silla. | silencio

## N005B | 13:41 | Restaurante
Leah, tu compañera, te quita una charola de las manos antes de que se te caiga.

—Kenny, te tiemblan las manos. ¿Estás bien?

> «Cruda.» -> N006 | 0 | dile que es cruda | =p «Cruda», le dijiste a Leah. Te creyó. | canon
> «No.» -> N006 | +0.25 | dile que no | =m «No», le dijiste a Leah. Fue la única que preguntó. | +leah_noto
> No contestar -> N006 | 0 | no contestes | =p No le contestaste a Leah. Te quitó la charola y siguió. | silencio

## N006 | 13:42 | Restaurante
@tiempo 15
El teléfono vibra en el bolsillo del delantal.

«TIENES 45 MINUTOS PARA LLEGAR AQUÍ».

Un mapa con un punto rojo a veinticuatro kilómetros.

«SI LLEGAS TARDE, EMPEZAMOS POR TU HERMANA».

Un minuto después, otro: «O DANOS EL NOMBRE DE ALGUIEN QUE VAYA EN TU LUGAR».

> Fingir que estás enfermo -> N007 | 0 | finge que estás enfermo | =m Fingiste estar enfermo. Empezaste a correr con cuarenta y cinco minutos en contra. | canon
> Ignorarlo y seguir trabajando -> N008 | 0 | ignóralo | =m Lo ignoraste y seguiste trabajando. Pronto te enseñaron el botón de ENVIAR. | silencio
> Enseñárselo a Leah, tu compañera -> NF01 | 0 | enséñaselo a leah | =g Se lo enseñaste a Leah. Desde esa tarde, también ella recibe mensajes.
> Ir primero a casa a borrar la laptop -> N090 | 0 | ve a casa a borrar la laptop | =m Fuiste primero a tu casa, a la laptop. Con eso ya no llegabas a tiempo. | si:!borro_portatil
> Dar el nombre de Leah -> N065 | -1 | dales el nombre de leah | =g Diste el nombre de Leah. Salió corriendo del restaurante para hacer tu día. | +arrastro_leah
> Pedirle a Leah que te cubra con el encargado -> N009 | +0.25 | pídele a leah que te cubra | =m Le pediste a Leah que te cubriera. Lo hizo sin preguntar. | si:k>=3.5

## NF01 | 13:53 | Restaurante
@fallo N006
@costo Leah, tu compañera del restaurante. Vio el mensaje; desde esa tarde, también ella recibe mensajes.
El número te dice que se lo enseñes a Leah. No entiendes por qué, pero lo haces.

Leah lee el mensaje por encima de tu hombro.

—¿Qué es esto, Kenny? ¿Quién te escribe así?

Antes de que puedas contestar, a ella le vibra el teléfono. Lo mira y se pone pálida.

—Me acaban de mandar algo tuyo —dice, muy bajo.

## N007 | 13:44 | Cocina del restaurante
El encargado te mira por encima de la plancha.

—¿Otra vez, Kenny? ¿Van dos esta semana?

> Fingir que vas a vomitar -> N009 | 0 | finge que vas a vomitar | =p Fingiste que ibas a vomitar. El encargado te dejó ir sin mirarte. | canon
> Decir que es una emergencia familiar -> N009 | 0 | di que es una emergencia familiar | =p Dijiste que era una emergencia familiar. Ya casi era cierto.
> Quitarte el delantal e irte sin más -> N009 | 0 | vete sin más | =m Te quitaste el delantal y te fuiste sin dar explicaciones.

## N008 | 13:52 | Restaurante
@tiempo 10
El teléfono vibra otra vez.

«35 MINUTOS».

Es una captura de tu lista de contactos con «Lindsay» marcada en amarillo y un botón: ENVIAR.

> Salir corriendo ya -> N009 | 0 | corre | =p Saliste corriendo, con diez minutos menos. | silencio +tarde
> Contestar: «por favor» -> N009 | 0 | escribe: por favor | =p Contestaste «por favor». Nadie te respondió. | +tarde
> Enseñárselo a Leah -> NF01 | 0 | enséñaselo a leah | =g Se lo enseñaste a Leah. Desde esa tarde, también ella recibe mensajes.
> Terminar tu turno -> NF11 | 0 | termina tu turno | =g Terminaste tu turno. Empezaron por tu hermana.

## N009 | 13:55 | Puerta trasera del restaurante
Veinticuatro kilómetros.

> La bici -> N010 | 0 | ve en bici | =p Elegiste la bici. Veinticuatro kilómetros con las piernas. | canon
> El autobús -> N010B | 0 | toma el autobús | =m Elegiste el autobús. Un rato viajaste entre gente que no sabía nada.
> El scooter de Leah, sin pedírselo -> N010C | -0.5 | agarra el scooter de leah | =m Te llevaste el scooter de Leah sin pedírselo. Ya le debías algo antes de que se enterara de lo demás.

## N010 | 14:10 | Carretera hacia Didcot
@tiempo 6
Pedaleas hasta que te arden los muslos. El mapa marca dos caminos: la avenida, más larga, o cortar por un parque lleno de lodo.

> Cortar por el parque -> N010D | 0 | corta por el parque | =p Cortaste por el parque. Ganaste minutos y te llenaste de lodo. | canon
> Seguir por la avenida -> N011 | 0 | sigue por la avenida | =p Seguiste por la avenida, más larga y más limpia. | +tarde
> Parar a respirar -> N011 | 0 | … | =p Paraste a respirar. El reloj no paró. | silencio +tarde

## N010D | 14:20 | Parque enlodado
@tiempo 5
A la mitad del parque, un perro suelto se te atraviesa frente a la rueda.

> Frenar -> N011 | 0 | frena | =p Frenaste por el perro. Te costó unos segundos. | +tarde
> Esquivarlo por el lodo -> N011 | 0 | esquívalo | =p Esquivaste al perro por el lodo y seguiste. | canon
> No frenar -> N011 | -0.5 | no frenes | =m No frenaste. Todavía oyes el aullido. | silencio +perro_herido

## N010B | 14:12 | Autobús
[si:!sin_rehen] En la radio del conductor hablan de un hombre que retiene a un empleado de Smithereen dentro de un auto, en un campo de Hertfordshire.

Luego, otra vez, del primer ministro y las cuatro de la tarde.

Una señora mayor te mira las manos. Te tiemblan.

> Bajarte en la siguiente y correr -> N011 | 0 | bájate. corre | =p Te bajaste en la siguiente y corriste. Una señora mayor se quedó mirando tu asiento.
> Quedarte sentado -> N011 | 0 | quédate sentado | =p Te quedaste sentado, con las manos temblando frente a una señora mayor. | silencio +tarde

## N010C | 14:06 | Carretera hacia Didcot
El scooter va más rápido que cualquier cosa que hayas manejado. A los diez minutos te llama Leah.

—Kenny, ¿te llevaste mi scooter?

> «Te lo devuelvo en la noche, te lo juro.» -> N011 | 0 | dile que se lo devuelves | =m Le juraste a Leah que se lo devolverías en la noche, sin saber dónde ibas a estar.
> «No sé de qué hablas.» -> N011 | -0.5 | miente | =m «No sé de qué hablas», le dijiste a Leah, arriba de su scooter.
> Colgar -> N011 | 0 | cuélgale | =p Le colgaste a Leah, arriba de su scooter. | silencio

## N011 | 14:27 | Explanada junto a un supermercado
[si:tarde] Llegas tarde. El teléfono vibra antes de que frenes: «TARDE. LE MANDAMOS TRES SEGUNDOS A LEAH. LA PRÓXIMA VEZ SERÁ TU HERMANA».

[si:perro_herido] Todavía oyes el aullido del perro.

En el punto rojo hay un hombre con casco de moto. Te entrega una caja de pastelería atada con cinta.

—No la abras —dice—. Ni la inclines.

> Preguntarle qué tienen de él -> N012 | 0 | pregúntale qué tienen de él | =m Le preguntaste al del casco qué tenían de él. «Lo mismo que de ti», dijo.
> Tomar la caja y seguir -> N014 | 0 | toma la caja. sigue | =p Tomaste la caja y seguiste. No la abriste ni la inclinaste. | canon
> Abrir la caja ahí mismo -> N013 | 0 | ábrela | =m Abriste la caja. Desde las 14:30 supiste lo que llevabas.

## N012 | 14:29 | Explanada junto a un supermercado
—Lo mismo que de ti, supongo —dice el del casco—. Llevo una semana así. Haz lo que te digan. Entre más rápido, más rápido se acaba.

—¿Se acaba?

Se ríe dentro del casco. No contesta.

> Pedirle su número para no estar solo -> N012B | +0.25 | pídele su número | =m Le pediste su número al del casco. Por primera vez en el día no estabas del todo solo. | +contacto_casco
> Dejarlo ir -> N012B | 0 | déjalo ir | =p Dejaste ir al del casco. Seguiste sin saber cuántos más recibían mensajes. | silencio

## N012B | 14:31 | Explanada junto a un supermercado
Antes de arrancar la moto, el del casco se voltea.

—Oye. Si en algún momento te mandan a un bosque —dice—, no vayas. Hagas lo que hagas.

> «¿Por qué?» -> N014 | 0 | pregúntale por qué | =m Preguntaste por qué no ir al bosque. «Porque solo sale uno», dijo. | +pregunto_bosque
> Asentir sin preguntar -> N014 | 0 | asiente | =p Asentiste sin preguntar. La advertencia se quedó sin explicación. | silencio

## N013 | 14:30 | Explanada junto a un supermercado
Levantas la tapa. Es un pastel de verdad, de chocolate, con una cara sonriente dibujada con betún blanco.

Dentro del pan, envuelta en plástico transparente, está la culata de una pistola.

El del casco ya se fue.

> Cerrar la caja y seguir -> N014 | 0 | ciérrala. sigue | =m Cerraste la caja y seguiste, sabiendo lo que traías.
> Tirarla al río -> NF02 | +0.25 | tírala al río | =g Tiraste la caja al río. Alguien tuvo que entregar otra.
> Llevarla a una comisaría -> N049 | +0.25 | llévala a una comisaría | =g Llevaste la caja a una comisaría. Hoy nadie asaltó un banco.

## NF02 | 14:45 | Puente sobre el Támesis
@fallo N013
@liberacion
@costo El hombre del casco. Si Kenny no entrega la caja, alguien tendrá que entregar otra.
«tírala al río», dice un mensaje en minúsculas. Por primera vez desde anoche, el número te pide algo que querías hacer.

La caja tarda un segundo en caer y otro en hundirse. Te quedas mirando el agua con las manos vacías.

El teléfono vibra otra vez. Esta vez son mayúsculas. No lo miras.

> Reintentar -> N013 | 0 | — | =g Reintentaste. Al hombre del casco le sigue tocando lo que tú tiraste al río. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Nadie asaltó un banco con esa pistola, y lo publicaron de todos modos. | +no_reintento +lib_rio

## N014 | 15:00 | Habitación 412, hotel junto a la circunvalación
Abre la puerta un hombre grande, de cincuenta años, en camisa, sudando. Mira la caja. Luego te mira a ti.

—¿Quién te manda? —dice.

Le enseñas el teléfono. Él te enseña el suyo: el mismo número.

> Contarle lo que tienen de ti -> N014B | 0 | cuéntale lo tuyo | =m Le empezaste a contar a Hector lo que tenían de ti. Se alivió de que no fuera peor.
> No decir nada -> N014D | 0 | no digas nada | =p No dijiste nada. Hector tampoco. | canon silencio
> Preguntarle qué tienen de él -> N014D | 0 | pregúntale lo suyo | =p Le preguntaste a Hector qué tenían de él. Tocaron la puerta antes de que contestara.

## N014B | 15:02 | Habitación 412
Te sale una frase a medias.

—Un video. Mío. Haciendo… cosas.

El hombre asiente, incómodo, aliviado de que no sea peor.

> Dejarlo ahí -> N014D | 0 | déjalo ahí | =m Lo dejaste ahí, a media frase. Hector creyó lo que quiso creer.
> Seguir hablando -> N014C | 0 | sigue hablando | =m Quisiste decir el resto y no te salió. Hector no quiso saberlo.

## N014C | 15:03 | Habitación 412
@ir N014D
Abres la boca para decir lo que había en la pantalla mientras te grababan. No te sale. Nunca lo has dicho en voz alta, ni siquiera a solas.

—No importa, muchacho —dice el hombre—. No me lo cuentes. No quiero saberlo.

## N014D | 15:05 | Habitación 412
Tocan la puerta: dos golpes suaves. Una voz de mujer:

—¿Hector? Soy Natasha. Vengo un poco tarde, disculpa.

Hector se pone blanco. Es la mujer que contrató.

> Abrir tú y decirle que se equivocó de habitación -> N015 | 0 | ábrele. dile que se equivocó | =m Abriste y le dijiste a Natasha que se equivocó. Te vio la cara. | +natasha_vio
> No abrir -> N015 | 0 | no abras | =p No abriste. Natasha se fue por el pasillo. | canon silencio
> Dejar que Hector lo resuelva -> N015 | 0 | que lo resuelva hector | =p Dejaste que Hector lo resolviera. Se puso más blanco.

## N015 | 15:08 | Habitación 412
Se llama Hector. Esperaba a una mujer que contrató por internet. Tiene esposa, Penny, y dos hijos. Si ella se entera, pierde a los niños.

A los dos les vibra el teléfono al mismo tiempo.

«AUTO PLATEADO. ESTACIONAMIENTO, NIVEL -2. LLAVES EN LA LLANTA TRASERA. LLEVEN EL PASTEL».

—Podríamos ir a la policía —dice Hector, sin creérselo—. Los dos.

> Ir al auto -> N016 | 0 | vayan al auto | =g Elegiste ir al auto. Hasta ahí podías haber vuelto. | canon
> «Vamos a la policía.» -> N040 | +0.25 | vayan a la policía | =g Fuiste a la policía con Hector. Se lo contaste a alguien antes que ellos.
> «Si nos negamos los dos a la vez, no pueden con todos.» -> N050 | +0.25 | niéguense los dos | =g Propusiste negarse los dos a la vez. Hector lo pensó en serio por primera vez.

<!-- ============================ RUTA O · OBEDECER ============================ -->

## N016 | 15:20 | Estacionamiento del hotel, nivel -2
Las llaves están sobre la llanta trasera de un auto plateado de lujo. Adentro huele a perfume caro. En el tablero, una cámara pequeña con una luz roja. En la guantera, una tarjeta: «Georgina Tarrington. Directora general. Hoteles Tarrington».

Hector maneja. Tú no tienes licencia.

> Arrancar la cámara del tablero -> N016B | 0 | arranca la cámara | =m Arrancaste la cámara del tablero. Eso no detuvo los mensajes.
> Guardarte la tarjeta de la dueña -> N016B | 0 | guárdate la tarjeta | =m Te guardaste la tarjeta de Georgina. Ahora sabías de quién era el auto.
> Salir sin tocar nada -> N016B | 0 | no toques nada | =p Saliste sin tocar nada. La luz roja de la cámara siguió prendida. | canon silencio

## N016B | 15:25 | Auto plateado
Hector maneja con las dos manos y la mandíbula apretada.

—¿Cuántos años tienes, muchacho?

—Diecinueve.

—Mi hijo mayor tiene catorce. —Pausa—. ¿Tienes hermanos?

> Hablarle de Lindsay -> N017 | +0.25 | háblale de lindsay | =m Le hablaste a Hector de Lindsay. Dejaste de ser solo «el muchacho». | +hector_vinculo
> Preguntarle por sus hijos -> N017 | 0 | pregúntale por sus hijos | =m Le preguntaste por sus hijos. Le recordaste lo que tenía que perder. | +hector_vinculo
> «Prefiero no hablar.» -> N017 | 0 | no hables | =p «Prefiero no hablar.» Hector siguió manejando con la mandíbula apretada. | canon silencio

## N017 | 15:30 | Gasolinera de la A34
Se detienen a cargar gasolina. Una mujer se acerca a la ventanilla de Hector con una sonrisa enorme.

—¡Hector! ¿Qué haces por aquí? Se me descompuso el auto. ¿Me das un aventón al pueblo?

Hector se pone gris. —Karen —te dice al oído—. Amiga de mi esposa.

> «Llévala. Si no, va a sospechar.» -> N018 | 0 | que la lleve | =m Dijiste que llevaran a Karen. Se subió una testigo al auto. | canon +conocio_karen
> Inventar una excusa para no llevarla -> N019 | 0 | inventa una excusa | =m Inventaste una excusa para no llevar a Karen. Se quedó junto a la bomba, con el teléfono en la oreja. | +conocio_karen +karen_sospecha +karen_plantada
> Contarle a Karen la verdad -> N070 | +0.25 | cuéntale la verdad | =g Le contaste la verdad a Karen. Era una desconocida y fue la primera en saberlo. | +conocio_karen

## N018 | 15:36 | Auto plateado, A34
[si:!karen_sabe] Karen habla sin parar. Hector maneja a ciento cuarenta. Karen ve la caja en tu regazo.
[si:!karen_sabe] —¡Un pastel! ¿Para quién es?
[si:karen_sabe] Karen no dice nada en todo el camino. Mira la caja en tu regazo como si fuera a explotar. Cuando por fin habla, le tiembla la voz: —¿Para quién es?

> «Para mi madre. Es su cumpleaños.» -> N019 | 0 | di que es para tu madre | =p «Para mi madre. Es su cumpleaños.» No lo era. | canon
> No contestar -> N019 | 0 | no contestes | =p No le contestaste a Karen. Se quedó mirando la caja. | silencio
> «Para alguien que no conocemos.» -> N019 | 0 | dile la verdad a medias | =m «Para alguien que no conocemos.» Karen dejó de preguntar y empezó a sospechar. | +karen_sospecha

## N019 | 15:45 | Auto plateado, A34
[si:karen_plantada] Por el retrovisor ves a Karen junto a la bomba de gasolina, con el teléfono ya en la oreja. —Le va a contar a Penny que me vio —dice Hector—. Lo sé.
[si:karen_sospecha&!karen_plantada] Karen se baja en el pueblo con cara de no entender nada. La ves sacar el teléfono antes de que arranquen. —Le va a escribir a Penny —dice Hector—. Lo sé.
[si:!karen_sospecha] Karen se baja en el pueblo y les dice adiós con la mano.

Hector se pasa la mano por la cara.

—Mi casa está a dos calles —dice—. Déjame ver a mis hijos un segundo. Solo por la ventana.

> «Está bien. Un segundo.» -> N019B | +0.25 | deja que los vea | =m Dejaste a Hector ver a sus hijos. Esos dos minutos le costaron su secreto.
> «No hay tiempo.» -> N020 | 0 | no hay tiempo | =m «No hay tiempo», le dijiste a Hector. Sus hijos estaban a dos calles. | canon

## N019B | 15:48 | Calle de Hector
Desde el auto se ve la ventana de una cocina. Dos niños comen algo; uno le avienta cosas al otro. Una mujer, de espaldas.

Hector no dice nada. Le suena el teléfono: «Penny». No contesta.

> Decirle a Hector que conteste -> N020 | 0 | que conteste | =m Le dijiste a Hector que contestara. Le dijo a Penny que la quería. Solo eso. | +hector_contesto
> Decirle que arranque -> N020 | 0 | que arranque | =m Le dijiste que arrancara. Penny se quedó marcando. | silencio

## N020 | 15:55 | Estacionamiento de una sucursal bancaria, Didcot
[si:hector_contesto] Hector le dijo a Penny que la quería. Solo eso. Ella no entendió por qué. A él le tiembla la barbilla.

Les vibran los teléfonos a la vez.

«ABRAN EL PASTEL».

Dentro del pan, una pistola. Abajo, un papel: «UNO ENTRA. EL OTRO MANEJA. 16:00».

—Yo manejo —dice Hector, rápido.

> Aceptar: entras tú -> N021 | 0 | entra tú | =m Aceptaste entrar tú. Hector se quedó con el volante. | canon
> «Entra tú, Hector.» -> N020B | -0.5 | que entre hector | =m «Entra tú, Hector.» Te recordó que tenía hijos.
> Negarte -> N020C | 0 | niégate | =m Te negaste. Te dieron tres minutos antes de ir por todos tus contactos.

## N020B | 15:56 | Estacionamiento de la sucursal
—¿Y quién maneja? —dice Hector—. ¿Tú? Si ni licencia tienes, muchacho. —Te mira con algo parecido a la lástima—. Tengo hijos. Ya lo viste.

> Entrar tú -> N021 | 0 | entra tú | =p Entraste tú. Ya habías intentado evitarlo.
> Bajarte del auto e irte a pie -> NF03 | +0.25 | bájate. vete a pie | =g Te bajaste y te fuiste a pie. Hector tuvo que entrar solo.

## N020C | 15:57 | Estacionamiento de la sucursal
@tiempo 10
Le dices que no. Hector te mira. Vibra su teléfono, y luego el tuyo.

«TRES MINUTOS. DESPUÉS, TODOS SUS CONTACTOS».

> Agarrar la pistola -> N021 | 0 | agarra la pistola | =m Agarraste la pistola. Nadie te la puso en la mano.
> Bajarte del auto e irte -> NF03 | +0.25 | bájate. vete | =g Te bajaste y te fuiste. Hector tuvo que entrar solo.
> Quedarte quieto -> N021 | 0 | … | =p Te quedaste quieto hasta que el reloj decidió. | silencio

## NF03 | 15:58 | Calle de Didcot
@fallo N020
@liberacion
@costo Hector. Sin Kenny, tuvo que entrar él; desde esa tarde, el número le pide el doble.
El mensaje dice «bájate. vete». Le haces caso.

Te bajas del auto y caminas. No corres; no puedes: te tiemblan las piernas.

Atrás de ti oyes la puerta del auto. Hector no te sigue: agarra la caja.

> Reintentar -> N020 | 0 | — | =g Reintentaste. A Hector el número le sigue pidiendo el doble. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Hector entró solo al banco y no lo buscaste. | +no_reintento +lib_banco

## N021 | 16:00 | Sucursal bancaria, Didcot
[si:solo] Nadie te espera afuera.

Adentro hay seis personas y ninguna te mira. En la pared hay una tele, y todos miran lo mismo, hasta la cajera, el guardia y una mujer con una carriola: una cuenta regresiva que acaba de llegar a cero. Lo del primer ministro.

Llevas puestos una gorra y unos lentes amarillos que venían en la caja. La pistola te pesa en el bolsillo.

> Sacar la pistola y apuntar a la cajera -> N022 | 0 | apunta a la cajera | =m Le apuntaste a la cajera. La gente de esa sucursal no olvida tu gorra. | canon
> Acercarte a la cajera y susurrarle que te obligan -> N022B | +0.25 | susúrrale que te obligan | =g Le susurraste a la cajera que te obligaban. Apretó la alarma y te dijo que corrieras.
> Esperar a que todos miren la tele -> N021B | 0 | espera | =p Esperaste a que todos miraran la tele. Nadie te miró. | silencio

## N021B | 16:01 | Sucursal bancaria, Didcot
Esperas. Nadie voltea. En la pantalla pasa algo que hace que la mujer de la carriola se tape la boca.

El guardia de seguridad tiene setenta años y la macana colgada de la silla.

> Apuntar a la cajera ahora -> N021C | 0 | apunta ahora | =m Le apuntaste a la cajera. El bebé empezó a llorar.
> Apuntar al guardia primero -> N022 | -0.5 | apunta al guardia | =m Le apuntaste primero a un guardia de setenta años.
> Apuntar a la mujer de la carriola para que nadie se mueva -> N022 | -1 | apunta a la mujer de la carriola | =g Le apuntaste a una mujer con una carriola para que nadie se moviera. | si:k<=1.4

## N021C | 16:01 | Sucursal bancaria, Didcot
El bebé de la carriola empieza a llorar. La madre te mira a ti, luego a la pistola, luego a su hijo. No grita: se para frente a la carriola.

> Bajar un poco la pistola -> N022 | +0.25 | baja la pistola | =m Bajaste un poco la pistola. La madre siguió frente a la carriola.
> «Váyase. Váyase ya.» -> N022 | +0.25 | dile que se vaya | =m «Váyase», le dijiste a la mujer de la carriola. Lo declaró después. | +madre_salio
> No mirarla -> N022 | 0 | no la mires | =p No la miraste. Ella no dejó de mirarte a ti. | silencio

## N022 | 16:02 | Sucursal bancaria, Didcot
@tiempo 10
La cajera llena una bolsa sin dejar de mirarte. Te das cuenta de que tienes los pantalones mojados. No sabes desde cuándo.

Aquí nadie le hace caso a nada que no sea la tele.

> Agarrar la bolsa y correr -> N023B | 0 | agarra la bolsa. corre | =m Agarraste la bolsa y corriste. Afuera te esperaba Hector. | canon silencio si:!solo
> Agarrar la bolsa y correr -> N023S | 0 | agarra la bolsa. corre | =m Agarraste la bolsa y corriste. Afuera no te esperaba nadie. | silencio si:solo
> Pedirle perdón a la cajera -> N023B | +0.25 | pídele perdón | =m Le pediste perdón a la cajera, con una pistola en la mano. | si:!solo
> Dejar la pistola en el mostrador y salir con las manos vacías -> NE12 | +0.5 | deja la pistola. sal | =g Dejaste la pistola en el mostrador. Saliste con las manos vacías.

## N022B | 16:01 | Sucursal bancaria, Didcot
La cajera te lee los labios y no grita. Mira la gorra, los lentes amarillos, tus manos temblando.

Aprieta algo debajo del mostrador con la rodilla y empieza a llenar la bolsa muy despacio.

—Corre —susurra—. Ya vienen.

> Correr -> N023 | 0 | corre | =m Corriste, como te dijo la cajera. Ya venían. | si:!solo +alarma
> Correr -> N023S | 0 | corre | =m Corriste solo, como te dijo la cajera. Ya venían. | si:solo +alarma
> Quedarte y esperar a la policía -> NE03 | +0.5 | quédate. espera a la policía | =g Te quedaste a esperar a la policía. Ya no corriste más por nadie.

## N023B | 16:05 | Auto plateado
Hector maneja mirando el teléfono más que la carretera.

[si:karen_sospecha] —Penny me escribió —dice—. Karen le contó que me vio con un muchacho y una caja. Me pregunta si estoy metido en algo.
[si:!karen_sospecha&hector_contesto] —Penny me escribió —dice—. Dice que por teléfono me oyó raro. Que si estoy bien.
[si:!karen_sospecha&!hector_contesto] —Penny me escribió —dice—. Pregunta dónde estoy. Que si estoy bien.

—¿Qué le contesto?

> «La verdad.» -> N023 | +0.25 | que le diga la verdad | =m Le dijiste a Hector que le contara la verdad a Penny. Se lo contó desde el auto. | +hector_le_conto
> «Que la quieres.» -> N023 | 0 | que le diga que la quiere | =p «Que la quieres.» Era cierto y no alcanzó.
> «Nada todavía.» -> N023 | 0 | que no conteste | =p «Nada todavía.» Penny siguió esperando. | canon silencio

## N023 | 16:06 | Auto plateado
@tiempo 10
[si:alarma] Hector arranca antes de que cierres la puerta.

A los dos les vibra el teléfono.

«EL GORDO QUEMA EL AUTO. EL CHICO LLEVA EL DINERO A ESTAS COORDENADAS».

[si:alarma] Atrás, una sirena, todavía lejos.

> Separarse, como dicen -> N024 | 0 | sepárense | =m Te separaste de Hector como te lo pidieron. Te quedaste solo con la bolsa. | canon silencio
> Quedarse juntos -> N024B | +0.25 | quédense juntos | =m Quisiste quedarte con Hector. Te dejó en una glorieta con la bolsa.
> Quedarte el dinero y desaparecer -> NF04 | -0.5 | quédate el dinero. desaparece | =g Te quedaste el dinero y desapareciste. A un chico de diecisiete años lo mandaron al bosque en tu lugar.
> Mandar a Hector al bosque en tu lugar -> N023H | -0.5 | manda a hector en tu lugar | =g Quisiste mandar a Hector al bosque en tu lugar. Le enseñaste el teléfono con el pulgar encima. | si:k<=1.4

## N023S | 16:06 | Calle de Didcot
Nadie te espera afuera. Corres a pie con la bolsa contra el pecho.

[si:alarma] Atrás, una sirena, todavía lejos.

El teléfono vibra: «AL BOSQUE. A PIE. ESTAS COORDENADAS».

> Seguir las coordenadas -> N024 | 0 | sigue las coordenadas | =p Seguiste las coordenadas, a pie y sin nadie. | silencio
> Esconderte en la entrada de un edificio -> N024 | 0 | escóndete un momento | =p Te escondiste en la entrada de un edificio. El teléfono sabía dónde estabas.

## N024B | 16:12 | Auto plateado
Hector niega con la cabeza.

—Si no hacemos lo que dicen, sale lo mío —dice—. Y lo tuyo. Lo siento, muchacho. Tienes que ir tú.

Te deja en una glorieta con la bolsa.

> Ir a las coordenadas -> N024 | 0 | ve a las coordenadas | =p Fuiste a las coordenadas. Hector no volteó.
> Suplicarle que no te deje solo -> N024 | 0 | suplícale que no te deje | =m Le suplicaste que no te dejara solo. Te dijo que lo sentía.

## NF04 | 16:15 | Glorieta de Didcot
@fallo N023
@liberacion
@costo Un chico de diecisiete años de Slough. Lo mandaron al bosque en lugar de Kenny.
«quédate el dinero. desaparece». Le haces caso.

Te bajas con la bolsa y echas a correr en dirección contraria a las coordenadas. Llevas más dinero del que has visto en tu vida.

A las 16:40, el teléfono vibra. Una foto: un chico más joven que tú, con uniforme escolar, caminando hacia un bosque.

> Reintentar -> N023 | 0 | — | =g Reintentaste. Un chico de diecisiete años ya iba caminando hacia el bosque. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Te quedaste con la bolsa, y un chico de uniforme caminó al bosque en tu lugar. | +no_reintento +lib_dinero

## N024 | 16:25 | Camino hacia Wittenham Clumps
El teléfono vibra. No es un mapa.

«HAY OTRA FORMA DE TERMINAR HOY».

«DANOS UN NOMBRE. ALGUIEN QUE TENGA ALGO QUE ESCONDER. TÚ TE VAS A CASA».

> Dar un nombre -> N060 | -0.5 | dales un nombre | =g Diste un nombre para salvarte. Le llegó una invitación.
> Ignorarlo y seguir caminando -> N024D | 0 | ignóralo. sigue | =m Ignoraste la oferta y seguiste caminando. Esa vez, nadie más pagó por ti. | canon

## N024D | 16:40 | Sendero hacia Wittenham Clumps
Un hombre mayor con un perro viene de frente por el sendero. Te mira la bolsa, los pantalones mojados, la cara.

—¿Estás bien, hijo?

> «Necesito ayuda.» -> N024E | +0.25 | pídele ayuda | =m Le dijiste «necesito ayuda» al hombre del perro. El teléfono vibró antes de que siguieras.
> «Sí, gracias.» -> N024C | 0 | dile que estás bien | =p «Sí, gracias.» El hombre siguió con su perro. | canon
> Pasar de largo -> N024C | 0 | pasa de largo | =p Pasaste de largo. El hombre se quedó mirándote. | silencio

## N024E | 16:41 | Sendero hacia Wittenham Clumps
El hombre se acerca y te pone una mano en el hombro.

—¿Qué te pasa?

El teléfono vibra antes de que contestes: «ÉL TAMBIÉN TIENE CONTACTOS».

> Contárselo todo -> NF10 | +0.25 | cuéntaselo todo | =g Le contaste todo al hombre del perro. Desde esa tarde, también él recibe mensajes.
> «Nada. Disculpe.» -> N024C | 0 | dile que nada | =m «Nada. Disculpe.» Lo protegiste sin que lo supiera.

## NF10 | 16:43 | Sendero hacia Wittenham Clumps
@fallo N024D
@liberacion
@costo El hombre del perro. Escuchó a Kenny; desde esa tarde, también él recibe mensajes.
«cuéntaselo todo», dice el mensaje. Se lo cuentas todo, de pie en el sendero, con la bolsa del banco en la mano. El hombre escucha sin soltar la correa. Al final saca un teléfono viejo, de los de tapa, y marca tres números.

A las 16:50, al hombre le vibra el bolsillo. Mira la pantalla y luego te mira a ti.

> Reintentar -> N024D | 0 | — | =g Reintentaste. Al hombre del perro le siguen escribiendo. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. El hombre del perro te acompañó a la comisaría sin soltar la correa. | +no_reintento +lib_perro

## N024C | 16:50 | Campo abierto, Wittenham Clumps
Oyes un zumbido arriba: un dron, a diez metros, te va siguiendo. El teléfono:

«PARA. MIRA ARRIBA».

Y luego:

«BAILA».

> Bailar -> N025 | -0.5 | baila | =m Bailaste para el dron. Grabó cada segundo. | +bailo
> Quedarte quieto mirando la cámara -> N025 | 0 | quédate quieto | =p Te quedaste quieto mirando la cámara. Siguió grabando. | canon silencio
> Enseñarle el dedo medio al dron -> N025 | 0 | enséñale el dedo medio | =p Le enseñaste el dedo medio al dron. Fue lo único que hiciste ese día sin permiso.

## N025 | 17:05 | Bosque de Wittenham Clumps
[si:bailo] Bailaste, torpe, con la bolsa en la mano, a la mitad de un campo. El dron grabó cada segundo.
[si:pregunto_bosque] Te acuerdas del hombre del casco: «Porque solo sale uno».

El dron te guía hasta un claro. Ahí espera un hombre de cuarenta y tantos, con un saco caro y cara de no haber dormido.

—Tú también, ¿no? —dice.

> Darle la bolsa del dinero -> N026B | 0 | dale el dinero | =p Le ofreciste la bolsa al hombre del claro. No la tomó.
> Preguntarle qué hay que hacer -> N026 | 0 | pregúntale qué hay que hacer | =m Le preguntaste qué había que hacer. Te lo dijo. | canon
> Salir corriendo -> NF06 | 0 | corre | =g Saliste corriendo. Mandaron a Hector al claro en tu lugar.

## NF06 | 17:06 | Bosque de Wittenham Clumps
@fallo N025
@liberacion
@costo Hector. Lo mandaron al claro en lugar de Kenny.
«corre», dice el mensaje. Le haces caso.

Corres entre los árboles con la bolsa golpeándote la pierna. El dron no te sigue; no le hace falta.

Cuando llegas a la carretera, ves subir por el sendero a un hombre grande, en camisa, sudando. Es Hector. Va hacia el claro.

> Reintentar -> N025 | 0 | — | =g Reintentaste. Hector ya iba subiendo por el sendero. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Viste subir a Hector hacia el claro y no volteaste a mirar. | +no_reintento +lib_bosque

## N026B | 17:07 | Claro del bosque
El hombre no toma la bolsa.

—No es el dinero, muchacho —dice—. Mira arriba.

El dron está quieto sobre ustedes, a quince metros.

—Nos están grabando para alguien. El dinero les da igual. Quieren ver una cosa.

> «¿Qué cosa?» -> N026 | 0 | pregúntale qué cosa | =p «¿Qué cosa?» Te dijo lo que querían ver.
> Tirar la bolsa al suelo -> N026 | 0 | tira la bolsa | =p Tiraste la bolsa al suelo. El dinero les daba igual.
> Mirar al dron -> N026 | 0 | mira al dron | =p Miraste al dron. Él ya te estaba mirando. | silencio

## N026 | 17:08 | Claro del bosque
—Tenemos que pelear —dice el hombre—. Hasta que uno no se levante. El que gane se queda con el dinero y su video no sale. Eso me dijeron.

Le vibra el teléfono; lo mira y lo guarda.

—Me escriben en minúsculas —dice, sin venir al caso—. Y al final de cada orden me piden perdón. ¿A ti también?

> «No pienso pelear.» -> N080 | 0 | niégate a pelear | =g Te negaste a pelear. El hombre tuvo que decidir sin ti.
> «¿Qué hiciste tú?» -> N027 | 0 | pregúntale qué hizo | =m Le preguntaste qué hizo. Te lo preguntó de vuelta. | canon
> Gritarle al dron -> N081 | 0 | grítale al dron | =m Le gritaste al dron. Bajó a tres metros de tu cara.
> Proponerle fingir la pelea para el dron -> N086 | +0.25 | proponle fingir la pelea | =g Le propusiste fingir la pelea para el dron. Nadie se hizo daño. | si:k>=3.5

## N027 | 17:10 | Claro del bosque
—¿Y tú? —dice el hombre—. ¿Qué hiciste?

—Nada. Yo solo… miré fotos.

—Yo también —dice el hombre. Luego, despacio—: ¿De qué edad?

No contestas. No hace falta. Ahora los dos saben lo que había en la pantalla mientras te grababan.

[si:jirafa] Sin querer, piensas en la niña de la jirafa.

> «No es lo mismo.» -> N028 | 0 | dile que no es lo mismo | =p «No es lo mismo», le dijiste. Él no te contestó. | +secreto_revelado
> Echarte a llorar -> N028 | 0 | llora | =p Te echaste a llorar. El dron siguió ahí. | +secreto_revelado
> Sacar la pistola y apuntarte a ti mismo -> N028B | 0 | apúntate a ti mismo | =g Te apuntaste a ti mismo. Quisiste escapar por el único lado que quedaba. | canon +secreto_revelado
> Sacar la pistola y apuntarle a él -> N028C | 0 | apúntale a él | =g Le apuntaste al hombre del claro. Él ya sabía lo que tú sabías. | +secreto_revelado

## N028 | 17:12 | Claro del bosque
El hombre se quita el saco y lo dobla con cuidado sobre una raíz, como si fuera a volver por él.

—Lo siento, muchacho —dice.

> Sacar la pistola y apuntarte a ti mismo -> N028B | 0 | apúntate a ti mismo | =g Te apuntaste a ti mismo. Quisiste escapar por el único lado que quedaba.
> Sacar la pistola y apuntarle a él -> N028C | 0 | apúntale a él | =g Le apuntaste al hombre del claro. Él ya sabía lo que tú sabías.
> Atacar primero -> N030 | -0.5 | ataca primero | =m Atacaste primero. Él apenas se estaba quitando el saco.
> Sentarte en el suelo -> N083 | +0.25 | siéntate en el suelo | =g Te sentaste en el suelo. Decidiste no pelear, pasara lo que pasara.

## N028B | 17:12 | Claro del bosque
@tiempo 8
[si:bajo_rescate&bajo_llamada&k<=1.4] La pistola pesa más que en el banco. Junto al gatillo hay un cable rojo que no estaba, y un cilindro con una palabra escrita a mano: DETONADOR.
Te pones el cañón en la sien. El hombre no se mueve. El dron baja dos metros para verlo mejor.

> Apretar el gatillo -> N029R | -0.5 | aprieta | =g Apretaste el gatillo. Ya no dependía de ti lo que hubiera adentro. | canon
> Bajar la pistola -> N028 | 0 | bájala | =m Bajaste la pistola. El hombre seguía ahí. | silencio
> Tirarla lejos -> N083 | +0.25 | tírala lejos | =g Tiraste la pistola lejos. Ya no había con qué terminar aquello.

## N029 | 17:13 | Claro del bosque
@tiempo 8
Clic.

Nada. La pistola nunca tuvo balas.

El hombre se te echa encima.

> Defenderte -> N030 | 0 | defiéndete | =m Te defendiste. Ahí empezó la pelea que querían ver. | canon
> Dejarte -> NE07 | 0 | déjate | =g No te defendiste. El dron bajó a dos metros para verlo bien. | silencio
> Gritarle: «¡Nos están mirando!» -> N082 | +0.25 | grítale que los miran | =m Le gritaste que los estaban mirando. Se quedó con el puño en el aire.

## N030 | 17:16 | Claro del bosque
@tiempo 8
Ruedan por el suelo. Él pesa más; tú eres más joven. Hay una piedra debajo de tu mano.

Le pegas una vez. Se queda quieto, pero respira.

> Parar -> NE10 | +0.25 | para | =g Paraste. Nadie sabe qué hacer con ese dato.
> Seguir -> N030B | -0.5 | sigue | =g Seguiste golpeando. Ya no se levantó. | canon
> No hacer nada -> N030B | 0 | … | =g No hiciste nada. Él ya no se volvió a levantar. | silencio

## N030B | 17:40 | Arroyo junto al bosque
Te lavas las manos en un arroyo. El agua sale roja y luego ya no.

Arriba, entre los árboles, está el claro. No se oye nada.

> Volver a mirar si respira -> N031 | 0 | vuelve a mirar | =m Volviste a mirar si respiraba. No respiraba. Te quedaste cinco minutos. | +volvio_claro
> Llamar a una ambulancia desde la caseta telefónica de la carretera -> N031 | +0.5 | llama a una ambulancia | =g Llamaste a una ambulancia. Llegó a las 18:20. Nadie te dijo si fue a tiempo. | +llamo_ambulancia
> Irte -> N031 | 0 | vete | =m Te fuiste sin mirar atrás, con la bolsa y con sangre que no era tuya. | canon silencio

## N031 | 18:30 | Carretera junto al bosque
Sales del bosque con la bolsa y con sangre que no es tuya. No sabes cuánto tiempo estuviste ahí adentro.

[si:!secreto_revelado] Mientras te limpias las manos en el pasto, lo piensas por fin con todas las palabras: lo que había en la pantalla mientras te grababan. Fotos. De niños.

Suena el teléfono. Es tu madre, gritando.

—¡A Lindsay y a sus amigas les llegó un video! ¡Dicen que eres tú, mirando… mirando niños! ¡Dime que no es verdad, Kenny! ¡Dímelo!

> Colgar -> N032 | 0 | cuelga | =m Le colgaste a tu madre. Fue lo último que oyó de ti en mucho tiempo. | canon
> «Es verdad.» -> N032 | +0.25 | dile que es verdad | =g «Es verdad», le dijiste a tu madre. Fue lo último que le dijiste en un año. | +confeso_madre
> «No es verdad.» -> N032 | -0.5 | dile que no es verdad | =m «No es verdad», le dijiste a tu madre. Ella ya había visto el video. | +mintio_madre
> «Fue Lindsay. Ella descargó el virus.» -> N032 | -1 | échale la culpa a lindsay | =g Le echaste la culpa a Lindsay. Ella oyó todo desde la cocina. | si:k<=1.4 +culpo_lindsay

## N032 | 18:34 | Carretera junto al bosque
El teléfono vibra una vez más. Es una cara sonriente, amarilla, burlona. Nada más.

A lo lejos, luces azules. Vienen hacia ti.

> Quedarte quieto -> NE01 | +0.25 | quédate quieto | =p Te quedaste quieto. Te esposaron en el acotamiento. | canon silencio
> Correr hacia el bosque -> NE01 | 0 | corre al bosque | =p Corriste hacia el bosque. Veinte metros. | +corrio_final
> Tirar el teléfono -> NE01 | 0 | tira el teléfono | =p Tiraste el teléfono a la zanja. Siguió vibrando entre el pasto. | +tiro_telefono_final

<!-- ============================ RUTA B · BOSQUE ============================ -->

## N080 | 17:09 | Claro del bosque
—Entonces me matas tú o te mato yo —dice el hombre—, pero alguien sale de aquí. Tienen a mi hija en la lista de contactos.

> Sentarte en el suelo -> N083 | +0.25 | siéntate | =g Te sentaste en el suelo. No ibas a pelear, te hiciera lo que te hiciera.
> Atacar primero -> N030 | -0.5 | ataca primero | =m Atacaste primero. Él te había dicho que tenían a su hija en la lista.
> Contarle la verdad de lo tuyo -> N084 | +0.25 | cuéntale la verdad | =g Le contaste la verdad de lo tuyo. Nunca lo habías dicho en voz alta.

## N081 | 17:08 | Claro del bosque
—¡Bajen! —le gritas al dron—. ¡Bajen si son tan hombres!

El dron baja y se queda a tres metros de tu cara. Notas cómo se ajusta la lente.

El hombre recoge una piedra. Luego otra.

> Tirarle piedras con él -> N085 | 0 | tírale piedras | =g Le tiraste piedras al dron junto con él. Por primera vez estuvieron del mismo lado.
> Callarte y escuchar al hombre -> N026 | 0 | cállate. escúchalo | =p Te callaste y escuchaste al hombre. El dron se quedó a tres metros. | silencio

## N082 | 17:16 | Claro del bosque
El hombre se queda con el puño en el aire. Mira hacia arriba, al dron. Le vibra el teléfono en el bolsillo y no lo saca.

> Tirar la pistola lejos -> N083 | +0.25 | tira la pistola | =g Tiraste la pistola lejos. Nadie iba a disparar en ese claro.
> Arrodillarte -> N083 | 0 | arrodíllate | =m Te arrodillaste. Esperaste a ver qué hacía él.

## N083 | 17:16 | Claro del bosque
@ir NE08 si:fue_honesto
@ir N083B
Te quedas en el suelo, con las manos en las rodillas. No vas a pelear.

El hombre te mira un buen rato. Luego saca el teléfono y lee.

## N083B | 17:16 | Claro del bosque
@tiempo 8
El hombre guarda el teléfono. Se le humedecen los ojos.

—Perdón —dice. Y se te echa encima.

> Defenderte -> N030 | 0 | defiéndete | =m Te defendiste. Ya no había otra cosa que hacer ahí.
> Dejarte -> NE07 | 0 | déjate | =g No te defendiste. El hombre lloró mientras lo hacía. | silencio
> Gritarle: «¡Nos están mirando!» -> N082 | +0.25 | grítale que los miran | =m Le gritaste que los estaban mirando. Se quedó con el puño en el aire.

## N086 | 17:10 | Claro del bosque
@ir NE08
@marca fingieron fue_honesto
El hombre te mira. Luego mira al dron.

—¿Fingir? —Lo piensa—. Si lo notan, publican lo de los dos.

Asiente de todos modos.

## N084 | 17:11 | Claro del bosque
@marca fue_honesto secreto_revelado
Se lo dices con todas las palabras. Nunca lo habías dicho en voz alta. Fotos. De niños. Que nunca has tocado a nadie. Que sabes lo que eres.

El hombre escucha sin moverse.

—Yo también —dice al final—. Yo también lo sé.

[si:jirafa] Piensas en la niña de la jirafa y te das asco de pensarlo.

> «Entonces no peleemos.» -> N083 | +0.25 | proponle no pelear | =g «Entonces no peleemos.» Él también sabía lo que era.
> «Mátame tú.» -> NE07 | 0 | pídele que te mate | =g «Mátame tú», le dijiste. Lloró mientras lo hacía.

## N085 | 17:16 | Claro del bosque
La tercera piedra le da. El dron se tambalea y cae entre los helechos, zumbando de lado, como un insecto.

Es barato, de plástico, con una calcomanía de una tienda de electrónica.

Los teléfonos de los dos vibran a la vez.

> Pisar la cámara del dron -> NE09 | 0 | pisa la cámara | =m Pisaste la cámara del dron. El hombre te ayudó. | +piso_dron
> Mirar a la cámara del dron -> NE09 | 0 | mira a la cámara | =m Miraste a la cámara, a tres centímetros. Del otro lado, alguien te miraba.

<!-- ============================ RUTA P · POLICÍA ============================ -->

## N040 | 15:10 | Calle junto al hotel
[si:!secreto_revelado] Hector camina a tu lado hacia la comisaría, rápido, como si tuviera miedo de arrepentirse.

—Lo contamos todo —dice—. Lo mío primero, si quieres. A mí ya me da igual.

Tú sí tienes miedo de arrepentirte. Sabes lo que hay en ese video.

> Seguir caminando con él -> N041B | 0 | sigue con él | =m Seguiste caminando con Hector hacia la comisaría.
> «No puedo ir a la policía.» -> N042 | 0 | dile que no puedes | =m «No puedo ir a la policía», dijiste. Hector te preguntó por qué.
> Salir corriendo -> NF07 | 0 | corre | =g Saliste corriendo. Hector entró solo y ahora el número le pide el doble.

## NF07 | 15:13 | Calle junto al hotel
@fallo N040
@liberacion
@costo Hector. Entró solo a la comisaría y salió solo; desde esa tarde, el número le pide el doble.
«corre», dice el mensaje. Echas a correr. Hector te grita algo. No volteas.

Te escondes en el baño de un McDonald's hasta que deja de vibrar. No deja de vibrar.

> Reintentar -> N040 | 0 | — | =g Reintentaste. A Hector el número le sigue pidiendo el doble. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Hector habló con la policía. Tú no. | +no_reintento +lib_comisaria

## N041B | 15:15 | Puerta de la comisaría de Didcot
@tiempo 12
En la puerta de la comisaría, Hector se detiene.

—Si entramos, se acabó —dice—. Lo de los dos. Para siempre. ¿Seguro?

Les vibra el teléfono. «SI ENTRAN, A LAS 16:00 LO SABRÁ TODO EL MUNDO».

> Entrar -> N041 | +0.25 | entra | =g Entraste a la comisaría con Hector. Se acabó para los dos.
> «Vámonos.» -> N016 | 0 | vámonos | =m «Vámonos.» Estuviste en la puerta y regresaste al auto.
> Quedarte paralizado en la puerta -> N016 | 0 | … | =m Te quedaste paralizado en la puerta. Terminaron otra vez en el auto. | silencio

## N041 | 15:35 | Comisaría de Didcot
Hector habla primero, de pie frente al agente del mostrador. Lo cuenta todo: la mujer de internet, Penny, los niños. Le tiembla la voz, pero no se detiene.

El agente se voltea hacia ti.

—¿Y usted? ¿Qué tienen de usted?

> Decir la verdad -> N043 | +0.5 | di la verdad | =g Le dijiste la verdad al agente. Se lo contaste antes que ellos. | +secreto_revelado
> «Un video mío. Masturbándome.» -> N044 | 0 | di que es un video tuyo | =g Le mentiste al agente sobre el video. A las cuatro llegó la respuesta.
> No decir nada -> N045 | 0 | no digas nada | =m No dijiste nada. El agente esperó y Hector te miró. | silencio

## N042 | 15:12 | Calle junto al hotel
Hector se detiene en seco.

—¿Qué hay en ese video que sea peor que lo que nos pueden obligar a hacer?

> Decírselo -> N046 | +0.25 | díselo | =g Se lo dijiste a Hector. Dio un paso atrás. | +secreto_revelado
> «Nada.» -> N016 | 0 | dile que nada | =m «Nada», le dijiste a Hector. Regresaron al auto.
> Salir corriendo -> NF07 | 0 | corre | =g Saliste corriendo. Hector entró solo y ahora el número le pide el doble.

## N043 | 15:37 | Comisaría de Didcot
Se lo dices. Fotos. De niños. Que te grabaron mirándolas. Que nunca has tocado a nadie.

El agente deja de escribir. Hector da un paso atrás, sin darse cuenta de que lo da.

[si:jirafa] Piensas en la niña de la jirafa. El agente te está mirando como si supiera en qué piensas.

> Pedir que llamen a tu madre antes que ellos -> N043B | +0.25 | que llamen a tu madre | =g Pediste que llamaran a tu madre antes que ellos. Se lo dijiste tú. | +llamo_madre
> Pedir un abogado y no decir nada más -> N043B | 0 | pide un abogado | =m Pediste un abogado y no dijiste nada más.
> «Necesito que alguien me detenga.» -> N043B | +0.5 | pide que te detengan | =g «Necesito que alguien me detenga.» El agente lo anotó palabra por palabra. | +pidio_ayuda

## N043B | 15:40 | Comisaría de Didcot
El agente se aclara la garganta.

—¿Dónde está esa laptop ahora?

[si:borro_portatil] Esta mañana la borraste completa. No sabes si eso se puede deshacer, ni si quieres que se pueda.

> «En mi casa. Vayan por ella.» -> NE02 | +0.25 | diles dónde está | =m Dijiste dónde estaba la laptop. Ya no quedaba nada que esconder.
> «La borré esta mañana.» -> NE02 | 0 | diles que la borraste | =m Dijiste que la borraste. Lo anotaron como posible destrucción de pruebas. | si:borro_portatil +confeso_borrado
> «No lo sé.» -> NE02 | -0.5 | miente | =m «No lo sé», dijiste. Hasta ahí llegó tu confesión.

## N044 | 15:37 | Comisaría de Didcot
El agente asiente, incómodo. Anota los datos, dice que van a rastrear el número y pide que nadie borre nada.

A las 16:00, en la sala de espera, te vibra el teléfono.

«LA POLICÍA. QUÉ PENA».

Y a los nueve segundos te llama tu madre.

> Contestar -> NE03 | 0 | contesta | =m Contestaste. Tu madre lloró de una forma que nunca le habías oído. | +contesto_madre
> No contestar -> NE03 | 0 | no contestes | =p No contestaste. El teléfono sonó once veces. | silencio

## N045 | 15:38 | Comisaría de Didcot
@tiempo 12
No dices nada. El agente espera, y Hector te mira.

Te vibra el teléfono: «SAL DE AHÍ. TIENES 20 MINUTOS PARA LLEGAR AL BANCO».

> Salir -> N047 | 0 | sal de ahí | =g Saliste de la comisaría rumbo al banco. Ya habías estado a un paso.
> Quedarte sentado -> NE03 | +0.25 | quédate | =g Te quedaste sentado. Nadie asaltó nada en tu nombre. | silencio +se_quedo_comisaria

## N046 | 15:14 | Calle junto al hotel
Hector se queda mirándote un buen rato. Luego da un paso atrás.

—¿Niños? —dice—. ¿Niños?

—Nunca he tocado a nadie.

—Yo voy a la policía —dice—. Tú haz lo que quieras. Pero no te acerques a mí.

> Ir con él de todos modos -> N043 | +0.25 | ve con él | =g Fuiste con él de todos modos. Se lo dijiste también al agente.
> Volver al auto tú solo -> N047 | 0 | vuelve al auto | =m Te quedaste sin Hector y sin quien manejara.
> Suplicarle que no cuente lo tuyo -> N047C | -0.5 | suplícale | =m Le suplicaste a Hector que no contara lo tuyo. «Cuéntalo tú», te dijo.

## N047C | 15:15 | Calle junto al hotel
@ir N047
—No voy a contar lo tuyo —dice Hector, sin mirarte—. Voy a contar lo mío. Lo tuyo cuéntalo tú, si tienes los huevos.

Se va. Te quedas en la banqueta con la caja de pastelería.

## N047 | 15:48 | Parada de autobús, Didcot
@tiempo 15
@marca solo
Sin Hector no hay auto. Tomas un autobús hasta la sucursal con la caja en las rodillas. El teléfono te va diciendo las paradas.

«A LAS 16:00 ENTRAS. NADIE MANEJA. CORRES».

> Ir al banco -> N021 | 0 | ve al banco | =g Fuiste al banco solo. Nadie manejaba. | silencio
> Bajarte antes y llamar a tu madre -> N048 | +0.25 | bájate. llama a tu madre | =g Te bajaste antes de llegar y llamaste a tu madre.

## N048 | 15:50 | Parada de autobús, Didcot
Marcas. Suena dos veces.

—¿Kenny? ¿No estabas trabajando?

> Contárselo todo -> NE13 | +0.5 | cuéntaselo todo | =g Se lo contaste todo a tu madre. No colgó. | +secreto_revelado
> «Solo quería oírte.» -> N021 | 0 | dile que solo querías oírla | =m «Solo quería oírte.» Colgaste y fuiste al banco.
> Colgar -> N021 | 0 | cuelga | =m Colgaste sin decirle nada y fuiste al banco. | silencio

<!-- ============================ RUTA A · ALIANZA ============================ -->

## N049 | 14:50 | Comisaría de Didcot
Entras a la comisaría con una caja de pastelería que trae una pistola adentro. El agente del mostrador levanta la vista.

—¿En qué puedo ayudarle?

> Contárselo todo, también lo que hay en el video -> N043B | +0.5 | cuéntaselo todo | =g Se lo contaste todo al agente, también lo del video. | +secreto_revelado +confeso_solo +sin_hector
> Dejar la caja en el mostrador y decir solo que te chantajean -> N044 | 0 | di solo que te chantajean | =m Dejaste la caja y dijiste solo que te chantajeaban. | +sin_hector
> Dar media vuelta -> N014 | 0 | da media vuelta | =m Diste media vuelta y volviste con la caja a seguir las órdenes. | silencio

## N050 | 15:15 | Habitación 412
Hector se sienta en la cama. Ahora sí lo está pensando en serio.

—Si nos negamos los dos a la vez… ¿cuántos crees que somos? El del pastel. Tú. Yo. El dueño de ese auto, seguro.

> Ir al auto a buscar algo de su dueño -> N051 | 0 | busca al dueño del auto | =m Buscaste al dueño del auto. Así encontraste a Georgina.
> Llamar al hombre del casco -> N052 | 0 | llama al del casco | =m Llamaste al hombre del casco. Al día siguiente le tocaba el bosque. | si:contacto_casco
> Tirar los dos teléfonos al río -> NF08 | +0.25 | tiren los teléfonos al río | =g Tiraste los dos teléfonos al río. El trabajo les cayó a una maestra y a un taxista de Reading.

## NF08 | 15:25 | Puente sobre el Támesis
@fallo N050
@liberacion
@costo Hector y Kenny tiraron sus teléfonos; la organización pasó sus tareas a otros dos, una maestra y un taxista de Reading.
El último mensaje dice «tírenlos al río». Los lanzan a la vez, como dos niños. Caen al agua casi sin ruido. Hector se ríe como si le hubieran quitado diez años de encima.

A las 15:40, en la barra de un bar, suena el teléfono del mesero. Contesta, escucha y pregunta en voz alta si alguien se llama Hector.

> Reintentar -> N050 | 0 | — | =g Reintentaste. Una maestra y un taxista de Reading siguen haciendo su parte. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Hector se rio en una banca hasta que dejó de reírse. | +no_reintento +lib_hector

## N051 | 15:28 | Estacionamiento del hotel, nivel -2
En la guantera del auto plateado, una tarjeta: «Georgina Tarrington. Directora general. Hoteles Tarrington».

Georgina contesta al segundo tono. Al principio lo niega todo; después se le quiebra la voz.

—¿A ustedes también?

Lo suyo son unos correos a sus empleados. Racistas, dice, como quien dice «antiguos».

—Escúchenme —añade—. A las cuatro todo el país va a estar mirando al primer ministro. Es el mejor momento del año para enterrar una noticia. Si lo publicamos nosotros a las cuatro, nadie lo va a ver.

> «Hagámoslo. Todos a la vez.» -> N053 | 0 | acepten el plan | =m «Hagámoslo. Todos a la vez.» Georgina entró al plan. | +plan_cuatro +georgina_aliada
> «No confío en ella.» -> N051B | 0 | no confíes | =p «No confío en ella.» Ella te dio la razón.
> «Mejor vamos a la policía.» -> N041 | +0.25 | vayan a la policía | =g Prefirieron la policía a Georgina. Hector habló primero.

## N051B | 15:32 | Teléfono
—Hacen bien en no confiar —dice Georgina—. Yo tampoco confiaría en mí. —Pausa—. Pero yo tengo abogados y un equipo de prensa. Ustedes tienen un pastel. Decidan.

> «Trato hecho.» -> N053 | 0 | acepten | =m «Trato hecho.» Georgina tenía abogados; ustedes, un pastel. | +plan_cuatro +georgina_aliada
> «Vamos a la policía, sin usted.» -> N041 | +0.25 | vayan a la policía | =g Fueron a la policía sin Georgina.
> Colgarle -> N053 | 0 | cuélgale | =p Le colgaste a Georgina. Su parte del plan se quedó en el aire. | silencio

## N052 | 15:30 | Teléfono
El hombre del casco contesta susurrando.

—Yo ya hice lo mío —dice—. Déjenme en paz. —Una pausa—. Me dijeron que mañana me toca el bosque. ¿Saben qué significa eso?

> Contarle lo que planean -> N053B | +0.25 | cuéntale el plan | =g Le contaste al del casco lo que planeaban. A las cuatro, también él lo contó.
> Colgar -> N053 | 0 | cuelga | =p Le colgaste al del casco. Al día siguiente le tocaba el bosque. | silencio

## N053B | 15:40 | Teléfono
El del casco se queda callado tanto rato que crees que colgó.

—Está bien —dice al final—. A las cuatro. Pero si sale mal, que conste que yo no quería.

—¿Qué tienen de ti?

—Mi esposa no sabe que yo… —Se interrumpe—. No importa. A las cuatro.

> «A las cuatro.» -> N053 | 0 | confirma | =p «A las cuatro.» Ya eran uno más. | +casco_aliado
> «No tienes por qué hacerlo.» -> N053 | +0.25 | dile que no tiene por qué | =m Le dijiste que no tenía por qué hacerlo. Lo hizo de todos modos.

## N053 | 15:45 | Habitación 412
El plan cabe en una frase: a las cuatro, cada uno le cuenta lo suyo a la persona a la que más miedo le da contárselo. Si ya lo contaste tú, no hay nada con qué chantajearte.

Hector te mira.

—¿Y tú, muchacho? ¿Qué tienen de ti? Si vamos juntos, vamos juntos.

> Decir la verdad -> N054 | +0.5 | di la verdad | =g Dijiste la verdad. La alianza se acabó en ese momento. | +secreto_revelado
> «Un video mío. Masturbándome.» -> N055 | 0 | miente | =g Les mentiste sobre el video. La alianza duró lo que tardó en llegar.
> No contestar -> N055 | 0 | no contestes | =m No contestaste. Siguieron sin saber a quién tenían al lado. | silencio

## N054 | 15:47 | Habitación 412
Hector se levanta de la cama como si quemara.

—¿Niños?

[si:plan_cuatro] Georgina, en el altavoz, cuelga sin decir nada.

—Yo no voy a arriesgar a mis hijos junto a eso —dice Hector—. Lo siento. No lo siento.

Te vibra el teléfono: «QUEDAN DIEZ MINUTOS».

> Ir al banco tú solo -> N047 | 0 | ve al banco solo | =g Fuiste al banco solo. Diez minutos antes todavía tenías aliados.
> Llamar a tu madre y contárselo tú -> NE14 | +0.5 | llama a tu madre | =g Llamaste a tu madre y se lo contaste tú, en una habitación que no era tuya.
> Tirar el teléfono por la ventana -> NF09 | +0.25 | tira el teléfono | =g Tiraste el teléfono por la ventana. Un mesero lo recogió.

## NF09 | 15:48 | Habitación 412
@fallo N054
@liberacion
@costo Un mesero de un bar de Didcot. Recogió el teléfono de la banqueta; desde esa tarde, también él recibe mensajes.
«tíralo por la ventana». Le haces caso.

El teléfono rebota en el toldo del bar de abajo y cae en la banqueta. Hector ni lo mira.

Desde la ventana ves cómo un mesero lo recoge, mira la pantalla y se lo guarda en el bolsillo.

> Reintentar -> N054 | 0 | — | =g Reintentaste. Al mesero de Didcot le siguen escribiendo. | reintento
> Dejarlo así -> NX01 | 0 | — | =g Lo dejaste así. Tu teléfono vive ahora en el bolsillo de un mesero. | +no_reintento +lib_ventana

## N055 | 16:00 | Habitación 412
A las cuatro, en todas las teles del país, empieza lo del primer ministro.

Hector llama a Penny y se lo cuenta todo, llorando.

[si:georgina_aliada] Georgina publica un comunicado de dos líneas que nadie lee.
[si:casco_aliado] El hombre del casco le manda a su esposa un mensaje que tarda veinte minutos en escribir.

Mientras tanto, el país entero mira otra cosa en la tele.

Te toca a ti. Llamas a tu madre.

—¿Kenny? ¿Qué pasa, cariño?

> Contarle la verdad -> N056 | +0.5 | cuéntale la verdad | =g Le contaste la verdad a tu madre. Ella misma llamó a la policía. | +secreto_revelado
> Contarle la mentira: un video tuyo, nada más -> N057 | -0.5 | cuéntale la mentira | =g Le mentiste a tu madre. A las 16:06 volvió a llamarte.

## N056 | 16:02 | Habitación 412
@ir NE04
Se lo cuentas. No hay forma bonita de decirlo y no la buscas.

Del otro lado no se oye nada durante mucho tiempo. Luego, tu madre, muy bajo:

—¿Por qué me lo cuentas tú?

—Porque si no, te lo iban a contar ellos.

## N057 | 16:03 | Habitación 412
Tu madre suspira, aliviada.

—Ay, cariño. Eso le pasa a todo el mundo. No pasa nada. Ven a casa.

A las 16:05 te vibra el teléfono. Una cara sonriente, amarilla. A las 16:06, tu madre te vuelve a llamar.

> Contestar -> NE05 | 0 | contesta | =p Contestaste. Ya no tenías nada qué decirle.
> No contestar -> NE05 | 0 | no contestes | =p No contestaste. El video ya había llegado. | silencio

<!-- ============================ RUTA R · ARRASTRAR ============================ -->

## N060 | 16:27 | Camino hacia Wittenham Clumps
«UN NOMBRE».

Repasas tu lista de contactos: treinta y dos personas, y ninguna sabe nada de esto.

> Leah, tu compañera del restaurante -> N061 | -0.5 | dales a leah | =g Diste el nombre de Leah, la que te había visto temblar. | +arrastro_leah
> Karen, la mujer de la gasolinera -> N061 | -0.5 | dales a karen | =g Diste el nombre de Karen, que solo te pidió un aventón. | si:conocio_karen +arrastro_karen
> «No conozco a nadie así.» -> N024C | +0.25 | diles que no conoces a nadie | =g «No conozco a nadie así.» Seguiste hacia el claro.

## N061 | 16:29 | Camino hacia Wittenham Clumps
«¿QUÉ ESCONDE?».

> Algo que sabes de verdad -> N061B | -0.5 | diles lo que sabes | =g Contaste algo que sabías de verdad sobre esa persona.
> «No lo sé. Búsquenlo ustedes.» -> N061B | 0 | que lo busquen ellos | =m «Búsquenlo ustedes.» Lo buscaron.
> «Inventen algo.» -> N061B | -1 | que se lo inventen | =g «Inventen algo.» Inventaron. No importó que fuera mentira. | +invento

## N061B | 16:30 | Camino hacia Wittenham Clumps
«ANOTADO».

Y un segundo después:

«UNO MÁS. ALGUIEN DE TU CASA».

> «No.» -> N024C | +0.25 | diles que no | =g «No.» Alguien de tu casa, no. Seguiste hacia el claro.
> No contestar -> N062 | 0 | … | =m No contestaste. «GRACIAS», escribieron. | silencio
> Escribir un nombre -> N061C | -1 | escribe un nombre | =g Empezaste a escribir el nombre de tu madre. Lo escribiste dos veces.

## N061C | 16:31 | Camino hacia Wittenham Clumps
@ir N062
Escribes «Mam». Lo borras. Lo vuelves a escribir.

Esta vez no haces lo que dice el teléfono. No puedes.

«ENTENDIDO. CON UNO BASTA».

## N062 | 16:31 | Camino hacia Wittenham Clumps
«GRACIAS. DEJA LA BOLSA EN EL TRONCO HUECO. VETE A CASA».

Dejas la bolsa en el tronco. Nadie te sigue. El dron se aleja hacia otro lado, hacia otro claro, donde alguien espera para pelear contra alguien que no eres tú.

> Ir a casa -> N063 | 0 | ve a casa | =p Te fuiste a casa. Cenaste con tu familia. | canon
> Esperar a ver quién va al claro -> N062B | 0 | espera a ver quién va | =m Te quedaste a ver. Llegó un chico con uniforme escolar.

## N062B | 16:50 | Orilla del bosque
@ir N063
Desde los árboles ves llegar a un chico con uniforme escolar. Diecisiete años, cuando mucho. Lleva una bolsa deportiva igual a la tuya.

No le ves la cara. No quieres vérsela.

## N063 | 21:40 | Habitación de Kenny
En casa todo es normal. Tu madre hizo pasta. Lindsay hace la tarea en la mesa de la cocina y te roba la mitad del pan. Nadie sabe nada.

[si:arrastro_leah] A las 21:40 te escribe Leah: «Kenny, me está escribiendo un número rarísimo. Dice que te conoce. ¿Qué es esto?».
[si:arrastro_leah&leah_noto] Hoy al mediodía te preguntó si estabas bien. Fue la única persona que lo hizo.
[si:arrastro_karen] A las 21:40 te escribe un número que no tienes guardado: «Soy Karen, la de la gasolinera. Un número me está escribiendo cosas y me pasó el tuyo. Dice que te conoce. ¿Qué es esto?».

> «No sé quién es.» -> NE06 | -0.5 | dile que no sabes quién es | =m «No sé quién es», contestaste. Esa noche ella tampoco durmió.
> Contarle la verdad -> NE06 | +0.25 | cuéntale la verdad | =g Le contaste la verdad: que diste su nombre. «Ojalá te hubieran publicado», escribió. | +conto_leah
> No contestar -> NE06 | 0 | no contestes | =p No contestaste. Esa noche ella tampoco durmió. | silencio

<!-- ============================ RUTA K · KAREN ============================ -->

## N070 | 15:31 | Gasolinera de la A34
@marca karen_sabe
Te bajas y te acercas a Karen antes de que Hector pueda detenerte.

—Nos están chantajeando —le dices—. Nos obligan a hacer cosas. Cuando nos vayamos, llame a la policía.

Karen te mira a ti, luego a Hector, luego la caja de pastelería que traes en la mano.

> Darle la caja -> N070B | +0.25 | dale la caja | =g Le diste la caja a Karen. La pistola se quedó con ella.
> Pedirle que los siga en su auto -> N072 | 0 | pídele que los siga | =m Le pediste a Karen que los siguiera. Hector no dejó de mirar el retrovisor.
> Volver al auto -> N018 | 0 | vuelve al auto | =m Volviste al auto con Karen. Ya no dijo nada en todo el camino.

## N070B | 15:32 | Gasolinera de la A34
—¿Cómo sé que no es una broma? —dice Karen—. ¿Que no están grabando uno de esos videos?

> Enseñarle los mensajes -> N071 | 0 | enséñale los mensajes | =p Le enseñaste los mensajes a Karen. Dejó de pensar que era una broma.
> Abrir la caja enfrente de ella -> N071 | 0 | ábrele la caja | =m Abriste la caja enfrente de Karen. Vio la pistola dentro del pastel. | +karen_vio_pistola
> «No lo sabe. Hágalo de todos modos.» -> N071 | +0.25 | pídele que confíe | =m «Hágalo de todos modos.» Karen te hizo caso sin saber por qué.

## N071 | 15:34 | Gasolinera de la A34
[si:karen_vio_pistola] Karen vio la pistola dentro del pastel. Ya no pregunta nada.

Karen toma la caja como si pesara diez kilos. Se mete a la tienda de la gasolinera y no sale.

Hector arranca sin ti. Te quedas junto a la bomba número cuatro.

Les vibra el teléfono al mismo tiempo, a ti y a Hector, que ya va por la carretera.

«¿DÓNDE ESTÁ EL PASTEL?».

> Contestar: «Se acabó.» -> NE11 | +0.25 | escribe: se acabó | =m Contestaste «Se acabó». Por una vez, tú dijiste la última palabra.
> No contestar -> NE11 | 0 | no contestes | =p No contestaste. Karen ya estaba adentro. | silencio

## N072 | 15:35 | Auto plateado, A34
Karen los sigue en su auto a cincuenta metros. Hector no deja de mirar el retrovisor.

—Me arruinaste, muchacho —dice—. Me arruinaste.

> Decirle a Karen por teléfono que llame ya a la policía -> NE11 | +0.25 | que llame ya a la policía | =g Le dijiste a Karen que llamara a la policía. Los detuvieron antes de llegar al banco. | +karen_llamo
> Decirle a Hector que la despiste -> N020 | -0.5 | que la despiste | =g Le dijiste a Hector que despistara a Karen. Perdiste a la única que quiso ayudarte.

<!-- ============================ RUTA C · CASA ============================ -->

## N090 | 14:00 | Habitación de Kenny
@marca tarde
La casa está vacía. Tu madre está en el trabajo; Lindsay, en la escuela. Abres la laptop.

El teléfono vibra antes de que termine de encender: «¿ADÓNDE VAS, KENNY?».

> Borrarlo todo -> N091 | 0 | bórralo todo | =m Borraste todo. «YA LO TENEMOS», contestaron. | +borro_portatil
> Romper la laptop a golpes -> N091 | 0 | rómpela | =m Rompiste la laptop a golpes. «YA LO TENEMOS», contestaron.
> Cerrarla y salir corriendo hacia el mapa -> N011 | 0 | ciérrala. corre | =p Cerraste la laptop y saliste hacia el mapa.

## N091 | 14:08 | Habitación de Kenny
«NO IMPORTA. YA LO TENEMOS. 19 MINUTOS».

La puerta de la casa se abre. Es Lindsay, con la mochila y la cara roja.

—Me mandaron a casa, tengo fiebre. ¿Qué haces con la laptop?

> Mentirle -> N092 | 0 | miéntele | =p Le mentiste a Lindsay con la laptop en las manos.
> Abrazarla -> N092 | +0.25 | abrázala | =m Abrazaste a Lindsay. Tenía fiebre y no entendió.
> Mandarla a su cuarto -> N092 | 0 | mándala a su cuarto | =p Mandaste a Lindsay a su cuarto. No se fue. | silencio

## N092 | 14:10 | Pasillo de casa
Lindsay no se va. Se queda en el pasillo, mirándote.

—Kenny. ¿Te metiste en algún problema?

> «Sí.» -> N093 | +0.25 | dile que sí | =m «Sí», le dijiste a Lindsay. Ya sabía que algo había.
> «No.» -> N093 | 0 | dile que no | =p «No», le dijiste a Lindsay. Se quedó en el pasillo, mirándote.
> «Si alguna vez ves algo mío en internet, no lo abras. Prométemelo.» -> N093 | 0 | pídele que no lo abra | =g Le pediste a Lindsay que no abriera nada tuyo. Te lo prometió sin entender qué prometía. | +aviso_lindsay

## N093 | 14:12 | Puerta de casa
@ir N011
Sales en la bici a toda velocidad. Vas a llegar tarde; lo sabes desde la primera cuadra.

[si:aviso_lindsay] Lindsay te lo prometió sin entender qué prometía.

<!-- ============================ FINALES ============================ -->

## N065 | 13:44 | Restaurante
Escribes «Leah». Presionas enviar antes de pensarlo.

A las 13:46, a Leah le vibra el teléfono en el bolsillo del delantal. Lo mira y se le cae una charola. Te mira a ti sin saber que fuiste tú. Se quita el delantal y sale corriendo por la puerta de atrás.

«GRACIAS. QUÉDATE AHÍ. TODO NORMAL».

> Seguir recogiendo platos -> N066 | -0.5 | sigue recogiendo platos | =m Seguiste recogiendo platos, como te ordenaron. Leah ya iba por la puerta de atrás. | canon silencio
> Correr detrás de ella -> N066 | +0.25 | corre detrás de ella | =m Corriste detrás de Leah. Te miró sin saber que habías sido tú. | +siguio_leah
> Escribirle a Leah -> N066 | 0 | escríbele a leah | =m Le escribiste a Leah «¿estás bien?». Lo leyó y no contestó. | +escribio_leah

## N066 | 16:00 | Restaurante
[si:siguio_leah] La alcanzas en el estacionamiento. Te mira con el teléfono en la mano y los ojos de quien no entiende nada. —Tengo cuarenta y cinco minutos —dice—. No me preguntes. —Y se sube a un autobús.
[si:escribio_leah] Le escribes «¿estás bien?». Lo lee. No contesta.

A las cuatro, el restaurante entero se queda mirando la tele: lo del primer ministro. Tú miras la puerta de atrás. Leah no vuelve.

> Llamarla -> NE15 | 0 | llámala | =p Llamaste a Leah. No contestó.
> Ir a la policía y contarlo todo -> NE15 | +0.5 | ve a la policía | =g Fuiste a la policía y lo contaste, porque mandaste a otra persona a hacerlo por ti. | +confeso_tarde +secreto_revelado
> No hacer nada -> NE15 | -0.5 | no hagas nada | =g No hiciste nada. Terminaste tu turno y te pagaron las horas. | silencio

## NE14 | 15:55 | Habitación 412
@fin La habitación 412
@titular 16:30 — Un joven confiesa por teléfono a su madre desde un hotel de Didcot
[si:plan_cuatro] Hector se fue. Georgina colgó. Te quedas solo en una habitación de hotel que no es tuya, sentado en una cama que alguien reservó para otra cosa.
[si:!plan_cuatro] Hector se fue. Te quedas solo en una habitación de hotel que no es tuya, sentado en una cama que alguien reservó para otra cosa.

Llamas a tu madre y se lo cuentas. No hay forma bonita de decirlo y no la buscas.

Del otro lado no se oye nada durante mucho tiempo. Luego, muy bajo:

—¿Por qué me lo cuentas tú?

—Porque si no, te lo iban a contar ellos.

A las 16:05 te vibra el teléfono. Una cara sonriente. Ya no queda nada que contar.

## NE15 | 18:40 | Restaurante
@fin En tu lugar
@titular 18:40 — Detenida en Wittenham Clumps una joven de veinticuatro años por el asalto de Didcot
[si:confeso_tarde] Te entregas a las 16:30. Cuando el agente te pregunta por qué lo cuentas ahora, le dices la verdad: porque mandaste a otra persona a hacerlo por ti.
[si:!confeso_tarde] Terminas tu turno y te pagan las horas. Nadie te pregunta por Leah.

A las 18:40, en la tele, una noticia de última hora: una joven detenida en un bosque de Oxfordshire con una bolsa de dinero de un asalto. La foto está borrosa. No hace falta que sea nítida.

[si:!secreto_revelado] Esa noche, a oscuras, piensas por fin en lo que había en la pantalla mientras te grababan. Fotos de niños. Te libraste de que lo supieran. Leah no se libró de nada.

A las 03:12 te vibra el teléfono. No es el número de siempre, y el mensaje no viene en mayúsculas.

«Alguien que te conoce pensó que te gustaría. BLACK MUSEUM. Hoy, 22:45. Entrada para una persona: Kenny».

## NX01 | 19:00 | Didcot
@fin Nadie al otro lado
@titular 16:05 — Se difunde el video de un joven de Didcot
No reintentas.

[si:lib_apagar] Te quedas en tu cuarto con el teléfono apagado. Tu madre grita en la cocina, luego llora, luego deja de hacer ruido.
[si:lib_rio] La caja de pastelería está en el fondo del Támesis. Nadie va a asaltar un banco con esa pistola.
[si:lib_banco] Hector entró solo al banco. No sabes qué pasó después, y no lo vas a buscar.
[si:lib_dinero] Llevas la bolsa del banco en el regazo, en un autobús que va a ninguna parte. Un chico de uniforme camina hacia un bosque en tu lugar.
[si:lib_bosque] Hector subía por el sendero hacia el claro. No volteaste a mirar.
[si:lib_comisaria] Sales del baño del McDonald's a las siete. Hector ya habló con la policía. Tú no.
[si:lib_hector] Los dos teléfonos están en el fondo del río. Hector se ríe en una banca del parque hasta que deja de reírse.
[si:lib_ventana] Tu teléfono vive ahora en el bolsillo de un mesero.
[si:lib_perro] El hombre del perro te acompaña a la comisaría sin soltar la correa.

Lo publican de todos modos, a las 16:05. Siempre lo publican.

[si:!secreto_revelado] Ahora lo saben todos tus contactos, y también tú, con todas las palabras: lo que había en la pantalla mientras te grababan eran fotos de niños.

A las siete, el último mensaje del día llega a un teléfono que ya no le importa a nadie.

## NE01 | 18:40 | Carretera junto al bosque
@fin Shut Up and Dance
@titular 18:40 — Detenido en Wittenham Clumps el autor del asalto de Didcot; hallan un cadáver en el bosque
[si:corrio_final] Corres veinte metros, te tropiezas y ya no te levantas.
[si:tiro_telefono_final] Avientas el teléfono a la zanja. Sigue vibrando entre el pasto.

Te esposan en el acotamiento con la bolsa del dinero todavía colgada del hombro.

El hombre del claro no se volvió a levantar.

[si:volvio_claro] Volviste al claro antes de irte. No respiraba. Te quedaste a su lado cinco minutos, sin saber para qué.
[si:llamo_ambulancia] La ambulancia que llamaste llega al claro a las 18:20. Nadie te dice si llegó a tiempo.

Hector llega a casa y encuentra a Penny sentada en la cocina, con el teléfono en la mano, sin llorar. Georgina Tarrington lee su nombre en una noticia sobre unos correos racistas. A cada uno le llegó la misma cara sonriente.

[si:hector_le_conto] Hector se lo había contado a Penny desde el auto. La cara sonriente no le cuenta nada nuevo.
[si:hector_vinculo] Esa noche, Hector ve tu video de pie en la cocina. Piensa en el muchacho que, en el auto, le habló de su familia.
[si:natasha_vio] La mujer del pasillo del hotel te reconoce en las noticias. Llama a la policía para decir que parecías asustado. Nadie lo anota.
[si:madre_salio] La mujer de la carriola declara que le dijiste que se fuera. Tu abogado lo usa a tu favor. No sirve de nada.

[si:confeso_madre] Le dijiste a tu madre que era verdad. Es lo último que le dices en un año.
[si:mintio_madre] Le dijiste a tu madre que no era verdad. Ella ya había visto el video.
[si:culpo_lindsay] Le dijiste a tu madre que fue culpa de Lindsay. Lindsay lo oyó desde la cocina. Tiene catorce años y lo va a recordar siempre.

Hiciste todo lo que te pidieron. Lo publicaron de todos modos.

## NE02 | 15:50 | Comisaría de Didcot
@fin Antes que ellos
@titular 15:50 — Un joven se entrega en Didcot y confiesa poseer imágenes de abuso infantil
[si:confeso_solo] Se lo cuentas al agente del mostrador con la caja de pastelería entre los dos: lo que había en la pantalla mientras te grababan. Fotos de niños.
[si:llamo_madre] El agente marca el número de tu madre y te pasa el teléfono. Se lo dices tú, con tu voz, antes que nadie. Ella no cuelga. No dice nada, pero no cuelga.
[si:pidio_ayuda] —Necesito que alguien me detenga —le dices al agente. Lo anota palabra por palabra. Luego deja la pluma, sale de detrás del mostrador y se sienta a tu lado, a medio metro, sin tocarte.
[si:confeso_borrado] Les dices que borraste la laptop esta mañana. El agente lo anota como «posible destrucción de pruebas». Tienes diecinueve años y ya sabes lo que significa.

A las 16:00, todas las teles de la comisaría muestran lo del primer ministro. Nadie te mira a ti.

Hoy nadie asalta un banco ni pelea en ningún bosque.

[si:!sin_hector] Hector sale de la comisaría a las cinco y se sienta en la banqueta a llamar a su esposa.

A las 16:05 te vibra el teléfono dentro de la bolsa de pruebas. Una cara sonriente. Llega tarde: ya no queda nada que contar que no hayas contado tú.

## NE03 | 16:40 | Comisaría de Didcot
@fin La versión de Kenny
@titular 16:40 — Detenido en Didcot un joven tras difundirse un video suyo
[si:contesto_madre] Contestas. Tu madre no grita: llora de una forma que nunca le habías oído. A Lindsay le llegó el video. A sus amigas también.
[si:!contesto_madre] No contestas. El teléfono suena once veces. Luego para.

[si:!secreto_revelado] El agente del mostrador ve el video en su propio teléfono. Lo detiene a los tres segundos y te mira. Ahora todo el mundo en la sala sabe lo que había en la pantalla mientras te grababan: fotos de niños.

[si:se_quedo_comisaria] Te quedaste sentado en la comisaría en vez de ir al banco. Nadie asaltó nada en tu nombre.

Te detienen esa misma tarde. No por el chantaje. Por lo que había en el video.

## NE04 | 16:30 | Habitación 412
@fin Todos a la vez
@titular 16:40 — Una madre entrega a su hijo a la policía en Didcot
A las cuatro, mientras el país entero mira lo del primer ministro, le cuentas tu secreto a la persona que más miedo te daba. No eres el único.

Penny corre a Hector de la casa.
[si:georgina_aliada] Georgina Tarrington renuncia el lunes.
[si:casco_aliado] El hombre del casco no vuelve a contestar el teléfono.

[si:casco_aliado] Al día siguiente, el bosque de Wittenham Clumps está vacío. Nadie fue a pelear.

Tu madre misma llama a la policía, a las 16:40. Te deja esperar en la cocina hasta que llegan. No te mira, pero te pone un vaso de agua enfrente.

A las 16:05 les vibraron los teléfonos a todos. Una cara sonriente. Esta vez no venía con nada adjunto.

## NE05 | 16:06 | Habitación 412
@fin La mentira
@titular 19:00 — Detenido un joven de diecinueve años tras difundirse un video suyo
El video te llegó a ti también, igual que a tus treinta y dos contactos, a Lindsay y a todas sus amigas.

Hector lo ve en su teléfono, de pie junto a la ventana. Te mira como se mira algo pisado.

—Nos vendiste a todos —dice—. Te creímos y nos vendiste.

La alianza duró exactamente lo que tardó en llegar el video. Penny perdona a Hector un año después. A ti no te perdona nadie.

Te detienen a las siete, y no por el chantaje: por lo que había en el video.

## NE06 | 21:50 | Habitación de Kenny
@fin Invitación
@titular Ninguna noticia sobre Kenny
[si:conto_leah] Le cuentas la verdad: que diste su nombre para salvarte. Ella tarda una hora en contestar. Solo escribe: «Ojalá te hubieran publicado».
[si:!conto_leah] No le cuentas nada. Esa noche ella tampoco duerme.

[si:invento] Lo que dijeron de ella era mentira. Te lo inventaste tú. No importó.

[si:!secreto_revelado] Acostado en la cama, a oscuras, piensas por fin en lo que había en la pantalla mientras te grababan. Fotos de niños. Te libraste de que se supiera. De haberlo hecho no te libras.

A las 03:12 te vibra el teléfono. No es el número de siempre, y el mensaje no viene en mayúsculas.

«Alguien que te conoce pensó que te gustaría. BLACK MUSEUM. Hoy, 22:45. Entrada para una persona: Kenny».

## NE07 | 17:20 | Claro del bosque
@fin El otro gana
@titular 18:30 — Hallan el cuerpo de un joven de diecinueve años en Wittenham Clumps
No te defiendes. El hombre llora mientras lo hace. Dice tu nombre, aunque tú nunca se lo dijiste; se lo dijeron ellos.

El dron baja a dos metros para verlo bien.

[si:!secreto_revelado] Antes del final, piensas en lo que había en la pantalla mientras te grababan. Fotos de niños. Es lo último que piensas.

El hombre se lleva el dinero. A las 18:00 le llega una cara sonriente con un video adjunto. Lo publicaron de todos modos.

El tuyo también.

## NE08 | 17:30 | Claro del bosque
@fin Dos que no
@titular 18:10 — Detenidos dos hombres sentados en un claro de Wittenham Clumps
[si:fingieron] Ruedan por el suelo sin pegarse de verdad. El dron baja hasta casi tocarlos. A los dos minutos, los teléfonos vibran a la vez: «NO NOS GUSTA QUE NOS MIENTAN». El hombre se sienta contra un árbol y se ríe hasta llorar.
[si:!fingieron] El hombre lee el mensaje. Lo vuelve a leer. Luego guarda el teléfono y se sienta en el suelo, a tres metros de ti, con la espalda contra un árbol.
[si:!fingieron] Por primera vez en todo el día, el hombre no hace lo que dice su teléfono.

El dron se queda encima un buen rato. Luego se va.

A las 18:00 les vibran los teléfonos a la vez. Una cara sonriente. Lo publican todo, lo tuyo y lo suyo.

Cuando llega la policía, los encuentra sentados en el mismo lugar. Nadie se movió y nadie murió.

## NE09 | 17:20 | Claro del bosque
@fin El dron
@titular 20:00 — Detenido el autor del asalto de Didcot; entregó un dron destrozado
[si:piso_dron] Pisas la cámara hasta que el plástico cruje. El hombre te ayuda.
[si:!piso_dron] Miras a la cámara del dron, a tres centímetros. Del otro lado, alguien te está mirando a ti. No sabes quién. Lo sabrás.

Los mensajes llegan a las 17:21. Una cara sonriente para cada uno. Lo publican todo.

Pero nadie pelea en el claro. El hombre y tú se van del bosque por caminos distintos, sin despedirse.

[si:!secreto_revelado] Mientras bajas la colina, sabes que esta noche todos tus contactos sabrán lo que mirabas. Fotos de niños. Lo dices en voz alta, solo, para acostumbrarte.

Te detienen a las ocho. Por el banco, y por lo otro.

## NE10 | 17:25 | Claro del bosque
@fin Ganar
@titular 18:45 — Detenido el autor del asalto de Didcot; un herido grave en el bosque
Paras. El hombre respira, sangrando, con los ojos abiertos. Está vivo.

El dron se queda encima un rato y se va. El teléfono te felicita con una cara sonriente.

A las 18:00 lo publican de todos modos, lo tuyo y lo suyo. Ganar no servía para nada. Nunca sirvió.

[si:!secreto_revelado] Todos tus contactos saben ya lo que había en la pantalla mientras te grababan. Fotos de niños.

Te detienen en el acotamiento con la bolsa del dinero. El hombre del claro declara contra ti dos meses después. Dice que paraste. Nadie sabe qué hacer con ese dato.

## NE11 | 16:00 | A34, camino de Didcot
@fin Karen
@titular 16:00 — Frustrado un asalto en Didcot gracias a una llamada
[si:karen_llamo] Karen llama a la policía a las 15:50. Los detienen a la entrada del estacionamiento del banco, con el pastel en tus rodillas.
[si:!karen_llamo] Karen le entrega la caja al empleado de la gasolinera y le pide que llame a la policía. Llegan en ocho minutos.

Nadie asalta nada. A las 16:00, todos los agentes miran de reojo la tele del primer ministro mientras te toman la declaración.

A las 16:05, los teléfonos vibran. Una cara sonriente. Lo publican todo: lo de Hector, lo de Georgina, lo tuyo. Karen lo ve en su propio teléfono, sentada en una banca de la gasolinera.

[si:!secreto_revelado] Karen descubre lo que mirabas al mismo tiempo que tu madre. Fotos de niños. Después dirá que te ayudó sin saber a quién ayudaba.

## NE13 | 16:20 | Parada de autobús, Didcot
@fin En una parada de autobús
@titular 16:20 — Una madre entrega a su hijo a la policía en Didcot
Se lo cuentas a tu madre en una parada de autobús, con una caja de pastelería en las rodillas y una pistola adentro.

Ella no cuelga. Respira. Te pregunta dónde estás.

A las 16:00, la pantalla de la parada pasa a mostrar lo del primer ministro. La gente de la parada se acerca a mirar. Nadie te mira a ti.

A las 16:05 te vibra el teléfono. Una cara sonriente. Llega tarde: ya no queda nada que contar que no hayas contado tú.

Tu madre llega en el auto a las 16:20. Llama ella misma a la policía desde ahí, contigo al lado. Deja la caja en el asiento de atrás sin abrirla.

Hoy nadie asalta ningún banco, y en el bosque no pelea nadie.

## NE12 | 16:03 | Sucursal bancaria, Didcot
@fin La pistola en el mostrador
@titular 16:40 — Un joven deja una pistola en el mostrador de un banco de Didcot y espera a la policía
Dejas la pistola en el mostrador. La cajera la mira. Tú también.

Sales con las manos vacías y los pantalones mojados.

[si:!solo] Hector te ve salir sin la bolsa y arranca sin ti.

Te sientas en la orilla de la banqueta. Nadie te detiene: adentro, todos miran la tele.

A las 16:05 te vibra el teléfono. Una cara sonriente. A las 16:06, te llama tu madre.

[si:!secreto_revelado] Esta tarde, todos tus contactos van a saber lo que había en la pantalla mientras te grababan. Fotos de niños.

Cuando por fin llega la policía, a las 16:40, sigues sentado en la banqueta. Te pones de pie antes de que te lo pidan.

<!-- ============================ ADAPTACIÓN: RUTAS DE JULIÁN ============================ -->

## N028C | 17:12 | Claro del bosque
@tiempo 8
[si:bajo_rescate&bajo_llamada&k<=1.4] La pistola pesa más que en el banco. Junto al gatillo hay un cable rojo que no estaba, y un cilindro con una palabra escrita a mano: DETONADOR.
Le apuntas al pecho. El hombre levanta las manos a medias, como si eso sirviera de algo. El dron baja dos metros para verlo mejor.

—Hazlo —dice. No sabes si es un reto o una súplica.

> Apretar el gatillo -> N029V | -0.5 | aprieta | =g Apretaste el gatillo contra el hombre del claro. Lo decidiste tú.
> Bajar la pistola -> N028 | 0 | bájala | =m Bajaste la pistola. El hombre te siguió mirando. | silencio

## N029R | 17:13 | Claro del bosque
@ir NE18 si:bajo_rescate&bajo_llamada&k<=1.4
@ir N029

## N029V | 17:13 | Claro del bosque
@ir NE19 si:bajo_rescate&bajo_llamada&k<=1.4
@ir N029

## NE18 | 17:13 | Claro del bosque
@fin Confeti
@marca confeti
@titular 18:05 — Hallan muerto a un joven en Wittenham Clumps; detienen a un hombre en el lugar
Esta vez no hace clic.

No alcanzas a oír el disparo. El resto lo registra el dron.

El cable rojo se tensa. El cilindro hace un ruidito de juguete. Y entonces, sobre el claro, el dron abre una compuerta y suelta confeti.

Papelitos de colores caen despacio sobre la bolsa del dinero, sobre el saco doblado, sobre ti. No hay explosión. Nunca iba a haberla. El detonador no estaba conectado a nada.

En tu bolsillo, el teléfono vibra: una cara sonriente, amarilla, burlona.

A las 17:40 llega la policía. Arrestan al otro hombre, que sigue de pie junto a tu cuerpo, con confeti en el pelo y sin saber explicarle a nadie qué pasó.

A las 18:00 publican todo: lo tuyo, lo suyo y los papelitos. Es el video más compartido del día, después de lo del primer ministro.

## NE19 | 17:13 | Claro del bosque
@fin Confeti
@marca confeti
@titular 18:05 — Detenido en Wittenham Clumps el autor del asalto de Didcot; un hombre muerto a tiros
Esta vez no hace clic.

El disparo le abre la camisa a la altura del pecho. El hombre se sienta en el suelo, despacio, y se mira como si se hubiera manchado. Luego ya no mira nada.

El cable rojo se tensa. El cilindro hace un ruidito de juguete. Te tiras al suelo con los brazos sobre la cabeza.

Sobre el claro, el dron abre una compuerta y suelta confeti.

Papelitos de colores caen despacio sobre la bolsa del dinero, sobre el saco doblado, sobre él. No hay explosión. Nunca iba a haberla. El detonador no estaba conectado a nada.

El teléfono vibra: una cara sonriente, amarilla, burlona.

A las 17:40 llega la policía. Te esposan de rodillas, con confeti en el pelo.

A las 18:00 publican todo: lo tuyo, lo suyo y los papelitos. Es el video más compartido del día, después de lo del primer ministro.

## N023H | 16:08 | Auto plateado
Le enseñas tu teléfono a Hector, con el pulgar sobre lo que no quieres que lea.

Podrías decirle que el mensaje está mal. Que a él le toca el bosque y a ti quemar el auto. Es un hombre de cincuenta años, sudado y asustado. Va a creerte.

> «Te toca a ti el bosque.» -> NE20 | -1 | miéntele. que vaya él | =g Mandaste a Hector al bosque con tu mentira. Tiene dos hijos. Ya los viste.
> Decirle la verdad -> N024 | +0.25 | dile la verdad | =m Le dijiste a Hector la verdad del mensaje. Cada quien siguió con lo suyo.

## NE20 | 21:00 | Didcot
@fin Arrastrar
@titular 19:10 — Detenido un padre de familia en Wittenham Clumps; hallan un cadáver en el bosque
Hector agarra la bolsa y se va sin voltear. Tú quemas el auto de Georgina con las manos temblando. Es lo más fácil que has hecho en todo el día.

A las 19:10 lo detienen en la carretera, con sangre hasta los codos, preguntándole a la policía por un muchacho. Tú no estás en ningún claro. Tus manos están limpias.

A las 18:00 ya habían publicado todo de todos modos. Lo suyo, lo tuyo. Te detienen en casa a las nueve, frente a tu madre.

Penny se lleva a los niños esa misma noche. Hector los vuelve a ver cuatro años después, con un cristal de por medio.

Te dijo «muchacho» hasta el final.

## NF11 | 14:27 | Restaurante
@fallo N006
@costo Lindsay, tu hermana. Le llegó el primer video; desde esa tarde, también ella recibe mensajes.
El número te escribió que terminaras tu turno. Le haces caso.

Limpias tres mesas más. A las 14:27 el teléfono deja de contar minutos.

«TARDE. EMPEZAMOS POR TU HERMANA».

A las 14:29, tu madre te llama. Lindsay salió de la escuela sin avisarle a nadie. No está contestando.
