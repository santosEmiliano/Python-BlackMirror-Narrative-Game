# La llamada
@capitulo llamada
@episodio Smithereens (Black Mirror, T5E2, 2019)
@sujeto Chris Gillhaney, conductor de una aplicación de viajes
@palabra Y
@dia mañana
@inicio L000

<!--
Rutas:
  Prólogo   L001-L014  la terapia, el chico del gafete, la pistola, la persecución
  Ruta E    L015-L039  «Empresa»: Smithereen, la policía, Hayley y la llamada de Billy. Contiene la línea original.
  Ruta D    L060-L079  «Directo»: Chris transmite el secuestro en vivo y la audiencia empieza a decidir.
  Ruta J    L050-L059  «Jaden»: el rehén también recibe órdenes del mismo número.
  Ruta A    L040-L049  «Aliado»: sin pistola; Jaden propone fingir el secuestro.
El secreto de Chris: el accidente donde murió Tamsin lo causó él, mirando una notificación de Smithereen.
Por el choque cumple condena Daniel Pike, el otro conductor, que iba borracho.
Jaden recibe mensajes del mismo número que Chris; los envía la otra visitante del museo.
-->

## L000 | | Vestíbulo, frente a la segunda puerta
@ir LT01
EXHIBICIÓN 2 · LA LLAMADA

La placa dice: «Un conductor secuestra a un empleado de la red social más grande del mundo. Solo quiere una llamada».

Debajo, en letra más pequeña: «¿Y si hubieras estado ahí para decidir?».

La voz del curador:

—Esta vez no es nadie importante. Es justo por eso que importa. A partir de ahora, eres él.

## LT01 | 09:30 | Salón parroquial, grupo de duelo
Sillas de plástico en círculo. Huele a café de termo. La coordinadora te mira con la paciencia de quien lleva tres años esperando.

—¿Chris? ¿Hoy quieres compartir algo?

Al otro lado del círculo, Hayley levanta la vista. Hace dos semanas dormiste en su casa. Desde entonces no han hablado de eso.

En tu bolsillo, el teléfono vibra.

> Contar lo de siempre: el conductor borracho -> LT02 | 0 | Cuenta la versión de siempre. | =p Contaste lo de siempre: el conductor borracho. Nadie en el círculo te volvió a preguntar. | canon
> Contar la verdad: que tú ibas mirando el teléfono -> LT02 | +0.5 | Cuenta la verdad. | =m Le contaste la verdad al grupo de duelo. Hayley fue la primera en oírla. | +confeso_grupo
> «Hoy no.» -> LT02 | 0 | Hoy no. | =p «Hoy no», dijiste. Llevabas tres años diciéndolo. | silencio

## LT02 | 10:40 | Estacionamiento del salón parroquial
[si:confeso_grupo] Nadie dijo nada cuando terminaste. Hayley te sigue hasta el auto con los ojos rojos. —Tres años —dice—. Llevas tres años cargando eso tú solo.
[si:!confeso_grupo] Hayley te alcanza en el estacionamiento. —Esta mañana tampoco dijiste nada de verdad —dice, sin reproche.

—Sigo intentando entrar en la cuenta de mi hija —añade—. Pruebo contraseñas por la noche. Fechas, nombres de perros. Nada.

> «Algún día vas a entrar. Te lo prometo.» -> L001C | +0.25 | Prométele que entrará. | =m Le prometiste a Hayley que algún día entraría a la cuenta de su hija. No era tuya para prometerla. | +promesa_hayley
> Decirle que hoy tienes mucho trabajo -> L001C | 0 | Despídete. Tienes trabajo. | =p Le dijiste a Hayley que tenías mucho trabajo. Tu trabajo de hoy estaba en la guantera. | canon
> Abrazarla -> L001C | 0 | Abrázala. | =p Abrazaste a Hayley en el estacionamiento. Fue lo único que hiciste sin que nadie te lo escribiera.

## L001C | 11:15 | Auto, frente a las oficinas de Smithereen
Tienes cinco minutos. Subes por el chat del número desconocido hasta el principio. Un mes de mensajes.

El primero es de hace treinta y dos días, a las 03:12 de la madrugada:

«Sabemos lo que mirabas a las 18:41 del 12 de marzo. Sabemos que nadie más lo sabe. Queremos ayudarte a que te escuchen».

Después, semanas de ayuda: los turnos de los guardias, el color de los gafetes, un manual de negociación en PDF, la dirección de una pastelería donde recoger una caja. Algunos mensajes vienen en minúsculas, como si los escribiera otra persona. Cada noche, una distinta.

> Escribir: «Estoy listo.» -> L001 | 0 | Escribe que estás listo. | =m Escribiste «Estoy listo». Llevaban un mes esperando esa frase. | canon
> Escribir: «No sé si puedo.» -> L001 | 0 | Escribe que no sabes si puedes. | =m Escribiste «No sé si puedo». La respuesta llegó en un segundo: «Por eso estamos aquí». | +dudo
> Borrar el chat entero -> L001 | 0 | Borra el chat. | =m Borraste el chat entero. Smithereen no borra nada. | +borro_chat

## L001 | 11:20 | Auto, frente a las oficinas de Smithereen
Llevas tres semanas estacionándote aquí. Conoces los turnos de los guardias, la hora a la que salen los de marketing a fumar, el color de los gafetes.

En el asiento del copiloto, tu teléfono. Arriba, la aplicación de viajes. Debajo, el chat con un número desconocido que lleva un mes ayudándote. Su último mensaje es de anoche:

«Mañana. El de la sudadera gris. Gafete azul».

[si:dudo] Hace cinco minutos le escribiste que no sabías si podías. La respuesta llegó en un segundo: «Por eso estamos aquí».

En la guantera hay una caja de pastelería. Dentro no hay ningún pastel.

Suena la aplicación: un chico con sudadera gris y gafete azul pide un viaje a Paddington.

> Aceptar el viaje -> L001B | 0 | Acepta el viaje. | =m Aceptaste el viaje del chico de la sudadera gris. Era justo el que te dijeron. | canon
> Esperar a alguien que parezca más importante -> L003 | 0 | Espera a alguien más importante. | =p Esperaste a alguien más importante. El viaje volvió a ofrecerse, solo a ti.
> Apagar la aplicación y volver a casa -> LF01 | +0.25 | Apaga la aplicación. Vete a casa. | =g Apagaste la aplicación y te fuiste a casa. Nadie salió herido por ti hoy.

## L001B | 11:24 | Auto, frente a las oficinas de Smithereen
@tiempo 10
El chico tarda un minuto en cruzar la calle. Abres la guantera. La caja de pastelería. Dentro, envuelta en un trapo de cocina, la pistola. Al lado, una cajita de balas.

No la has cargado nunca.

> Cargarla -> L002 | -0.5 | Cárgala. | =g Cargaste la pistola. Horas después, eso decidió quién podía morir. | canon
> Dejarla descargada -> L002 | +0.25 | Déjala descargada. | =g Dejaste la pistola descargada. Solo tú lo sabías. | +pistola_vacia
> Cerrar la guantera sin tocar nada -> L002 | 0 | … | =m Cerraste la guantera sin tocar nada. La pistola siguió descargada y ni siquiera lo decidiste. | silencio +pistola_vacia

## L003 | 11:21 | Auto, frente a las oficinas de Smithereen
Sale una mujer con traje y gafete rojo. Se sube al auto negro de delante sin mirar a nadie.

El chico de la sudadera gris sigue en la banqueta, mirando su teléfono. Vuelve a pedir el viaje. Esta vez solo te lo ofrece a ti.

Un agente de tránsito se acerca a tu ventanilla.

> Aceptar el viaje del chico -> L001B | 0 | Acéptalo. | =m Aceptaste el viaje a la segunda. El número hizo que solo te lo ofrecieran a ti.
> Dar una vuelta a la cuadra y seguir esperando -> L003B | 0 | Da una vuelta y espera. | =p Diste una vuelta a la cuadra. El chico seguía ahí, como si te estuviera esperando.
> Irte -> LF01 | +0.25 | Vete. | =g Te fuiste. Nadie salió herido por ti hoy, y a Hayley le empezaron a escribir.

## L003B | 11:23 | Auto, frente a las oficinas de Smithereen
Cuando vuelves, el chico sigue ahí. Te mira. Por un segundo tienes la sensación absurda de que te estaba esperando.

Tu teléfono vibra. Ya sabes lo que dice.

> Aceptar el viaje -> L001B | 0 | Acéptalo ya. | =m Aceptaste el viaje después de dos intentos de no hacerlo.
> Irte de verdad -> LF01 | +0.25 | Vete de verdad. | =g Te fuiste de verdad. Nadie salió herido por ti hoy, y a Hayley le empezaron a escribir.

## LF01 | 11:35 | Carretera de vuelta a casa
@fallo L001
@liberacion
@costo Hayley Blackwood. Si Chris no lo hace, alguien tendrá que hacerlo; desde esa mañana, también ella recibe mensajes.
Por primera vez en un mes, el número te dice algo que no esperabas: que te vayas a casa. Le haces caso.

Manejas con las dos manos en el volante. En un semáforo abres la guantera, sacas la caja de pastelería y la dejas en un bote de basura, con todo lo que tiene dentro.

Llegas a casa. Te sientas en la cama. A las 12:10 te llega un mensaje, pero no es del número. Es de Hayley:

«Chris, me está escribiendo alguien que dice que te conoce».

> Reintentar -> L001 | 0 | — | =g Reintentaste. Hayley sigue recibiendo mensajes de alguien que dice que te conoce. | reintento
> Dejarlo así -> LX01 | 0 | — | =g Lo dejaste así. Nadie salió herido por ti hoy, y a Hayley le empezaron a escribir a las 12:10. | +no_reintento +lib_casa +sin_rehen

## LF05 | 11:40 | Estación de Paddington
@fallo L004
@liberacion
@costo Hayley Blackwood. Si Chris no lo hace, alguien tendrá que hacerlo; desde esa tarde, también ella recibe mensajes.
El número te dice que lo lleves a Paddington y te olvides de todo. Le haces caso.

Dejas a Jaden en la puerta de la estación. Te da las gracias y cinco estrellas en la aplicación. No sabe que en la guantera había una pistola para él.

A las 12:10 te escribe Hayley: «Chris, me está escribiendo alguien que dice que te conoce».

> Reintentar -> L004 | 0 | — | =g Reintentaste. Jaden volvió a tu asiento de atrás y Hayley ya estaba recibiendo mensajes. | reintento
> Dejarlo así -> LX01 | 0 | — | =g Lo dejaste así. Jaden te dio cinco estrellas y a Hayley le empezaron a escribir. | +no_reintento +lib_paddington +sin_rehen

## L002 | 11:26 | Auto, rumbo a Paddington
El chico se sube detrás. Se llama Jaden, según la aplicación. Habla rápido, como la gente que todavía no se ha acostumbrado a un trabajo.

—Uf, perdón. Llevo desde las siete. Primer mes.

> Preguntarle en qué trabaja -> L004 | 0 | Pregúntale en qué trabaja. | =p Le preguntaste en qué trabajaba. Te contestó sin saber quién eras.
> Poner la radio -> L005 | 0 | Pon la radio. | =p Pusiste la radio: la princesa, el primer ministro, el cerdo, las cuatro de la tarde.
> No decir nada -> L006 | 0 | No digas nada. | =p No dijiste nada y seguiste manejando. | canon silencio

## L004 | 11:30 | Auto, rumbo a Paddington
—¿Yo? Soy becario —se ríe—. Ni siquiera tengo mesa. Me siento donde hay lugar.

Becario. Un mes planeándolo, y el número te ha mandado a un becario.

> Seguir con el plan de todos modos -> L006 | -0.5 | Sigue con el plan. | =m Supiste que era un becario y seguiste. Ya no podías decir que no lo sabías. | +sabe_becario
> Pedirle ayuda: «¿Podrías conseguirme el teléfono de Billy Bauer?» -> L009 | +0.25 | Pídele ayuda. Sin pistola. | =m Le pediste ayuda al becario en lugar de sacar nada. Algo le vibró en el teléfono. | +sabe_becario
> Llevarlo a Paddington y olvidarlo todo -> LF05 | +0.25 | Llévalo a su destino. Olvídalo todo. | =g Lo llevaste a Paddington. Él nunca supo de la pistola, y a Hayley le empezaron a escribir.

## L005 | 11:30 | Auto, rumbo a Paddington
La radio habla de lo de siempre hoy: la princesa, el primer ministro, el cerdo, las cuatro de la tarde.

—Qué locura —dice Jaden—. A las cuatro todo el país va a estar mirando lo mismo.

Todo el país mirando lo mismo. Nadie mirando otra cosa.

> Preguntarle qué haría él en el lugar del primer ministro -> L006 | 0 | Pregúntale qué haría él. | =p Le preguntaste qué haría él. «Lo que me dijeran», contestó. | +jaden_vinculo
> Apagar la radio -> L006 | 0 | Apaga la radio. | =p Apagaste la radio. Lo de las cuatro siguió ahí.

