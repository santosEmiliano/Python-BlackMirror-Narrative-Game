# El rescate
@capitulo rescate
@episodio The National Anthem (Black Mirror, T1E1, 2011)
@sujeto Michael Callow, primer ministro del Reino Unido
@palabra CÁLLATE
@dia mañana
@inicio R000

<!--
Rutas:
  Prólogo  R001-R007  (todas)
  Ruta S   S001-S065  «Silencio»: aviso D, el montaje, el dedo, el ultimátum. Contiene la línea original.
  Ruta V   V001-V022  «Verdad»: hablarle al país, quitarle la audiencia, salir a buscarla.
  Ruta C   C001-C028  «Caza»: encontrar al secuestrador y descubrir que también obedece.
Regla de la princesa: el plan del secuestrador es soltarla a las 15:30 en el puente del Milenio.
Solo cambia si el primer ministro anuncia en voz alta que se niega antes de esa hora.
-->

## R000 | | Vestíbulo, frente a la primera puerta
@ir R001
EXHIBICIÓN 1 · EL RESCATE

La placa dice: «Secuestran a la princesa más querida del país. El rescate no se paga con dinero».

Debajo, en letra más pequeña: «¿Y si hubieras estado ahí para decidir?».

La voz del curador suena muy cerca de tu oído:

—Acomódate. A partir de ahora, eres él.

## R001 | 04:12 | Dormitorio, Downing Street
@tiempo 12
Dos cosas pasan a la vez.

El teléfono rojo del buró, el oficial, el que nunca suena de noche, suena.

Y tu teléfono personal, el que solo tiene treinta contactos, vibra boca abajo junto al vaso de agua.

Jane se da la vuelta bajo la sábana.

> Contestar el teléfono oficial -> R002 | 0 | Contesta el oficial. | =p Contestaste primero el teléfono oficial. El personal siguió vibrando junto al vaso de agua. | canon
> Voltear tu teléfono personal -> R003 | 0 | Mira tu teléfono primero. | =p Viste la foto antes que nadie. Por un minuto fuiste el único en el país que lo sabía.
> No moverte -> R002 | 0 | … | =p No te moviste. El teléfono rojo decidió por ti. | silencio

## R002 | 04:13 | Dormitorio, Downing Street
@tiempo 12
El teléfono rojo no deja de sonar hasta que contestas. Es Alex Cairns, la ministra del Interior. Nunca la habías oído hablar tan despacio.

—Señor primer ministro. Secuestraron a la princesa Susannah. Hay un video. Lo esperamos en la sala COBR.

Cuelgas. Tu teléfono personal sigue vibrando. Número desconocido.

Una foto: Susannah atada a una silla, el rímel corrido, mirando a la cámara. Debajo, un mensaje:

«Este número es tu única línea con ella. Si alguien se entera de que existe, ella muere».

> Guardar el teléfono en el bolsillo de la bata -> R004 | 0 | Guárdalo. No digas nada. | =m Guardaste el teléfono en la bata. Desde ese bolsillo te mandaron todo el día. | canon silencio
> Escribirle al número: «¿Quién eres?» -> R005 | 0 | Pregúntale quién es. | =m Le escribiste al número. Desde el primer minuto supieron que ibas a contestar.
> Reenviarle la foto a Cairns -> RF01 | 0 | Reenvíasela a Cairns. | =g Le reenviaste la foto a Cairns. Una mano entró a cuadro con unas tijeras de podar.

## R003 | 04:12 | Dormitorio, Downing Street
@tiempo 12
Volteas el teléfono. Número desconocido.

Una foto: la princesa Susannah atada a una silla, el rímel corrido, mirando a la cámara. Debajo:

«Este número es tu única línea con ella. Si alguien se entera de que existe, ella muere».

El teléfono rojo vuelve a sonar. Jane prende la lámpara y te ve la cara.

—Michael, ¿quién es?

> Contestar el rojo y darle la espalda a Jane -> R004 | 0 | Contesta el rojo. Que Jane no vea la pantalla. | =p Le diste la espalda a Jane. Fue lo primero que le ocultaste ese día. | silencio
> Borrar la foto antes de que Jane se acerque -> R004 | -0.5 | Borra la foto. | =m Borraste la foto con Jane a un metro de ti. Ella no vio nada. Tú sí. | +foto_borrada
> Enseñarle la foto a Jane -> RF02 | 0 | Enséñasela a Jane. | =g Le enseñaste la foto a Jane. Desde esa mañana, también ella recibe mensajes.

## R004 | 04:15 | Dormitorio, Downing Street
[si:foto_borrada] El teléfono rojo vuelve a sonar. Lo contestas al tercer intento: es Cairns. Secuestro, video, sala COBR.
[si:!foto_borrada] Te pones la bata. Cairns ya te lo dijo por el teléfono rojo: secuestro, video, sala COBR.

Abajo ya se oyen pasos, puertas, alguien que corre por un pasillo donde nadie corre nunca.

Jane está sentada en la cama, ya completamente despierta.

—Michael. ¿Qué pasa?

> Contarle lo del secuestro, pero no lo del número -> R006 | +0.25 | Cuéntale lo del secuestro. Nada más. | =m Le contaste a Jane lo del secuestro. Por lo menos no se enteró por televisión. | +jane_sabe
> «Nada. Un asunto de seguridad. Duérmete.» -> R006 | 0 | Miéntele. | =m Le dijiste a Jane que no pasaba nada. Se enteró por una chica de la escolta. | canon
> Abrazarla sin decir nada -> R006 | 0 | Abrázala. No digas nada. | =p Abrazaste a Jane sin explicarle nada. Se enteró por una chica de la escolta.

## R005 | 04:14 | Dormitorio, Downing Street
Escribes «¿Quién eres?» con el pulgar torpe. La respuesta llega antes de que termines de respirar:

«No importa quién soy. Importa lo que hagas».

Y un segundo después: «Baja. Actúa normal».

> Pedir una prueba de que sigue viva -> R005B | 0 | Pide una prueba de vida. | =m Pediste una prueba de vida. Te mandaron un video con campanas al fondo.
> Obedecer y guardar el teléfono -> R004 | 0 | Obedece. Guárdalo. | =p Obedeciste a la primera: «Baja. Actúa normal». Ya te estaban entrenando.

## R005B | 04:15 | Dormitorio, Downing Street
Llega un video de cuatro segundos. Susannah, con la boca seca, mira a la cámara y dice:

—Hazle caso.

Al fondo, muy bajo, suenan campanas.

> Guardar el video -> R004 | 0 | Guárdalo. | =m Guardaste el video de las campanas. Era la única pista que te mandaron sin querer. | +tiene_video
> Borrarlo para que nadie lo encuentre -> R004 | 0 | Bórralo. | =m Borraste el video para que nadie lo encontrara. Con él se fueron las campanas.

## RF01 | 04:16 | Dormitorio, Downing Street
@fallo R002
@costo Alex Cairns, ministra del Interior. Vio la foto; desde esa mañana, también ella recibe mensajes.
Lo que te ordena el número no tiene sentido, pero lo haces: reenvías la foto. Ves aparecer las dos palomitas azules.

Cuatro minutos después, en la sala COBR, todos miran un video nuevo: Susannah llora y una mano entra a cuadro con unas tijeras de podar.

Tu teléfono personal vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## RF02 | 04:16 | Dormitorio, Downing Street
@fallo R003
@costo Jane Callow. Vio la foto; desde esa mañana, también ella recibe mensajes.
El número te pide que se la enseñes. No entiendes por qué. Lo haces.

Jane mira la foto. Se tapa la boca. Antes de que puedas detenerla, ya está marcando el número de la escolta.

—Hay un teléfono —le dice a alguien—. Michael tiene un teléfono.

El tuyo vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## R006 | 04:40 | Sala COBR
La sala COBR huele a café recalentado. Están Cairns; Tom Blice, de prensa; Julian Hereford, tu jefe de gabinete, y Walker, de la policía.

En la pantalla grande, el video. Susannah lee un papel con la voz rota:

—El primer ministro, Michael Callow, a las cuatro de la tarde de hoy, tendrá relaciones sexuales completas y sin simulación con un cerdo, en vivo, en todas las cadenas nacionales…

Nadie te mira. Todos te están mirando.

> Ordenar que nadie salga y que entreguen sus teléfonos -> R007 | 0 | Que nadie salga. Que entreguen los teléfonos. | =m Hiciste que todos entregaran sus teléfonos. El tuyo siguió en tu bolsillo. | +telefonos_confiscados
> Preguntar cuánta gente lo ha visto -> R007 | 0 | Pregunta cuántos lo han visto. | =p Preguntaste cuánta gente lo había visto. Tu primera duda fue el público, no ella. | canon
> Llamar al palacio antes de hacer cualquier otra cosa -> R006B | +0.25 | Llama al palacio. | =m Llamaste al palacio antes que a nadie. Te contestaron con una sola palabra: todo.

## R006B | 04:44 | Sala COBR
El secretario privado del rey contesta al primer tono, como si llevara toda la noche despierto.

—Su Majestad confía en que el Gobierno hará todo lo necesario, primer ministro. Todo.

Lo repite: todo. Hace una pausa para que entiendas que en esa palabra también cabe lo de las cuatro de la tarde.

> «Haré todo lo que esté en mis manos.» -> R007 | 0 | Promételo todo. | =m Le prometiste al palacio hacer todo. Esa palabra ya incluía las cuatro de la tarde. | +promesa_palacio
> «Hay cosas que no voy a hacer.» -> R007 | +0.25 | Dile que hay límites. | =m Le marcaste un límite al palacio. Se lo contaron a Cairns. | +limite_palacio
> Colgar sin prometer nada -> R007 | 0 | Cuelga sin prometer nada. | =p Colgaste sin prometer nada. En el palacio también tomaron nota de eso. | silencio

## R007 | 04:52 | Sala COBR
Blice voltea su laptop hacia ti.

—Lo subieron a YouTube a las cuatro y dos. Lo quitamos a las cuatro y veintiuno. Lo vieron cincuenta mil personas antes. Ya hay copias por todas partes.

Hereford carraspea.

—Podemos pedir un aviso D: que los medios no lo toquen. Es voluntario, pero siempre lo han respetado.

Cairns no dice nada. Te mira como se mira a un caballo antes de comprarlo.

> Pedir el aviso D: silencio total -> S001 | 0 | Pide el aviso D. Silencio total. | =g Pediste silencio a los medios. Duró menos de tres horas. | canon
> Salir tú a contarlo antes de que lo cuenten otros -> V001 | +0.25 | Adelántate. Cuéntalo tú. | =g Saliste a contarlo tú antes de que amaneciera. Desde ese momento, el país te miró a ti.
> Olvidarte de la prensa: todo a encontrar al secuestrador -> C001 | 0 | Olvida la prensa. Encuéntralo. | =g Pusiste todo a encontrar al secuestrador. Encontrarlo no te iba a decir quién le escribía.

<!-- ============================ RUTA S · SILENCIO ============================ -->

## S001 | 05:30 | Pasillo de Downing Street
Cairns camina a tu lado sin mirarte.

—Hay maneras de cumplir la exigencia sin que usted la cumpla, primer ministro.

—¿Qué maneras?

—Prefiero que usted pueda decir que no sabía nada.

> «Entonces no quiero saberlo.» -> S002 | 0 | Dile que no quieres saberlo. | =g Dejaste que Cairns preparara al doble sin preguntar. De ahí salieron la foto y el dedo. | canon +falso_secreto
> «Explíquese, Alex.» -> S003 | 0 | Que se explique. | =m Preguntaste qué maneras había. Ya no pudiste decir que no sabías nada.
> «Nada a mis espaldas. Ni hoy ni nunca.» -> S004 | +0.25 | Prohíbele hacer nada a tus espaldas. | =m Le prohibiste a Cairns actuar a tus espaldas. Te contestó demasiado rápido.

## S003 | 05:34 | Pasillo de Downing Street
—Un actor —dice Cairns—. Un cuerpo parecido al suyo. Su cara, puesta encima por computadora. Nadie lo notará.

—¿Y si él lo nota?

—Entonces habremos perdido lo mismo que si no hacemos nada.

> «Hágalo.» -> S002 | -0.5 | Autorízalo. | =g Autorizaste al doble. Te grabaron la cara para ponérsela a otro. | +falso_aprobado
> «No. Si se da cuenta, la mata.» -> S002 | +0.25 | Rechaza el montaje. | =m Rechazaste al doble porque podía costarle la vida a ella. Era lo correcto y no detuvo a Cairns. | +falso_rechazado
> «Haga lo que tenga que hacer. Yo no sé nada.» -> S002 | -0.5 | Que lo haga. Tú no sabes nada. | =g Dijiste «yo no sé nada». Cuando salió la foto de la máscara, nadie te creyó. | +falso_secreto

## S004 | 05:34 | Pasillo de Downing Street
Cairns se detiene.

—Como usted diga.

Lo dice demasiado rápido.

> Pedirle a Hereford que no la pierda de vista -> S002 | 0 | Que Hereford la vigile. | =g Pusiste a Hereford a vigilar a Cairns. Por eso nunca hubo actor ni máscara. | +falso_rechazado +hereford_vigila
> Creerle -> S002 | 0 | Créele. | =m Le creíste a Cairns. Hizo exactamente lo que le prohibiste. | +falso_secreto

## S002 | 06:15 | Cocina del departamento privado
Nadie toca el desayuno. Jane está de pie junto a la ventana.

[si:jane_sabe] —¿Lo vas a hacer? —pregunta, sin voltearse.
[si:!jane_sabe] —Me lo contó una de las chicas de la escolta —dice, sin voltearse—. Tú no. ¿Lo vas a hacer?