## L006 | 11:40 | Carretera secundaria
[si:jaden_vinculo] —¿Yo? —dijo Jaden hace un momento—. Lo que me dijeran que hiciera, supongo.

Te sales de la ruta. Jaden levanta la vista del teléfono.

—Eh… ¿no era por la A40?

> Sacar la pistola de la guantera -> L007 | 0 | Saca la pistola. | =g Sacaste la pistola. Desde ese momento fuiste un secuestrador. | canon
> Decirle la verdad sin sacarla -> L009 | +0.25 | Dile la verdad. Sin pistola. | =g Le dijiste la verdad sin sacar la pistola. Por eso pudo ofrecerte ayuda.
> Seguir manejando sin contestar -> L008 | 0 | … | =m Seguiste manejando sin contestarle. Jaden descubrió el seguro infantil. | silencio

## L007 | 11:44 | Acotamiento de una carretera secundaria
La pistola pesa más de lo que recordabas. Jaden levanta las manos. Le atas las muñecas con cinta gris y le pones una bolsa de tela en la cabeza, como habías ensayado con un cojín.

—¿Cuál es tu cargo en Smithereen? —le preguntas.

—Soy… soy becario.

[si:sabe_becario] Ya lo sabías. Lo hiciste igual.

> Gritarle -> L007B | -0.25 | Grítale. | =p Le gritaste con la pistola en la mano. Seguía siendo un becario. | canon
> Reírte de ti mismo -> L007B | 0 | Ríete. | =p Te reíste de ti mismo. A él no le hizo gracia.
> Quitarle la bolsa: «No eres tú. Lo siento.» -> L007B | +0.25 | Quítale la bolsa. Pídele perdón. | =m Le quitaste la bolsa y le pediste perdón. Seguía atado. | +jaden_vinculo

## L008 | 11:41 | Semáforo en rojo, Hillingdon
Jaden jala la manija. El seguro infantil está puesto. Golpea la ventanilla.

—¡¿Qué haces?! ¡Déjame salir!

Un hombre en la parada del autobús voltea a ver.

> Sacar la pistola ahora -> L007 | 0 | Saca la pistola. | =m Sacaste la pistola con un hombre mirándote desde la parada.
> Quitar el seguro y dejarlo ir -> LF04 | +0.25 | Déjalo salir. | =g Quitaste el seguro y lo dejaste ir. Jaden corrió sin voltear y esa misma tarde le empezaron a escribir.
> Hablarle: «No te voy a hacer daño. Necesito ayuda.» -> L009 | 0 | Háblale. | =m Le dijiste que no le harías daño. Se lo dijiste con el seguro puesto.

## LF04 | 11:42 | Semáforo en rojo, Hillingdon
@fallo L006
@liberacion
@costo Jaden Tommins. Se fue corriendo con la cara de Chris grabada en la cabeza; desde esa tarde, el número le pide a él lo que ya no puede pedirle a Chris.
Quitas el seguro. Jaden sale corriendo entre los autos sin mirar atrás.

El semáforo se pone en verde. Detrás de ti, alguien toca el claxon.

El número te ha dicho que lo dejes ir. Es la primera orden del mes que te quita un peso de encima. Te quedas ahí, en verde, hasta que dejan de tocar el claxon.

> Reintentar -> L006 | 0 | — | =g Reintentaste. Jaden volvió al asiento de atrás, y el número le sigue pidiendo a él lo que ya no puede pedirte a ti. | reintento
> Dejarlo así -> LX01 | 0 | — | =g Lo dejaste así. Jaden corrió veinte calles y esa misma tarde le empezaron a escribir. | +no_reintento +lib_semaforo +sin_rehen

## L009 | 11:43 | Acotamiento de una carretera secundaria
Paras. No sacas nada de la guantera.

—Necesito hablar con Billy Bauer. Cinco minutos. No te voy a hacer daño.

Jaden te mira como se mira a un loco. Le vibra el teléfono. Lo lee. Algo en su cara cambia.

—Está bien —dice—. Te ayudo.

> Preguntarle qué le acaban de escribir -> L040 | 0 | Pregúntale qué le han escrito. | =m Le preguntaste qué le acababan de escribir. «Mi madre», te dijo.
> Darle las gracias y arrancar -> L041 | 0 | Dale las gracias. Arranca. | =m Le diste las gracias y arrancaste. No preguntaste por qué aceptó tan rápido.
> No confiar en él y sacar la pistola de todos modos -> L007 | -0.5 | No confíes. Saca la pistola. | =m No le creíste y sacaste la pistola de todos modos. Ya te había dicho que sí.

## L010 | 12:05 | A40, dirección oeste
@tiempo 8
Una patrulla se pone a tu altura en un semáforo. La agente del copiloto ve a Jaden en el asiento de atrás. Ve la cinta en sus muñecas. Te mira a los ojos.

Las luces se encienden.

> Acelerar -> L011 | 0 | Acelera. | =g Aceleraste. Todo lo que pasó después pasó a ciento diez. | canon silencio
> Parar y entregarte -> LE02 | +0.25 | Para. Entrégate. | =g Paraste y te entregaste. Nadie preguntó por qué.
> Bajar con Jaden enfrente, como escudo -> L013 | -1 | Usa a Jaden de escudo. | =g Bajaste con Jaden enfrente, como escudo. La agente vio lo que estabas haciendo, y tú también.

## L011 | 12:09 | Camino rural, Hertfordshire
@tiempo 8
Vas a ciento diez por un camino de un solo carril. Al salir de una curva, dos adolescentes en bicicleta ocupan el carril.

> Volantazo hacia el campo -> L014 | 0 | Esquívalos. | =m Esquivaste a las dos adolescentes. Por eso quedaste varado en el trigo. | canon
> No frenar -> L012 | -1 | No frenes. | =g No frenaste. Una de las dos se quedó en el suelo con la pierna rota.
> Soltar el volante -> L012 | -0.5 | … | =g Soltaste el volante. Diste el volantazo tarde y una chica se quedó en el suelo. | silencio

## L012 | 12:09 | Camino rural, Hertfordshire
@tiempo 10
Por primera vez en un mes, no haces lo que dice el teléfono. Das el volantazo tarde, demasiado tarde.

El retrovisor te enseña una bicicleta en la cuneta y una chica en el suelo que no se levanta.

> Parar a ayudarla -> L012B | +0.5 | Para. Ayúdala. | =g Te bajaste a ayudarla. Su amiga te grabó de rodillas.
> Seguir hacia el campo -> L014 | -0.5 | Sigue. | =g Seguiste hacia el campo y la dejaste en la cuneta. | silencio
> Llamar a una ambulancia sin parar -> L014 | 0 | Llama a una ambulancia. No pares. | =m Llamaste a una ambulancia sin detenerte. Te pareció suficiente.

## L012B | 12:11 | Cuneta del camino rural
Te arrodillas junto a la chica. Respira. Tiene la pierna rota y te mira con más miedo que dolor. Su amiga te graba con el teléfono.

Detrás de ti, el auto con la puerta abierta. Dentro, Jaden con una bolsa en la cabeza. A lo lejos, las sirenas.

> Quedarte con ella hasta que llegue la ambulancia -> LE15 | +0.25 | Quédate con ella. | =g Te quedaste hasta que llegó la ambulancia. Ahí se acabó tu plan.
> Volver al auto -> L014 | 0 | Vuelve al auto. | =m Volviste al auto y la dejaste con su amiga. Las sirenas ya venían.

## L013 | 12:07 | Acotamiento de la A40
Abres la puerta de atrás y sacas a Jaden con la bolsa todavía en la cabeza. Lo pones enfrente de ti. La pistola, contra su espalda.

La agente joven no dispara. Te grita algo. Tú te das cuenta, de golpe, de lo que estás haciendo.

> Volver al auto y huir -> L011 | 0 | Vuelve al auto. Huye. | =m Volviste al auto y huiste. Ya sabías de lo que eras capaz con él.
> Soltarlo y entregarte -> LE02 | +0.25 | Suéltalo. Entrégate. | =g Soltaste a Jaden y te entregaste. Nadie te preguntó por qué.

## L014 | 12:12 | Auto, en mitad de un campo de trigo
@tiempo 15
El auto se ha quedado clavado en mitad de un campo de trigo. El motor no arranca. Por el retrovisor ves llegar una patrulla, luego otra, luego cuatro.

Jaden respira dentro de la bolsa como un animal.

Ahora o nunca.

> Mandar a su jefe una foto de Jaden con la pistola en la cabeza -> L015 | 0 | Manda la foto a su jefe. | =m Le mandaste a su jefe una foto con la pistola en la cabeza de Jaden. De Londres pasó a California. | canon silencio +foto_enviada
> Abrir un directo con el teléfono de Jaden -> L060 | 0 | Abre un directo. | =g Abriste un directo. Le diste a todo el mundo un asiento en tu auto.
> Quitarle la bolsa y hablar con él primero -> L050 | +0.25 | Quítale la bolsa. Habla con él. | =g Le quitaste la bolsa a Jaden. Viste por fin a quién tenías.

<!-- ============================ RUTA E · EMPRESA ============================ -->

## L015 | 12:20 | Auto, en mitad del campo
[si:foto_enviada] La foto llega a Londres. De Londres pasa a California, donde son las cuatro de la madrugada.
[si:!foto_enviada] Llamas al conmutador de Smithereen con el teléfono de Jaden y dices quién eres y a quién llevas en el asiento de atrás. De Londres pasa a California, donde son las cuatro de la madrugada.

A las 12:20 suena el teléfono de Jaden.

—Me llamo Penelope Wu. Soy la directora de operaciones de Smithereen. Billy está en un retiro de silencio de diez días, en Utah. No tiene teléfono. Nadie puede llamarlo.

> «Despiértenlo.» -> L016 | 0 | Que lo despierten. | =p «Despiértenlo», dijiste. Billy estaba en Utah, sin teléfono. | canon
> Contarle por qué necesitas hablar con él -> L017 | 0 | Cuéntale por qué. | =m Le contaste a Penelope por qué. Ella ya tenía once años de tu vida en sus datos.
> «Tiene una hora o lo mato.» -> L016 | -0.5 | Dale una hora. Amenaza. | =m «Tiene una hora o lo mato.» Jaden te oyó decirlo.

## L016 | 12:40 | Auto, en mitad del campo
Una mujer con chaleco antibalas y megáfono se presenta: superintendente Linda Grace. Tiene la voz de alguien que no ha levantado la voz nunca.

—Christopher. Nadie tiene que salir herido hoy.

Jaden lleva veinte minutos sin decir nada.

> Hablar con ella por la ventanilla -> L016B | 0 | Habla con ella. | =p Hablaste con Grace por la ventanilla. Te llamó Christopher.
> Ignorarla -> L016B | 0 | Ignórala. | =p Ignoraste a Grace. Siguió hablándote por el megáfono. | canon silencio
> Pedirle una botella de agua para Jaden -> L016B | 0 | Pide agua para Jaden. | =m Pediste agua para Jaden. Grace la dejó a veinte metros del auto. | +agua

## L016B | 12:50 | Auto, en mitad del campo
—Christopher —dice Grace—, necesito ver que el chico está bien. Acércalo a la ventanilla. Diez segundos.

Al otro lado del trigo, entre las patrullas, hay hombres pecho a tierra con algo largo apoyado en el suelo.

> Acercar a Jaden a la ventanilla -> L018 | +0.25 | Enséñales a Jaden. | =m Acercaste a Jaden a la ventanilla. Por diez segundos, Grace supo que seguía vivo.
> «No. Confíe en mí.» -> L018 | 0 | Niégate. | =p «No. Confíe en mí.» Nadie en el cordón tenía por qué hacerlo. | canon
> Dejar que Jaden vaya solo por la botella de agua -> L018 | +0.25 | Deja que vaya por el agua. | =g Dejaste que Jaden fuera solo por el agua. Grace le gritó que corriera. Volvió. | si:k>=3.5 +jaden_volvio
> Dejar que Jaden hable con ella por teléfono -> L018 | 0 | Que hable Jaden con ella. | =p Dejaste que Jaden hablara con Grace por teléfono. Oíste todo lo que le dijo.

## L017 | 12:24 | Auto, en mitad del campo
Penelope escucha. Luego te lee tu propia vida.

—Christopher Gillhaney. Cuarenta y un años. Profesor de lengua hasta hace tres. Su prometida, Tamsin, murió en un accidente de tránsito. Usted manejaba.

Hace dos minutos no sabía tu nombre. Ahora sabe más que la policía.

—¿Cómo…?

—Usted lleva once años usando nuestra aplicación, Christopher.

> «Entonces ya sabe por qué.» -> L019X | 0 | Dile que ya sabe por qué. | =p «Entonces ya sabe por qué.» Penelope lo sabía.
> Colgarle -> L016 | 0 | Cuélgale. | =p Le colgaste a Penelope. Se quedó con toda tu vida en la pantalla.

## L019X | 12:30 | Auto, en mitad del campo
—Lo sé —dice Penelope—. Y le propongo algo. Deje ir al chico y le damos lo que quiera. Un abogado. Dinero. La contraseña de una cuenta de Persona, si es eso. Todo, excepto a Billy.

Tu teléfono vibra.

> Aceptar: Jaden a cambio de la contraseña de Hayley -> LE16 | 0 | Acepta el trato. | =g Cambiaste a Jaden por la contraseña. Lo soltaste y nunca hablaste con Billy.
> «Solo Billy.» -> L016 | 0 | Solo Billy. | =m «Solo Billy.» Rechazaste todo lo demás que te ofrecían. | canon
> Preguntarle cómo sabe lo de la contraseña -> L019Y | 0 | Pregúntale cómo lo sabe. | =m Preguntaste cómo sabía lo de la contraseña. Te contestó que lo veían todo.

## L019Y | 12:32 | Auto, en mitad del campo
—Hayley Blackwood le ha escrito diecisiete veces en la última hora —dice Penelope—. Lo vemos todo, Christopher. También vemos que lleva un mes hablando con un número que no está en nuestros registros. Alguien le está diciendo qué hacer.

[si:borro_chat] —Borró el chat a las 11:16 —añade—. Nosotros no borramos nada.

Te quedas helado. Es la primera persona en todo el día que dice eso en voz alta.

> «Ese número es el único que me ha escuchado.» -> L016 | 0 | Defiende al número. | =m Defendiste al número frente a Penelope: el único que te había escuchado.
> «No sé de qué me habla.» -> L016 | 0 | Niégalo. | =p «No sé de qué me habla.» Penelope tenía el chat entero. | silencio
> «¿Quién es?» -> L019Z | 0 | Pregúntale quién es. | =m Preguntaste quién era. Penelope tampoco lo sabía.

## L019Z | 12:34 | Auto, en mitad del campo
—No lo sabemos —dice Penelope—. No aparece en ninguna red. Reenvíenos el chat completo y nuestros ingenieros lo rastrearán en una hora. Billy confía en ellos más que en la policía.

> Reenviarle el chat -> L016 | +0.25 | Reenvíale el chat. | =g Le reenviaste el chat a Penelope. Un mes de órdenes quedó en manos de Smithereen. | +chat_smithereen
> «No.» -> L016 | 0 | Niégate. | =p Dijiste que no. El chat siguió siendo solo tuyo. | silencio
> «Primero que llame Billy.» -> L016 | 0 | Que primero llame Billy. | =p «Primero que llame Billy.» Todo lo condicionaste a una llamada.

## L018 | 13:10 | Auto, en mitad del campo
[si:agua] Grace deja una botella de agua a veinte metros del auto. No vas a buscarla. Jaden la mira como si fuera el mar.

[si:jaden_volvio] Jaden fue por el agua con las manos atadas. Grace le gritó que corriera hacia ellos. Volvió al auto. No sabes por qué. Él tampoco.

—Tengo que mear —dice Jaden—. Perdón. Llevo tres horas.

> Dejarlo salir del auto, a punta de pistola -> L019 | 0 | Déjalo salir. Vigílalo. | =p Dejaste que Jaden orinara a punta de pistola. Grace lo vio todo. | canon
> Que se aguante -> L019 | -0.5 | Que se aguante. | =m «Que se aguante», dijiste. Jaden se quedó sentado con eso.
> Preguntarle por su vida para que piense en otra cosa -> L018B | +0.25 | Pregúntale por su vida. | =m Le preguntaste por su vida. Supiste de la impresora y de su mamá en Croydon.

## L018B | 13:15 | Auto, en mitad del campo
—Mi madre vive en Croydon —dice Jaden—. Cree que trabajo en algo importante. Le he dicho que me sentaban cerca de los jefes. —Se ríe sin ganas—. Me siento junto a la impresora.

Te recuerda a alguien. A un alumno de hace años que se quedaba al final de la clase para preguntar cosas que no venían en el examen.

> Contarle que eras profesor -> L018C | +0.25 | Cuéntale que eras profesor. | =m Le contaste que eras maestro. Te preguntó lo que nadie te había preguntado en tres años. | +jaden_vinculo
> No contarle nada de ti -> L019 | 0 | No le cuentes nada. | =p No le contaste nada de ti. Seguiste siendo una pistola con voz. | silencio

## L018C | 13:18 | Auto, en mitad del campo
—¿Qué enseñabas?

—Lengua.

—¿Y por qué lo dejaste?

Nadie te lo había preguntado en tres años. Ni siquiera en el grupo.

> Contarle lo de Tamsin, toda la verdad -> L019 | +0.25 | Cuéntale lo de Tamsin. | =g Le contaste a Jaden lo de Tamsin, toda la verdad. Te oyó con las manos atadas. | +jaden_sabe_tamsin
> «Me cansé.» -> L019 | 0 | Dile que te cansaste. | =p «Me cansé.» Ya casi lo decías como si fuera cierto.
> No contestar -> L019 | 0 | No contestes. | =p No contestaste. Jaden dejó de preguntar. | silencio

## L019 | 13:30 | Auto, en mitad del campo
Suena otra vez el teléfono de Jaden. Una voz de hombre, amable, sin prisa.

—Chris, me llamo David. ¿Te importa si te llamo Chris? Solo quiero entender qué necesitas.

Reconoces la técnica. Leíste el mismo manual de negociación que él, durante tres semanas, en la biblioteca.

> Seguirle el juego -> L020 | 0 | Síguele el juego. | =p Le seguiste el juego al negociador. Habían leído el mismo manual.
> Desmontarle las técnicas una por una -> L020 | 0 | Desmonta sus técnicas. | =m Le desmontaste las técnicas una por una. Se rindió a los diez minutos. | canon +gilkes_fuera
> Colgarle -> L020 | 0 | Cuélgale. | =p Le colgaste al negociador. Te quedaste sin nadie que fingiera entenderte. | silencio

## L020 | 13:50 | Auto, en mitad del campo
[si:gilkes_fuera] El negociador se rinde a los diez minutos. Te deja hablando solo.

Tu propio teléfono suena. Es Hayley.

> Contestar -> L021 | 0 | Contesta a Hayley. | =p Le contestaste a Hayley. Te dijo que estabas en la tele.
> No contestar -> L022 | 0 | No contestes. | =p No le contestaste a Hayley. Su nombre se quedó brillando en la pantalla. | canon silencio

## L021 | 13:52 | Auto, en mitad del campo
—Chris. Estás en la tele. —Hayley respira rápido, como si hubiera corrido—. Lo que sea que quieras conseguir no vale la vida de ese chico.

[si:confeso_grupo] —Esta mañana dijiste la verdad delante de todos —añade—. Ya lo hiciste una vez. No necesitas una pistola para hacerlo otra.

> Prometerle que conseguirás la contraseña de su hija -> L021G | 0 | Prométele la contraseña. | =m Le prometiste a Hayley la contraseña de su hija. «Nunca te pedí eso», dijo. | +promesa_hayley +promesa_hayley_llamada
> Decirle que venga -> L021G | 0 | Pídele que venga. | =m Le dijiste a Hayley que viniera. La metiste en el trigo contigo. | +hayley_viene
> Colgar -> L022 | -0.5 | Cuélgale. | =m Le colgaste a Hayley mientras te pedía por la vida del chico.

## L021G | 13:55 | Auto, en mitad del campo
—Chris, otra cosa. —Hayley baja la voz—. ¿Alguien te está diciendo lo que tienes que hacer? Mi hija… la última semana me dijo que alguien le escribía. Pensé que era una chica de la escuela.

> Contarle lo del número desconocido -> L021B | +0.25 | Cuéntale lo del número. | =g Le contaste a Hayley lo del número desconocido. Su hija le había dicho lo mismo. | +hayley_sabe_numero
> «Nadie me dice nada.» -> L021B | 0 | Niégalo. | =m «Nadie me dice nada», le dijiste a Hayley. Ella acababa de hablarte de su hija.
> Quedarte callado -> L021B | 0 | … | =p Te quedaste callado. Hayley entendió lo que quiso. | silencio

## L021B | 13:56 | Auto, en mitad del campo
@ir L021C si:hayley_viene
@ir L022
[si:promesa_hayley_llamada] Hayley se queda callada un momento. —No te pedí eso —dice—. Nunca te pedí eso. —Y cuelga.

## L021C | 14:30 | Cordón policial, borde del campo
Media hora después, Hayley está en el cordón policial con el abrigo mal abrochado. Grace la deja usar el megáfono.

—Chris. Soy yo.

Jaden levanta la cabeza.

> Pedirle que se acerque al auto -> L021D | 0 | Pídele que se acerque. | =m Le pediste a Hayley que se acercara. Caminó por el trigo con las manos a la vista.
> Pedirle a Grace que se la lleve de ahí -> L022 | 0 | Que se la lleven. | =m Pediste que se llevaran a Hayley. Fue la última que vino a hablarte sin un arma.
> Escucharla sin hacer nada -> L022 | 0 | Escúchala. | =p La escuchaste sin hacer nada. Tu silencio también se oyó por el megáfono. | silencio

## L021D | 14:38 | Auto, en mitad del campo
@tiempo 15
Grace tarda ocho minutos en permitirlo. Hayley camina por el trigo despacio, con las manos a la vista, y se agacha junto a tu ventanilla.

—Dame la pistola, Chris —dice—. Yo se la llevo. Nadie tiene que disparar a nadie.

> Darle la pistola -> LE17 | +0.5 | Dale la pistola. | =g Le diste la pistola a Hayley. Cien metros de trigo y nadie disparó.
> «Todavía no. Billy no ha llamado.» -> L022 | 0 | Todavía no. | =m «Todavía no», le dijiste a Hayley. Tenías la salida junto a tu ventanilla. | silencio
> Pedirle que se suba al auto -> L021E | -1 | Que se suba al auto. | =g Le pediste a Hayley que se subiera al auto. «No me vas a usar a mí también», dijo.

## L021E | 14:40 | Auto, en mitad del campo
@ir L022
Hayley te mira con una pena que no te esperabas. No se sube.

—No me vas a usar a mí también —dice. Se levanta y vuelve al cordón con las manos en alto.

Por los altavoces de la policía oyes a Grace ordenar que nadie dispare.

## L022 | 14:45 | Auto, en mitad del campo
Jaden mira la pistola. Tiene los labios agrietados.

—¿Es de verdad?

> «No. Es falsa.» -> L023 | 0 | Dile que es falsa. | =g Le dijiste a Jaden que la pistola era falsa. Por eso llegaron los francotiradores. | canon +mentira_falsa
> «Sí. Está cargada.» -> L023 | 0 | Dile que está cargada. | =m Le dijiste a Jaden que estaba cargada. Estuviera como estuviera, ya no dudó.
> No contestar -> L023 | 0 | No contestes. | =p No le contestaste a Jaden. Se quedó mirando la pistola. | silencio
> Disparar al suelo para que sepan que va en serio -> L023 | -1 | Dispara al suelo. | =g Disparaste al suelo. Veinte armas cambiaron de lugar en el cordón. | si:k<=1.4&!pistola_vacia +disparo_suelo
> Dispararle a Jaden en la pierna para que te tomen en serio -> L022H | -1 | Dispárale en la pierna. | =g Le disparaste a Jaden en la pierna para que te tomaran en serio. | si:k<=1.4&!pistola_vacia

## L023 | 14:50 | Auto, en mitad del campo
[si:mentira_falsa] Los agentes del cordón cambian de postura. Alguien con un micrófono direccional lo ha oído. Dos curiosos lo han oído también y ya lo han publicado: «es falsa jaja».

[si:disparo_suelo] El disparo levanta tierra junto a la rueda. En el cordón alguien grita «¡disparos!» y veinte armas cambian de lugar.

Penelope vuelve a llamar.

—Billy ha salido del retiro. Está bajando de la montaña. Está decidiendo si te llama. Hay agentes del FBI con él diciéndole que no.

> Esperar -> L030P | 0 | Espera. | =p Esperaste. Antes que Billy, llamó Margaret Pike.
> Dar un ultimátum: cinco minutos -> L025 | 0 | Cinco minutos o disparas. | =g Le diste cinco minutos a Billy. Fue la primera vez que alguien te contestó. | canon
> Dejar que Jaden llame a su madre mientras tanto -> L026 | +0.25 | Deja que Jaden llame a su madre. | =m Dejaste que Jaden llamara a su mamá. Le mintió para que no sufriera.

## L030P | 15:00 | Auto, en mitad del campo
Penelope otra vez.

—Hay alguien que quiere hablar con usted. Ha llamado a la línea de la policía y no cuelga. Dice que se llama Margaret Pike.

La madre de Daniel Pike. El hombre que lleva tres años en la cárcel por la muerte de Tamsin.