> «No. Jamás.» -> S005 | 0 | Dile que jamás. | =m Le prometiste a Jane que jamás. Fue lo primero que rompiste. | canon +promesa_jane
> «No lo sé.» -> S005 | +0.25 | Dile la verdad: no lo sabes. | =p «No lo sé», le dijiste a Jane. Fue lo más honesto que dijiste en toda la mañana.
> Salir de la cocina sin contestar -> S005 | -0.5 | Sal sin contestar. | =m Saliste de la cocina sin contestarle a Jane. Ella se quedó con la pregunta.

## S005 | 07:40 | Despacho del primer ministro
Una cadena estadounidense rompió el aviso D a las siete. A las siete y veinte lo rompieron las británicas: «No podemos ser los únicos que no lo cuentan».

En la pantalla del despacho, tu cara junto a la de un cerdo. Abajo, una encuesta en vivo: el 72 % cree que no debes hacerlo.

—Ahora todo el mundo opina —dice Blice.

> Salir a la puerta a dar una declaración -> S006 | 0 | Sal a declarar. | =p Saliste a la puerta a declarar. Nadie recuerda qué dijiste; todos recuerdan al cerdo.
> Llamar a los directores de las cadenas, uno por uno -> S006 | -0.5 | Llama a los directores. Amenázalos. | =m Llamaste a los directores uno por uno. Ninguno quitó tu cara y todos anotaron que llamaste.
> No decir nada. Que hablen. -> S006 | 0 | No digas nada. | =p No dijiste nada y dejaste que hablaran. Hablaron. | canon

## S006 | 08:30 | Despacho del primer ministro
@ir S010 si:falso_aprobado
@ir S030 si:hereford_vigila
@ir S020
Pasa una hora sin que nadie te diga nada. En este edificio, eso significa que alguien está decidiendo algo sin ti.

## S010 | 10:40 | Despacho del primer ministro
Callett, de los servicios especiales, al teléfono:

—Tenemos al actor. Rod Senseless. El problema son las especificaciones del secuestrador: señal en vivo, sin edición, una cámara concreta. Para que la cara funcione necesitamos grabarlo a usted. Expresiones. Movimiento.

—¿Qué expresiones?

Callett tarda en contestar.

> Grabar tu cara para el montaje -> S011 | -0.5 | Graba tu cara. | =m Grabaste tu cara para el montaje. Catorce técnicos vieron todas tus expresiones.
> Que usen material de archivo -> S011 | 0 | Que usen material de archivo. | =p Pediste que usaran material de archivo. No tuviste que hacer ningún gesto frente a nadie.
> Cancelar el montaje -> S030 | +0.25 | Cancélalo. | =g Cancelaste el montaje a tiempo. Callett colgó sin despedirse y no quedó nada que filtrar.

## S011 | 11:20 | Videollamada con el estudio
Hay catorce técnicos en el estudio. Uno se ríe por algo que ve en su teléfono y lo esconde cuando nota que la cámara lo enfoca.

[si:telefonos_confiscados] Te acuerdas de la sala COBR esta mañana: la caja de cartón llena de teléfonos.

> Ordenar que les quiten los teléfonos a todos -> S012 | 0 | Que les quiten los teléfonos. | =g Mandaste quitarles los teléfonos a los técnicos. Por eso la foto de la máscara nunca salió.
> «Son profesionales. Que sigan.» -> S020 | 0 | Que sigan trabajando. | =g Dijiste «son profesionales». Uno de ellos no pudo aguantarse y la foto le dio la vuelta al país.

## S012 | 13:10 | Despacho del primer ministro
Nadie ha filtrado nada. En el estudio, Rod Senseless ensaya con una máscara de malla que lleva tu cara impresa. Callett dice que a las cuatro será imposible notar la diferencia.

—Casi imposible —corrige Hereford.

Jane llama por tercera vez.

> Contestarle a Jane -> S013 | 0 | Contéstale a Jane. | =p Le contestaste a Jane a la tercera llamada.
> Dejarlo sonar -> S014 | 0 | No contestes. | =p Dejaste sonar el teléfono. Era la tercera vez que Jane te llamaba. | silencio

## S013 | 13:12 | Despacho del primer ministro
[si:promesa_jane] —Me prometiste que jamás —dice Jane.
[si:!promesa_jane] —Dime qué vas a hacer —dice Jane.

> Contarle lo del actor -> S014 | +0.25 | Cuéntale lo del actor. | =m Le contaste a Jane lo del actor. Desde entonces ella también carga con la mentira. | +jane_sabe_falso
> «Confía en mí.» -> S014 | 0 | Pídele que confíe en ti. | =p «Confía en mí», le dijiste a Jane mientras un actor ensayaba con tu cara.
> Colgar -> S014 | -0.5 | Cuélgale. | =m Le colgaste a Jane. Así no tuviste que decidir qué mentira contarle.

## S014 | 15:20 | Despacho del primer ministro
@tiempo 15
Faltan cuarenta minutos. Callett, en voz baja:

—Hay un treinta por ciento de probabilidades de que el secuestrador detecte el montaje.

Cairns te sostiene la mirada. En once horas no lo había hecho ni una vez.

—Si lo detecta, perdemos a la princesa. Si lo hace usted, no perdemos nada que no podamos perder.

> Emitir el montaje -> S015 | 0 | Emite el montaje. | =g Emitiste el montaje. Salvaste tu dignidad y le diste al número algo con qué tenerte para siempre.
> Hacerlo de verdad -> S040 | 0 | Hazlo tú. De verdad. | =g Elegiste hacerlo de verdad, con un actor listo a unos pasos de ti.
> No emitir nada -> S052 | 0 | No emitas nada. | =g No emitiste nada. A las cuatro, el país entero vio una mesa vacía. | silencio

## S015 | 16:09 | Despacho del primer ministro
A las cuatro, el país ve a su primer ministro hacer lo que pidió el secuestrador.

Tú lo ves desde un sillón de tu despacho, con el sonido apagado. Es tu cara. Se mueve como tu cara. Hasta el gesto que haces con la boca cuando te concentras está ahí. Callett hizo un trabajo excelente.

A las 16:09, Cairns entra sin tocar.

—La princesa apareció a las tres y media en el puente del Milenio. Ilesa. Lo supe a diez para las cuatro.

—¿Y no me lo dijo?

—Usted no iba a hacer nada. No había nada que decir.

> Despedir a Cairns -> RE03 | 0 | Despídela. | =m Despediste a Cairns. Se fue sabiendo tu secreto. | +cairns_despedida
> No decir nada y servirte un whisky -> RE03 | 0 | Sírvete un whisky. Calla. | =m Brindaste con la mujer que te ocultó que la princesa ya estaba libre. | silencio
> Jurar que nadie te va a chantajear con esto -> RE14 | +0.25 | Jura que nadie te va a chantajear. | =g Juraste que nadie te chantajearía. Diecinueve días después, un técnico vendió las pruebas.

## S020 | 12:10 | Despacho del primer ministro
@marca dedo
[si:falso_secreto] Te enteras como se entera todo el mundo: por Twitter.
[si:falso_rechazado] Te enteras por Twitter de que Cairns hizo exactamente lo que le prohibiste.
[si:falso_aprobado] Uno de los técnicos no pudo aguantarse.

Una foto: un hombre en bata, en un estudio, con tu cara impresa en una máscara de malla. El pie de foto: «¿Este es el primer ministro?». Doscientos mil retuits en media hora.

A las 12:40 llega un paquete a la redacción de UKN. Dentro hay un dedo. Y un video: Susannah grita.

El país cambia de opinión en veinte minutos.

> Encararte con Cairns delante de todos -> S021 | 0 | Encara a Cairns delante de todos. | =p Encaraste a Cairns delante de todos. Nadie olvidó en qué tono. | canon
> Asumir la culpa en público: «Fue decisión mía» -> S021 | +0.5 | Di que fue decisión tuya. | =m Dijiste que fue decisión tuya. Durante una hora, el país casi te respetó.
> Culpar a Cairns en público -> S021 | -1 | Échale la culpa a ella. En público. | =m Culpaste a Cairns en público. Esa tarde, nadie te cubrió. | +cairns_culpada
> Detener a alguien y presentarlo como el secuestrador -> S021B | -1 | Detén a alguien. Preséntalo como el secuestrador. | =g Presentaste a Marek Dudek como el secuestrador. Su única culpa era una moto. | si:k<=1.4

## S021 | 13:00 | Despacho del primer ministro
Hereford te pasa una hoja. Nueva encuesta: el 86 % cree que debes hacerlo.

—Esta mañana eran el veintiocho —dice—. El dedo los convenció.

[si:!sin_rehen] En la pantalla, debajo de tu cara, pasa un rótulo: «Hertfordshire: un hombre armado retiene a un empleado de Smithereen dentro de un auto, en medio de un campo». Nadie en la sala lo lee.

Suena tu teléfono oficial. Es Jane.

> Contestarle a Jane -> S022 | 0 | Contéstale a Jane. | =p Le contestaste a Jane justo después de la encuesta. El país ya había decidido por ti.
> No contestar -> S023 | 0 | No contestes. | =p No le contestaste a Jane. Tenías el teléfono en la mano y un mapa enfrente. | canon silencio

## S022 | 13:04 | Despacho del primer ministro
[si:promesa_jane] —Me prometiste que jamás —dice Jane—. Dime que sigue siendo jamás.
[si:!promesa_jane] —Están diciendo que vas a hacerlo —dice Jane—. Dime que no.

> «No lo voy a hacer.» -> S023 | 0 | Dile que no lo harás. | =p Le dijiste a Jane que no lo harías. Hora y media después, Cairns te cerró todas las salidas. | +promesa_jane
> «Si no lo hago, la matan.» -> S023 | +0.25 | Dile la verdad. | =m «Si no lo hago, la matan.» Fue la primera vez que lo dijiste en voz alta.
> Colgar -> S023 | -0.5 | Cuélgale. | =m Le colgaste a Jane cuando te pedía una sola frase.

## S023 | 13:30 | Sala COBR
Walker señala un mapa.

—El primer video se subió desde un edificio de la universidad, en Bloomsbury. Tenemos un equipo listo. Si está ahí, la sacamos.

—¿Y si no está?

—Entonces habremos asustado a alguien que tiene unas tijeras de podar.

> «Entren ya.» -> S024 | 0 | Que entren ya. | =m Mandaste entrar sin confirmar. Un agente le disparó en la pierna a una periodista. | canon
> «Primero confirmen que ella está dentro.» -> S025 | +0.25 | Que confirmen primero. | =m Pediste confirmar primero. Esa tarde nadie salió herido de ese edificio.
> Filtrarle la dirección a la prensa para presionarlo -> RF08 | -0.5 | Filtra la dirección a la prensa. | =g Filtraste la dirección a la prensa. Walker te lo dijo: acababas de avisarle por televisión.

## S024 | 13:52 | Sala COBR
El equipo entra. Habitaciones vacías, una laptop, un proyector. Un señuelo.

Afuera, una periodista grababa desde la banqueta. Un agente la confundió con otra cosa y le disparó en la pierna. Se llama Malaika. Su video ya circula: el agente, el grito, la sangre en el asfalto.

> Que confisquen su video -> S026 | -0.5 | Que confisquen su video. | =m Mandaste confiscar el video de Malaika. Alguien lo guardó. | +malaika_censurada
> Que la atiendan y la dejen irse con su video -> S026 | +0.25 | Que la atiendan. Que se quede su video. | =m Dejaste que Malaika se fuera con su video. Fue lo único que hiciste bien en esa banqueta. | +malaika_libre
> No intervenir -> S026 | 0 | No intervengas. | =p No interviniste. El video de Malaika siguió circulando solo. | canon silencio
> Que digan que la periodista iba armada -> S026 | -1 | Que digan que iba armada. | =g Dijiste que Malaika iba armada. Ella lo desmintió con muletas. | si:k<=1.4 +malaika_censurada

## S025 | 14:05 | Sala COBR
La cámara térmica no detecta a nadie. El edificio es un señuelo; si hubieran entrado, habrían perdido una hora y quizá a alguien.

[si:dedo] Walker, a regañadientes: —Tenemos al mensajero que llevó el dedo. Dice que lo recogió en una calle de Shoreditch.
[si:!dedo] Walker, a regañadientes: —Un vecino vio salir a un hombre con una bolsa de deporte hacia Shoreditch a las cuatro de la mañana.

> Que sigan esa pista hasta donde llegue -> S026 | 0 | Que sigan la pista. | =m Mandaste seguir la pista de Shoreditch. Si todo salía mal, era lo único que podía llevar hasta ella. | +rastro_paquete
> Que lo dejen y vuelvan a la sala -> S026 | 0 | Que lo dejen. | =m Dejaste la pista de Shoreditch. Si todo salía mal, ya nadie iba a llegar a ese almacén.

## S026 | 14:30 | Despacho del primer ministro
@tiempo 20
Cairns cierra la puerta.

—Escúcheme bien, porque solo se lo voy a decir una vez. Si a las cuatro usted no está en ese estudio, mañana no habrá Gobierno, ni partido, ni escolta para su mujer. La gente no se lo va a perdonar. Yo tampoco.

[si:cairns_culpada] —Y después de lo que dijo de mí esta mañana —añade—, no espere que nadie lo cubra.
[si:promesa_palacio] —Le prometió al palacio que haría todo. En el palacio se acuerdan. Yo también.
[si:limite_palacio] —En el palacio me contaron lo de sus «límites», primer ministro. No les gustó.
[si:k<=1.4] Lo dice casi con respeto. Hoy hiciste cosas que habría hecho ella.
[si:k>=3.5] Mientras lo dice no te mira a los ojos. Hoy hiciste cosas que ella no habría hecho.