> Hablar con ella -> L030Q | 0 | Habla con ella. | =g Aceptaste hablar con Margaret Pike. Por fin alguien te preguntó por Daniel.
> «No.» -> L024 | 0 | Niégate. | =m No quisiste hablar con Margaret Pike. Su hijo siguió en la cárcel por lo tuyo. | silencio

## L030Q | 15:03 | Auto, en mitad del campo
@tiempo 15
—Señor Gillhaney —dice una voz de mujer mayor, muy educada—. Mi hijo iba bebido, lo sé. Nunca lo he negado. Pero él jura que fue usted quien cruzó la línea primero. Lleva tres años jurándolo. ¿Usted sabe algo?

> «Su hijo dice la verdad.» -> L024 | +0.5 | Dile que su hijo dice la verdad. | =g «Su hijo dice la verdad.» Margaret Pike grabó la llamada. | +confeso_pike_madre
> «Lo siento. No sé nada.» -> L024 | -0.5 | Miéntele. | =g «No sé nada», le dijiste a la madre de Daniel Pike. Él se quedó en la cárcel.
> Colgar -> L024 | 0 | … | =m Le colgaste a Margaret Pike sin contestarle. | silencio

## L024 | 15:30 | Auto, en mitad del campo
Pasa una hora. El trigo se mueve. Un helicóptero de una cadena de televisión da vueltas encima de ustedes.

—¿Me vas a matar? —pregunta Jaden.

[si:k>=3.5] Lo pregunta como quien ya sabe la respuesta y solo quiere oírla.
[si:k<=1.4] Lo pregunta sin mirarte.

> «No.» -> L025B | +0.25 | Dile que no. | =m «No», le dijiste a Jaden. Fue lo primero que le prometiste. | +jaden_vinculo
> «Depende de él.» -> L025B | -0.5 | Dile que depende de Billy. | =m «Depende de él», le dijiste a Jaden. Billy no estaba en el auto; Jaden, sí.
> No contestar -> L025B | 0 | No contestes. | =p No le contestaste a Jaden. Le dejaste imaginar la respuesta. | silencio

## L025B | 15:40 | Auto, en mitad del campo
Grace, por el megáfono, ya no suena tranquila.

—Christopher. Tengo francotiradores. No quiero usarlos. Ayúdame a no usarlos.

> «Que se vayan.» -> L025 | 0 | Que se vayan los francotiradores. | =p «Que se vayan», le dijiste a Grace. No se fueron.
> «Que miren bien antes de disparar.» -> L025 | 0 | Que miren bien. | =p «Que miren bien antes de disparar.» Miraron.
> Sacar la mano abierta por la ventanilla -> L025 | +0.25 | Saca la mano abierta. | =m Sacaste la mano abierta por la ventanilla. Grace la vio. | +mano_fuera

## L025 | 15:50 | Auto, en mitad del campo
@tiempo 15
Le dices a Penelope que Billy tiene cinco minutos. Si no llama, disparas.

En la camioneta de la policía, una pantalla pequeña muestra una cuenta regresiva que no tiene nada que ver contigo: diez minutos para las cuatro, para el primer ministro.

> Contar los minutos en voz alta -> L027 | 0 | Cuenta los minutos en voz alta. | =p Contaste los minutos en voz alta. Jaden los oyó todos. | canon silencio
> Apuntar a Jaden -> L027 | -0.5 | Apunta a Jaden. | =m Apuntaste a Jaden mientras corrían los minutos. Seguía siendo solo un becario.
> Apuntarte a ti mismo -> L027 | 0 | Apúntate a ti mismo. | =m Te apuntaste a ti mismo. Por un rato, la amenaza dejó de ser él. | +apunto_cabeza

## L026 | 15:05 | Auto, en mitad del campo
Le das a Jaden su teléfono. Marca con los dedos torpes.

—Mamá. Mamá, estoy bien. No, no mires la tele. Mamá…

Lo oyes mentirle a su madre para que no sufra. Lo hace mejor que tú.

> Dejarlo terminar -> L026B | +0.25 | Déjalo terminar. | =m Dejaste que terminara de hablar con su mamá. Ella quiso hablar contigo. | +jaden_vinculo
> Quitarle el teléfono -> L024 | -0.5 | Quítale el teléfono. | =m Le quitaste el teléfono mientras hablaba con su mamá.

## L026B | 15:08 | Auto, en mitad del campo
—Mi madre quiere hablar contigo —dice Jaden, y te tiende el teléfono con las muñecas atadas.

> Agarrar el teléfono -> L026C | 0 | Agarra el teléfono. | =m Agarraste el teléfono y hablaste con la madre de Jaden.
> «No.» -> L024 | 0 | Niégate. | =p No quisiste hablar con la madre de Jaden. Ella oyó cómo te negabas. | silencio

## L026C | 15:09 | Auto, en mitad del campo
—¿Es usted? —dice una mujer—. Me llamo Grace, como la policía. Mi hijo es lo único que tengo. Lo que sea que le hayan hecho a usted, él no lo hizo.

> «Lo sé. Se lo voy a devolver.» -> L024 | +0.25 | Prométele que se lo devolverás. | =g Le prometiste a la madre de Jaden que se lo devolverías. | +promesa_madre_jaden
> Colgar -> L024 | 0 | Cuelga. | =m Le colgaste a la madre de Jaden. | silencio

## L027 | 15:56 | Auto, en mitad del campo
El teléfono de Jaden suena. Un número de Estados Unidos.

—Soy Billy.

Tiene la voz de alguien que lleva una semana sin hablar. Detrás de él, viento.

[si:chat_smithereen] —Leí tu chat con ese número en el auto —dice—. Te llevan un mes preparando para esto, Chris. ¿Lo sabías?

> Contarle la verdad del accidente -> L028 | 0 | Cuéntale la verdad del accidente. | =g Le contaste a Billy la verdad del accidente. Era lo que llevabas tres años sin decir. | canon
> Acusarlo sin contar lo tuyo -> L029 | 0 | Acúsalo. No cuentes lo tuyo. | =m Lo acusaste sin contar lo tuyo. Billy te preguntó: ¿por qué yo?
> Exigirle que diga en público que su aplicación mata -> L029B | 0 | Exígele que lo diga en público. | =m Le exigiste que lo dijera en público. Te contestó que la aplicación seguiría igual sin él.

## L028 | 16:00 | Auto, en mitad del campo
—Estaba mirando tu aplicación —dices—. Una notificación. Un like. Era un perro. Por mirar un perro, me salté la línea. El otro iba borracho, sí. Pero el que iba mirando el teléfono era yo.

[si:confeso_grupo] Lo dijiste una vez esta mañana, en una sala con sillas de plástico. Esta vez te tiembla menos la voz.

Silencio al otro lado. Luego:

—Lo siento —dice Billy—. Hace tiempo que quiero dejarlo. Esto ya no es lo que…

En la camioneta de la policía, la cuenta regresiva llega a cero. Durante un segundo, todos los agentes del cordón miran hacia la pantalla.

> Pedirle la contraseña de la hija de Hayley -> L031 | 0 | Pídele la contraseña para Hayley. | =m Le pediste a Billy la contraseña para Hayley. Encontró cientos de mensajes. | canon +password_hayley
> Pedirle que saque de la cárcel a Daniel Pike, el otro conductor -> L032 | +0.5 | Pídele que saque a Pike de la cárcel. | =g Pediste que sacaran a Daniel Pike de la cárcel. Por fin dijiste quién debía estar ahí.
> Despedirte -> L033 | 0 | Despídete. | =m Te despediste sin pedirle nada a Billy. Tuviste al dueño de la red en la línea y no pediste nada.

## L029 | 15:58 | Auto, en mitad del campo
Billy escucha todo lo que tienes que decir de su aplicación. No te interrumpe ni una vez.

—¿Pero por qué yo, Chris? —pregunta al final—. ¿Qué te hizo a ti?

No puedes contestar sin contarlo.

> Contarlo -> L028 | +0.25 | Cuéntalo. | =g Se lo contaste a Billy. Lo de Tamsin dejó de ser solo tuyo.
> Colgar -> L033 | 0 | Cuelga. | =m Le colgaste sin contestar. Seguiste sin contarlo. | silencio

## L029B | 15:58 | Auto, en mitad del campo
—Si lo digo en público, mañana no seré director —dice Billy—. Y la aplicación seguirá exactamente igual sin mí. Lo sabes, ¿verdad?

> Insistir -> L033 | 0 | Insiste. | =p Insististe en que lo dijera en público. Billy colgó sin prometerte nada. | +billy_publico
> Dejarlo y contarle lo tuyo -> L028 | +0.25 | Déjalo. Cuéntale lo tuyo. | =g Dejaste lo público y le contaste lo tuyo.

## L031 | 16:08 | Auto, en mitad del campo
Billy te lo promete. Le crees, y no sabes por qué.

Le dices a Jaden que puede irse. Le cortas la cinta de las muñecas.

> Abrirle la puerta -> L035 | +0.5 | Ábrele la puerta. | =g Le abriste la puerta a Jaden. No quiso salir. | canon
> Pedirle que se quede un minuto más -> L036 | 0 | Pídele que se quede un minuto. | =m Le pediste a Jaden que se quedara un minuto más. En ese minuto le vibró el teléfono.

## L032 | 16:05 | Auto, en mitad del campo
—Tienen los datos —dices—. Saben a qué hora exacta toqué la pantalla. Un segundo antes del choque. Eso saca a Pike de la cárcel.

Billy tarda en contestar.

—Puedo publicarlos. Pero te hundo a ti.

> «Publícalos.» -> L032B | +0.25 | Que los publique. | =g «Publícalos.» Te hundiste con tal de sacar a Daniel Pike. | +pike
> «Déjalo así.» -> L031 | 0 | Déjalo. | =g «Déjalo así.» Pike se quedó en la cárcel porque tú lo pediste.

## L032B | 16:07 | Auto, en mitad del campo
—Lo haré —dice Billy—. Pero necesito que lo digas tú también, con tu nombre, para que nadie diga que lo inventamos.

> Decirlo al megáfono de la policía -> L031 | +0.25 | Dilo al megáfono. | =g Lo dijiste por el megáfono de la policía, con tu nombre.
> «Con los datos basta.» -> L031 | 0 | Que basten los datos. | =m «Con los datos basta.» Dejaste que una tabla lo dijera por ti.

## L033 | 16:10 | Auto, en mitad del campo
[si:billy_publico] Billy cuelga sin prometerte nada.
[si:!billy_publico] Cuelgas tú.

Te quedas mirando la pistola en tu regazo. Jaden la está mirando también.

> Soltar a Jaden -> L035 | +0.25 | Suéltalo. | =m Soltaste a Jaden. Se quedó con la mano en la manija.
> Darle la pistola a Jaden -> L037 | 0 | Dale la pistola a Jaden. | =g Le diste la pistola a Jaden. Lo que pasó después ya no dependió de ti.
> Apuntarte a ti mismo -> L038 | 0 | Apúntate a ti mismo. | =g Te apuntaste a ti mismo. Jaden leyó algo en su teléfono y se lanzó hacia ti. | +apunto_cabeza
> Pedirle a Jaden que salga primero y grite que no disparen -> LE19 | +0.25 | Que salga Jaden primero. | =g Le pediste a Jaden que saliera primero. Le confiaste tu vida. | si:k>=3.5

## L035 | 16:15 | Auto, en mitad del campo
@tiempo 8
Jaden se queda con la mano en la manija. Le vibra el teléfono. Lo mira. Te mira.

[si:apunto_cabeza] —No te lo hagas —dice.
[si:!apunto_cabeza] —Lo siento —dice.

Y se tira sobre la pistola.

> Soltar la pistola -> LE03 | +0.25 | Suéltala. | =g Soltaste la pistola. Nadie disparó.
> Forcejear -> LE01 | 0 | Forcejea. | =g Forcejeaste con Jaden. Los francotiradores no pudieron distinguirlos. | canon
> No hacer nada -> LE01 | 0 | … | =g No hiciste nada. Los francotiradores no pudieron distinguirlos. | silencio

## L036 | 16:12 | Auto, en mitad del campo
Jaden se queda. Miran el trigo un rato, sin decir nada. El helicóptero se aleja: en algún lugar, algo importa más que ustedes.

A Jaden le vibra el teléfono. Una vez. Otra. Lo pone boca arriba sin querer y lo ves: «ahora. perdón».

El número que se lo manda es el mismo que te ha escrito a ti durante un mes.

> Enseñarle tu chat con el mismo número -> L036B | +0.25 | Enséñale tu chat. | =g Le enseñaste tu chat con el mismo número. Los dos supieron que los habían juntado.
> Decirle que no lo mire -> L035 | 0 | Que no lo mire. | =m Le dijiste que no lo mirara. Lo miró.

## L036B | 16:13 | Auto, en mitad del campo
@tiempo 12
Jaden lee tu chat de arriba abajo, rápido, con el suyo vibrando en la otra mano.

—Es el mismo —dice—. Nos ha juntado a propósito.

«ahora», insiste su teléfono.

> «Ponlo boca abajo.» -> LE10 | +0.25 | Que lo ponga boca abajo. | =g «Ponlo boca abajo», le dijiste a Jaden. Te hizo caso y pusiste el tuyo a su lado. | +jaden_vinculo
> «Haz lo que quieras.» -> L035 | 0 | Que haga lo que quiera. | =m «Haz lo que quieras», le dijiste. Hizo lo que le decía su teléfono.
> No decir nada -> L035 | 0 | … | =m No le dijiste nada. Hizo lo que le decía su teléfono. | silencio

## L037 | 16:12 | Auto, en mitad del campo
@ir LE04 si:jaden_vinculo
@ir LE05B si:pistola_vacia
@ir LE05
Le pones la pistola en las manos. Jaden la sostiene como si quemara.

Le vibra el teléfono. Lo lee. Te mira.

## L038 | 16:12 | Auto, en mitad del campo
@tiempo 8
Te pones el cañón bajo la barbilla. Está frío.

Jaden lee algo en su teléfono y se lanza hacia ti.

> Dejar que te la quite -> LE03 | +0.25 | Deja que te la quite. | =g Dejaste que Jaden te la quitara. Nadie disparó.
> Forcejear -> LE01 | 0 | Forcejea. | =g Forcejeaste con Jaden. Los francotiradores no pudieron distinguirlos.
> No hacer nada -> LE01 | 0 | … | =g No hiciste nada. Los francotiradores no pudieron distinguirlos. | silencio

<!-- ============================ RUTA J · JADEN ============================ -->

## L050 | 12:14 | Auto, en mitad del campo
Le quitas la bolsa. Jaden parpadea contra la luz.

—¿Qué quieres de mí? Soy becario. No conozco a nadie.

En su bolsillo, el teléfono vibra. Para. Vibra otra vez. Y otra.

> Agarrar su teléfono y leerlo -> L051 | -0.5 | Agarra su teléfono. Léelo. | =m Agarraste su teléfono y lo leíste. Supiste que a él también le escribían.
> Preguntarle quién le escribe tanto -> L051B | 0 | Pregúntale quién le escribe. | =p Le preguntaste quién le escribía tanto. «Mi madre», dijo demasiado rápido.
> Ignorarlo y llamar a Smithereen -> L015 | 0 | Ignóralo. Llama a Smithereen. | =m Lo ignoraste y llamaste a Smithereen. El teléfono de Jaden siguió vibrando en su bolsillo.

## L051B | 12:15 | Auto, en mitad del campo
—Mi madre —dice Jaden, demasiado rápido.

El teléfono vibra otra vez.

> Insistir -> L051 | 0 | Insiste. | =m Insististe hasta que supiste que a él también le escribían.
> Creerle -> L015 | 0 | Créele. | =m Le creíste que era su mamá. Seguiste sin saber que era el mismo número. | silencio

## L051 | 12:16 | Auto, en mitad del campo
Número desconocido.

«11:24. sube al auto gris. no preguntes. perdón».
«SI LO HACES ENOJAR, PUBLICAMOS LO TUYO».
«haz lo que él diga. perdón».

Jaden se mira los zapatos.

—Me escriben desde hace un mes. Tienen… fotos mías. No quiero hablar de eso.

Sacas tu propio teléfono. Comparas los números.

Es el mismo.

> Enseñarle tus mensajes -> L052 | +0.25 | Enséñale tus mensajes. | =g Le enseñaste tus mensajes. Por primera vez alguien supo quién te había mandado.
> No decirle nada de ti -> L053 | 0 | No le digas nada de ti. | =m No le dijiste nada de ti. Te quedaste con la única ventaja que tenías.

## L052 | 12:17 | Auto, en mitad del campo
Jaden lee tu chat de arriba abajo. Un mes. La pistola en la caja de pastelería. Su sudadera gris descrita la noche anterior.

—Nos ha juntado a propósito —dice—. ¿Para qué?

Ninguno de los dos lo sabe. Los dos teléfonos vibran a la vez.

> Tirar los dos teléfonos al trigo -> LF02 | +0.5 | Tira los dos teléfonos. | =g Tiraste los dos teléfonos al trigo. Esa noche, a Billy Bauer le vibró uno que no tenía registrado.
> Gritárselo a la policía por la ventanilla -> L054 | 0 | Grítaselo a la policía. | =g Se lo gritaste a la policía. A las 13:10, el número cumplió su amenaza con los dos.
> Seguir con el plan, ahora juntos -> L055 | 0 | Sigan juntos. | =m Siguieron con el plan, ahora juntos. Ya no sabían quién mandaba a quién. | +jaden_vinculo

## L053 | 12:17 | Auto, en mitad del campo
Él no sabe que a ti también te escriben. Tú sabes que a él le han dicho que te obedezca.

Es una ventaja. Es la única que tienes.

> Usarla: «Ya has leído lo que te dicen. Haz lo que yo diga.» -> L055 | -0.5 | Úsalo. Que te obedezca. | =g Usaste las órdenes que le daban para mandarlo tú. Le hiciste lo mismo que te hacían. | +manipulo
> Contarle la verdad -> L052 | +0.25 | Cuéntale la verdad. | =g Le contaste la verdad. Renunciaste a la única ventaja que tenías.

## LF02 | 12:31 | Auto, en mitad del campo
@fallo L052
@liberacion
@costo Billy Bauer. Alguien tenía que ocupar el lugar de los dos teléfonos en el trigo; desde esa noche, también él recibe mensajes.
Por primera vez en un mes, el número te ordena lo que llevas todo el día queriendo hacer. Bajas la ventanilla y lanzas tu teléfono tan lejos como puedes. Jaden te mira un segundo y hace lo mismo con el suyo.

Desaparecen en el trigo. Siguen vibrando un rato, cada vez más lejos, como grillos.

Nadie te dice qué hacer. Jaden se ríe. Tú también. Ninguno de los dos sabe de qué.

> Reintentar -> L052 | 0 | — | =g Reintentaste. Los teléfonos volvieron a vibrar y a Billy le siguen escribiendo. | reintento
> Dejarlo así -> LX02 | 0 | — | =g Lo dejaste así. Nadie disparó a las cuatro, y esa noche a Billy Bauer le vibró un teléfono. | +no_reintento +lib_trigo

## L054 | 12:40 | Auto, en mitad del campo
—¡A los dos nos escribe el mismo número! —gritas por la ventanilla—. ¡Rastréenlo!

Grace no contesta. Pero alguien en el cordón tiene un teléfono levantado, grabando.

A las 13:05, Penelope llama.

—Lo hemos rastreado. No existe. La señal no sale de ninguna parte: rebota y se pierde.

A las 13:06 los dos teléfonos vibran a la vez. Es el mismo mensaje para los dos: «Se los dijimos».

> Encender la radio -> LE09 | 0 | Enciende la radio. | =p Prendiste la radio. Todavía hablaba del primer ministro.
> Abrazar a Jaden -> LE09 | +0.25 | Abraza a Jaden. | =m Abrazaste a Jaden. Fue lo último que hicieron antes de que salieran sus fotos.

## L055 | 12:18 | Auto, en mitad del campo
—Si quieres que Billy te llame —dice Jaden—, tiene que parecer que me vas a matar de verdad. Hazme gritar.

Lo dice muy tranquilo. Demasiado tranquilo para alguien con cinta en las muñecas.

> Hacerlo: que Jaden actúe -> L055C | 0 | Que actúe. | =m Aceptaste que Jaden actuara. Lloró para la policía como un actor.
> «No voy a fingir nada.» -> L015 | 0 | No finjas nada. | =m «No voy a fingir nada.» Regresaste al plan con la pistola de verdad.
> Preguntarle qué fotos tienen de él -> L055B | 0 | Pregúntale qué fotos tienen. | =m Le preguntaste qué fotos tenían de él. Te lo contó, y te tocó a ti.

## L055C | 14:30 | Auto, en mitad del campo
Jaden llora para la policía cuando toca, como un actor. Entre toma y toma, le vibra el teléfono: su madre. Diecinueve llamadas.

—Si contesto, me lo va a notar —dice—. Si no contesto, se muere de miedo.

> «Contesta. Dile la verdad.» -> L056 | +0.25 | Que conteste y diga la verdad. | =m «Contesta. Dile la verdad», le dijiste. Su mamá lo supo antes que la policía. | +jaden_vinculo
> «No contestes.» -> L056 | 0 | Que no conteste. | =p «No contestes.» Su mamá siguió llamando. | silencio
> Contestar tú -> L056 | -0.5 | Contesta tú. | =m Le contestaste tú a la mamá de Jaden. Un secuestrador de mentira le habló a una madre de verdad.

## L055B | 12:19 | Auto, en mitad del campo
Jaden tarda en contestar.

—Fotos que le mandé a alguien que creía que era una chica. Tenía diecinueve años. —Se encoge de hombros—. Lo de siempre. ¿Y tú?

Es tu turno.

> Contarle lo de Tamsin -> L056 | +0.25 | Cuéntale lo de Tamsin. | =g Le contaste lo de Tamsin. Ya sabían lo mismo el uno del otro. | +jaden_vinculo
> «Lo mío es peor.» -> L056 | 0 | Dile que lo tuyo es peor. | =p «Lo mío es peor.» Le dejaste imaginar.

## L056 | 15:56 | Auto, en mitad del campo
Jaden grita cuando hay que gritar. Llora cuando hay que llorar. A las 15:56, Billy llama.

—Soy Billy.

Jaden te mira: «Adelante».

> Confesarle lo del accidente -> L057 | 0 | Confiésaselo. | =m Le confesaste a Billy lo del accidente. Te dijo que ya lo había visto en los registros.
> Pedirle que rastree el número que les escribe a los dos -> L058 | 0 | Que rastree el número. | =g Le pediste rastrear el número. Te ofreció hacerlo desaparecer de su red.

## L056B | 16:09 | Auto, en mitad del campo
@tiempo 12
El teléfono de Jaden vuelve a vibrar sobre su rodilla. El mismo mensaje.

—¿Y ahora qué? —susurra—. Si no lo hago, publican lo mío. Si lo hago, nos disparan.

> «Ponlo boca abajo.» -> LE10 | +0.25 | Que lo ponga boca abajo. | =g «Ponlo boca abajo», le dijiste. Te hizo caso y pusiste el tuyo a su lado.
> «Haz lo que te digan.» -> L035 | -0.5 | Que haga lo que le digan. | =g «Haz lo que te digan», le dijiste. Se lanzó sobre la pistola.
> No decir nada -> L035 | 0 | … | =m No dijiste nada. Se lanzó sobre la pistola. | silencio

## L057 | 16:08 | Auto, en mitad del campo
@ir L056B si:jaden_vinculo&!manipulo
@ir L035
Se lo cuentas todo. Billy escucha. Al final, solo dice: «Lo siento». Y luego, más bajo: «Lo sé. Lo vi en los registros hace una hora».

Cuelgas. El teléfono de Jaden vibra.

«ahora. quítale la pistola. perdón».

## L058 | 16:00 | Auto, en mitad del campo
—No puedo ver de dónde sale —dice Billy, despacio—. Nadie puede. Pero puedo hacer que ese número deje de existir en mi red. Ahora mismo.

> «Hazlo.» -> LF03 | +0.25 | Que lo haga. | =g «Hazlo.» Los dos teléfonos dejaron de vibrar, y esa noche le escribieron a Billy.
> «No. Primero escúchame.» -> L057 | 0 | Que te escuche primero. | =m «Primero escúchame.» El número siguió existiendo.

## LF03 | 16:02 | Auto, en mitad del campo
@fallo L056
@liberacion
@costo Billy Bauer. Cortó la línea; desde esa noche, también él recibe mensajes.
—Hecho —dice Billy.

Los dos teléfonos dejan de vibrar al mismo tiempo. Jaden se queda mirando el suyo como si se hubiera muerto alguien.

Por primera vez en un mes, el silencio es completo.

> Reintentar -> L056 | 0 | — | =g Reintentaste. La línea volvió y a Billy le siguen escribiendo. | reintento
> Dejarlo así -> LX02 | 0 | — | =g Lo dejaste así. Nadie disparó a las cuatro, y esa noche a Billy Bauer le vibró un teléfono. | +no_reintento +lib_billy

<!-- ============================ RUTA A · ALIADO ============================ -->

## L040 | 11:45 | Acotamiento de una carretera secundaria
—Mi madre —dice Jaden. Pone el teléfono boca abajo sobre la rodilla.

Mientes peor que él, piensas. Pero no mucho peor.

> Insistir: «Enséñamelo.» -> L048 | 0 | Insiste. | =m Insististe hasta que te enseñó el teléfono. Le escribía el mismo número.
> Dejarlo así -> L041 | 0 | Déjalo así. | =p Lo dejaste así. Hiciste como que le creías. | silencio