> «Lo haré.» -> S040 | 0 | Dile que lo harás. | =g Le dijiste a Cairns que lo harías. A las 15:30 ya la habían soltado. | canon
> «No lo haré.» -> S050 | 0 | Dile que no. | =g Le dijiste a Cairns que no. Desde ese momento, todo dependió de quedarte callado.
> «Renuncio.» -> S060 | 0 | Renuncia. | =g Renunciaste. La exigencia era con quien fuera primer ministro a las cuatro.
> «Antes necesito ver a Jane.» -> S027 | +0.25 | Pide ver a Jane. | =m Pediste ver a Jane antes de decidir. Por lo menos te lo dijo a la cara. | si:k>=3.5
> Quedarte callado -> S040 | 0 | … | =g Te quedaste callado frente a Cairns. Ella lo tomó como un sí. | silencio

## S027 | 14:45 | Departamento privado
Jane vino. No llora. Te toma la mano por encima de la mesa.

—Si lo haces, no sé si voy a poder mirarte. Si no lo haces y ella muere, no sé si vas a poder mirarte tú.

> «Lo voy a hacer.» -> S040 | 0 | Dile que lo harás. | =g Le dijiste a Jane que lo harías. Te había avisado que quizá no podría volver a mirarte. | +jane_acompana
> «No lo voy a hacer.» -> S050 | 0 | Dile que no lo harás. | =g Le dijiste a Jane que no. Ya solo faltaba decírselo al país, o no decirlo. | +jane_acompana
> «Decide tú.» -> S028 | -1 | Que decida ella. | =m «Decide tú», le dijiste a Jane. Te soltó la mano.

## S028 | 14:50 | Departamento privado
Jane te suelta la mano.

—No. Esto no me lo vas a dejar a mí.

Sale. Oyes cómo le dice algo a la escolta, y luego la puerta.

> Seguirla por la escalera -> S029 | 0 | Síguela. | =p Seguiste a Jane por la escalera. Te dejó una sola frase: que lo decidieras tú. | +siguio_jane
> Dejarla ir -> S029 | 0 | Déjala ir. | =p Dejaste ir a Jane. Te quedaste oyendo arrancar el auto. | silencio

## S029 | 14:55 | Pasillo de Downing Street
@marca jane_se_fue
[si:siguio_jane] La alcanzas en la escalera. Te dice una sola frase antes de subirse al auto: «Decidas lo que decidas, que lo decidas tú».
[si:!siguio_jane] Te quedas solo en el departamento. Oyes arrancar el auto.

Cairns te espera al final del pasillo.

> «Lo haré.» -> S040 | 0 | Dile a Cairns que lo harás. | =g Dijiste que lo harías, ya sin Jane. Cairns te estaba esperando para oírlo.
> «No lo haré.» -> S050 | 0 | Dile que no. | =g Dijiste que no, ya sin Jane. Cairns te contestó que se lo dijeras tú al país.
> «Renuncio.» -> S060 | 0 | Renuncia. | =g Renunciaste, ya sin Jane. El cargo pasó a Cairns, y la exigencia también.

## S030 | 11:30 | Despacho del primer ministro
[si:hereford_vigila] No hay actor ni máscara. Hereford se aseguró de que no los hubiera.
[si:!hereford_vigila] Cancelaste el montaje. Callett no lo discute, pero cuelga sin despedirse.

El país discute: el 51 % dice que lo hagas, el 49 % que no. Cada media hora cambia de lado.

A las 11:50, el secuestrador sube un segundo video. Susannah, más pálida, lee: «El primer ministro cree que tiene tiempo».

> Pedirle a Walker más agentes en la calle -> S023 | 0 | Más agentes en la calle. | =p Pediste más agentes en la calle. A la una, Walker ya tenía un edificio que señalar.
> Escribirle al número -> S032 | 0 | Escríbele al número. | =m Le escribiste al número. Contestarle ya era parte de su juego.
> Esperar -> S023 | 0 | Espera. | =p Esperaste. El secuestrador no. | silencio

## S032 | 11:55 | Despacho del primer ministro
Tecleas y borras tres veces. ¿Qué se le escribe a alguien así?

> «Tómame a mí en lugar de ella.» -> S033 | +0.25 | Ofrécete por ella. | =m Te ofreciste en lugar de ella. «No queremos tu cuerpo», contestaron.
> «Si la tocas, te encontraré.» -> RA01 | -0.5 | Amenázalo. | =g Amenazaste al número. Veinte minutos después, Susannah leía un papel por tu culpa.
> «¿Por qué yo?» -> S033 | 0 | Pregúntale por qué tú. | =p Preguntaste por qué tú. La respuesta fue peor que el silencio.

## S033 | 11:56 | Despacho del primer ministro
La respuesta tarda once segundos.

«No queremos tu cuerpo. Queremos que te miren».

Luego, una foto: la mano izquierda de Susannah sobre una mesa. Los cinco dedos. Todavía cinco.

> Enseñarle la foto a Walker -> RF05 | 0 | Enséñasela a Walker. | =g Le enseñaste la foto a Walker. Desde esa mañana, también él recibe mensajes.
> Borrarla -> S023 | 0 | Bórrala. | =p Borraste la foto de la mano de Susannah. Seguiste sin poder contárselo a nadie.
> Guardarla y no decir nada -> S023 | 0 | Guárdala. Calla. | =p Guardaste la foto de la mano de Susannah. Se quedó en el mismo bolsillo de siempre. | silencio

## RF05 | 11:58 | Despacho del primer ministro
@fallo S033
@costo Walker, de la policía. Vio la foto; desde esa mañana, también él recibe mensajes.
El número te escribió que se la enseñaras a Walker. Obedeces sin entender.

Walker mira la foto. Luego te mira a ti.

—¿De dónde sacó esto?

No te da tiempo de mentir. Tu teléfono vibra en su mano: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## S040 | 15:30 | Estudio de televisión, Westminster
Te ponen un micrófono que no hace falta. En un rincón, detrás de una lona, algo respira.

Un técnico te explica, sin mirarte, que antes de la emisión sonará un tono muy molesto, para que la gente que no quiera mirar tenga tiempo de apagar.

—¿Y cuánta gente apaga? —preguntas.

No contesta.

> Pedir que el equipo salga de la sala -> S040R | 0 | Que salga todo el equipo. | =p Sacaste al equipo de la sala. Alguien tuvo que quedarse a prender la luz roja.
> Pedirle a Jane que entre contigo -> S040R | +0.25 | Pide que entre Jane. | =m Le pediste a Jane que entrara contigo y entró. Nadie más en ese edificio te miraba a los ojos. | si:k>=3.5 +jane_en_sala
> Pedir algo de beber -> S040R | 0 | Pide algo de beber. | =p Pediste algo de beber. Te lo trajo alguien que no te miró. | canon
> Pedir un minuto a solas con tu teléfono -> S040R | 0 | Pide un minuto a solas. | =p Pediste un minuto con tu teléfono. No te dijo nada que no supieras.

## S040R | 15:45 | Estudio de televisión, Westminster
@ir S043 si:anuncio_negativa
@ir S041
Faltan quince minutos. Nadie en el estudio habla más alto que el cerdo.

## S041 | 15:50 | Estudio de televisión, Westminster
@tiempo 10
Cairns está junto a la puerta. Su teléfono vibra. Lo lee. Lo guarda. No cambia de expresión, pero se queda muy quieta.

[si:hereford_vigila] Hereford se acerca a tu oído: —La ministra acaba de recibir algo.

> Preguntarle a Cairns qué recibió -> S042 | 0 | Pregúntale qué recibió. | =g Le preguntaste a Cairns qué había recibido. Esa pregunta valía todo el día.
> Seguir adelante sin preguntar -> S043 | 0 | No preguntes nada. | =g No preguntaste qué decía el teléfono de Cairns. Ya estaba libre. | canon silencio
> Salir corriendo del estudio -> RF09 | 0 | Sal corriendo. | =g Saliste corriendo del estudio. El técnico del micrófono te vio; desde esa tarde, también él recibe mensajes.

## S042 | 15:52 | Estudio de televisión, Westminster
@tiempo 10
—Nada importante —dice Cairns.

Tiene el teléfono bloqueado en la mano, con la pantalla contra la cadera.

> Exigirle que te enseñe el teléfono -> S044 | 0 | Exígele el teléfono. | =g Le exigiste el teléfono a Cairns. Así supiste que la princesa ya estaba libre.
> Creerle -> S043 | 0 | Créele. | =g Le creíste a Cairns. Tenía en la mano la prueba de que ya no hacía falta. | silencio

## S043 | 16:00 | Estudio de televisión, Westminster
@tiempo 10
Suena el tono. Es peor de lo que pensabas.

Se prende una luz roja. En algún lugar, mil trescientos millones de personas dejan lo que estaban haciendo.

> Mirar a la cámara -> RE01 | 0 | Mira a la cámara. | =p Miraste a la cámara. Mil trescientos millones lo recuerdan. | +miro_camara
> Cerrar los ojos -> RE01 | 0 | Cierra los ojos. | =p Cerraste los ojos. Lo demás ya no te tocó verlo. | canon silencio

## S044 | 15:53 | Estudio de televisión, Westminster
Cairns no se mueve. Tú tampoco. Hereford se pone entre los dos y, despacio, Cairns voltea la pantalla.

«PRINCESA LIBERADA 15:30. PUENTE DEL MILENIO. ILESA. CONFIRMADO 15:49».

—Iba a decírselo después —dice.

> Cancelar la emisión y salir sin mirarla -> RE02 | 0 | Cancélalo. No la mires. | =m Cancelaste y saliste sin mirar a Cairns. Esa noche no le contestaste las llamadas.
> Cancelar la emisión y contar lo que ella ocultó -> RE02 | +0.25 | Cancélalo. Cuenta lo que ocultó. | =g Cancelaste y contaste lo que Cairns ocultó. Renunció a las nueve y nadie te dio las gracias. | +cairns_expuesta
> Cancelar la emisión y guardarle el secreto -> RE02 | -0.5 | Cancélalo. Guárdale el secreto. | =m Cancelaste y le guardaste el secreto a Cairns. Ahora te debe algo para siempre. | +cairns_debe

## S050 | 15:00 | Despacho del primer ministro
Cairns te mira un momento largo.

—Entonces dígaselo usted al país. Yo no pienso hacerlo.

> Anunciarlo en vivo -> S051 | +0.25 | Anúncialo tú, en vivo. | =g Te negaste en voz alta. A alguien le escribieron: «cambio de planes. perdón». | +anuncio_negativa
> No anunciar nada y esperar a las cuatro -> S052 | 0 | No anuncies nada. Espera. | =g No anunciaste nada. Por eso Susannah salió viva al puente. | silencio
> Escribirle al número: «No lo haré. Pide otra cosa.» -> S053 | 0 | Escríbele: pide otra cosa. | =m Le escribiste al número que no lo harías. «Ya lo pedimos», contestaron.

## S051 | 15:10 | Puerta de Downing Street
Las cámaras. Un murmullo enorme detrás de las vallas.

—No voy a hacer lo que me piden. No porque mi dignidad valga más que su vida. Porque si cedemos hoy, mañana habrá otro, y otro…

Alguien lanza un huevo. Luego otro. Alguien grita el nombre de la princesa.

> Seguir hablando bajo los huevos -> S052 | +0.25 | Sigue hablando. | =p Seguiste hablando bajo los huevos. Por lo menos nadie pudo decir que te escondiste.
> Entrar -> S052 | 0 | Entra. | =p Entraste a media frase. Todo el país oyó tu «no» y nadie te vio terminarlo.

## S053 | 15:04 | Despacho del primer ministro
La respuesta llega de inmediato: «Ya lo pedimos».

Y otra: «Si a las cuatro no hay nada en la pantalla, la pantalla tendrá otra cosa».

> Responder: «Tómame a mí en su lugar.» -> S054 | +0.25 | Ofrécete por ella. | =m Te ofreciste en lugar de ella. Te respondieron que no querían tu cuerpo.
> Responder: «Lo voy a contar todo.» -> S051 | 0 | Amenaza con contarlo. | =g Amenazaste con contarlo todo y terminaste negándote en vivo. | +anuncio_negativa
> No responder -> S052 | 0 | No respondas. | =m No respondiste. Tu «no» se quedó entre tú y el número, y nadie más lo supo. | silencio

## S054 | 15:05 | Despacho del primer ministro
«No queremos tu cuerpo. Queremos que te miren».

Te quedas mirando la frase. Llevas todo el día sintiendo que alguien te mira.

> Apagar la pantalla del despacho -> S052 | 0 | Apaga la pantalla. | =p Apagaste la pantalla del despacho. Seguiste sintiendo que te miraban.
> Anunciar en vivo que te niegas -> S051 | +0.25 | Anúncialo en vivo. | =g Anunciaste en vivo que te negabas. A alguien le escribieron: «cambio de planes. perdón». | +anuncio_negativa

## S052 | 16:00 | Despacho del primer ministro
@ir RE05 si:sabe_plan
@ir RE05 si:!anuncio_negativa
@ir RE05 si:rastro_paquete
@ir RE04
A las cuatro, todas las cadenas muestran el mismo plano: una mesa vacía en un estudio.

## S060 | 15:00 | Despacho del primer ministro
Escribes la carta a mano. Dos líneas. Hereford la lee y se pone pálido.

A las 15:10, el partido nombra a Alex Cairns primera ministra en funciones.

A las 15:20, un video nuevo. Susannah lee: «El trato es con quien sea primer ministro a las cuatro».

Cairns voltea hacia ti despacio. Por primera vez en el día, tiene miedo.