## L048 | 11:46 | Acotamiento de una carretera secundaria
Jaden duda. Luego le da la vuelta al teléfono.

Número desconocido. «sube al auto gris. no preguntes. perdón». «si te pide ayuda, ayúdale. perdón».

—Me escriben desde hace un mes —dice—. Tienen fotos mías. No me preguntes cuáles.

El número es el mismo que te escribe a ti.

> Enseñarle tu chat -> L041 | +0.25 | Enséñale tu chat. | =g Le enseñaste tu chat. Ya eran dos los que lo sabían. | +jaden_vinculo +sabe_mismo_numero
> No decirle nada -> L041 | 0 | No le digas nada. | =m No le dijiste nada. Él siguió pensando que estaba solo. | silencio

## L041 | 12:00 | Cafetería de una gasolinera, Hillingdon
Se sientan en una cafetería de gasolinera. Jaden pide un té y no se lo toma.

—Billy está en un retiro de silencio en Utah. Diez días sin teléfono. Solo lo despiertan si hay vidas en juego. —Le da vueltas a la taza—. Si quieres que te llame… tiene que parecer que mi vida está en juego.

En la tele de la cafetería, el primer ministro. Una cuenta regresiva.

> «¿Me estás pidiendo que te secuestre?» -> L047 | 0 | Pregúntale si te pide que lo secuestres. | =p «¿Me estás pidiendo que te secuestre?» «Más o menos», dijo.
> Buscar otra forma: llamar a la prensa -> L043 | +0.25 | Llama a la prensa. | =m Buscaste otra forma y llamaste a la prensa. Hoy solo había lugar para el cerdo.
> «No. Vete a casa, Jaden.» -> LE11 | +0.25 | Dile que se vaya a casa. | =g «Vete a casa, Jaden.» Nadie secuestró a nadie. | +despidio_jaden +sin_rehen

## L047 | 12:05 | Cafetería de una gasolinera, Hillingdon
—Más o menos —dice Jaden. Mira la tele de la cafetería: el primer ministro, otra vez, una cuenta regresiva—. Oye. ¿Tú lo harías? Lo del cerdo. Si fuera alguien que quieres.

> «Sí.» -> L042 | 0 | Di que sí. | =p Dijiste que sí harías lo del cerdo por alguien que quieres.
> «No.» -> L042 | 0 | Di que no. | =p Dijiste que no harías lo del cerdo. Jaden no preguntó más.
> «Ya hice algo peor.» -> L042 | +0.25 | Dile que ya hiciste algo peor. | =m «Ya hice algo peor», le dijiste. Tampoco te preguntó qué. | +jaden_vinculo

## L042 | 12:15 | Cafetería de una gasolinera, Hillingdon
—De mentira —dice Jaden—. Lloro un poco, llamo a mi jefe, tú pones cara de loco. Billy llama. Te escucha. Nos vamos a casa.

Lo dice como quien describe una práctica de clase.

> Vaciar la pistola antes de empezar -> L044 | +0.25 | Vacía la pistola. | =g Vaciaste la pistola antes de empezar. Si alguien disparaba, no ibas a ser tú. | si:!pistola_vacia +pistola_vacia +jaden_vinculo
> Enseñarle que ya está vacía -> L044 | +0.25 | Enséñale que está vacía. | =m Le enseñaste que la pistola ya estaba vacía. Le confiaste lo único que te protegía. | si:pistola_vacia +jaden_vinculo
> Dejarla cargada, por si acaso -> L044 | -0.5 | Déjala cargada. | =g La dejaste cargada por si acaso. Ya no era del todo de mentira. | si:!pistola_vacia
> Negarte -> L043 | 0 | Niégate. | =m Te negaste a fingir y llamaste a la prensa.

## L043 | 12:15 | Cafetería de una gasolinera, Hillingdon
Llamas a tres periódicos. En el tercero te atiende una periodista con prisa.

—Hoy no —dice—. Hoy no hay lugar para nada que no sea el cerdo. Llámeme mañana.

Jaden se encoge de hombros: «Te lo dije».

> Rendirte por hoy -> LE11 | 0 | Ríndete por hoy. | =g Te rendiste por hoy. La caja de pastelería siguió en la guantera. | +sin_rehen
> Hacerlo a la manera de Jaden -> L042 | 0 | Hazlo a su manera. | =m Lo hiciste a la manera de Jaden.

## L044 | 12:40 | Auto, en mitad de un campo de trigo
Jaden llama a su jefe llorando. Es tan convincente que te asustas. Veinte minutos después están rodeados: patrullas, una camioneta negra, hombres con fusiles pecho a tierra en el trigo.

Ellos no saben que es de mentira. Esa es la idea. Ese es el problema.

> Seguir con la farsa -> L045 | 0 | Sigue con la farsa. | =g Seguiste con la farsa, frente a francotiradores de verdad.
> Salir con las manos en alto y explicarlo -> LE12 | +0.25 | Sal con las manos en alto. | =g Saliste con las manos en alto a explicarlo. Nadie le cree a un becario que se inventa un secuestro.

## L045 | 15:56 | Auto, en mitad de un campo de trigo
A las 15:56, Billy llama.

—Soy Billy. ¿Chris?

Jaden asiente: «Ahora».

> Confesarle lo del accidente -> L046 | 0 | Confiésaselo. | =m Le confesaste a Billy lo del accidente. Al menos eso no fue de mentira.
> Confesarle que todo es un montaje -> L045B | +0.25 | Confiésale que es un montaje. | =m Le confesaste que era un montaje. Ya lo sabía, y llamó igual.

## L045B | 16:00 | Auto, en mitad de un campo de trigo
Billy se ríe, cansado.

—Lo sé. Lo vi en los datos de sus teléfonos hace una hora: los dos, en una cafetería de gasolinera, pidiendo un té. —Pausa—. Te llamé igual. Si no te llamo, alguien va a morir de verdad. Siempre pasa.

> Confesarle lo del accidente -> L046 | 0 | Confiésale lo del accidente. | =m Le confesaste a Billy lo del accidente. Sabía que el secuestro era falso y te escuchó igual.
> Colgar y salir del auto -> LE12 | 0 | Cuelga. Sal del auto. | =g Colgaste y saliste del auto. Nadie le creyó a Jaden cuando dijo que fue idea suya.

## L046 | 16:10 | Auto, en mitad de un campo de trigo
@tiempo 8
Le cuentas a Billy lo del accidente. Él escucha. Cuelgas.

Al teléfono de Jaden llega un mensaje. Lo lee. Ya no tiene cara de práctica de clase.

[si:sabe_mismo_numero] Es el mismo número. El de los dos.

—Me dicen que te quite la pistola —susurra—. Que lo vean todos.

> Dársela -> LE14 | 0 | Dásela. | =g Le diste la pistola a Jaden para que se viera bien desde los drones. Los francotiradores dispararon.
> «No. Salimos juntos, con las manos en alto.» -> LE12 | +0.25 | Salgan juntos, con las manos en alto. | =g «Salimos juntos, con las manos en alto.» Nadie disparó.
> No hacer nada -> LE14 | 0 | … | =g No hiciste nada. Jaden te la arrancó y los francotiradores dispararon. | silencio

<!-- ============================ RUTA D · DIRECTO ============================ -->

## L060 | 12:20 | Auto, en mitad del campo
Abres Smithereen en el teléfono de Jaden. «Iniciar directo». Le pones un título: ESCÚCHENME.

40 espectadores. 600. 3.000. Los comentarios suben más rápido de lo que puedes leer: «¿es real?», «pobre chavo», «dispárale lol», «llamen a la policía», «¿esto es una peli?».

> Hablarle a la cámara de Tamsin -> L061 | +0.25 | Habla de Tamsin. | =m Le hablaste a la cámara de Tamsin. No dijiste quién miraba el teléfono.
> Enfocar a Jaden -> L062 | -0.5 | Enfoca a Jaden. | =g Enfocaste a Jaden. Los espectadores se multiplicaron por diez.
> Leer los comentarios en voz alta -> L063 | 0 | Lee los comentarios. | =m Leíste los comentarios en voz alta. Los insultos y los corazones sonaron igual.

## L061 | 12:30 | Auto, en mitad del campo
Hablas de Tamsin. De cómo se reía. De la carretera. No dices quién miraba el teléfono.

Los comentarios se ablandan. #EscuchenAChris es tendencia a las 12:35. Un millón de espectadores.

Penelope Wu llama al teléfono de Jaden mientras transmites.

—Corte el directo y Billy lo llamará en privado. Se lo prometo.

> Cortar el directo a cambio de la llamada -> L016 | 0 | Corta el directo. | =g Cortaste el directo a cambio de una llamada en privado. Te lo prometió Penelope.
> «Que me llame aquí, delante de todos.» -> L069 | 0 | Que llame en directo. | =m «Que me llame aquí, delante de todos.» Seis mil personas se volvieron tus vigías.

## L062 | 12:35 | Auto, en mitad del campo
En cuanto Jaden aparece en el plano, los espectadores se multiplican por diez.

«que hable el rehén», «que llore», «a la pierna», «¿está atado de verdad?».

Jaden susurra: «Por favor».

> Apagar la cámara -> L016 | +0.25 | Apaga la cámara. | =m Apagaste la cámara. Jaden dejó de ser un espectáculo.
> Hacer lo que piden: que Jaden hable a la cámara -> L065 | -0.5 | Que Jaden hable a la cámara. | =g Hiciste lo que pedían y Jaden habló a la cámara. Llegaron los regalos.
> Leer los comentarios -> L063 | 0 | Lee los comentarios. | =p Seguiste leyendo, con Jaden susurrando «por favor».

## L063 | 12:45 | Auto, en mitad del campo
Lees en voz alta. Los insultos y los corazones suenan igual dichos por ti.

Uno se repite cada vez más: «hazlo a las 4 cuando todos estén viendo lo del primer ministro, así nadie te ve».

Otro, de una cuenta verificada: «Chris, soy Hayley. Por favor».

> Responderle a Hayley en directo -> L070 | +0.25 | Respóndele a Hayley. | =m Le respondiste a Hayley en directo. La metiste en tu transmisión.
> Seguir leyendo -> L066 | 0 | Sigue leyendo. | =m Seguiste leyendo. Los comentarios empezaron a dar órdenes.
> Cerrar los comentarios -> L064 | 0 | Cierra los comentarios. | =p Cerraste los comentarios. Seguían ahí.

## L069 | 13:20 | Auto, en mitad del campo
Los comentarios cambian de tono de golpe: «A TU IZQUIERDA», «hay uno arrastrándose por el trigo», «chris cuidado lol», «policía a las 9».

Seis mil personas acaban de convertirse en tus vigías.

> Hacerles caso y apuntar por la ventanilla izquierda -> L064 | -0.5 | Apunta a la izquierda. | =g Les hiciste caso y apuntaste a la izquierda. Ya trabajabas para ellos.
> Avisar al policía de que lo están viendo -> L064 | +0.25 | Avisa al policía. | =m Le avisaste al policía que lo estaban viendo. Les quitaste un blanco a tus vigías.
> Ignorarlos -> L064 | 0 | Ignóralos. | =p Los ignoraste. Siguieron avisándote. | silencio

## L070 | 13:00 | Auto, en mitad del campo
Hayley entra al directo por videollamada. Aparece en un recuadro, en su cocina, con la luz encendida a mediodía.

—Chris. Te está viendo medio mundo. Haz algo que no te dé vergüenza que vean.

> Pedirle perdón en directo -> L064 | +0.25 | Pídele perdón en directo. | =m Le pediste perdón a Hayley en directo. Medio mundo lo vio. | +hayley_directo
> Cortarle la llamada -> L064 | -0.5 | Córtale. | =m Le cortaste la llamada a Hayley frente a medio mundo.
> Pedirle que se quede conectada -> L064 | 0 | Que se quede conectada. | =m Le pediste a Hayley que se quedara conectada. Se quedó hasta el final. | +hayley_directo

## L071 | 13:05 | Auto, en mitad del campo
El directo se congela. «Este contenido infringe nuestras normas». Smithereen ha cortado la señal.

Dos millones de personas esperan delante de una pantalla negra. Te queda tu propio teléfono, con el chat del número desconocido abierto. Si transmites desde él, se verá ese chat.

> Seguir en directo desde tu teléfono, con el chat a la vista -> LE18 | 0 | Sigue desde tu teléfono. | =g Seguiste en directo con el chat a la vista. Dos millones de personas leyeron un mes de órdenes.
> Leer en voz alta los mensajes del número -> LE18 | +0.25 | Lee en voz alta los mensajes del número. | =g Leíste en voz alta los mensajes del número. El número cumplió su amenaza.
> Dejarlo así -> L018 | 0 | Déjalo así. | =m Lo dejaste así. La señal siguió cortada y te quedaste sin público. | silencio