> Quedarte con ella hasta las cuatro -> S061 | +0.25 | Quédate con ella. | =m Te quedaste con Cairns hasta las cuatro. Nadie más iba a hacerlo.
> «Usted me lo iba a hacer a mí.» -> S062 | -0.5 | Recuérdale lo que te iba a hacer. | =m «Usted me lo iba a hacer a mí», le dijiste. Te contestó que estaban en paz.
> Escribirle al número: «Era conmigo. Lo hago yo.» -> S063 | +0.25 | Escríbele: lo haré yo. | =m Quisiste recuperarlo: «Era conmigo». «El cargo. No la persona», contestaron.

## S061 | 15:40 | Estudio de televisión, Westminster
Cairns se está quitando los aretes. Le tiemblan tanto las manos que no encuentra el cierre.

—¿Me ayuda? —dice, sin mirarte.

> Ayudarla con los aretes -> S065 | +0.25 | Ayúdala. | =m Le ayudaste a Cairns con los aretes. Fue lo único que hiciste por ella ese día.
> Salir del estudio -> S064 | 0 | Sal de ahí. | =m Saliste del estudio y dejaste a Cairns con las manos temblando.

## S062 | 15:35 | Despacho del primer ministro
—Sí —dice Cairns—. Se lo iba a hacer. Y ahora usted me lo hace a mí. Estamos en paz.

Sale. No vuelve a mirarte.

> Seguirla -> S061 | 0 | Síguela. | =p Seguiste a Cairns. Ya no tenías ningún cargo con el cual hablarle.
> Irte a casa -> S064 | 0 | Vete a casa. | =p Te fuiste a casa. Creíste que a las cuatro ya no sería tu problema.

## S063 | 15:24 | Despacho del primer ministro
«No. El cargo. No la persona».

Y luego: «Ahora sabes cómo se siente ella».

> Ir con Cairns -> S061 | 0 | Ve con Cairns. | =p Fuiste con Cairns. El número ya te había dicho cómo se sentía ella.
> Irte a casa -> S064 | 0 | Vete a casa. | =p Te fuiste a casa con esa frase en el teléfono.

## S064 | 15:46 | Departamento privado
@tiempo 10
[si:jane_se_fue] La tele de la sala está prendida. Te sientas solo frente a ella.
[si:!jane_se_fue] Jane tiene la tele prendida. Te sientas a su lado. Ninguno de los dos habla.

En la pantalla, una cuenta regresiva. Catorce minutos.

> Apagar la tele -> RE06 | +0.25 | Apaga la tele. | =m Apagaste la tele. No viste lo que le pasó a Cairns. | +no_miro
> Mirar -> RE06 | 0 | Mira. | =m Miraste. Te sentaste a ver lo que iban a hacerte a ti, hecho a otra persona. | silencio

## S065 | 15:47 | Estudio de televisión, Westminster
@tiempo 10
Le pones el segundo arete en la palma de la mano. Ella lo aprieta.

—Váyase —dice—. No quiero que esté aquí nadie que me conozca.

> Quedarte de todos modos -> RE06 | +0.25 | Quédate. | =m Te quedaste con Cairns aunque te pidió que te fueras. Fuiste el único que estuvo. | +te_quedaste
> Irte -> RE06 | 0 | Vete. | =p Le hiciste caso a Cairns y te fuiste. Te lo contaron después, por teléfono. | silencio

<!-- ============================ RUTA V · VERDAD ============================ -->

## V001 | 05:45 | Puerta de Downing Street
Todavía es de noche. Hay seis cámaras y un poste de luz. Blice te escribió tres frases en una tarjeta. No las lees.

> «No vamos a negociar con quien hace esto.» -> V002 | 0 | Di que no negociarás. | =m Dijiste que no se negociaba. A las siete, él te agradeció el público.
> «Haré lo que haga falta para traerla a casa.» -> V002 | 0 | Di que harás lo que haga falta. | =g «Lo que haga falta», dijiste. El comentario más votado te lo recordó todo el día. | +discurso_entrega
> «Necesito su ayuda.» -> V002 | +0.25 | Pídele ayuda a la gente. | =m Le pediste ayuda al país. Nadie esperaba oírte decir eso.
> «Si le tocan un pelo, los voy a encontrar.» -> RA01 | -0.5 | Amenázalo en público. | =g Amenazaste frente a seis cámaras. Tu frase dio la vuelta al mundo antes de que cerraras la puerta. | +amenaza_publica
> «Todo apunta a un gobierno extranjero.» -> RF07 | -0.5 | Culpa a otro país. | =g Culpaste a un gobierno extranjero. Hereford tuvo que corregirte frente a las cámaras; desde esa mañana, también él recibe mensajes.

## V002 | 07:10 | Despacho del primer ministro
A las siete hay un video nuevo. Susannah lee:

«Gracias por contárselo a todos, primer ministro. Así habrá más público».

[si:discurso_entrega] Debajo de tu discurso, el comentario más votado dice: «Lo que haga falta. Ya lo dijo él».

Blice deja la laptop sobre la mesa.

—Le gusta la audiencia —dice—. Es lo único que sabemos de él.

> «Entonces le quitaremos la audiencia.» -> V003 | +0.25 | Quítale la audiencia. | =g Quisiste quitarle la audiencia. Era lo único que sabían de él.
> «Que hable conmigo. En vivo.» -> V010 | 0 | Desafíalo a hablar contigo en vivo. | =g Le pediste que hablara contigo en vivo. Le diste el segundo episodio de su programa.
> Pedirle a Walker que rastree el video -> C003 | 0 | Que rastreen el video. | =m Pediste rastrear el video. Dejaste a la gente y te fuiste tras él.

## V003 | 08:50 | Despacho del primer ministro
—La gente va a mirar —dice Blice—. La gente siempre mira.

—La exigencia es emitirlo —dice Hereford—, no que alguien lo vea. Un boicot no cambia nada.

Lo piensas. Si a las cuatro todo el país está delante de una pantalla, nadie estará mirando ninguna otra cosa.

> Pedirle a la gente que apague la televisión a las cuatro -> V004 | +0.25 | Pídeles a todos que apaguen la tele. | =g Le pediste al país que apagara la tele. Por eso alguien salió a pasear al perro.
> Pedirle a la gente que salga a la calle a buscarla -> V005 | +0.25 | Pídele a la gente que salga a buscarla. | =g Le pediste a la gente que saliera a buscarla. Una multitud no sabe buscar sin lastimar. | +busqueda
> Olvidar la idea -> V030 | 0 | Olvídalo. | =m Olvidaste la idea. Las pantallas siguieron llenas.

## V004 | 09:40 | Despacho del primer ministro
#ApagaLaTele es tendencia mundial a las nueve. Lo apoyan actores, futbolistas, un arzobispo.

A las 9:40, el secuestrador responde. Susannah, con los ojos cerrados:

«Si a las cuatro hay menos de mil millones de personas mirando, me quitarán otra cosa».

> Mantener el boicot -> V006 | 0 | Mantén el boicot. | =m Mantuviste el boicot aunque amenazó con quitarle otra cosa. Las audiencias empezaron a bajar.
> Cancelarlo -> V030 | 0 | Cancélalo. | =g Cancelaste el boicot a la primera amenaza. La gente volvió a mirar.
> «Miren a las cuatro. Pero hasta entonces, salgan a buscarla.» -> V005 | +0.25 | Pide que la busquen hasta las cuatro. | =g Pediste que miraran a las cuatro y que hasta entonces salieran a buscarla. Las calles se llenaron. | +busqueda

## V005 | 10:20 | Despacho del primer ministro
A las diez hay más gente en la calle que en cualquier manifestación que recuerdes. Grupos con linternas en los túneles del metro, en los parques, en los almacenes del puerto.

A las 10:20, el secuestrador responde: «Si alguien la encuentra antes de las cuatro, no la encontrará entera».

> Mantener la búsqueda -> V007 | 0 | Mantén la búsqueda. | =g Mantuviste la búsqueda. En Peckham, un repartidor de colchones lo pagó.
> Pedir que vuelvan a casa -> V030 | 0 | Pide que vuelvan a casa. | =g Mandaste a todos a su casa. Las calles se vaciaron y las pantallas se llenaron.
> Pedir que busquen sin acercarse: «Si la ven, llamen» -> V008 | +0.25 | Que busquen sin acercarse. | =m Pediste que buscaran sin acercarse. Por eso nadie atacó a nadie en Peckham.

## V006 | 11:30 | Despacho del primer ministro
Las audiencias previstas para las cuatro bajan cada hora. Las cadenas, furiosas, transmiten cuentas regresivas.

Jane aparece en la puerta del despacho.

[si:jane_sabe] —Estoy orgullosa de ti —dice—. Y tengo mucho miedo.
[si:!jane_sabe] —Me enteré de todo por el radio del auto —dice—. Me alegra que alguien en esta casa diga la verdad en voz alta.

> Pedirle que se quede contigo hasta las cuatro -> V006B | +0.25 | Pídele que se quede. | =m Le pediste a Jane que se quedara contigo. Te ofreció algo más que quedarse. | +jane_acompana
> Pedirle que se vaya lejos de Londres -> V008 | 0 | Pídele que se vaya de Londres. | =p Mandaste a Jane lejos de Londres. La quisiste a salvo y la dejaste afuera.

## V006B | 11:40 | Despacho del primer ministro
Jane se sienta en la orilla de tu escritorio.

—Déjame hablar a mí —dice—. A la gente. No como tu mujer. Como alguien que también está mirando.

> «Hazlo.» -> V008 | +0.25 | Deja que hable Jane. | =g Dejaste hablar a Jane. Salió a la calle y medio Londres salió con ella. | +jane_hablo
> «No quiero meterte en esto.» -> V008 | 0 | No la metas en esto. | =m No quisiste meter a Jane en esto. Esa salida era suya y se la quitaste.
> «Quédate conmigo. Solo eso.» -> V008 | 0 | Que se quede. Nada más. | =p «Quédate conmigo», le dijiste a Jane. Se quedó. Solo eso. | silencio

## V007 | 12:15 | Despacho del primer ministro
En Peckham, un grupo de voluntarios rodeó una camioneta. El conductor, un hombre calvo que repartía colchones, está en el hospital. Creyeron que era él.

—Es lo que pasa cuando le das una misión a una multitud —dice Hereford.

> Pedir calma en vivo -> V008 | +0.25 | Pide calma en vivo. | =m Pediste calma en vivo. El repartidor de colchones ya estaba en el hospital.
> Sacar al ejército a las calles -> V008 | -0.5 | Saca al ejército. | =m Sacaste al ejército a las calles. Por un día, Londres pareció otro país.
> «Es el precio. Que sigan.» -> V008 | -1 | Que sigan buscando. Es el precio. | =g Dijiste que era el precio. El repartidor de colchones murió a las seis. | +sin_calma
> Darle a la multitud el nombre de un sospechoso -> V008 | -1 | Dale un nombre a la multitud. | =g Le diste a la multitud el nombre de un sospechoso. Ya sabías lo que hacía con el último. | si:k<=1.4 +sin_calma

## V008 | 13:30 | Despacho del primer ministro
Malaika, periodista de UKN, llamó tres veces. Blice la conoce: tiene una fuente dentro, un tal Martin, de tu propio equipo.

—Dice que sabe desde dónde se subió el primer video —dice Blice—. Quiere una entrevista a cambio.

> Darle la entrevista -> V008B | 0 | Dale la entrevista. | =m Le diste la entrevista a Malaika. Te dio una dirección y te hizo la única pregunta que no querías. | +entrevista
> Denunciar a Martin -> V009 | -0.5 | Denuncia a Martin. | =m Denunciaste a Martin. Malaika publicó que el Gobierno persigue a sus propias fuentes. | +martin_denunciado
> Ignorarla -> V009 | 0 | Ignórala. | =p Ignoraste a Malaika. La dirección de Bloomsbury se quedó con ella. | silencio

## V008B | 13:50 | Set de UKN
Malaika tiene un cuaderno en la rodilla y ninguna prisa.

—Primer ministro. Sin rodeos. Si a las cuatro no la han encontrado, ¿lo hará?

Ocho millones de personas esperan la respuesta.

@tiempo 12
> «Sí.» -> V009 | 0 | Di que sí. | =g Dijiste «sí» frente a ocho millones de personas. Después de eso, ya no pudiste esperar a la policía. | +dijo_si_tv
> «No lo sé.» -> V009 | +0.25 | Di que no lo sabes. | =m «No lo sé», dijiste en vivo. Te dejó todas las salidas abiertas.
> «No.» -> V009 | 0 | Di que no. | =g Dijiste «no» en vivo. A alguien le escribieron: «cambio de planes. perdón». | +anuncio_negativa +dijo_no_tv
> No contestar -> V009 | 0 | … | =m No contestaste frente a ocho millones de personas. Cada quien entendió lo que quiso. | silencio

## V009 | 14:20 | Despacho del primer ministro
@ir V011
[si:entrevista] Malaika cumple su parte: te da una dirección en Bloomsbury. Walker manda revisar con una cámara térmica: vacío, un señuelo. Esta vez nadie entra a tiros.
[si:martin_denunciado] A Martin lo sacan del edificio con una caja de cartón. Malaika publica que el Gobierno persigue a sus propias fuentes.

Hereford te deja una nota sobre la mesa. Solo trae escrita la hora.

## V011 | 15:20 | Despacho del primer ministro
@ir V012 si:busqueda&!anuncio_negativa
@ir V012B si:busqueda&anuncio_negativa
@ir V013 si:!anuncio_negativa
@ir V013B
Faltan cuarenta minutos. Nadie en el edificio habla en voz alta.

## V012 | 15:31 | Puente del Milenio
@ir V014
Amira, una chica de diecisiete años que lleva desde las once buscando por la orilla sur, ve a una mujer descalza sentada en el suelo del puente del Milenio.

La graba. Le tiemblan las manos. A las 15:33 el video está en todas partes.

## V013 | 15:41 | Puente del Milenio
@ir V014
Un hombre que sacó a pasear al perro porque no pensaba ver nada a las cuatro encuentra a una mujer descalza sentada en el suelo del puente del Milenio.

A las 15:42 el video está en todas partes.

## V012B | 15:20 | Almacén de Southwark
@ir V014
A las 15:20, un grupo de voluntarios fuerza la cortina metálica de un almacén de Southwark porque uno de ellos creyó oír un grito.

Adentro, atada a una silla, está la princesa. A dos metros, un hombre con la mano vendada se está subiendo a una silla con una cuerda. No le da tiempo: la multitud lo saca a la calle.

A las 15:23 el video está en todas partes.

## V013B | 15:45 | Despacho del primer ministro
@tiempo 15
Nadie la encuentra. Las calles están medio vacías y las pantallas medio apagadas, y ella no aparece en ninguna de las dos mitades.

[si:dijo_no_tv] Dijiste «no» en vivo a la una y cincuenta. Desde entonces el secuestrador no ha vuelto a decir nada.
[si:!dijo_no_tv] Dijiste «no» en vivo esta mañana. Desde media mañana, el secuestrador no ha vuelto a decir nada.

Cairns está en la puerta.

> «Lo haré.» -> S043 | 0 | Dile que lo harás. | =g Dijiste que lo harías después de negarte en vivo. Tu «no» ya le había costado una hora a ella.
> «No lo haré.» -> S052 | 0 | Dile que no. | =g Sostuviste tu «no» hasta las cuatro. Nadie la había encontrado todavía. | silencio

## V014 | 15:43 | Estudio de televisión, Westminster
@tiempo 12
Cairns entra con el teléfono en la mano.

[si:anuncio_negativa] —Hay un video. Una mujer atada en un almacén de Southwark. Podría ser ella.
[si:!anuncio_negativa] —Hay un video. Una mujer en el puente. Podría ser ella.

—O una doble —añade—. Si es una doble y cancelamos, él la mata.

[si:busqueda&!anuncio_negativa] La encontraron a las 15:31. Llevas doce minutos sin saberlo.
[si:busqueda&anuncio_negativa] La encontraron a las 15:20. Llevas veintitrés minutos sin saberlo.
[si:!busqueda] Faltan diecisiete minutos.

> Cancelar la emisión ya -> V015 | 0 | Cancélalo ya. | =g Cancelaste sin confirmación. Durante cinco minutos nadie supo si acababas de matarla.
> Esperar a que la policía lo confirme -> V016 | 0 | Espera la confirmación. | =m Esperaste a que la policía lo confirmara. El cerdo esperó contigo. | si:!dijo_si_tv
> Seguir adelante, por si acaso -> V017 | -0.5 | Sigue adelante. Por si acaso. | =g Seguiste adelante por si acaso. El video ya estaba en todas partes. | silencio si:!dijo_no_tv

## V015 | 15:44 | Estudio de televisión, Westminster
Lo cancelas. El técnico te mira como si le hubieras quitado algo.

Durante cinco minutos nadie sabe si acabas de matarla.

A las 15:49 suena el teléfono de Cairns. Escucha. Cierra los ojos.

—Es ella.

> Salir a la calle -> RE07 | +0.25 | Sal a la calle. | =m Saliste a la calle sin escolta. Te aplaudieron los mismos que esa mañana pedían que lo hicieras. | +salio_calle
> Llamar a Jane -> RE07 | 0 | Llama a Jane. | =p Llamaste a Jane antes que a nadie.
> Quedarte sentado en el estudio -> RE07 | 0 | Quédate sentado. | =p Te quedaste sentado en el estudio. Nadie se atrevió a pedirte que te levantaras. | silencio

## V016 | 15:45 | Estudio de televisión, Westminster
@tiempo 10
Esperas. El cerdo, detrás de la lona, también espera.

A las 15:49 suena el teléfono de Cairns. Ella escucha y no dice nada. Te mira. Tú la miras.

> «¿Es ella?» -> V018B | 0 | Pregúntale si es ella. | =m Preguntaste si era ella. Cairns tardó un segundo de más en contestar.
> No preguntar y salir al set -> V017 | -0.5 | No preguntes. Sal al set. | =g Saliste al set sin preguntar. Cairns ya sabía la respuesta. | silencio

## V018B | 15:50 | Estudio de televisión, Westminster
Cairns tarda un segundo de más.

—Es ella.

En ese segundo de más entiendes que Alex Cairns pensó en no decírtelo.

> Cancelar y no decirle nada a Cairns -> RE07 | 0 | Cancélalo. No le digas nada. | =p Cancelaste y no le dijiste nada a Cairns. Te quedaste con ese segundo de más.
> Cancelar y preguntarle por ese segundo -> RE07 | 0 | Cancélalo. Pregúntale por ese segundo. | =m Cancelaste y le preguntaste a Cairns por ese segundo. No te contestó. | +cairns_expuesta

## V017 | 16:00 | Estudio de televisión, Westminster
@tiempo 10
Suena el tono. La luz roja.

[si:!anuncio_negativa] En la esquina del monitor de control, sin sonido, una cadena de noticias repite el video de una mujer descalza en un puente.
[si:anuncio_negativa] En la esquina del monitor de control, sin sonido, una cadena de noticias repite el video de un almacén de Southwark: una multitud, una cuerda, una mujer atada a una silla.

> Mirar a la cámara -> RE08 | 0 | Mira a la cámara. | =m Miraste a la cámara mientras lo hacías. Todavía discuten qué había en tus ojos. | +miro_camara
> Cerrar los ojos -> RE08 | 0 | Cierra los ojos. | =p Cerraste los ojos. En la esquina del monitor seguía el video. | silencio

## V010 | 08:00 | Set de la BBC
Te sientas en un set de televisión. Miras a la cámara.

—Hable conmigo.

A las 8:40 llega un video nuevo. Susannah lee una sola pregunta:

«¿Qué estaría dispuesto a hacer, primer ministro? Dígalo en voz alta».

> «Cualquier cosa.» -> V018 | -0.5 | Di: cualquier cosa. | =g «Cualquier cosa», dijiste. Tu frase dio la vuelta al mundo junto a la foto de un cerdo. | +cualquier_cosa
> «Cualquier cosa menos eso.» -> V018 | 0 | Di: cualquier cosa menos eso. | =m «Cualquier cosa menos eso.» Eso era lo único que pedían. | +anuncio_negativa
> «Dígame dónde está y voy yo solo, sin escolta.» -> V018 | +0.25 | Ofrécete a ir solo. | =m Ofreciste ir solo, sin escolta. «No queremos tu cuerpo», contestaron. | +ofrecio_ir

## V018 | 08:45 | Set de la BBC
[si:cualquier_cosa] La respuesta: «Entonces ya sabe qué hacer a las cuatro». Tu frase da la vuelta al mundo junto a la foto de un cerdo.
[si:ofrecio_ir] La respuesta: «No queremos tu cuerpo. Queremos que te miren».
[si:!cualquier_cosa&!ofrecio_ir] La respuesta: «Eso es lo único que pedimos».

Blice, fuera de cámara:

—No está negociando. Está haciendo un programa. Y usted acaba de darle el segundo episodio.

> Seguir hablándole en vivo cada hora -> V019 | 0 | Háblale cada hora. | =m Seguiste hablándole cada hora. Hiciste el programa más visto de la historia del país.
> Dejar de hablarle -> V030 | 0 | Deja de hablarle. | =m Dejaste de hablarle. Tardaste en darte cuenta de que era un programa. | silencio
> Cambiar de idea: quitarle la audiencia -> V003 | +0.25 | Quítale la audiencia. | =g Cambiaste de idea y quisiste quitarle la audiencia. Por fin dejaste de hacerle el programa.

## V019 | 12:00 | Set de la BBC
Cada hora, una pregunta del secuestrador y una respuesta tuya. Es el programa más visto de la historia del país. Las cadenas venden publicidad entre pregunta y pregunta.

La pregunta de las doce: «¿Ama usted a su mujer más que a su país?».

> «Sí.» -> V021 | +0.25 | Di que sí. | =m Dijiste en vivo que amabas a Jane más que a tu país. Ella te oyó. El país también.
> «Mi mujer no tiene nada que ver con esto.» -> V021 | 0 | Deja a Jane fuera. | =p Dejaste a tu mujer fuera de la pregunta. Las cadenas vendieron otro corte comercial.
> No contestar -> V021 | 0 | No contestes. | =p No contestaste. Las cadenas pasaron a comerciales. | silencio

## V021 | 14:00 | Set de la BBC
La pregunta de las dos te deja sin aire:

«¿Sabe usted quién le está escribiendo?».

Sientes tu teléfono personal contra el muslo. El presentador te mira. Ocho millones de personas te miran.

> Contar en vivo que alguien te escribe desde un número desconocido -> RF03 | 0 | Cuéntalo en vivo. | =g Contaste en vivo lo del número. Blice estaba en el set; desde esa tarde, también él recibe mensajes.
> Hacer como que no entiendes la pregunta -> V022 | 0 | Haz como que no entiendes. | =m Hiciste como que no entendías. Ocho millones de personas vieron la cara que pusiste.
> Cortar la emisión -> V022 | 0 | Corta la emisión. | =m Cortaste la emisión. Fue la única respuesta que nadie te había pedido.

## V022 | 15:00 | Despacho del primer ministro
A las tres, el secuestrador ya no pregunta nada. Su último video dura dos segundos: «Nos vemos a las cuatro».

Cairns está en la puerta.

> «Lo haré.» -> S040 | 0 | Dile que lo harás. | =g Dijiste que lo harías. El programa del secuestrador ya tenía su último episodio.
> «No lo haré.» -> S050 | 0 | Dile que no. | =g Dijiste que no. Cairns te contestó que se lo dijeras tú al país.
> «Renuncio.» -> S060 | 0 | Renuncia. | =g Renunciaste. El programa siguió con otra persona.

## V030 | 12:30 | Despacho del primer ministro
@ir S023
[si:busqueda] Las calles se vacían. Las pantallas se llenan. Blice dice que es lo normal: la gente se cansa de salir y nunca se cansa de mirar.
[si:!busqueda] Las pantallas siguen llenas. Blice dice que es lo normal: la gente nunca se cansa de mirar.

## RF03 | 14:01 | Set de la BBC
@fallo V021
@costo Tom Blice, jefe de prensa. Estaba en el set; desde esa tarde, también él recibe mensajes.
El número te escribió que lo contaras. Lo cuentas.

—Alguien me escribe —dices—. Desde las cuatro de la mañana. Un número que no conozco.

El presentador abre la boca y no le sale nada. En la cabina de control, alguien grita que corten.

Tu teléfono vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.

<!-- ============================ RUTA C · CAZA ============================ -->

## C001 | 05:10 | Sala COBR
Walker y Callett, de los servicios especiales, hablan a la vez.

—Necesitamos acceso a todo —dice Callett—. Teléfonos, cámaras, correos. De cualquier persona en Londres. Hoy.

—Eso no es legal —dice Hereford.

—Hoy sí, si él lo firma.

> Firmarlo -> C002 | -0.5 | Fírmalo. | =m Firmaste el acceso a todo, de cualquier persona en Londres. Nadie te pidió deshacerlo después.
> Solo para sospechosos concretos -> C002 | +0.25 | Solo sospechosos concretos. | =p Limitaste el permiso a sospechosos concretos. Callett perdió tiempo y Londres conservó algo.
> «Hagan lo que haga falta. No me cuenten cómo.» -> C002 | -0.5 | Que hagan lo que haga falta. | =m «No me cuenten cómo», dijiste. No te contaron.

## C002 | 06:00 | Sala COBR
Callett repasa el video de la exigencia cuadro por cuadro.

—Nada. Ni un ruido de fondo. El tipo sabe lo que hace.

[si:tiene_video] En tu bolsillo está el video de la prueba de vida. Las campanas.

> Enseñarle el video y decir que llegó al correo del partido -> C003 | 0 | Enséñaselo. Di que llegó al correo del partido. | =g Enseñaste el video con una mentira sobre el correo del partido. Las campanas llevaron a Callett hasta Shoreditch. | si:tiene_video +pista_campanas
> Hablarle de unas campanas sin enseñarle nada -> C003 | 0 | Háblale de las campanas. No enseñes nada. | =g Hablaste de unas campanas sin enseñar nada. Callett encontró St Leonard's por su cuenta. | si:tiene_video +pista_campanas
> Contarle la verdad sobre tu teléfono -> RF04 | 0 | Cuéntale lo del número. | =g Le contaste a Callett lo de tu teléfono. Desde esa mañana, también él recibe mensajes.
> Callar -> C003 | 0 | Calla. | =m Te callaste. El estudio de Bloom tardó una hora y media más en aparecer. | silencio

## RF04 | 06:02 | Sala COBR
@fallo C002
@costo Callett, de los servicios especiales. Supo lo del número; desde esa mañana, también él recibe mensajes.
El número te escribió que se lo contaras. Se lo cuentas.

Callett te escucha sin parpadear. Luego extiende la mano.

—Deme ese teléfono.

Se lo das. Vibra en su palma: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## C003 | 07:30 | Sala COBR
Walker:

—El primer video se subió desde un edificio de la universidad, en Bloomsbury. Tenemos un equipo a dos calles.

> «Entren ya.» -> C003B | 0 | Que entren ya. | =m Mandaste entrar sin confirmar. Un agente le disparó en la pierna a una periodista.
> «Vigilen quién entra y quién sale.» -> C005 | +0.25 | Que vigilen el edificio. | =m Pediste vigilar en vez de entrar. Por eso viste al mensajero y nadie recibió un disparo.