## L064 | 15:50 | Auto, en mitad del campo
Tres horas en directo. Seis millones de espectadores. Ningún agente se acerca al auto: hay drones de cuatro cadenas encima del campo y nadie quiere disparar en directo.

En Utah, alguien despierta a Billy Bauer porque el directo es lo más visto en la historia de su aplicación.

A las 15:50, Billy llama. Sale su nombre en pantalla. Seis millones de personas lo ven sonar.

—Soy Billy. Me está viendo todo el mundo, Chris.

> Confesar en directo lo del accidente -> L067 | +0.25 | Confiésalo en directo. | =g Confesaste en directo. Seis millones de personas lo oyeron y a las cuatro se fueron.
> Pedirle que confiese él, en directo -> L068 | 0 | Que confiese él en directo. | =g Le pediste a Billy que confesara él. A las cuatro, cinco millones y medio se fueron a ver lo del primer ministro.
> Cortar el directo y hablar en privado -> L027 | 0 | Corta el directo. Habla en privado. | =m Cortaste el directo para hablar en privado. Seis millones se quedaron sin saber qué le dijiste.

## L065 | 12:50 | Auto, en mitad del campo
Jaden mira a la cámara.

—Me llamo Jaden. Tengo veintitrés años. Mi madre se llama Grace, como la policía…

Empiezan a llegar regalos virtuales: rosas, coronas, diamantes. Smithereen los convierte en dinero. Cada vez que Jaden llora, llegan más.

> Parar -> L064 | +0.25 | Para esto. | =m Paraste. Jaden dejó de llorar para las rosas.
> Dejar que siga -> L066 | -0.5 | Deja que siga. | =g Dejaste que siguiera. Cada vez que Jaden lloraba, Smithereen cobraba.
> Pedir a los espectadores que paguen para que lo sueltes -> L066 | -1 | Pide dinero por soltarlo. | =g Le pediste a la gente que pagara para soltarlo. Le pusiste precio a Jaden. | si:k<=1.4

## L066 | 13:00 | Auto, en mitad del campo
Los comentarios ya no preguntan. Ordenan. «que lo suelte», «que dispare», «que se rinda», «que baile». Aparece una encuesta que nadie ha creado.

Lo miras y entiendes algo que llevas un mes sin entender: llevas un mes haciendo lo que te dice una pantalla.

> Lanzar tu propia encuesta: «¿Lo suelto?» -> LE06 | -1 | Haz una encuesta: ¿lo sueltas? | =g Lanzaste tu propia encuesta. Un agente vio un objeto negro en tu mano.
> Cortar el directo y guardar el teléfono -> L018 | +0.25 | Corta el directo. | =m Cortaste el directo y guardaste el teléfono. Volviste a estar solo con Jaden.
> Seguir -> L071 | 0 | Sigue. | =m Seguiste. Smithereen cortó la señal. | silencio

## L067 | 15:55 | Auto, en mitad del campo
Lo cuentas todo. El perro. El like. La línea continua. Tamsin.

Billy dice que lo siente. Seis millones de personas lo oyen.

Luego el reloj marca las 16:00 y ves cómo el contador de espectadores se desploma: seis millones, dos, ochocientos mil, cuatrocientos mil. Se van a ver lo del primer ministro.

El último comentario antes de que el chat se quede quieto dice: «¿y?».

> Seguir hablando para los que quedan -> L067B | 0 | Sigue hablando. | =m Seguiste hablando para los que quedaban. Quedó una: la madre de Tamsin.
> Apagar el directo -> LE07 | 0 | Apágalo. | =p Apagaste el directo. De pronto solo se oía el viento. | +apago_directo

## L067B | 16:15 | Auto, en mitad del campo
A las 16:12 quedan cuarenta personas en el directo. A las 16:15, una. Su nombre de usuario es «ruth.c». La foto de perfil la conoces: es la madre de Tamsin.

No ha escrito nada en todo el día.

> Hablarle a ella -> LE07 | +0.25 | Háblale a ella. | =g Le hablaste a la madre de Tamsin durante cinco minutos. Nunca le habías dicho nada de eso. | +madre_tamsin
> Apagar el directo -> LE07 | 0 | Apágalo. | =m Apagaste el directo con la madre de Tamsin mirando. | +apago_directo
> Esperar a que escriba algo -> LE07 | 0 | … | =m Esperaste a que escribiera algo. No escribió nada. | silencio

## L068 | 15:55 | Auto, en mitad del campo
Billy respira hondo.

—Sí —dice—. La diseñamos para que no pudieran soltarla. Equipos enteros dedicados a eso. Lo siento.

Seis millones de personas lo oyen. A las 16:00, cinco millones y medio se van a ver lo del primer ministro.

> Darle las gracias -> LE08 | +0.25 | Dale las gracias. | =p Le diste las gracias a Billy. A la semana, las acciones habían subido un 5 %.
> «No basta.» -> LE08 | 0 | Dile que no basta. | =p «No basta», le dijiste. Estuvo de acuerdo. Eso tampoco bastó. | +no_basta

<!-- ============================ FINALES ============================ -->

## LE01 | 16:16 | Auto, en mitad del campo
@fin Smithereens
@titular 16:16 — Disparos en el campo de Hertfordshire donde un conductor retenía a un empleado de Smithereen
Forcejean. La pistola entre los dos, el codo de Jaden en tu cara, sus dedos sobre los tuyos.

Grace da la orden. Los francotiradores disparan al auto.

No sabes cuál de los dos grita.

[si:pistola_vacia] La pistola estaba vacía. Nadie lo supo hasta que la policía la abrió.
[si:mano_fuera] Media hora antes habías sacado la mano abierta por la ventanilla. Grace lo dirá en la investigación.
[si:herio_jaden] Jaden llevaba más de una hora con tu bala en la pierna. Por eso no pudo apartarse.
[si:promesa_madre_jaden] Le prometiste a la madre de Jaden que se lo devolverías.

[si:password_hayley] A las 21:12, Hayley entra por fin en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».
[si:password_hayley&hayley_sabe_numero] Reconoce el número antes de abrir el primer mensaje. Es el mismo del que le habló Chris.
[si:pike] Esa noche, Smithereen publica los registros del accidente. Daniel Pike sale de la cárcel nueve días después.
[si:confeso_pike_madre&!pike] Margaret Pike grabó la llamada. Esa misma tarde se la entrega a un abogado.

Por todo el mundo, la gente mira la noticia en el teléfono. Luego sigue con lo suyo.

## LE02 | 12:08 | Acotamiento de la A40
@fin Sin llamada
@marca sin_rehen
@titular 12:08 — Detenido en la A40 un conductor que había secuestrado a un pasajero
Te tiras al suelo con las manos en la nuca. Te esposan sobre el asfalto caliente. Jaden llora dentro del auto y nadie le quita la bolsa durante un minuto que dura un año.

En comisaría nadie te pregunta por qué. Lo apuntan como «secuestro frustrado, motivación desconocida».

Billy Bauer termina su retiro de silencio cuatro días después sin saber que existes.

Tu teléfono está en una bolsa de pruebas. Vibra una última vez. Nadie lo mira.

## LE03 | 16:16 | Auto, en mitad del campo
@fin Manos vacías
@titular 16:16 — El secuestrador de Hertfordshire se entrega; el rehén, ileso
Sueltas la pistola. Jaden se queda con ella en la mano, temblando, sin saber qué hacer con lo que acaba de ganar.

En el cordón, Grace grita que nadie dispare. Por una vez, nadie dispara.

Te sacan del auto con la cara contra el trigo. Jaden sale detrás, con la pistola sujeta por el cañón, como se sujeta algo sucio.
[si:herio_jaden] Sale arrastrando la pierna que le destrozaste. Los médicos le dicen que va a cojear siempre.

[si:password_hayley] A las 21:12, Hayley entra por fin en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».
[si:password_hayley&hayley_sabe_numero] Reconoce el número antes de abrir el primer mensaje. Es el mismo del que le habló Chris.
[si:pike] Daniel Pike sale de la cárcel nueve días después. Te escribe una carta desde la calle. No la abres en un año.
[si:confeso_pike_madre&!pike] Margaret Pike grabó la llamada en la que le dijiste que su hijo decía la verdad. Daniel sale en primavera.

Jaden vive. Tú vas a prisión. Y a la semana siguiente, Smithereen actualiza su aplicación: ahora las notificaciones llegan un segundo antes.

Por todo el mundo, la gente mira la noticia en el teléfono. Luego sigue con lo suyo.

## LE04 | 16:14 | Auto, en mitad del campo
@fin La pistola en el trigo
@titular 16:14 — Termina sin heridos el secuestro de Hertfordshire
Jaden te mira. Mira el teléfono. Baja la ventanilla y lanza la pistola al trigo, lejos, con un movimiento torpe de quien nunca ha lanzado nada.

Por primera vez en todo el día, Jaden no hace lo que le dice su teléfono.

Salen los dos con las manos en alto. Nadie dispara.

[si:jaden_sabe_tamsin] Antes de que los separen, Jaden te dice que siente lo de Tamsin. Es el primero que lo dice sin que suene a fórmula.

En la camioneta de la policía, Jaden te pregunta si alguien lo estaba mirando. Le dices que todo el mundo. Te dice que no se refería a eso.

## LE05 | 16:14 | Auto, en mitad del campo
@fin Dispara
@titular 16:14 — Un becario de Smithereen mata a su secuestrador
Jaden lee el mensaje dos veces. Le tiemblan las manos y luego dejan de temblar.

Te apunta.

—Lo siento —dice—. Tienen mis fotos.

Por primera vez en todo el día, ves a alguien hacer lo que le dice su teléfono desde fuera, y entiendes cómo se te veía a ti.

El disparo suena dentro del auto como una puerta. Los francotiradores no llegan a disparar.

Esa noche, Jaden sale en todas las portadas: el becario que se liberó de su secuestrador. Nadie le pregunta qué le dijo su teléfono.

## LE05B | 16:14 | Auto, en mitad del campo
@fin Clic
@titular 16:14 — El rehén de Hertfordshire sale llorando del auto; el secuestrador, detenido
Jaden lee el mensaje dos veces. Te apunta a la cara. Aprieta.

Clic.

La pistola estaba vacía. La dejaste vacía tú, en la guantera, a las 11:24.

Jaden mira el arma como si le hubiera mentido. Luego se echa a llorar con la boca abierta, como un niño.

—Me dijeron que disparara —dice—. Me lo dijeron y lo hice.

Por primera vez en todo el día, ves desde fuera a alguien hacer lo que le dice su teléfono.

Los francotiradores no disparan: desde el cordón solo han visto a un rehén llorar. Salen los dos. A Jaden lo abrazan. A ti te avientan al trigo. Ninguno de los dos le cuenta nunca a nadie lo del clic.

## LE18 | 14:06 | Auto, en mitad del campo
@fin Pantalla compartida
@titular 14:06 — El secuestrador de Hertfordshire publica los mensajes del número que lo guiaba
Dos millones de personas leen un mes de chat. «Sabemos lo que mirabas a las 18:41 del 12 de marzo». «Queremos ayudarte a que te escuchen». La dirección de una pastelería.

A las 14:06 el número cumple su amenaza: publica el registro de tu teléfono del día del accidente. Un toque en la pantalla un segundo antes del choque.

Por primera vez, el país no discute si eres un monstruo. Discute quién te escribía.

A las 14:30 sales del auto con las manos en alto. Jaden sale detrás. Nadie dispara: hay demasiada gente mirando.

Billy Bauer no llama nunca. Dos días después, Smithereen publica un comunicado: el número no existe en sus servidores. Nadie sabe si creérselo.

## LE19 | 16:12 | Campo de trigo
@fin Delante
@titular 16:12 — El rehén sale primero y pide que no disparen: el secuestro termina sin heridos
Jaden te mira mucho rato. Luego abre la puerta y sale primero, con las manos atadas en alto.

—¡No disparen! —grita hacia el cordón—. ¡No disparen, ya está, ya está!

Sales detrás de él con la pistola en el suelo del auto y las manos abiertas. Jaden camina despacio para que no lo adelantes, para que nadie tenga un ángulo limpio.

Nadie dispara. Le confiaste tu vida a un chico al que esta mañana metiste una bolsa en la cabeza. Él te confió la suya. Ninguno de los dos sabe explicarlo.

## LX01 | 16:00 | Tu casa
@fin Nadie llamó a nadie
@titular Ninguna noticia sobre Chris Gillhaney
No reintentas.

[si:lib_casa] Pasas el día en tu casa con las persianas bajadas. La caja de pastelería sigue en un bote de basura de Ealing.
[si:lib_casa] Hoy nadie sale herido por tu culpa. Lo de Tamsin sigue siendo solo tuyo, y mañana volverás a recoger pasajeros frente a esas oficinas.
[si:lib_paddington] Jaden llega a su oficina a las doce y cuarto. No sabe que hoy era su último día de algo.
[si:lib_semaforo] Jaden corre veinte calles sin mirar atrás y no le cuenta a nadie lo del auto. Esta noche no dormirá.