## C003B | 08:05 | Sala COBR
El edificio es un señuelo: una laptop, un proyector, nada más. Afuera, una periodista que grababa desde la banqueta recibe un disparo en la pierna. Se llama Malaika. Su video ya circula.

> Que confisquen su video -> C004 | -0.5 | Que confisquen su video. | =m Mandaste confiscar el video de Malaika. Alguien lo guardó. | +malaika_censurada
> Que la atiendan y la dejen irse con su video -> C004 | +0.25 | Que la atiendan. Que se quede su video. | =m Dejaste que Malaika se fuera con su video. Fue lo único que hiciste bien en esa banqueta. | +malaika_libre
> No intervenir -> C004 | 0 | No intervengas. | =p No interviniste. El video de Malaika siguió circulando solo. | silencio

## C004 | 08:50 | Sala COBR
@marca dedo
A las 8:50 llega a la redacción de UKN un paquete. Dentro hay un dedo. Y un video: Susannah grita. Al final, una frase escrita a mano en un papel: «Dije que no buscaran».

> Que analicen el dedo ya: huellas, ADN -> C014 | 0 | Que analicen el dedo. | =m Mandaste analizar el dedo. No era de la princesa.
> Detener la búsqueda -> C008 | 0 | Que paren la búsqueda. | =g Detuviste la búsqueda por una frase escrita a mano. A las dos y media, Cairns pidió verte a solas.
> Pedirle a UKN que no emita el video del dedo -> C007 | 0 | Pídele a UKN que no lo emita. | =p Le pediste a UKN que no lo emitiera. Te hicieron un favor que piensan cobrar.

## C005 | 09:10 | Sala COBR
@tiempo 12
Nadie entra al edificio en dos horas. A las 9:10, un mensajero en moto recoge una caja pequeña en la puerta.

—¿Lo paramos? —pregunta Walker.

> Pararlo y abrir la caja -> C009 | 0 | Páralo. Abre la caja. | =m Paraste al mensajero y abriste la caja. El país no vio el dedo, pero él supo que lo paraste.
> Seguirlo sin que lo note -> C010 | 0 | Que lo sigan. | =m Seguiste al mensajero sin detenerlo. El dedo llegó a todas las pantallas y tú conseguiste un número.
> No hacer nada -> C011 | 0 | … | =p No hiciste nada y el mensajero se perdió en Holborn. El dedo llegó a todas las pantallas. | silencio

## C007 | 09:20 | Sala COBR
@ir C014
La directora de UKN tarda diez minutos en decir que sí. Lo dice como quien hace un favor que piensa cobrar.

El país no verá el dedo. Callett ya tiene una muestra en el laboratorio.

## C008 | 10:45 | Sala COBR
@ir S026
Ordenas parar la búsqueda. Walker se levanta y sale sin despedirse.

Las horas siguientes pasan como en una sala de espera de hospital: nadie habla y todos miran el reloj. A las dos y media, Cairns pide verte a solas.

## C009 | 09:15 | Calle de Bloomsbury
Dentro de la caja hay un dedo envuelto en gasa. Y una nota: «Para UKN».

—El país no lo verá —dice Walker—. Pero él sabrá que lo paramos.

> Que analicen el dedo -> C014 | 0 | Que lo analicen. | =m Mandaste analizar el dedo. Era del propio secuestrador.
> Que tomen una muestra y lo entreguen como si nada -> C014 | -0.5 | Que lo entreguen como si nada. | =m Tomaste la muestra y entregaste el dedo como si nada. Pudiste evitar que el país lo viera. | +dedo

## C010 | 09:40 | Redacción de UKN
@marca dedo
El mensajero entrega la caja en UKN. A las 10:10 el dedo está en todas las pantallas.

Interrogado, el mensajero enseña su teléfono: el encargo se lo hizo un número desconocido.

> Que rastreen ese número -> C019B | 0 | Que rastreen el número. | =m Mandaste rastrear el número del mensajero. Salía de una central telefónica que ahora es un museo.
> Que analicen el dedo -> C014 | 0 | Que analicen el dedo. | =m Mandaste analizar el dedo. Te llevó al nombre de Carlton Bloom.

## C011 | 10:10 | Sala COBR
@marca dedo
Lo dejan ir. Lo pierden en Holborn. A las 10:10, el dedo está en todas las pantallas del país.

Walker no dice nada. No hace falta.

> Que analicen el dedo -> C014 | 0 | Que analicen el dedo. | =p Mandaste analizar el dedo cuando ya lo había visto todo el país.
> Detener la búsqueda -> C008 | 0 | Que paren la búsqueda. | =g Detuviste la búsqueda. Walker salió sin despedirse.

## C014 | 11:20 | Sala COBR
Callett deja una carpeta sobre la mesa.

—El dedo no es de la princesa. Es de un hombre. Carlton Bloom, artista, ganó el premio Turner. Lo detuvieron en 2009 en una protesta frente a la Tate: por eso tenemos su ADN.

—¿Se cortó su propio dedo?

—Eso parece.

Una foto: un hombre de cincuenta años con cara de no haber dormido en un mes.

[si:pista_campanas] —Las campanas del video son de St Leonard's, en Shoreditch —añade—. Su estudio está a dos calles.

> Poner su cara en todas las pantallas -> C015 | 0 | Publica su cara. | =m Pusiste la cara de Bloom en todas las pantallas. En Croydon y Brixton persiguieron a hombres que se le parecían.
> Buscarlo en silencio -> C016 | 0 | Búscalo en silencio. | =m Buscaste a Bloom en silencio. Nadie persiguió a nadie por parecérsele. | silencio

## C015 | 12:00 | Despacho del primer ministro
En una hora, la cara de Bloom está en todos los teléfonos del país. En Croydon, una multitud persigue a un hombre que se le parece. En Brixton, a otro.

A las 12:30, un video nuevo. Susannah, temblando: «Ya me vio todo el mundo. Lo paga ella».

> Retirar su foto -> C016 | 0 | Retira la foto. | =p Retiraste la foto de Bloom. Los que ya la habían visto no la retiraron.
> Mantenerla -> C016 | -0.5 | Mantenla. | =m Mantuviste la foto de Bloom. Siguieron persiguiendo a gente que se le parecía.
> Ofrecer una recompensa por él, vivo o muerto -> C016 | -1 | Ofrece una recompensa. Vivo o muerto. | =g Ofreciste una recompensa por Bloom, vivo o muerto. Cualquiera con su cara quedó en la mira. | si:k<=1.4

## C016 | 13:10 | Sala COBR
[si:pista_campanas] Encontraron el estudio de Bloom a los veinte minutos de tener su nombre: un antiguo taller de Shoreditch, a dos calles de St Leonard's. Desde entonces, Walker prepara la entrada.
[si:!pista_campanas] Encuentran el estudio de Bloom a la una y diez: un antiguo taller de Shoreditch.

—¿Entramos con ruido o sin ruido? —pregunta Walker.

> Con ruido: tirando las puertas -> C017 | 0 | Que entren con ruido. | =m Entraste tirando las puertas. No había nadie, pero ya todos sabían que habías estado ahí.
> Sin ruido: que nadie note que estamos ahí -> C017 | +0.25 | Que entren sin ruido. | =p Entraste sin ruido. No había nadie y nadie se enteró.

## C017 | 13:40 | Estudio de Bloom, Shoreditch
@marca sabe_plan
No hay nadie. En las paredes, bocetos: un hombre de traje y un cerdo, cien veces, desde todos los ángulos. Una lona con dos palabras pintadas: EL HIMNO.

Sobre la mesa, un teléfono vibra. En la pantalla, mensajes de un número desconocido:

«corta. perdón».
«SÚBELO A LAS 4:02».
«15:30: suéltala en el puente del milenio. perdón».
«16:00: cuélgate. perdón».

Callett lo lee dos veces.

—A este hombre lo están manejando —dice—. Y quien le escribe le pide perdón. Cada vez.

> Comparar ese número con el de tu teléfono -> C018 | 0 | Compara el número. | =g Comparaste los números. Supiste que Bloom y tú obedecían a la misma voz.
> Que rastreen ese número -> C019 | 0 | Que rastreen el número. | =g Mandaste rastrear el número. Salía de un museo que solo abre de noche.
> Guardarte el teléfono de Bloom sin decir nada -> C020 | -0.5 | Guárdate su teléfono. | =m Te guardaste el teléfono de Bloom. Ya traías dos teléfonos de dos hombres obedientes.

## C018 | 13:44 | Estudio de Bloom, Shoreditch
Es el mismo número.

Lo revisas tres veces, dígito por dígito, con el pulgar tapando la pantalla para que Callett no la vea. Es el mismo.

En tu bolsillo, tu teléfono vibra. Esta vez el mensaje no es una orden: «Ya saben que existimos. Eso no cambia nada. Sigue».

> Contárselo a Callett -> C021 | 0 | Cuéntaselo a Callett. | =g Se lo contaste a Callett. Ya fueron dos los que lo sabían. | +conto_numero
> Callar -> C019 | 0 | Calla. | =m Te callaste con el mismo número en dos pantallas. Callett siguió trabajando sin saberlo. | silencio
> Estrellar tu teléfono contra el suelo -> RF06 | 0 | Rompe el teléfono. | =g Estrellaste tu teléfono contra el suelo. Diez minutos después le escribieron a Jane.

## RF06 | 13:45 | Estudio de Bloom, Shoreditch
@fallo C018
@liberacion
@costo Jane Callow. Si tú ya no contestas, contestará ella.
Por primera vez en todo el día, el número te ordena algo que querías hacer: que lo rompas. Le haces caso.

Lo estrellas contra el suelo de cemento. Una vez. Otra. Callett te mira sin entender. Tu bolsillo se queda en silencio.

Diez minutos después te llama Jane. Le tiembla la voz.

—Michael… me llegó un mensaje de un número que no conozco.

> Reintentar -> C018 | 0 | — | =g Reintentaste. Jane sigue recibiendo esos mensajes y nadie le dijo por qué. | reintento
> Dejarlo así -> RX01 | 0 | — | =g Lo dejaste así. Jane duerme con su teléfono debajo de la almohada. | +no_reintento

## C019B | 10:30 | Sala COBR
Callett cuelga después de hablar con GCHQ.

—El número que contrató al mensajero no es real. La señal rebota por medio mundo y sale de una antigua central telefónica. Ahora es un museo. Solo abre de noche.

—¿Dónde?

—No lo sabemos. Ni siquiera sabemos en qué país.

Tu teléfono personal te pesa en el bolsillo como una piedra.

> Que analicen el dedo -> C014 | 0 | Que analicen el dedo. | =m Volviste al dedo. Sabías de dónde salía la señal y no pudiste decirlo.
> Detener la búsqueda -> C008 | 0 | Que paren la búsqueda. | =g Detuviste la búsqueda sabiendo que la señal salía de un museo. Walker salió sin despedirse.
> No decir nada -> C014 | 0 | … | =p No dijiste nada, con el teléfono pesándote en el bolsillo. | silencio

## C019 | 14:30 | Sala COBR
Callett cuelga después de hablar con GCHQ.

—No es un número real. La señal rebota por medio mundo. Lo único que sabemos es de dónde sale: de una antigua central telefónica. Ahora es un museo. Solo abre de noche.

—¿Dónde?

—No lo sabemos. Ni siquiera sabemos en qué país.

> Concentrarlo todo en el puente a las 15:30 -> C023 | +0.25 | Todo al puente a las 15:30. | =g Concentraste todo en el puente a las 15:30. Por fin le hiciste caso a un teléfono que no era el tuyo.
> Escribirle al número: «Sé dónde estás» -> C022 | 0 | Escríbele: sé dónde estás. | =m Le escribiste «Sé dónde estás». Te mandaron una foto tuya, tomada hacía un minuto.
> No confiar en nada y esperar a las cuatro -> C026 | 0 | No confíes en nada. Espera. | =g No confiaste en el teléfono de Bloom y esperaste. El puente se quedó sin nadie. | silencio

## C020 | 13:50 | Estudio de Bloom, Shoreditch
Te guardas el teléfono de Bloom en el bolsillo interior del abrigo, junto al tuyo. Dos teléfonos de dos hombres que hacen lo que les dicen.

A las 13:58, el de Bloom vibra: «¿Dónde estás, Carlton?».

> Contestar como si fueras él: «En el estudio» -> C019 | 0 | Contesta como si fueras Bloom. | =m Contestaste como si fueras Bloom. Por un momento, le obedeciste a ese número desde otro teléfono.
> No contestar -> C019 | 0 | No contestes. | =p No contestaste en el teléfono de Bloom. Siguió vibrando junto al tuyo. | silencio
> Dárselo a Callett -> C019 | +0.25 | Dáselo a Callett. | =m Le diste el teléfono de Bloom a Callett. Fue lo único limpio que hiciste con esa prueba.

## C021 | 14:10 | Estudio de Bloom, Shoreditch
Callett no dice nada durante mucho rato.

—¿Desde cuándo?

—Desde las cuatro y doce.

—¿Y qué le ha mandado hacer?

Abres la boca para contestar y te das cuenta de que no sabes separar lo que te mandaron de lo que hiciste.

> «Nada que yo no hubiera hecho.» -> C019 | 0 | Dile: nada que no hubieras hecho. | =m «Nada que yo no hubiera hecho», le dijiste a Callett. Ninguno de los dos lo creyó.
> «Todo.» -> C019 | +0.25 | Dile: todo. | =m «Todo», le dijiste a Callett. Fue la primera vez que lo aceptaste.

## C022 | 14:32 | Sala COBR
La respuesta llega antes de que bloquees la pantalla:

«Nosotros también sabemos dónde estás tú».

Y debajo, una foto tomada hace un minuto: tú, de espaldas, en la sala COBR, desde el ángulo exacto de la cámara de seguridad del techo.

> Arrancar la cámara del techo -> C023 | 0 | Arranca la cámara. | =p Arrancaste la cámara del techo. La foto ya estaba tomada.
> Concentrarlo todo en el puente a las 15:30 -> C023 | +0.25 | Todo al puente. | =g A pesar de la foto, pusiste a tu gente en el puente a las 15:30.
> Esperar a las cuatro -> C026 | 0 | Espera a las cuatro. | =g Esperaste a las cuatro después de la foto. Con una sola imagen te hicieron quedarte quieto. | silencio

## C023 | 15:30 | Puente del Milenio
@tiempo 10
Agentes vestidos de civil en las dos orillas. A las 15:30 en punto, un hombre con capucha cruza el puente llevando del brazo a una mujer descalza. La sienta en el suelo con cuidado, como quien deja una lámpara. Se da la vuelta y se va.

—Señor —dice Walker por el auricular—. ¿Qué hacemos con él?

> Detenerlo -> C023B | 0 | Detenlo. | =g Detuviste a Bloom en el puente. Le quitaste la cuerda de las cuatro.
> Dejarlo ir y seguirlo -> C025 | 0 | Que lo sigan. | =g Dejaste ir a Bloom y lo seguiste. Llegaste hasta una ventana sucia. | silencio
> Que los francotiradores lo abatan -> C027 | -1 | Que lo abatan. | =g Mandaste abatir a Bloom frente a ella. Acababa de soltarla.
> Bajar tú al puente y pedirle que se entregue -> C024 | +0.25 | Baja tú. Pídele que se entregue. | =g Bajaste tú al puente. Bloom te reconoció de lejos y se entregó sin pelear. | si:k>=3.5 +hablo_con_bloom

## C023B | 15:40 | Ambulancia, puente del Milenio
Te llevan hasta la ambulancia. Susannah tiene una manta térmica sobre los hombros y los pies sucios. Te mira como se mira a alguien que sale en la tele.

—¿Usted lo iba a hacer? —pregunta—. Lo de las cuatro.

> «Sí.» -> C024 | +0.25 | Dile la verdad: sí. | =p «Sí», le dijiste a Susannah. Fue lo primero que supo de ti.
> «No.» -> C024 | 0 | Dile que no. | =p «No», le dijiste a Susannah. No te preguntó nada más.
> «Ya no importa.» -> C024 | 0 | Dile que ya no importa. | =p «Ya no importa», le dijiste a Susannah. A ella sí le importaba. | silencio

## C024 | 16:10 | Comisaría de Paddington Green
Cancelaste la emisión a las 15:34. La princesa está en un hospital, con sus diez dedos.

Bloom, esposado, tiene la mano izquierda vendada. Le falta un dedo. Mira la mesa.

—No sé quién es —dice—. Me escriben desde hace tres meses. Tienen algo mío.

Levanta los ojos hacia ti.

—Usted también tiene uno, ¿verdad? Un número.

[si:conto_numero] Callett no te mira. Lo sabe desde las dos.
[si:!conto_numero] Callett te mira.
[si:hablo_con_bloom] Bloom se entregó cuando bajaste tú al puente. Te reconoció desde lejos, se sentó en el suelo junto a la princesa y esperó.

> «Sí.» -> C028 | +0.25 | Dile que sí. | =g «Sí», le dijiste a Bloom. Callett cerró la carpeta.
> «No sé de qué me habla.» -> RE09 | 0 | Niégalo. | =g «No sé de qué me habla.» A las 23:10, tu teléfono volvió a vibrar. | silencio

## C025 | 15:56 | Almacén de Southwark
@tiempo 10
Lo siguen hasta un almacén vacío. Por una ventana sucia ves a Bloom subirse a una silla. Ata una cuerda a una viga. Mira su reloj.

Son las 15:58.

> Entrar y bajarlo -> C024 | +0.25 | Entra y bájalo. | =g Entraste y bajaste a Bloom. Esposado, te preguntó si tú también tenías un número.
> Esperar a ver qué hace -> RE10 | -1 | Espera. | =g Miraste por la ventana y esperaste. Tú sabes cuánto duraron los dos minutos. | silencio

## C026 | 15:45 | Despacho del primer ministro
@tiempo 15
Nadie sabe dónde está. Tienes un teléfono que decía que la soltarían a las 15:30, y no sabes si creerle.

Cairns está en la puerta.

> «Lo haré.» -> S041 | 0 | Dile que lo harás. | =g Dijiste que lo harías, sin nadie vigilando el puente.
> «No lo haré.» -> S052 | 0 | Dile que no. | =g Dijiste que no. A las cuatro solo hubo una mesa vacía.
> Quedarte callado -> S041 | 0 | … | =g Te quedaste callado frente a Cairns. Ella lo tomó como un sí. | silencio

## C027 | 15:31 | Puente del Milenio
@ir RE11
El disparo suena más bajo de lo que esperabas. La capucha cae hacia adelante.

Susannah lo ve todo desde el suelo del puente, a tres metros.

## C028 | 16:30 | Comisaría de Paddington Green
—Sí —dices—. Desde las cuatro y doce de la mañana.

Bloom asiente despacio, como si le hubieras quitado un peso de encima a él.

Callett cierra la carpeta.

—Esto no puede salir de esta sala —dice.

> «Va a salir. Lo voy a contar yo.» -> RE12 | +0.5 | Cuéntalo tú. A todo el país. | =g Le contaste al país lo del número. Nadie volvió a mirar su teléfono igual.
> «No saldrá.» -> RE09 | -0.5 | Que no salga de aquí. | =g Le prometiste a Callett que no saldría de esa sala. Ahora son dos los que lo saben. | +callett_sabe

<!-- ============================ FINALES ============================ -->

## RX01 | 16:00 | Estudio de Bloom, Shoreditch
@fin Silencio en el bolsillo
@titular 13:45 — Fuentes de Downing Street: el primer ministro destruyó su teléfono personal a mitad del día
No reintentas nada. Te quedas en el estudio de Bloom con los pedazos del teléfono a tus pies.

A las 15:30, la policía está en el puente del Milenio porque el teléfono de Bloom lo decía. La princesa aparece descalza y viva. A las cuatro no hay nada que emitir.

Jane no te cuenta qué le escriben. Esa noche duerme con su teléfono debajo de la almohada, y tú la miras dormir sin atreverte a preguntar.

A las cuatro en punto, un último mensaje llega a un teléfono hecho pedazos en el suelo de un estudio de Shoreditch.

## RE01 | 16:40 | Baño de servicio, estudio de Westminster
@fin El himno nacional
@titular 16:00 — El primer ministro cumple en vivo la exigencia del secuestrador ante mil trescientos millones de personas
Dura lo que dura. Nadie en la sala dice nada.

Vomitas en un baño de servicio. En el teléfono oficial, siete llamadas perdidas de Jane.

[si:!anuncio_negativa] A las 16:40 entra Cairns. La princesa apareció a las 15:30 en el puente del Milenio, ilesa. Nadie la vio porque las calles estaban vacías: todo el mundo estaba delante de una pantalla esperando las cuatro. No te dice a qué hora se enteró ella.
[si:anuncio_negativa] A las 16:20 encuentran a la princesa atada a una silla en un almacén de Southwark, viva. Tu «no» en vivo le costó una hora más a ella. Lo que hiciste a las cuatro le salvó la vida. Las dos cosas son verdad.
[si:sabe_plan] El teléfono de Bloom lo decía: las 15:30, el puente. No mandaste a nadie a comprobarlo. Bloom se ahorcó a las cuatro en punto, como también decía el teléfono.
[si:!sabe_plan] El secuestrador era Carlton Bloom, un artista con un premio Turner. Se ahorcó en un almacén mientras tú estabas al aire. El dedo era suyo.
[si:jane_en_sala] Jane estuvo en la sala todo el tiempo. No apartó la vista ni una vez.

[si:miro_camara] Esa noche, todos los programas repiten el mismo segundo: el momento en que miraste a la cámara. Nadie sabe decir qué significa.
[si:malaika_censurada] Alguien filtrará que mandaste confiscar el video de la periodista herida. Será la segunda cosa que el país no te perdone.
[si:inocente] A Marek Dudek lo sueltan nueve días después, con la mandíbula rota. Nadie le pide perdón. Tampoco tú.
[si:jane_se_fue] Jane no vuelve a casa esa noche.
[si:!jane_se_fue] Jane te espera despierta. Te ve entrar. No dice nada. Se va a dormir al cuarto de invitados.

Tu teléfono personal vibra una última vez.

## RE02 | 15:55 | Estudio de televisión, Westminster
@fin Cuatro minutos
@titular 15:55 — Cancelada la emisión del primer ministro: la princesa estaba libre desde las 15:30
Cancelas la emisión a las 15:55. El técnico apaga la luz roja. Detrás de la lona, alguien se lleva al cerdo.

La princesa estaba libre desde las 15:30. Cairns lo sabía desde las 15:49. Si no le hubieras pedido el teléfono, lo habrías hecho para nada, y ella lo habría sabido mientras lo hacías.

[si:cairns_expuesta] A las ocho de la noche, lo cuentas en la puerta de Downing Street. Cairns renuncia a las nueve. Nadie te da las gracias: el país había sintonizado para ver otra cosa.
[si:cairns_debe] No se lo cuentas a nadie. Cairns te debe algo para siempre, y los dos lo saben.
[si:!cairns_expuesta&!cairns_debe] Sales sin mirarla. Esa noche no le contestas las llamadas.

Bloom se ahorcó a las cuatro en punto, en un almacén, sin saber que ya no hacía falta.

Tu teléfono personal vibra una última vez.

## RE03 | 23:40 | Despacho del primer ministro
@fin El doble
@titular 16:00 — El primer ministro cumple en vivo la exigencia del secuestrador
El país cree que lo hiciste. No lo hiciste. Lo saben Cairns, Callett, Rod Senseless y catorce técnicos sin teléfono.

[si:cairns_despedida] Despides a Cairns esa misma tarde. Antes de salir, te dice: «Ahora usted tiene un secreto. Cuídelo».
[si:!cairns_despedida] Te sirves el whisky. Cairns se sirve otro. Brindan sin decir por qué.

[si:jane_sabe_falso] Jane lo sabe. Esa noche te pregunta si podrás vivir con una mentira tan grande. Le dices que sí. No sabes si es verdad.

Bloom se ahorcó a las cuatro en punto. Murió creyendo que lo habías hecho.

A las 23:40 tu teléfono personal vibra:

«Sabemos lo del actor. A partir de hoy, cuando este número escriba, contestarás».

Te quedas mirando la pantalla mucho rato. Salvaste tu dignidad. A cambio, el país tiene un primer ministro que contesta a un número desconocido.

## RE04 | 17:10 | Despacho del primer ministro
@fin La silla vacía
@titular 17:10 — Hallan muerta a la princesa Susannah después de que el primer ministro se negara
A las 16:20 llega un video nuevo. No lo ves. Te lo cuentan.

A las 17:10 encuentran el cuerpo de la princesa Susannah en un almacén de Southwark. Carlton Bloom cuelga de una viga a dos metros de ella.

Dijiste en voz alta que no. Poco después, alguien le escribió a Bloom: «cambio de planes. perdón».

[si:jane_acompana] Jane no se separa de ti en toda la noche. Es la única persona en el país que lo hace.
[si:!jane_acompana] Esa noche, miles de personas se juntan frente a Downing Street y gritan tu nombre hasta la madrugada.

Tu teléfono personal vibra una última vez.

## RE05 | 16:45 | Despacho del primer ministro
@fin Tenía razón
@titular 16:45 — La princesa aparece viva: el primer ministro se negó y acertó
[si:!anuncio_negativa] A las 16:45 confirman lo que nadie había visto: la princesa estaba sentada en el puente del Milenio desde las 15:30. Descalza. Viva. Las calles estaban vacías porque todo el mundo esperaba delante de una pantalla.
[si:sabe_plan&!anuncio_negativa] Sabías lo que decía el teléfono de Bloom. Aun así, no respiraste hasta las 16:45.
[si:anuncio_negativa&sabe_plan] Lo anunciaste en voz alta y alguien cambió el plan. Pero el teléfono de Bloom estaba en una bolsa de pruebas: la orden nueva nunca le llegó. A las 15:30 la soltó en el puente, como decía la orden anterior. A las 16:45 lo confirman.
[si:anuncio_negativa&!sabe_plan] A las 16:12, siguiendo la pista de Shoreditch, la policía entra a un almacén. La princesa está atada a una silla, viva. Bloom cuelga de una viga. En su teléfono hay un mensaje sin leer: «cambio de planes. perdón».

Tenías razón. Las encuestas de esa noche dicen que el 61 % habría preferido que lo hicieras de todos modos.

A las nueve, tu propio partido te pide la renuncia. Nadie te reprocha el resultado: te reprochan la apuesta. Mañana y siempre serás el hombre que jugó con la vida de ella y tuvo suerte.

Tu teléfono personal vibra una última vez.

## RE06 | 15:50 | Estudio de televisión, Westminster
@fin La primera ministra
@titular 15:10 — Renuncia el primer ministro; Alex Cairns hereda la exigencia del secuestrador
[si:te_quedaste] Estás a su lado cuando su teléfono vibra a las 15:49. Ves cómo lo lee y cómo lo entiende.
[si:!te_quedaste] Te lo cuentan después, por teléfono.