[si:lib_casa] A Hayley empiezan a escribirle a las 12:10.
[si:lib_paddington] A Hayley empiezan a escribirle a las 12:10.
[si:lib_semaforo] A Jaden empiezan a escribirle esa misma tarde. Ahora le piden a él lo que ya no pueden pedirte a ti.

A las cuatro en punto, el último mensaje del día sale hacia un teléfono que ya nadie va a leer.

## LX02 | 16:05 | Campo de trigo
@fin Silencio en el trigo
@titular 16:05 — Termina sin heridos el secuestro de Hertfordshire
No reintentas.

[si:lib_trigo] Los dos teléfonos se quedan en el trigo, vibrando cada vez más lejos.
[si:lib_billy] Billy cortó la línea. Los dos teléfonos se quedan mudos, uno junto al otro.

Poco después de las cuatro, Jaden y tú salen del auto con las manos en alto y nadie dispara. En el cordón, medio mundo tiene un ojo en la pantalla de la camioneta, donde empieza lo del primer ministro.

Esa noche, en Utah, a Billy Bauer le vibra un teléfono que no tiene registrado.

## LE06 | 13:40 | Auto, en mitad del campo
@fin La encuesta
@titular 13:40 — La policía abate al secuestrador de Hertfordshire en pleno directo
«¿Lo suelto?». Sí: 48 %. No: 52 %. Cuatro millones de votos en veinte minutos.

Te ríes. Jaden llora.

Abres la puerta igual. —Vete —le dices—. No les hagas caso.

Jaden corre por el trigo. Tú te quedas en el auto con el teléfono en la mano, transmitiendo un asiento vacío.

Cuando bajas del auto con el teléfono en alto para que vean que no es un arma, un agente ve un objeto negro en tu mano y dispara.

El video del asiento vacío tiene, al día siguiente, más reproducciones que el del primer ministro.

## LE07 | 16:20 | Auto, en mitad del campo
@fin Cambio de canal
@titular 16:20 — El secuestrador de Hertfordshire confiesa en directo y se entrega; casi nadie lo ve
[si:apago_directo] Apagas el directo. En el campo, de repente, solo se oye el viento.
[si:!apago_directo] Sigues hablando para cuatrocientas mil personas que no te escuchan. Luego para doscientas mil. Luego para una.
[si:hayley_directo] Hayley siguió conectada hasta el final.
[si:madre_tamsin] Le hablas a la madre de Tamsin durante cinco minutos. No escribe nada. Cuando sales del auto, sigue conectada.

A las 16:20 sales del auto con las manos en alto. Nadie dispara. Casi nadie mira.

[si:password_hayley] A las 21:12, Hayley entra en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».

En las noticias de la noche, tu confesión ocupa cuarenta segundos, después de lo del primer ministro.

Margaret Pike, la madre del hombre al que dejaste cargar con tu culpa, guarda el clip. Es lo único que queda en serio: a la mañana siguiente, tu cara llorando ya es un meme, y a la otra ya nadie sabe de qué era.

## LE08 | 16:30 | Auto, en mitad del campo
@fin El fundador
@titular 15:55 — Billy Bauer admite en directo que Smithereen fue diseñada para enganchar
[si:no_basta] —No basta —le dices. Billy está de acuerdo. Eso tampoco basta.

Billy Bauer confesó en directo que su aplicación estaba diseñada para que nadie pudiera soltarla. Medio millón de personas lo vieron. El resto estaba mirando lo del primer ministro.

Al día siguiente, las acciones de Smithereen bajan un 3 %. A la semana, han subido un 5 %.

Te sacan del auto esposado. Jaden sale detrás, ileso, con la marca de la cinta en las muñecas.

## LE09 | 13:10 | Auto, en mitad del campo
@fin Los dos teléfonos
@titular 13:10 — Se filtran las fotos íntimas del rehén de Hertfordshire
A las 13:10, el número cumple su amenaza con los dos.

El registro de tu teléfono del día del accidente aparece en todas partes: un toque en la pantalla un segundo antes del choque. Las fotos de Jaden, también, pixeladas por las cadenas y sin pixelar en todo lo demás.

Salen del auto juntos. Nadie dispara. A esas alturas, no hace falta.

Daniel Pike sale de la cárcel once días después. Jaden no vuelve a Smithereen. Ni a ningún lugar donde la gente lo reconozca.

Nadie muere hoy en este campo. Por todo el mundo, la gente comenta las fotos de Jaden. Luego sigue con lo suyo.

## LE10 | 16:14 | Auto, en mitad del campo
@fin Boca abajo
@titular 16:14 — Secuestrador y rehén salen juntos del auto con las manos en alto
Jaden lee el mensaje. Te lo enseña. Luego pone el teléfono boca abajo sobre el tablero, despacio, como quien deja una carta sobre la mesa.

Por primera vez en todo el día, Jaden no hace lo que le dice su teléfono.

Tú pones el tuyo boca abajo a su lado.

Salen con las manos en alto. Nadie dispara. Los dos teléfonos se quedan vibrando sobre el tablero, uno junto al otro, sin que nadie los mire.

## LE11 | 16:00 | Cafetería de una gasolinera, Hillingdon
@fin Hoy no
@titular Ninguna noticia sobre Chris Gillhaney
[si:despidio_jaden] Jaden se va a casa. Tú te quedas en la cafetería con su té frío delante.
[si:despidio_jaden] A las cuatro, la cafetería entera se queda callada mirando la tele. Tú también.
[si:!despidio_jaden] A las cuatro, la cafetería entera se queda callada mirando la tele. Jaden y tú también.

Nadie secuestra a nadie. Billy Bauer termina su retiro cuatro días después sin saber que existes.

[si:!despidio_jaden] Al salir, Jaden te da su número de verdad. —Algún día —dice.

En el auto, la caja de pastelería sigue en la guantera. Tu teléfono vibra.

## LE12 | 16:12 | Campo de trigo
@fin Era de mentira
@titular 16:12 — El rehén de Hertfordshire asegura que el secuestro era falso; nadie le cree
Salen del auto con las manos en alto. Jaden grita que era de mentira, que fue idea suya. Nadie le cree. Un becario no se inventa un secuestro.

[si:pistola_vacia] La pistola estaba vacía. En el informe pone «cargada»: alguien encontró las balas en la guantera.

A ti te condenan por secuestro. A él lo despiden por estar en un auto que no era de la empresa.

Tu teléfono está en una bolsa de pruebas. Vibra una última vez.

## LE14 | 16:11 | Auto, en mitad de un campo de trigo
@fin De mentira
@titular 16:11 — Un becario desarma a su secuestrador ante las cámaras
Jaden te arranca la pistola de las manos como le han dicho, despacio, para que se vea bien desde los drones.

Los francotiradores ven a un secuestrador forcejeando con un rehén y disparan.

[si:pistola_vacia] La pistola estaba vacía. Jaden y tú lo sabían. Los francotiradores, no.

Esa noche, Jaden sale en todas las portadas: el becario que desarmó a su secuestrador. Solo él sabe que la idea fue suya.

## LE15 | 12:25 | Cuneta del camino rural
@fin El volantazo
@marca sin_rehen
@titular 12:25 — Un secuestrador se detiene a socorrer a una ciclista y es arrestado
Cuando llega la policía, estás de rodillas en la cuneta, sujetando la pierna de una chica de catorce años con tu cinturón. La pistola está en el asiento de atrás, junto a Jaden.

Te esposan sin que sueltes el cinturón hasta que llega la ambulancia.

El video de la amiga de la chica da la vuelta al mundo: «el secuestrador que paró a ayudar». En los comentarios no se ponen de acuerdo sobre si eres un monstruo o un héroe.

Billy Bauer no sabrá nunca que existes.

## LE16 | 12:45 | Auto, en mitad del campo
@fin El trato
@titular 12:45 — Liberado el rehén de Hertfordshire tras una negociación con Smithereen
Sueltas a Jaden. Corre por el trigo hacia las patrullas sin mirar atrás.

A las 12:45, Penelope te manda por mensaje una contraseña de once caracteres. Se la reenvías a Hayley un segundo antes de que te esposen.

Billy Bauer termina su retiro sin saber que existes. Smithereen no pierde nada que no pueda permitirse.

A las 21:12, Hayley entra en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».

## LE17 | 14:41 | Campo de trigo
@fin Hayley
@titular 14:41 — Una mujer saca la pistola del auto del secuestrador de Hertfordshire
Le das la pistola por la ventanilla, con la culata por delante. Hayley la agarra con dos dedos.

Camina hacia el cordón con la pistola apuntando al suelo y la otra mano en alto. Cien metros de trigo. Nadie respira.

Nadie dispara.

[si:promesa_hayley] En la camioneta de la policía, Hayley te dice que ya no quiere entrar en la cuenta de su hija. Que lo ha pensado: hay preguntas que es mejor no abrir.

Billy Bauer termina su retiro cuatro días después sin saber que existes. Jaden le cuenta a la policía que le pediste perdón dos veces.

<!-- ============================ ADAPTACIÓN: RUTAS DE JULIÁN ============================ -->

## L007B | 11:48 | Acotamiento de una carretera secundaria
El plan decía la cajuela. Lo ensayaste con el cojín: entra, se cierra, nadie ve nada.

La abres. Jaden oye el cerrojo y lo entiende a través de la bolsa. Las piernas se le doblan. Empieza a jalar aire como si se le acabara.

—No. No, no, no. Ahí no. Por favor. No puedo respirar ahí. No puedo.

> Dejarlo en el asiento de atrás, con la bolsa puesta -> L010 | 0 | Déjalo atrás. | =g Tuviste compasión y lo dejaste en el asiento de atrás. Por eso la patrulla lo vio. | canon
> Meterlo a la fuerza -> L007C | -1 | Mételo a la cajuela. | =g Metiste a Jaden en la cajuela sabiendo que no podía respirar ahí.

## L007C | 11:58 | A40, dirección oeste
@tiempo 12
Cierras. Los golpes empiezan antes de que arranques. Patadas, luego gritos, luego una tos que no para.

En un semáforo, una patrulla se pone a tu altura. La agente del copiloto ve el asiento de atrás vacío y voltea para otro lado. Tenías razón: nadie ve nada.

A los diez minutos, los golpes se detienen.

> Parar y abrir la cajuela -> L007D | +0.5 | Para. Abre la cajuela. | =m Paraste a abrir la cajuela. Jaden respiró, y una patrulla te vio hacerlo.
> Subirle a la radio y seguir -> LE20 | -0.5 | Súbele a la radio. Sigue. | =g Le subiste a la radio cuando dejaron de oírse los golpes.
> No hacer nada -> LE20 | 0 | … | =g No hiciste nada. Los golpes ya se habían detenido. | silencio

## L007D | 12:00 | Acotamiento de la A40
@ir L010
Jaden tiene la cara morada y los ojos abiertos debajo de la bolsa. Tarda un minuto entero en jalar aire de verdad. Lo sientas atrás. Le tiemblan hasta los dientes.

No vuelves a tocar esa cajuela. El plan, tan bien ensayado, ya no sirve: en la siguiente glorieta hay una patrulla.

## L022H | 14:47 | Auto, en mitad del campo
@marca herio_jaden
@ir L027
Le pones el cañón en el muslo y disparas.

En un auto cerrado, el ruido es peor que el agujero. Jaden deja de ser una persona durante unos segundos: es solo un grito y mucha sangre en el tapete. Le amarras la pierna con su propia sudadera. Afuera, Grace grita por el megáfono que nadie dispare.

Ya nadie te pregunta si vas en serio. Smithereen deja de darte largas: Billy va a llamar en cuanto baje de la montaña.

## LE20 | 14:20 | Bodega, Slough
@fin La cajuela
@marca sin_rehen
@titular 14:20 — Hallan muerto a un becario de Smithereen en la cajuela de un auto, en Slough
Nadie te persigue. Llegas a la bodega que elegiste hace tres semanas. Funciona todo, exactamente como lo ensayaste.

A las 13:50 consigues lo imposible: el teléfono de Jaden suena y es Billy Bauer. Se lo cuentas todo. Tamsin, la notificación, los tres años. Es la primera vez que lo dices en voz alta, y alguien te escucha hasta el final.

—¿Y el chico? —pregunta Billy.

Abres la cajuela.

Jaden tiene la frente contra la alfombra y las uñas rotas. La bolsa de tela se le pegó a la boca. No responde cuando le hablas ni cuando le gritas ni cuando le soplas aire con tus manos sudadas, como viste en un video.

Billy sigue en la línea. Te pregunta otra vez. Le cuelgas.

Dijiste tu verdad. Nadie va a volver a escucharla: esta noche, solo importa la de él.

Por todo el mundo, la gente mira la noticia en el teléfono. Luego sigue con lo suyo.