[si:!anuncio_negativa] A las 15:50, Alex Cairns cancela la emisión. La princesa estaba libre desde las 15:30. Lo confirmaron a las 15:49.
[si:!anuncio_negativa] Tardó un minuto en cancelarla.
[si:anuncio_negativa] A las 15:49 no llega ningún mensaje. Dijiste en vivo que no lo harías, y alguien cambió el plan. A las cuatro, Alex Cairns lo hace. A las 16:20 encuentran a la princesa atada en un almacén de Southwark, viva.

[si:no_miro] Tú tenías la tele apagada. Te enteras por un mensaje de Hereford: «Se acabó. Ella lo canceló».

[si:!anuncio_negativa] Esa noche, con la luz apagada, piensas en ese minuto: en lo que habría pasado si a las 15:49 tú siguieras siendo el primer ministro, y en si ella te lo habría dicho.
[si:anuncio_negativa] Esa noche, con la luz apagada, piensas que lo hizo ella por algo que dijiste tú.

[si:!anuncio_negativa] Bloom se ahorcó a las cuatro en punto, en un almacén, sin saber que ya no hacía falta.

Tu teléfono personal vibra una última vez.

## RE07 | 15:50 | Estudio de televisión, Westminster
@fin La calle
@titular 15:50 — Ciudadanos encuentran a la princesa minutos antes de la emisión
Lo cancelas. A las cuatro no hay nada que ver en ninguna pantalla.

[si:busqueda&anuncio_negativa] La encontraron unos voluntarios que forzaron una cortina metálica porque uno de ellos creyó oír un grito.
[si:busqueda&!anuncio_negativa] La encontró una chica de diecisiete años que llevaba cuatro horas y media buscándola. Se llama Amira. Esa noche, su video tiene más reproducciones que cualquier programa que haya transmitido la BBC en su historia.
[si:!busqueda] La encontró un hombre que había sacado a pasear a su perro porque no pensaba mirar nada a las cuatro.
[si:sin_calma] En Peckham, el repartidor de colchones murió a las seis de la tarde. Nadie lo relaciona contigo hasta el día siguiente.
[si:jane_hablo] Jane habló a las doce: «Apaguen la tele y salgan. Yo también voy a salir». Salió. Medio Londres salió con ella.
[si:salio_calle] Sales a la calle sin escolta. La gente te aplaude. Aplaude más fuerte la que esta mañana pedía que lo hicieras.
[si:cairns_expuesta] Cairns no te contesta por qué tardó un segundo de más. No hace falta.

[si:!anuncio_negativa] Bloom se ahorcó a las cuatro en punto, en un almacén. Nadie lo estaba mirando.
[si:anuncio_negativa] A Carlton Bloom lo sacó la multitud a la calle. Llegó vivo a la comisaría. Por poco.

Esa noche se filtra una foto tuya en el estudio, con el micrófono puesto, a minutos de las cuatro. Cancelaste, sí. Pero ya estabas ahí, y ahora todo el país lo sabe.

Tu teléfono personal vibra una última vez.

## RE08 | 16:30 | Estudio de televisión, Westminster
@fin Por si acaso
@titular 16:00 — El primer ministro cumple la exigencia aunque la princesa ya estaba libre
Lo haces. Dura lo que dura.

[si:busqueda&!anuncio_negativa] Al terminar, Cairns te dice lo que el país sabía desde las 15:33, lo que tú viste en la esquina de un monitor: la mujer del puente era ella. Estaba libre desde las 15:30. La policía lo confirmó a las 15:49.
[si:!busqueda] Al terminar, Cairns te dice lo que el país sabía desde las 15:42, lo que tú viste en la esquina de un monitor: la mujer del puente era ella. Estaba libre desde las 15:30. La policía lo confirmó a las 15:49.
[si:busqueda&anuncio_negativa] Al terminar, Cairns te dice lo que el país sabía desde las 15:23, lo que tú viste en la esquina de un monitor: la mujer del almacén era ella. Estaba libre desde las 15:20. La policía lo confirmó a las 15:49.

Lo hiciste por si acaso.

[si:miro_camara] Miraste a la cámara mientras lo hacías. Esa noche, millones de personas discuten si en tus ojos había vergüenza o alivio. Ninguna pregunta qué había en los suyos.

[si:!anuncio_negativa] Bloom se ahorcó a las cuatro en punto, en un almacén.
[si:anuncio_negativa] A Bloom lo sacó la multitud del almacén a las 15:20. Mientras lo hacías, él estaba en una celda, vivo.

Tu teléfono personal vibra una última vez.

## RE09 | 17:00 | Comisaría de Paddington Green
@fin El artista
@titular 16:30 — Detenido el artista Carlton Bloom; la princesa, a salvo
Bloom no dice nada más. Lo trasladan a Belmarsh esa misma tarde.

[si:callett_sabe] Callett guarda la carpeta en un cajón con llave. Ahora son dos los que lo saben, y los dos tienen algo que perder.
[si:conto_numero] Callett lo sabe desde las dos de la tarde, desde el estudio de Bloom. No lo ha anotado en ninguna parte.
[si:!callett_sabe&!conto_numero] Callett no insiste. No le hace falta: vio tu cara cuando Bloom habló del número.

La princesa está viva. Nadie te vio hacer nada en vivo. Esa noche eres el primer ministro más popular desde la guerra.

A las 23:10 tu teléfono personal vibra. No lo miras enseguida. Sabes que no va a dejar de vibrar nunca.

## RE10 | 16:05 | Almacén de Southwark
@fin La ventana
@titular 16:05 — El secuestrador se ahorca ante la policía; la princesa, a salvo
A las 16:00 en punto, Bloom aparta la silla de una patada.

Lo ves por la ventana sucia. Tardas en dar la orden lo que tarda en dejar de moverse.

La princesa está a salvo en el hospital. Nadie tuvo que hacer nada en vivo. En el informe, la muerte de Bloom figura como «suicidio, sin posibilidad de intervención».

Tú sabes cuánto duraron los dos minutos.

Tu teléfono personal vibra una última vez.

## RE11 | 15:40 | Puente del Milenio
@fin Un disparo
@titular 15:31 — Abatido en el puente del Milenio el secuestrador de la princesa
La princesa está a salvo. Lo primero que hace en la ambulancia es preguntar por qué le dispararon a un hombre que acababa de soltarla.

Carlton Bloom murió con un teléfono que no era suyo en el bolsillo. Nadie lo leyó nunca.

A las 15:40, el tuyo vibra:

«Gracias».

## RE12 | 18:00 | Puerta de Downing Street
@fin El hombre que obedecía
@titular 18:00 — El primer ministro: «Alguien me ha estado diciendo qué hacer»
A las seis de la tarde sales a la puerta de Downing Street sin papeles.

—Desde las cuatro y doce de la mañana, alguien me ha estado diciendo qué hacer —dices—. Le hice caso en todo. Carlton Bloom también. No sé quién es. No sé cuántos somos.

[si:malaika_libre] La primera periodista a la que llamas es Malaika. Te recibe con muletas y sin una sola pregunta preparada.

Esa noche nadie habla de la princesa. Todo el país hace lo mismo a la vez: mira su propio teléfono y se pregunta si alguna vez lo obedeció sin saberlo.

Renuncias a las nueve. Antes de dormir, tu teléfono vibra por última vez.

<!-- ============================ ADAPTACIÓN: RUTAS DE JULIÁN ============================ -->

## RA01 | | Despacho del primer ministro
@marca amenazo1
[si:amenaza_publica] Lo dijiste frente a seis cámaras. Tu frase da la vuelta al mundo antes de que cierres la puerta.
[si:!amenaza_publica] Mandas el mensaje. Las dos palomitas se ponen azules de inmediato.

Veinte minutos después hay un video nuevo. Susannah, con los ojos hinchados, lee un papel:

«El primer ministro cree que esto es una negociación. Le damos una oportunidad de corregirse».

Hereford no te mira.

—Todavía puede desdecirse, señor.

> Desdecirte -> RA0R | 0 | Desdícete. | =m Amenazaste una vez y te echaste para atrás. El país ya sabía que lo habías provocado.
> Sostener la amenaza -> RA02 | -0.5 | Sostén la amenaza. | =g Sostuviste la amenaza. Por eso Susannah gritó ante todo el país.

## RA02 | | Despacho del primer ministro
@marca amenazo2
@tiempo 15
Este video no trae ningún papel.

Susannah está atada a una silla. Una mano entra a cuadro con unas tijeras de podar y le abre los dedos de la mano izquierda, uno por uno, sin cortar ninguno. Ella grita hasta quedarse sin voz. Dura cuarenta segundos. A los tres minutos lo han visto seis millones de personas.

Debajo, una sola línea: «Una oportunidad más».

—Ese grito es suyo, primer ministro —dice Cairns.

> Desdecirte y pedir perdón -> RA0R | -0.25 | Desdícete. Pide perdón. | =m Pediste perdón después de oírla gritar. Te perdonaron menos a ti que a él.
> «Si la vuelves a tocar, te cazo como a un perro.» -> RE13 | -1 | Amenázalo otra vez. | =g Amenazaste por tercera vez. Ya no hubo más videos.
> No hacer nada -> RA0R | 0 | … | =m No hiciste nada. Dejaste que el grito hablara por ti. | silencio

## RA0R | | Despacho del primer ministro
@ir V002 si:amenaza_publica
@ir S023
[si:amenaza_publica] Sales otra vez a la puerta. Dices que te expresaste mal. Alguien en la valla se ríe, y luego se ríe mucha gente.
[si:!amenaza_publica] Escribes tres líneas y las borras. Mandas una: «Haré lo que me pidan». Tardan un minuto en contestar. Es un minuto muy largo.

[si:amenazo2] Esa tarde, en cualquier pantalla del país, el grito de Susannah sigue sonando con tu nombre abajo.

## RE13 | 13:20 | Almacén de Southwark
@fin La tercera amenaza
@titular 13:20 — Hallan muerta a la princesa Susannah tras las amenazas del primer ministro
No hay más videos.

Poco después de tu mensaje, alguien le escribió a Bloom: «cambio de planes. perdón».

A las 13:20 la policía entra a un almacén de Southwark. La princesa está atada a una silla, con la cabeza caída hacia un lado y los diez dedos en su lugar. No hizo falta cortarle ninguno. Carlton Bloom cuelga de una viga, a dos metros de ella.

Te dieron dos oportunidades. Las viste las dos.

Tu teléfono personal vibra una última vez.

## RE14 | 23:40 | Despacho del primer ministro
@fin Semanas después
@titular 16:00 — El primer ministro cumple en vivo la exigencia del secuestrador
A las 23:40 tu teléfono personal vibra:

«Sabemos lo del actor. A partir de hoy, cuando este número escriba, contestarás».

No contestas. Ni esa noche ni las siguientes. Por primera vez en todo el día, te sientes limpio.

Diecinueve días después, uno de los catorce técnicos le vende a un periódico las pruebas de cámara: Rod Senseless, la máscara de malla, tu cara. Nadie cree que el técnico actuara solo. Nadie puede demostrar lo contrario.

Susannah está viva y embarazada. Tú renuncias un martes, con las cámaras gritándote una sola pregunta: si la vida de una mujer valía menos que tu vergüenza.

A las 23:40 de esa noche, tu teléfono no vibra. Ya no les sirves.

## S021B | 13:05 | Despacho del primer ministro
Walker tiene a alguien: Marek Dudek, mensajero, detenido una vez en una protesta. Su moto pasó por Bloomsbury esa mañana. No hay nada más.

A las 13:15 lo sacan esposado frente a todas las cámaras. Durante tres horas, el país respira.

A las 13:25 te vibra el teléfono: «Ese no soy yo. Buen intento».

Walker te avisa que en la celda ya se enteraron de quién es. Dice que no puede garantizar nada.

> Dejarlo donde está -> S023 | -0.5 | Déjalo donde está. | =g Dejaste a Marek Dudek en esa celda sabiendo lo que iba a pasar. Salió con la mandíbula rota. | +inocente
> Pedir que lo aíslen, sin soltarlo -> S023 | 0 | Que lo aíslen. | =m Pediste que aislaran a Marek Dudek sin soltarlo. Te lavaste las manos a medias. | silencio
> Soltarlo y admitir el error -> S023 | +0.25 | Suéltalo. Admite el error. | =m Soltaste a Marek Dudek y admitiste el error. Cayó sobre ti y no sobre él.

## RF07 | 05:50 | Puerta de Downing Street
@fallo V001
@costo Julian Hereford, jefe de gabinete. Te corrigió frente a las cámaras; desde esa mañana, también él recibe mensajes.
El número te escribió que lo dijeras. Lo dices.

Dos embajadas responden antes de las siete, con mapas y horarios. Hereford, pálido, tiene que corregirte frente a las cámaras. Le tiembla la tarjeta.

Tu teléfono vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## RF08 | 13:35 | Sala COBR
@fallo S023
@costo Martin, de tu equipo de prensa. Él llevó la dirección a UKN; desde esa tarde, también él recibe mensajes.
El número te escribió que la filtraras. La filtras.

A las 13:45 hay tres unidades móviles frente al edificio de Bloomsbury y una periodista hablando a cámara. Walker te mira como si le hubieras escupido.

—Acaba de avisarle por televisión —dice.

Tu teléfono vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.

## RF09 | 15:53 | Pasillo del estudio, Westminster
@fallo S041
@costo El técnico que te puso el micrófono. Te vio correr; desde esa tarde, también él recibe mensajes.
El número te escribió: «corre». Corres.

Llegas hasta el pasillo de servicio con el micrófono colgando. Un técnico te sigue con la mirada y no dice nada. Afuera, los escoltas ya hablan por radio.

Tu teléfono vibra una sola vez: «Te lo dijimos».

Después, ya no vuelve a vibrar.
