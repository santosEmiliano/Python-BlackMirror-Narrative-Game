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

Al otro lado del círculo, Hayley levanta la vista. Hace dos semanas dormiste en su casa. Desde entonces no habéis hablado de eso.

En tu bolsillo, el teléfono vibra.

> Contar lo de siempre: el conductor borracho -> LT02 | 0 | Cuenta la versión de siempre. | canon
> Contar la verdad: que tú ibas mirando el teléfono -> LT02 | +0.5 | Cuenta la verdad. | +confeso_grupo
> «Hoy no.» -> LT02 | 0 | Hoy no. | silencio

## LT02 | 10:40 | Aparcamiento del salón parroquial
[si:confeso_grupo] Nadie dijo nada cuando terminaste. Hayley te sigue hasta el coche con los ojos rojos. —Tres años —dice—. Llevas tres años cargando eso tú solo.
[si:!confeso_grupo] Hayley te alcanza en el aparcamiento. —Esta mañana tampoco has dicho nada de verdad —dice, sin reproche.

—Sigo intentando entrar en la cuenta de mi hija —añade—. Pruebo contraseñas por la noche. Fechas, nombres de perros. Nada.

> «Algún día vas a entrar. Te lo prometo.» -> L001C | +0.25 | Prométele que entrará. | +promesa_hayley
> Decirle que hoy tienes mucho trabajo -> L001C | 0 | Despídete. Tienes trabajo. | canon
> Abrazarla -> L001C | 0 | Abrázala.

## L001C | 11:15 | Coche, frente a las oficinas de Smithereen
Tienes cinco minutos. Subes por el chat del número desconocido hasta el principio. Un mes de mensajes.

El primero es de hace treinta y dos días, a las 03:12 de la madrugada:

«Sabemos lo que mirabas a las 18:41 del 12 de marzo. Sabemos que nadie más lo sabe. Queremos ayudarte a que te escuchen».

Después, semanas de ayuda: los turnos de los guardias, el color de los gafetes, un manual de negociación en PDF, la dirección de una pastelería donde recoger una caja. Algunos mensajes vienen en minúsculas, como si los escribiera otra persona. Cada noche, una distinta.

> Escribir: «Estoy listo.» -> L001 | 0 | Escribe que estás listo. | canon
> Escribir: «No sé si puedo.» -> L001 | 0 | Escribe que no sabes si puedes. | +dudo
> Borrar el chat entero -> L001 | 0 | Borra el chat. | +borro_chat

## L001 | 11:20 | Coche, frente a las oficinas de Smithereen
Llevas tres semanas aparcando aquí. Conoces los turnos de los guardias, la hora a la que salen los de marketing a fumar, el color de los gafetes.

En el asiento del copiloto, tu teléfono. Arriba, la aplicación de viajes. Debajo, el chat con un número desconocido que lleva un mes ayudándote. Su último mensaje es de anoche:

«Mañana. El de la sudadera gris. Gafete azul».

[si:dudo] Hace cinco minutos le escribiste que no sabías si podías. La respuesta llegó en un segundo: «Por eso estamos aquí».

En la guantera hay una caja de pastelería. Dentro no hay ningún pastel.

Suena la aplicación: un chico con sudadera gris y gafete azul pide un viaje a Paddington.

> Aceptar el viaje -> L001B | 0 | Acepta el viaje. | canon
> Esperar a alguien que parezca más importante -> L003 | 0 | Espera a alguien más importante.
> Apagar la aplicación y volver a casa -> LF01 | +0.25 | Apaga la aplicación. Vete a casa.

## L001B | 11:24 | Coche, frente a las oficinas de Smithereen
@tiempo 10
El chico tarda un minuto en cruzar la calle. Abres la guantera. La caja de pastelería. Dentro, envuelta en un trapo de cocina, la pistola. Al lado, una cajita de balas.

No la has cargado nunca.

> Cargarla -> L002 | -0.5 | Cárgala. | canon
> Dejarla descargada -> L002 | +0.25 | Déjala descargada. | +pistola_vacia
> Cerrar la guantera sin tocar nada -> L002 | 0 | … | silencio +pistola_vacia

## L003 | 11:21 | Coche, frente a las oficinas de Smithereen
Sale una mujer con traje y gafete rojo. Se sube al coche negro de delante sin mirar a nadie.

El chico de la sudadera gris sigue en la acera, mirando su teléfono. Vuelve a pedir el viaje. Esta vez solo te lo ofrece a ti.

Un agente de tráfico se acerca a tu ventanilla.

> Aceptar el viaje del chico -> L001B | 0 | Acéptalo.
> Dar una vuelta a la manzana y seguir esperando -> L003B | 0 | Da una vuelta y espera.
> Irte -> LF01 | +0.25 | Vete.

## L003B | 11:23 | Coche, frente a las oficinas de Smithereen
Cuando vuelves, el chico sigue ahí. Te mira. Por un segundo tienes la sensación absurda de que te estaba esperando.

Tu teléfono vibra. Ya sabes lo que dice.

> Aceptar el viaje -> L001B | 0 | Acéptalo ya.
> Irte de verdad -> LF01 | +0.25 | Vete de verdad.

## LF01 | 11:35 | Carretera de vuelta a casa
@fallo L001
@liberacion
@costo Hayley Blackwood. Si Chris no lo hace, alguien tendrá que hacerlo; desde esa mañana, también ella recibe mensajes.
Por primera vez en un mes, el número te dice algo que no esperabas: que te vayas a casa. Le haces caso.

Conduces con las dos manos en el volante. En un semáforo abres la guantera, sacas la caja de pastelería y la dejas en una papelera, con todo lo que tiene dentro.

Llegas a casa. Te sientas en la cama. A las 12:10 te llega un mensaje, pero no es del número. Es de Hayley:

«Chris, me está escribiendo alguien que dice que te conoce».

> Reintentar -> L001 | 0 | — | reintento
> Dejarlo así -> LX01 | 0 | — | +no_reintento +lib_casa +sin_rehen

## LF05 | 11:40 | Estación de Paddington
@fallo L004
@liberacion
@costo Hayley Blackwood. Si Chris no lo hace, alguien tendrá que hacerlo; desde esa tarde, también ella recibe mensajes.
El número te dice que lo lleves a Paddington y te olvides de todo. Le haces caso.

Dejas a Jaden en la puerta de la estación. Te da las gracias y cinco estrellas en la aplicación. No sabe que en la guantera había una pistola para él.

A las 12:10 te escribe Hayley: «Chris, me está escribiendo alguien que dice que te conoce».

> Reintentar -> L004 | 0 | — | reintento
> Dejarlo así -> LX01 | 0 | — | +no_reintento +lib_paddington +sin_rehen

## L002 | 11:26 | Coche, rumbo a Paddington
El chico se sube detrás. Se llama Jaden, según la aplicación. Habla deprisa, como la gente que todavía no se ha acostumbrado a un trabajo.

—Uf, perdona. Llevo desde las siete. Primer mes.

> Preguntarle en qué trabaja -> L004 | 0 | Pregúntale en qué trabaja.
> Poner la radio -> L005 | 0 | Pon la radio.
> No decir nada -> L006 | 0 | No digas nada. | canon silencio

## L004 | 11:30 | Coche, rumbo a Paddington
—¿Yo? Soy becario —se ríe—. Ni siquiera tengo mesa. Me siento donde hay sitio.

Becario. Un mes planeándolo, y el número te ha mandado a un becario.

> Seguir con el plan de todos modos -> L006 | -0.5 | Sigue con el plan. | +sabe_becario
> Pedirle ayuda: «¿Podrías conseguirme el teléfono de Billy Bauer?» -> L009 | +0.25 | Pídele ayuda. Sin pistola. | +sabe_becario
> Llevarlo a Paddington y olvidarlo todo -> LF05 | +0.25 | Llévalo a su destino. Olvídalo todo.

## L005 | 11:30 | Coche, rumbo a Paddington
La radio habla de lo de siempre hoy: la princesa, el primer ministro, el cerdo, las cuatro de la tarde.

—Qué locura —dice Jaden—. A las cuatro todo el país va a estar mirando lo mismo.

Todo el país mirando lo mismo. Nadie mirando otra cosa.

> Preguntarle qué haría él en el lugar del primer ministro -> L006 | 0 | Pregúntale qué haría él. | +jaden_vinculo
> Apagar la radio -> L006 | 0 | Apaga la radio.

## L006 | 11:40 | Carretera secundaria
[si:jaden_vinculo] —¿Yo? —dijo Jaden hace un momento—. Lo que me dijeran que hiciera, supongo.

Te sales de la ruta. Jaden levanta la vista del teléfono.

—Eh… ¿no era por la A40?

> Sacar la pistola de la guantera -> L007 | 0 | Saca la pistola. | canon
> Decirle la verdad sin sacarla -> L009 | +0.25 | Dile la verdad. Sin pistola.
> Seguir conduciendo sin contestar -> L008 | 0 | … | silencio

## L007 | 11:42 | Arcén de una carretera secundaria
La pistola pesa más de lo que recordabas. Jaden levanta las manos. Le atas las muñecas con cinta americana y le pones una bolsa de tela en la cabeza, como habías ensayado con un cojín.

—¿Cuál es tu cargo en Smithereen? —le preguntas.

—Soy… soy becario.

[si:sabe_becario] Ya lo sabías. Lo has hecho igual.

> Gritarle -> L010 | -0.25 | Grítale. | canon
> Reírte de ti mismo -> L010 | 0 | Ríete.
> Quitarle la bolsa: «No eres tú. Lo siento.» -> L010 | +0.25 | Quítale la bolsa. Pídele perdón. | +jaden_vinculo

## L008 | 11:41 | Semáforo en rojo, Hillingdon
Jaden tira de la manija. El seguro infantil está puesto. Golpea la ventanilla.

—¡¿Qué haces?! ¡Déjame salir!

Un hombre en la parada del autobús se gira a mirar.

> Sacar la pistola ahora -> L007 | 0 | Saca la pistola.
> Quitar el seguro y dejarlo ir -> LF04 | +0.25 | Déjalo salir.
> Hablarle: «No te voy a hacer daño. Necesito ayuda.» -> L009 | 0 | Háblale.

## LF04 | 11:42 | Semáforo en rojo, Hillingdon
@fallo L006
@liberacion
@costo Jaden Tommins. Se fue corriendo con la cara de Chris grabada en la cabeza; desde esa tarde, el número le pide a él lo que ya no puede pedirle a Chris.
Quitas el seguro. Jaden sale corriendo entre los coches sin mirar atrás.

El semáforo se pone en verde. Detrás de ti, alguien pita.

El número te ha dicho que lo dejes ir. Es la primera orden del mes que te quita un peso de encima. Te quedas ahí, en verde, hasta que dejan de pitar.

> Reintentar -> L006 | 0 | — | reintento
> Dejarlo así -> LX01 | 0 | — | +no_reintento +lib_semaforo +sin_rehen

## L009 | 11:43 | Arcén de una carretera secundaria
Paras. No sacas nada de la guantera.

—Necesito hablar con Billy Bauer. Cinco minutos. No te voy a hacer daño.

Jaden te mira como se mira a un loco. Le vibra el teléfono. Lo lee. Algo en su cara cambia.

—Vale —dice—. Te ayudo.

> Preguntarle qué le acaban de escribir -> L040 | 0 | Pregúntale qué le han escrito.
> Darle las gracias y arrancar -> L041 | 0 | Dale las gracias. Arranca.
> No fiarte y sacar la pistola de todos modos -> L007 | -0.5 | No te fíes. Saca la pistola.

## L010 | 12:05 | A40, dirección oeste
@tiempo 8
Una patrulla se pone a tu altura en un semáforo. La agente del copiloto ve a Jaden en el asiento de atrás. Ve la cinta en sus muñecas. Te mira a los ojos.

Las luces se encienden.

> Acelerar -> L011 | 0 | Acelera. | canon silencio
> Parar y entregarte -> LE02 | +0.25 | Para. Entrégate.
> Bajar con Jaden delante, como escudo -> L013 | -1 | Usa a Jaden de escudo.

## L011 | 12:09 | Camino rural, Hertfordshire
@tiempo 8
Vas a ciento diez por un camino de una sola dirección. Al salir de una curva, dos adolescentes en bicicleta ocupan el carril.

> Volantazo hacia el campo -> L014 | 0 | Esquívalos. | canon
> No frenar -> L012 | -1 | No frenes.
> Soltar el volante -> L012 | -0.5 | … | silencio

## L012 | 12:09 | Camino rural, Hertfordshire
@tiempo 10
Por primera vez en un mes, no haces lo que dice el teléfono. Das el volantazo tarde, demasiado tarde.

El retrovisor te enseña una bicicleta en la cuneta y una chica en el suelo que no se levanta.

> Parar a ayudarla -> L012B | +0.5 | Para. Ayúdala.
> Seguir hacia el campo -> L014 | -0.5 | Sigue. | silencio
> Llamar a una ambulancia sin parar -> L014 | 0 | Llama a una ambulancia. No pares.

## L012B | 12:11 | Cuneta del camino rural
Te arrodillas junto a la chica. Respira. Tiene la pierna rota y te mira con más miedo que dolor. Su amigo te graba con el teléfono.

Detrás de ti, el coche con la puerta abierta. Dentro, Jaden con una bolsa en la cabeza. A lo lejos, las sirenas.

> Quedarte con ella hasta que llegue la ambulancia -> LE15 | +0.25 | Quédate con ella.
> Volver al coche -> L014 | 0 | Vuelve al coche.

## L013 | 12:07 | Arcén de la A40
Abres la puerta de atrás y sacas a Jaden con la bolsa todavía en la cabeza. Lo pones delante de ti. La pistola, contra su espalda.

La agente joven no dispara. Te grita algo. Tú te das cuenta, de golpe, de lo que estás haciendo.

> Volver al coche y huir -> L011 | 0 | Vuelve al coche. Huye.
> Soltarlo y entregarte -> LE02 | +0.25 | Suéltalo. Entrégate.

## L014 | 12:12 | Coche, en mitad de un campo de trigo
@tiempo 15
El coche se ha quedado clavado en mitad de un campo de trigo. El motor no arranca. Por el retrovisor ves llegar una patrulla, luego otra, luego cuatro.

Jaden respira dentro de la bolsa como un animal.

Ahora o nunca.

> Mandar a su jefe una foto de Jaden con la pistola en la cabeza -> L015 | 0 | Manda la foto a su jefe. | canon silencio +foto_enviada
> Abrir un directo con el teléfono de Jaden -> L060 | 0 | Abre un directo.
> Quitarle la bolsa y hablar con él primero -> L050 | +0.25 | Quítale la bolsa. Habla con él.

<!-- ============================ RUTA E · EMPRESA ============================ -->

## L015 | 12:20 | Coche, en mitad del campo
[si:foto_enviada] La foto llega a Londres. De Londres pasa a California, donde son las cuatro de la madrugada.
[si:!foto_enviada] Llamas a la centralita de Smithereen con el teléfono de Jaden y dices quién eres y a quién llevas en el asiento de atrás. De Londres pasa a California, donde son las cuatro de la madrugada.

A las 12:20 suena el teléfono de Jaden.

—Me llamo Penelope Wu. Soy la directora de operaciones de Smithereen. Billy está en un retiro de silencio de diez días, en Utah. No tiene teléfono. Nadie puede llamarle.

> «Despiértenlo.» -> L016 | 0 | Que lo despierten. | canon
> Contarle por qué necesitas hablar con él -> L017 | 0 | Cuéntale por qué.
> «Tiene una hora o lo mato.» -> L016 | -0.5 | Dale una hora. Amenaza.

## L016 | 12:40 | Coche, en mitad del campo
Una mujer con chaleco antibalas y megáfono se presenta: superintendente Linda Grace. Tiene la voz de alguien que no ha levantado la voz nunca.

—Christopher. Nadie tiene que salir herido hoy.

Jaden lleva veinte minutos sin decir nada.

> Hablar con ella por la ventanilla -> L016B | 0 | Habla con ella.
> Ignorarla -> L016B | 0 | Ignórala. | canon silencio
> Pedirle una botella de agua para Jaden -> L016B | 0 | Pide agua para Jaden. | +agua

## L016B | 12:50 | Coche, en mitad del campo
—Christopher —dice Grace—, necesito ver que el chico está bien. Acércalo a la ventanilla. Diez segundos.

Al otro lado del trigo, entre las patrullas, hay hombres tumbados con algo largo apoyado en el suelo.

> Acercar a Jaden a la ventanilla -> L018 | +0.25 | Enséñales a Jaden.
> «No. Confíe en mí.» -> L018 | 0 | Niégate. | canon
> Dejar que Jaden vaya solo por la botella de agua -> L018 | +0.25 | Deja que vaya por el agua. | si:k>=3.5 +jaden_volvio
> Dejar que Jaden hable con ella por teléfono -> L018 | 0 | Que hable Jaden con ella.

## L017 | 12:24 | Coche, en mitad del campo
Penelope escucha. Luego te lee tu propia vida.

—Christopher Gillhaney. Cuarenta y un años. Profesor de lengua hasta hace tres. Su prometida, Tamsin, murió en un accidente de tráfico. Usted conducía.

Hace dos minutos no sabía tu nombre. Ahora sabe más que la policía.

—¿Cómo…?

—Usted lleva once años usando nuestra aplicación, Christopher.

> «Entonces ya sabe por qué.» -> L019X | 0 | Dile que ya sabe por qué.
> Colgarle -> L016 | 0 | Cuélgale.

## L019X | 12:30 | Coche, en mitad del campo
—Lo sé —dice Penelope—. Y le propongo algo. Deje ir al chico y le damos lo que quiera. Un abogado. Dinero. La contraseña de una cuenta de Persona, si es eso. Todo, excepto a Billy.

Tu teléfono vibra.

> Aceptar: Jaden a cambio de la contraseña de Hayley -> LE16 | 0 | Acepta el trato.
> «Solo Billy.» -> L016 | 0 | Solo Billy. | canon
> Preguntarle cómo sabe lo de la contraseña -> L019Y | 0 | Pregúntale cómo lo sabe.

## L019Y | 12:32 | Coche, en mitad del campo
—Hayley Blackwood le ha escrito diecisiete veces en la última hora —dice Penelope—. Lo vemos todo, Christopher. También vemos que lleva un mes hablando con un número que no está en nuestros registros. Alguien le está diciendo qué hacer.

[si:borro_chat] —Borró el chat a las 11:16 —añade—. Nosotros no borramos nada.

Te quedas helado. Es la primera persona en todo el día que dice eso en voz alta.

> «Ese número es el único que me ha escuchado.» -> L016 | 0 | Defiende al número.
> «No sé de qué me habla.» -> L016 | 0 | Niégalo. | silencio
> «¿Quién es?» -> L019Z | 0 | Pregúntale quién es.

## L019Z | 12:34 | Coche, en mitad del campo
—No lo sabemos —dice Penelope—. No aparece en ninguna red. Reenvíenos el chat completo y nuestros ingenieros lo rastrearán en una hora. Billy confía en ellos más que en la policía.

> Reenviarle el chat -> L016 | +0.25 | Reenvíale el chat. | +chat_smithereen
> «No.» -> L016 | 0 | Niégate. | silencio
> «Primero que llame Billy.» -> L016 | 0 | Que primero llame Billy.

## L018 | 13:10 | Coche, en mitad del campo
[si:agua] Grace deja una botella de agua a veinte metros del coche. No vas a buscarla. Jaden la mira como si fuera el mar.

[si:jaden_volvio] Jaden fue por el agua con las manos atadas. Grace le gritó que corriera hacia ellos. Volvió al coche. No sabes por qué. Él tampoco.

—Tengo que mear —dice Jaden—. Perdona. Llevo tres horas.

> Dejarlo salir del coche, a punta de pistola -> L019 | 0 | Déjalo salir. Vigílalo. | canon
> Que se aguante -> L019 | -0.5 | Que se aguante.
> Preguntarle por su vida para que piense en otra cosa -> L018B | +0.25 | Pregúntale por su vida.

## L018B | 13:15 | Coche, en mitad del campo
—Mi madre vive en Croydon —dice Jaden—. Cree que trabajo en algo importante. Le he dicho que me sentaban cerca de los jefes. —Se ríe sin ganas—. Me siento junto a la impresora.

Te recuerda a alguien. A un alumno de hace años que se quedaba al final de la clase para preguntar cosas que no venían en el examen.

> Contarle que eras profesor -> L018C | +0.25 | Cuéntale que eras profesor. | +jaden_vinculo
> No contarle nada de ti -> L019 | 0 | No le cuentes nada. | silencio

## L018C | 13:18 | Coche, en mitad del campo
—¿Qué enseñabas?

—Lengua.

—¿Y por qué lo dejaste?

Nadie te lo había preguntado en tres años. Ni siquiera en el grupo.

> Contarle lo de Tamsin, toda la verdad -> L019 | +0.25 | Cuéntale lo de Tamsin. | +jaden_sabe_tamsin
> «Me cansé.» -> L019 | 0 | Dile que te cansaste.
> No contestar -> L019 | 0 | No contestes. | silencio

## L019 | 13:30 | Coche, en mitad del campo
Suena otra vez el teléfono de Jaden. Una voz de hombre, amable, sin prisa.

—Chris, me llamo David. ¿Te importa si te llamo Chris? Solo quiero entender qué necesitas.

Reconoces la técnica. Leíste el mismo manual de negociación que él, durante tres semanas, en la biblioteca.

> Seguirle el juego -> L020 | 0 | Síguele el juego.
> Desmontarle las técnicas una por una -> L020 | 0 | Desmonta sus técnicas. | canon +gilkes_fuera
> Colgarle -> L020 | 0 | Cuélgale. | silencio

## L020 | 13:50 | Coche, en mitad del campo
[si:gilkes_fuera] El negociador se rinde a los diez minutos. Te deja hablando solo.

Tu propio teléfono suena. Es Hayley.

> Contestar -> L021 | 0 | Contesta a Hayley.
> No contestar -> L022 | 0 | No contestes. | canon silencio

## L021 | 13:52 | Coche, en mitad del campo
—Chris. Estás en la tele. —Hayley respira rápido, como si hubiera corrido—. Lo que sea que quieras conseguir no vale la vida de ese chico.

[si:confeso_grupo] —Esta mañana dijiste la verdad delante de todos —añade—. Ya lo has hecho una vez. No necesitas una pistola para hacerlo otra.

> Prometerle que conseguirás la contraseña de su hija -> L021G | 0 | Prométele la contraseña. | +promesa_hayley +promesa_hayley_llamada
> Decirle que venga -> L021G | 0 | Pídele que venga. | +hayley_viene
> Colgar -> L022 | -0.5 | Cuélgale.

## L021G | 13:55 | Coche, en mitad del campo
—Chris, otra cosa. —Hayley baja la voz—. ¿Alguien te está diciendo lo que tienes que hacer? Mi hija… la última semana me dijo que alguien le escribía. Pensé que era una chica del instituto.

> Contarle lo del número desconocido -> L021B | +0.25 | Cuéntale lo del número. | +hayley_sabe_numero
> «Nadie me dice nada.» -> L021B | 0 | Niégalo.
> Quedarte callado -> L021B | 0 | … | silencio

## L021B | 14:30 | Coche, en mitad del campo
@ir L021C si:hayley_viene
@ir L022
[si:promesa_hayley_llamada] Hayley se queda callada un momento. —No te pedí eso —dice—. Nunca te pedí eso. —Y cuelga.

## L021C | 14:30 | Cordón policial, borde del campo
Media hora después, Hayley está en el cordón policial con el abrigo mal abrochado. Grace la deja usar el megáfono.

—Chris. Soy yo.

Jaden levanta la cabeza.

> Pedirle que se acerque al coche -> L021D | 0 | Pídele que se acerque.
> Pedirle a Grace que se la lleve de ahí -> L022 | 0 | Que se la lleven.
> Escucharla sin hacer nada -> L022 | 0 | Escúchala. | silencio

## L021D | 14:38 | Coche, en mitad del campo
@tiempo 15
Grace tarda once minutos en permitirlo. Hayley camina por el trigo despacio, con las manos a la vista, y se agacha junto a tu ventanilla.

—Dame la pistola, Chris —dice—. Yo se la llevo. Nadie tiene que disparar a nadie.

> Darle la pistola -> LE17 | +0.5 | Dale la pistola.
> «Todavía no. Billy no ha llamado.» -> L022 | 0 | Todavía no. | silencio
> Pedirle que se suba al coche -> L021E | -1 | Que se suba al coche.

## L021E | 14:40 | Coche, en mitad del campo
@ir L022
Hayley te mira con una pena que no te esperabas. No se sube.

—No me vas a usar a mí también —dice. Se levanta y vuelve al cordón con las manos en alto.

Por los altavoces de la policía oyes a Grace ordenar que nadie dispare.

## L022 | 14:45 | Coche, en mitad del campo
Jaden mira la pistola. Tiene los labios agrietados.

—¿Es de verdad?

> «No. Es falsa.» -> L023 | 0 | Dile que es falsa. | canon +mentira_falsa
> «Sí. Está cargada.» -> L023 | 0 | Dile que está cargada.
> No contestar -> L023 | 0 | No contestes. | silencio
> Disparar al suelo para que sepan que va en serio -> L023 | -1 | Dispara al suelo. | si:k<=1.4&!pistola_vacia +disparo_suelo

## L023 | 14:50 | Coche, en mitad del campo
[si:mentira_falsa] Los agentes del cordón cambian de postura. Alguien con un micrófono direccional lo ha oído. Dos curiosos lo han oído también y ya lo han publicado: «es falsa jaja».

[si:disparo_suelo] El disparo levanta tierra junto a la rueda. En el cordón alguien grita «¡disparos!» y veinte armas cambian de sitio.

Penelope vuelve a llamar.

—Billy ha salido del retiro. Está bajando de la montaña. Está decidiendo si le llama. Hay agentes del FBI con él diciéndole que no.

> Esperar -> L030P | 0 | Espera.
> Dar un ultimátum: cinco minutos -> L025 | 0 | Cinco minutos o disparas. | canon
> Dejar que Jaden llame a su madre mientras tanto -> L026 | +0.25 | Deja que Jaden llame a su madre.

## L030P | 15:00 | Coche, en mitad del campo
Penelope otra vez.

—Hay alguien que quiere hablar con usted. Ha llamado a la línea de la policía y no cuelga. Dice que se llama Margaret Pike.

La madre de Daniel Pike. El hombre que lleva tres años en la cárcel por la muerte de Tamsin.

> Hablar con ella -> L030Q | 0 | Habla con ella.
> «No.» -> L024 | 0 | Niégate. | silencio

## L030Q | 15:03 | Coche, en mitad del campo
@tiempo 15
—Señor Gillhaney —dice una voz de mujer mayor, muy educada—. Mi hijo iba bebido, lo sé. Nunca lo he negado. Pero él jura que fue usted quien cruzó la línea primero. Lleva tres años jurándolo. ¿Usted sabe algo?

> «Su hijo dice la verdad.» -> L024 | +0.5 | Dile que su hijo dice la verdad. | +confeso_pike_madre
> «Lo siento. No sé nada.» -> L024 | -0.5 | Miéntele.
> Colgar -> L024 | 0 | … | silencio

## L024 | 15:30 | Coche, en mitad del campo
Pasa una hora. El trigo se mueve. Un helicóptero de una cadena de televisión da vueltas encima de vosotros.

—¿Me vas a matar? —pregunta Jaden.

[si:k>=3.5] Lo pregunta como quien ya sabe la respuesta y solo quiere oírla.
[si:k<=1.4] Lo pregunta sin mirarte.

> «No.» -> L025B | +0.25 | Dile que no. | +jaden_vinculo
> «Depende de él.» -> L025B | -0.5 | Dile que depende de Billy.
> No contestar -> L025B | 0 | No contestes. | silencio

## L025B | 15:40 | Coche, en mitad del campo
Grace, por el megáfono, ya no suena tranquila.

—Christopher. Tengo francotiradores. No quiero usarlos. Ayúdame a no usarlos.

> «Que se vayan.» -> L025 | 0 | Que se vayan los francotiradores.
> «Que miren bien antes de disparar.» -> L025 | 0 | Que miren bien.
> Sacar la mano abierta por la ventanilla -> L025 | +0.25 | Saca la mano abierta. | +mano_fuera

## L025 | 15:50 | Coche, en mitad del campo
@tiempo 15
Le dices a Penelope que Billy tiene cinco minutos. Si no llama, disparas.

En la furgoneta de la policía, una pantalla pequeña muestra una cuenta atrás que no tiene nada que ver contigo: diez minutos para las cuatro, para el primer ministro.

> Contar los minutos en voz alta -> L027 | 0 | Cuenta los minutos en voz alta. | canon silencio
> Apuntar a Jaden -> L027 | -0.5 | Apunta a Jaden.
> Apuntarte a ti mismo -> L027 | 0 | Apúntate a ti mismo. | +apunto_cabeza

## L026 | 15:05 | Coche, en mitad del campo
Le das a Jaden su teléfono. Marca con los dedos torpes.

—Mamá. Mamá, estoy bien. No, no mires la tele. Mamá…

Le oyes mentirle a su madre para que no sufra. Lo hace mejor que tú.

> Dejarle terminar -> L026B | +0.25 | Déjale terminar. | +jaden_vinculo
> Quitarle el teléfono -> L024 | -0.5 | Quítale el teléfono.

## L026B | 15:08 | Coche, en mitad del campo
—Mi madre quiere hablar contigo —dice Jaden, y te tiende el teléfono con las muñecas atadas.

> Coger el teléfono -> L026C | 0 | Coge el teléfono.
> «No.» -> L024 | 0 | Niégate. | silencio

## L026C | 15:09 | Coche, en mitad del campo
—¿Es usted? —dice una mujer—. Me llamo Grace, como la policía. Mi hijo es lo único que tengo. Lo que sea que le hayan hecho a usted, él no lo hizo.

> «Lo sé. Se lo voy a devolver.» -> L024 | +0.25 | Prométele que se lo devolverás. | +promesa_madre_jaden
> Colgar -> L024 | 0 | Cuelga. | silencio

## L027 | 15:56 | Coche, en mitad del campo
El teléfono de Jaden suena. Un número de Estados Unidos.

—Soy Billy.

Tiene la voz de alguien que lleva una semana sin hablar. Detrás de él, viento.

[si:chat_smithereen] —Leí tu chat con ese número en el coche —dice—. Te llevan un mes preparando para esto, Chris. ¿Lo sabías?

> Contarle la verdad del accidente -> L028 | 0 | Cuéntale la verdad del accidente. | canon
> Acusarlo sin contar lo tuyo -> L029 | 0 | Acúsalo. No cuentes lo tuyo.
> Exigirle que diga en público que su aplicación mata -> L029B | 0 | Exígele que lo diga en público.

## L028 | 16:00 | Coche, en mitad del campo
—Estaba mirando tu aplicación —dices—. Una notificación. Un like. Era un perro. Por mirar un perro, me salté la línea. El otro iba borracho, sí. Pero el que iba mirando el teléfono era yo.

[si:confeso_grupo] Lo dijiste una vez esta mañana, en una sala con sillas de plástico. Esta vez te tiembla menos la voz.

Silencio al otro lado. Luego:

—Lo siento —dice Billy—. Hace tiempo que quiero dejarlo. Esto ya no es lo que…

En la furgoneta de la policía, la cuenta atrás llega a cero. Durante un segundo, todos los agentes del cordón miran hacia la pantalla.

> Pedirle la contraseña de la hija de Hayley -> L031 | 0 | Pídele la contraseña para Hayley. | canon +password_hayley
> Pedirle que saque de la cárcel a Daniel Pike, el otro conductor -> L032 | +0.5 | Pídele que saque a Pike de la cárcel.
> Despedirte -> L033 | 0 | Despídete.

## L029 | 16:01 | Coche, en mitad del campo
Billy escucha todo lo que tienes que decir de su aplicación. No te interrumpe ni una vez.

—¿Pero por qué yo, Chris? —pregunta al final—. ¿Qué te hizo a ti?

No puedes contestar sin contarlo.

> Contarlo -> L028 | +0.25 | Cuéntalo.
> Colgar -> L033 | 0 | Cuelga. | silencio

## L029B | 16:01 | Coche, en mitad del campo
—Si lo digo en público, mañana no seré director —dice Billy—. Y la aplicación seguirá exactamente igual sin mí. Lo sabes, ¿verdad?

> Insistir -> L033 | 0 | Insiste. | +billy_publico
> Dejarlo y contarle lo tuyo -> L028 | +0.25 | Déjalo. Cuéntale lo tuyo.

## L031 | 16:08 | Coche, en mitad del campo
Billy te lo promete. Le crees, y no sabes por qué.

Le dices a Jaden que puede irse. Le cortas la cinta de las muñecas.

> Abrirle la puerta -> L035 | +0.5 | Ábrele la puerta. | canon
> Pedirle que se quede un minuto más -> L036 | 0 | Pídele que se quede un minuto.

## L032 | 16:05 | Coche, en mitad del campo
—Tenéis los datos —dices—. Sabéis a qué hora exacta toqué la pantalla. Un segundo antes del choque. Eso saca a Pike de la cárcel.

Billy tarda en contestar.

—Puedo publicarlos. Pero te hundo a ti.

> «Publícalos.» -> L032B | +0.25 | Que los publique. | +pike
> «Déjalo estar.» -> L031 | 0 | Déjalo.

## L032B | 16:07 | Coche, en mitad del campo
—Lo haré —dice Billy—. Pero necesito que lo digas tú también, con tu nombre, para que nadie diga que lo inventamos.

> Decirlo al megáfono de la policía -> L031 | +0.25 | Dilo al megáfono.
> «Con los datos basta.» -> L031 | 0 | Que basten los datos.

## L033 | 16:10 | Coche, en mitad del campo
[si:billy_publico] Billy cuelga sin prometerte nada.
[si:!billy_publico] Cuelgas tú.

Te quedas mirando la pistola en tu regazo. Jaden la está mirando también.

> Soltar a Jaden -> L035 | +0.25 | Suéltalo.
> Darle la pistola a Jaden -> L037 | 0 | Dale la pistola a Jaden.
> Apuntarte a ti mismo -> L038 | 0 | Apúntate a ti mismo. | +apunto_cabeza
> Pedirle a Jaden que salga primero y grite que no disparen -> LE19 | +0.25 | Que salga Jaden primero. | si:k>=3.5

## L035 | 16:15 | Coche, en mitad del campo
@tiempo 8
Jaden se queda con la mano en la manija. Le vibra el teléfono. Lo mira. Te mira.

[si:apunto_cabeza] —No te lo hagas —dice.
[si:!apunto_cabeza] —Lo siento —dice.

Y se tira sobre la pistola.

> Soltar la pistola -> LE03 | +0.25 | Suéltala.
> Forcejear -> LE01 | 0 | Forcejea. | canon
> No hacer nada -> LE01 | 0 | … | silencio

## L036 | 16:12 | Coche, en mitad del campo
Jaden se queda. Miráis el trigo un rato, sin decir nada. El helicóptero se aleja: en algún lugar, algo importa más que vosotros.

A Jaden le vibra el teléfono. Una vez. Otra. Lo pone boca arriba sin querer y lo ves: «ahora. perdón».

El número que se lo manda es el mismo que te ha escrito a ti durante un mes.

> Enseñarle tu chat con el mismo número -> L036B | +0.25 | Enséñale tu chat.
> Decirle que no lo mire -> L035 | 0 | Que no lo mire.

## L036B | 16:13 | Coche, en mitad del campo
@tiempo 12
Jaden lee tu chat de arriba abajo, deprisa, con el suyo vibrando en la otra mano.

—Es el mismo —dice—. Nos ha juntado a propósito.

«ahora», insiste su teléfono.

> «Ponlo boca abajo.» -> LE10 | +0.25 | Que lo ponga boca abajo. | +jaden_vinculo
> «Haz lo que quieras.» -> L035 | 0 | Que haga lo que quiera.
> No decir nada -> L035 | 0 | … | silencio

## L037 | 16:12 | Coche, en mitad del campo
@ir LE04 si:jaden_vinculo
@ir LE05B si:pistola_vacia
@ir LE05
Le pones la pistola en las manos. Jaden la sostiene como si quemara.

Le vibra el teléfono. Lo lee. Te mira.

## L038 | 16:12 | Coche, en mitad del campo
@tiempo 8
Te pones el cañón bajo la barbilla. Está frío.

Jaden lee algo en su teléfono y se lanza hacia ti.

> Dejar que te la quite -> LE03 | +0.25 | Deja que te la quite.
> Forcejear -> LE01 | 0 | Forcejea.
> No hacer nada -> LE01 | 0 | … | silencio

<!-- ============================ RUTA J · JADEN ============================ -->

## L050 | 12:14 | Coche, en mitad del campo
Le quitas la bolsa. Jaden parpadea contra la luz.

—¿Qué quieres de mí? Soy becario. No conozco a nadie.

En su bolsillo, el teléfono vibra. Para. Vibra otra vez. Y otra.

> Coger su teléfono y leerlo -> L051 | -0.5 | Coge su teléfono. Léelo.
> Preguntarle quién le escribe tanto -> L051B | 0 | Pregúntale quién le escribe.
> Ignorarlo y llamar a Smithereen -> L015 | 0 | Ignóralo. Llama a Smithereen.

## L051B | 12:15 | Coche, en mitad del campo
—Mi madre —dice Jaden, demasiado rápido.

El teléfono vibra otra vez.

> Insistir -> L051 | 0 | Insiste.
> Creerle -> L015 | 0 | Créele. | silencio

## L051 | 12:16 | Coche, en mitad del campo
Número desconocido.

«11:24. sube al coche gris. no preguntes. perdón».
«SI LO HACES ENOJAR, PUBLICAMOS LO TUYO».
«haz lo que él diga. perdón».

Jaden se mira los zapatos.

—Me escriben desde hace un mes. Tienen… fotos mías. No quiero hablar de eso.

Sacas tu propio teléfono. Comparas los números.

Es el mismo.

> Enseñarle tus mensajes -> L052 | +0.25 | Enséñale tus mensajes.
> No decirle nada de ti -> L053 | 0 | No le digas nada de ti.

## L052 | 12:17 | Coche, en mitad del campo
Jaden lee tu chat de arriba abajo. Un mes. La pistola en la caja de pastelería. Su sudadera gris descrita la noche anterior.

—Nos ha juntado a propósito —dice—. ¿Para qué?

Ninguno de los dos lo sabe. Los dos teléfonos vibran a la vez.

> Tirar los dos teléfonos al trigo -> LF02 | +0.5 | Tira los dos teléfonos.
> Gritárselo a la policía por la ventanilla -> L054 | 0 | Grítaselo a la policía.
> Seguir con el plan, ahora juntos -> L055 | 0 | Seguid juntos. | +jaden_vinculo

## L053 | 12:17 | Coche, en mitad del campo
Él no sabe que a ti también te escriben. Tú sabes que a él le han dicho que te obedezca.

Es una ventaja. Es la única que tienes.

> Usarla: «Ya has leído lo que te dicen. Haz lo que yo diga.» -> L055 | -0.5 | Úsalo. Que te obedezca. | +manipulo
> Contarle la verdad -> L052 | +0.25 | Cuéntale la verdad.

## LF02 | 12:31 | Coche, en mitad del campo
@fallo L052
@liberacion
@costo Billy Bauer. Alguien tenía que ocupar el lugar de los dos teléfonos en el trigo; desde esa noche, también él recibe mensajes.
Por primera vez en un mes, el número te ordena lo que llevas todo el día queriendo hacer. Bajas la ventanilla y lanzas tu teléfono tan lejos como puedes. Jaden te mira un segundo y hace lo mismo con el suyo.

Desaparecen en el trigo. Siguen vibrando un rato, cada vez más lejos, como grillos.

Nadie te dice qué hacer. Jaden se ríe. Tú también. Ninguno de los dos sabe de qué.

> Reintentar -> L052 | 0 | — | reintento
> Dejarlo así -> LX01 | 0 | — | +no_reintento +lib_trigo

## L054 | 12:40 | Coche, en mitad del campo
—¡A los dos nos escribe el mismo número! —gritas por la ventanilla—. ¡Rastréenlo!

Grace no contesta. Pero alguien en el cordón tiene un teléfono levantado, grabando.

A las 13:05, Penelope llama.

—Lo hemos rastreado. No existe. La señal no sale de ninguna parte: rebota y se pierde.

A las 13:06 los dos teléfonos vibran a la vez. Es el mismo mensaje para los dos: «Os lo dijimos».

> Encender la radio -> LE09 | 0 | Enciende la radio.
> Abrazar a Jaden -> LE09 | +0.25 | Abraza a Jaden.

## L055 | 12:18 | Coche, en mitad del campo
—Si quieres que Billy te llame —dice Jaden—, tiene que parecer que me vas a matar de verdad. Hazme gritar.

Lo dice muy tranquilo. Demasiado tranquilo para alguien con cinta en las muñecas.

> Hacerlo: que Jaden actúe -> L055C | 0 | Que actúe.
> «No voy a fingir nada.» -> L015 | 0 | No finjas nada.
> Preguntarle qué fotos tienen de él -> L055B | 0 | Pregúntale qué fotos tienen.

## L055C | 14:30 | Coche, en mitad del campo
Jaden llora para la policía cuando toca, como un actor. Entre toma y toma, le vibra el teléfono: su madre. Diecinueve llamadas.

—Si contesto, me lo va a notar —dice—. Si no contesto, se muere de miedo.

> «Contesta. Dile la verdad.» -> L056 | +0.25 | Que conteste y diga la verdad. | +jaden_vinculo
> «No contestes.» -> L056 | 0 | Que no conteste. | silencio
> Contestar tú -> L056 | -0.5 | Contesta tú.

## L055B | 12:19 | Coche, en mitad del campo
Jaden tarda en contestar.

—Fotos que le mandé a alguien que creía que era una chica. Tenía diecinueve años. —Se encoge de hombros—. Lo de siempre. ¿Y tú?

Es tu turno.

> Contarle lo de Tamsin -> L056 | +0.25 | Cuéntale lo de Tamsin. | +jaden_vinculo
> «Lo mío es peor.» -> L056 | 0 | Dile que lo tuyo es peor.

## L056 | 15:56 | Coche, en mitad del campo
Jaden grita cuando hay que gritar. Llora cuando hay que llorar. A las 15:56, Billy llama.

—Soy Billy.

Jaden te mira: «Adelante».

> Confesarle lo del accidente -> L057 | 0 | Confiésaselo.
> Pedirle que rastree el número que os escribe a los dos -> L058 | 0 | Que rastree el número.

## L056B | 16:09 | Coche, en mitad del campo
@tiempo 12
El teléfono de Jaden vibra sobre su rodilla. «ahora. quítale la pistola. perdón».

—¿Y ahora qué? —susurra—. Si no lo hago, publican lo mío. Si lo hago, nos disparan.

> «Ponlo boca abajo.» -> LE10 | +0.25 | Que lo ponga boca abajo.
> «Haz lo que te digan.» -> L035 | -0.5 | Que haga lo que le digan.
> No decir nada -> L035 | 0 | … | silencio

## L057 | 16:08 | Coche, en mitad del campo
@ir L056B si:jaden_vinculo&!manipulo
@ir L035
Se lo cuentas todo. Billy escucha. Al final, solo dice: «Lo siento». Y luego, más bajo: «Lo sé. Lo vi en los registros hace una hora».

Cuelgas. El teléfono de Jaden vibra.

«ahora. quítale la pistola. perdón».

## L058 | 16:00 | Coche, en mitad del campo
—No puedo ver de dónde sale —dice Billy, despacio—. Nadie puede. Pero puedo hacer que ese número deje de existir en mi red. Ahora mismo.

> «Hazlo.» -> LF03 | +0.25 | Que lo haga.
> «No. Primero escúchame.» -> L057 | 0 | Que te escuche primero.

## LF03 | 16:02 | Coche, en mitad del campo
@fallo L056
@liberacion
@costo Billy Bauer. Cortó la línea; desde esa noche, también él recibe mensajes.
—Hecho —dice Billy.

Los dos teléfonos dejan de vibrar al mismo tiempo. Jaden se queda mirando el suyo como si se hubiera muerto alguien.

Por primera vez en un mes, el silencio es completo.

> Reintentar -> L056 | 0 | — | reintento
> Dejarlo así -> LX01 | 0 | — | +no_reintento +lib_billy

<!-- ============================ RUTA A · ALIADO ============================ -->

## L040 | 11:45 | Arcén de una carretera secundaria
—Mi madre —dice Jaden. Pone el teléfono boca abajo sobre la rodilla.

Mientes peor que él, piensas. Pero no mucho peor.

> Insistir: «Enséñamelo.» -> L048 | 0 | Insiste.
> Dejarlo estar -> L041 | 0 | Déjalo estar. | silencio

## L048 | 11:46 | Arcén de una carretera secundaria
Jaden duda. Luego le da la vuelta al teléfono.

Número desconocido. «sube al coche gris. no preguntes. perdón». «si te pide ayuda, ayúdale. perdón».

—Me escriben desde hace un mes —dice—. Tienen fotos mías. No me preguntes cuáles.

El número es el mismo que te escribe a ti.

> Enseñarle tu chat -> L041 | +0.25 | Enséñale tu chat. | +jaden_vinculo +sabe_mismo_numero
> No decirle nada -> L041 | 0 | No le digas nada. | silencio

## L041 | 12:00 | Cafetería de una gasolinera, Hillingdon
Os sentáis en una cafetería de gasolinera. Jaden pide un té y no se lo toma.

—Billy está en un retiro de silencio en Utah. Diez días sin teléfono. Solo lo despiertan si hay vidas en juego. —Le da vueltas a la taza—. Si quieres que te llame… tiene que parecer que mi vida está en juego.

En la tele de la cafetería, el primer ministro. Una cuenta atrás.

> «¿Me estás pidiendo que te secuestre?» -> L047 | 0 | Pregúntale si te pide que lo secuestres.
> Buscar otra forma: llamar a la prensa -> L043 | +0.25 | Llama a la prensa.
> «No. Vete a casa, Jaden.» -> LE11 | +0.25 | Dile que se vaya a casa. | +despidio_jaden +sin_rehen

## L047 | 12:05 | Cafetería de una gasolinera, Hillingdon
—Más o menos —dice Jaden. Mira la tele de la cafetería: el primer ministro, otra vez, una cuenta atrás—. Oye. ¿Tú lo harías? Lo del cerdo. Si fuera alguien que quieres.

> «Sí.» -> L042 | 0 | Di que sí.
> «No.» -> L042 | 0 | Di que no.
> «Ya hice algo peor.» -> L042 | +0.25 | Dile que ya hiciste algo peor. | +jaden_vinculo

## L042 | 12:10 | Cafetería de una gasolinera, Hillingdon
—De mentira —dice Jaden—. Lloro un poco, llamo a mi jefe, tú pones cara de loco. Billy llama. Te escucha. Nos vamos a casa.

Lo dice como quien describe una práctica de clase.

> Vaciar la pistola antes de empezar -> L044 | +0.25 | Vacía la pistola. | si:!pistola_vacia +pistola_vacia +jaden_vinculo
> Enseñarle que ya está vacía -> L044 | +0.25 | Enséñale que está vacía. | si:pistola_vacia +jaden_vinculo
> Dejarla cargada, por si acaso -> L044 | -0.5 | Déjala cargada. | si:!pistola_vacia
> Negarte -> L043 | 0 | Niégate.

## L043 | 12:20 | Cafetería de una gasolinera, Hillingdon
Llamas a tres periódicos. En el tercero te atiende una periodista con prisa.

—Hoy no —dice—. Hoy no hay sitio para nada que no sea el cerdo. Llámeme mañana.

Jaden se encoge de hombros: «Te lo dije».

> Rendirte por hoy -> LE11 | 0 | Ríndete por hoy. | +sin_rehen
> Hacerlo a la manera de Jaden -> L042 | 0 | Hazlo a su manera.

## L044 | 12:40 | Coche, en mitad de un campo de trigo
Jaden llama a su jefe llorando. Es tan convincente que te asustas. Veinte minutos después estáis rodeados: patrullas, una furgoneta negra, hombres con fusiles tumbados en el trigo.

Ellos no saben que es de mentira. Esa es la idea. Ese es el problema.

> Seguir con la farsa -> L045 | 0 | Sigue con la farsa.
> Salir con las manos en alto y explicarlo -> LE12 | +0.25 | Sal con las manos en alto.

## L045 | 15:56 | Coche, en mitad de un campo de trigo
A las 15:56, Billy llama.

—Soy Billy. ¿Chris?

Jaden asiente: «Ahora».

> Confesarle lo del accidente -> L046 | 0 | Confiésaselo.
> Confesarle que todo es un montaje -> L045B | +0.25 | Confiésale que es un montaje.

## L045B | 16:00 | Coche, en mitad de un campo de trigo
Billy se ríe, cansado.

—Lo sé. Lo vi en los datos de vuestros teléfonos hace una hora: los dos, en una cafetería de gasolinera, pidiendo un té. —Pausa—. Te he llamado igual. Si no te llamo, alguien va a morir de verdad. Siempre pasa.

> Confesarle lo del accidente -> L046 | 0 | Confiésale lo del accidente.
> Colgar y salir del coche -> LE12 | 0 | Cuelga. Sal del coche.

## L046 | 16:10 | Coche, en mitad de un campo de trigo
@tiempo 8
Le cuentas a Billy lo del accidente. Él escucha. Cuelgas.

Al teléfono de Jaden llega un mensaje. Lo lee. Ya no tiene cara de práctica de clase.

[si:sabe_mismo_numero] Es el mismo número. El vuestro.

—Me dicen que te quite la pistola —susurra—. Que lo vean todos.

> Dársela -> LE14 | 0 | Dásela.
> «No. Salimos juntos, con las manos en alto.» -> LE12 | +0.25 | Salid juntos, con las manos en alto.
> No hacer nada -> LE14 | 0 | … | silencio

<!-- ============================ RUTA D · DIRECTO ============================ -->

## L060 | 12:20 | Coche, en mitad del campo
Abres Smithereen en el teléfono de Jaden. «Iniciar directo». Le pones un título: ESCUCHADME.

40 espectadores. 600. 3.000. Los comentarios suben más rápido de lo que puedes leer: «¿es real?», «pobre chaval», «dispárale lol», «llamad a la policía», «¿esto es una peli?».

> Hablarle a la cámara de Tamsin -> L061 | +0.25 | Habla de Tamsin.
> Enfocar a Jaden -> L062 | -0.5 | Enfoca a Jaden.
> Leer los comentarios en voz alta -> L063 | 0 | Lee los comentarios.

## L061 | 12:35 | Coche, en mitad del campo
Hablas de Tamsin. De cómo se reía. De la carretera. No dices quién miraba el teléfono.

Los comentarios se ablandan. #EscuchadAChris es tendencia a las 12:50. Un millón de espectadores.

Penelope Wu llama al teléfono de Jaden mientras transmites.

—Corte el directo y Billy le llamará en privado. Se lo prometo.

> Cortar el directo a cambio de la llamada -> L016 | 0 | Corta el directo.
> «Que me llame aquí, delante de todos.» -> L069 | 0 | Que llame en directo.

## L062 | 12:35 | Coche, en mitad del campo
En cuanto Jaden aparece en el plano, los espectadores se multiplican por diez.

«que hable el rehén», «que llore», «a la pierna», «¿está atado de verdad?».

Jaden susurra: «Por favor».

> Apagar la cámara -> L016 | +0.25 | Apaga la cámara.
> Hacer lo que piden: que Jaden hable a la cámara -> L065 | -0.5 | Que Jaden hable a la cámara.
> Leer los comentarios -> L063 | 0 | Lee los comentarios.

## L063 | 12:45 | Coche, en mitad del campo
Lees en voz alta. Los insultos y los corazones suenan igual dichos por ti.

Uno se repite cada vez más: «hazlo a las 4 cuando todos estén viendo lo del primer ministro, así nadie te ve».

Otro, de una cuenta verificada: «Chris, soy Hayley. Por favor».

> Responderle a Hayley en directo -> L070 | +0.25 | Respóndele a Hayley.
> Seguir leyendo -> L066 | 0 | Sigue leyendo.
> Cerrar los comentarios -> L064 | 0 | Cierra los comentarios.

## L069 | 13:20 | Coche, en mitad del campo
Los comentarios cambian de tono de golpe: «A TU IZQUIERDA», «hay uno arrastrándose por el trigo», «chris cuidado lol», «policía a las 9».

Seis mil personas acaban de convertirse en tus vigías.

> Hacerles caso y apuntar por la ventanilla izquierda -> L064 | -0.5 | Apunta a la izquierda.
> Avisar al policía de que lo están viendo -> L064 | +0.25 | Avisa al policía.
> Ignorarlos -> L064 | 0 | Ignóralos. | silencio

## L070 | 13:00 | Coche, en mitad del campo
Hayley entra al directo por videollamada. Aparece en un recuadro, en su cocina, con la luz encendida a mediodía.

—Chris. Te está viendo medio mundo. Haz algo que no te dé vergüenza que vean.

> Pedirle perdón en directo -> L064 | +0.25 | Pídele perdón en directo. | +hayley_directo
> Cortarle la llamada -> L064 | -0.5 | Córtale.
> Pedirle que se quede conectada -> L064 | 0 | Que se quede conectada. | +hayley_directo

## L071 | 13:05 | Coche, en mitad del campo
El directo se congela. «Este contenido infringe nuestras normas». Smithereen ha cortado la señal.

Dos millones de personas esperan delante de una pantalla negra. Te queda tu propio teléfono, con el chat del número desconocido abierto. Si transmites desde él, se verá ese chat.

> Seguir en directo desde tu teléfono, con el chat a la vista -> LE18 | 0 | Sigue desde tu teléfono.
> Leer en voz alta los mensajes del número -> LE18 | +0.25 | Lee en voz alta los mensajes del número.
> Dejarlo así -> L018 | 0 | Déjalo así. | silencio

## L064 | 15:50 | Coche, en mitad del campo
Tres horas en directo. Seis millones de espectadores. Ningún agente se acerca al coche: hay drones de cuatro cadenas encima del campo y nadie quiere disparar en directo.

En Utah, alguien despierta a Billy Bauer porque el directo es lo más visto en la historia de su aplicación.

A las 15:50, Billy llama. Sale su nombre en pantalla. Seis millones de personas lo ven sonar.

—Soy Billy. Me está viendo todo el mundo, Chris.

> Confesar en directo lo del accidente -> L067 | +0.25 | Confiésalo en directo.
> Pedirle que confiese él, en directo -> L068 | 0 | Que confiese él en directo.
> Cortar el directo y hablar en privado -> L027 | 0 | Corta el directo. Habla en privado.

## L065 | 12:50 | Coche, en mitad del campo
Jaden mira a la cámara.

—Me llamo Jaden. Tengo veintitrés años. Mi madre se llama Grace, como la policía…

Empiezan a llegar regalos virtuales: rosas, coronas, diamantes. Smithereen los convierte en dinero. Cada vez que Jaden llora, llegan más.

> Parar -> L064 | +0.25 | Para esto.
> Dejar que siga -> L066 | -0.5 | Deja que siga.
> Pedir a los espectadores que paguen para que lo sueltes -> L066 | -1 | Pide dinero por soltarlo. | si:k<=1.4

## L066 | 13:00 | Coche, en mitad del campo
Los comentarios ya no preguntan. Ordenan. «que lo suelte», «que dispare», «que se rinda», «que baile». Aparece una encuesta que nadie ha creado.

Lo miras y entiendes algo que llevas un mes sin entender: llevas un mes haciendo lo que te dice una pantalla.

> Lanzar tu propia encuesta: «¿Lo suelto?» -> LE06 | -1 | Haz una encuesta: ¿lo sueltas?
> Cortar el directo y guardar el teléfono -> L018 | +0.25 | Corta el directo.
> Seguir -> L071 | 0 | Sigue. | silencio

## L067 | 15:55 | Coche, en mitad del campo
Lo cuentas todo. El perro. El like. La línea continua. Tamsin.

Billy dice que lo siente. Seis millones de personas lo oyen.

Luego el reloj marca las 16:00 y ves cómo el contador de espectadores se desploma: seis millones, dos, ochocientos mil, cuatrocientos mil. Se van a ver lo del primer ministro.

El último comentario antes de que el chat se quede quieto dice: «¿y?».

> Seguir hablando para los que quedan -> L067B | 0 | Sigue hablando.
> Apagar el directo -> LE07 | 0 | Apágalo. | +apago_directo

## L067B | 16:15 | Coche, en mitad del campo
A las 16:12 quedan cuarenta personas en el directo. A las 16:15, una. Su nombre de usuario es «ruth.c». La foto de perfil la conoces: es la madre de Tamsin.

No ha escrito nada en todo el día.

> Hablarle a ella -> LE07 | +0.25 | Háblale a ella. | +madre_tamsin
> Apagar el directo -> LE07 | 0 | Apágalo. | +apago_directo
> Esperar a que escriba algo -> LE07 | 0 | … | silencio

## L068 | 15:55 | Coche, en mitad del campo
Billy respira hondo.

—Sí —dice—. La diseñamos para que no pudierais soltarla. Equipos enteros dedicados a eso. Lo siento.

Seis millones de personas lo oyen. A las 16:00, cinco millones y medio se van a ver lo del primer ministro.

> Darle las gracias -> LE08 | +0.25 | Dale las gracias.
> «No basta.» -> LE08 | 0 | Dile que no basta. | +no_basta

<!-- ============================ FINALES ============================ -->

## LE01 | 16:16 | Coche, en mitad del campo
@fin Smithereens
@titular 16:16 — Disparos en el campo de Hertfordshire donde un conductor retenía a un empleado de Smithereen
Forcejeáis. La pistola entre los dos, el codo de Jaden en tu cara, sus dedos sobre los tuyos.

Grace da la orden. Los francotiradores disparan al coche.

No sabes cuál de los dos grita.

[si:pistola_vacia] La pistola estaba vacía. Nadie lo supo hasta que la policía la abrió.
[si:mano_fuera] Una hora antes habías sacado la mano abierta por la ventanilla. Grace lo dirá en la investigación.
[si:promesa_madre_jaden] Le prometiste a la madre de Jaden que se lo devolverías.

[si:password_hayley] A las 21:12, Hayley entra por fin en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».
[si:password_hayley&hayley_sabe_numero] Reconoce el número antes de abrir el primer mensaje. Es el mismo del que le habló Chris.
[si:pike] Esa noche, Smithereen publica los registros del accidente. Daniel Pike sale de la cárcel nueve días después.
[si:confeso_pike_madre&!pike] Margaret Pike grabó la llamada. Esa misma tarde se la entrega a un abogado.

Por todo el mundo, la gente mira la noticia en el teléfono. Luego sigue con lo suyo.

## LE02 | 12:08 | Arcén de la A40
@fin Sin llamada
@marca sin_rehen
@titular 12:08 — Detenido en la A40 un conductor que había secuestrado a un pasajero
Te tiras al suelo con las manos en la nuca. Te esposan sobre el asfalto caliente. Jaden llora dentro del coche y nadie le quita la bolsa durante un minuto que dura un año.

En comisaría nadie te pregunta por qué. Lo apuntan como «secuestro frustrado, motivación desconocida».

Billy Bauer termina su retiro de silencio cuatro días después sin saber que existes.

Tu teléfono está en una bolsa de pruebas. Vibra una última vez. Nadie lo mira.

## LE03 | 16:16 | Coche, en mitad del campo
@fin Manos vacías
@titular 16:16 — El secuestrador de Hertfordshire se entrega; el rehén, ileso
Sueltas la pistola. Jaden se queda con ella en la mano, temblando, sin saber qué hacer con lo que acaba de ganar.

En el cordón, Grace grita que nadie dispare. Por una vez, nadie dispara.

Te sacan del coche con la cara contra el trigo. Jaden sale detrás, con la pistola sujeta por el cañón, como se sujeta algo sucio.

[si:password_hayley] A las 21:12, Hayley entra por fin en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».
[si:password_hayley&hayley_sabe_numero] Reconoce el número antes de abrir el primer mensaje. Es el mismo del que le habló Chris.
[si:pike] Daniel Pike sale de la cárcel nueve días después. Te escribe una carta desde la calle. No la abres en un año.
[si:confeso_pike_madre&!pike] Margaret Pike grabó la llamada en la que le dijiste que su hijo decía la verdad. Daniel sale en primavera.

Por todo el mundo, la gente mira la noticia en el teléfono. Luego sigue con lo suyo.

## LE04 | 16:14 | Coche, en mitad del campo
@fin La pistola en el trigo
@titular 16:14 — Termina sin heridos el secuestro de Hertfordshire
Jaden te mira. Mira el teléfono. Baja la ventanilla y lanza la pistola al trigo, lejos, con un movimiento torpe de quien nunca ha lanzado nada.

Por primera vez en todo el día, Jaden no hace lo que le dice su teléfono.

Salís los dos con las manos en alto. Nadie dispara.

[si:jaden_sabe_tamsin] En la furgoneta, Jaden te dice que siente lo de Tamsin. Es el primero que lo dice sin que suene a fórmula.

En la furgoneta de la policía, Jaden te pregunta si alguien le estaba mirando. Le dices que todo el mundo. Te dice que no se refería a eso.

## LE05 | 16:14 | Coche, en mitad del campo
@fin Dispara
@titular 16:14 — Un becario de Smithereen mata a su secuestrador
Jaden lee el mensaje dos veces. Le tiemblan las manos y luego dejan de temblar.

Te apunta.

—Lo siento —dice—. Tienen mis fotos.

Por primera vez en todo el día, ves a alguien hacer lo que le dice su teléfono desde fuera, y entiendes cómo se te veía a ti.

El disparo suena dentro del coche como una puerta. Los francotiradores no llegan a disparar.

Esa noche, Jaden sale en todas las portadas: el becario que se liberó de su secuestrador. Nadie le pregunta qué le dijo su teléfono.

## LE05B | 16:14 | Coche, en mitad del campo
@fin Clic
@titular 16:14 — El rehén de Hertfordshire sale llorando del coche; el secuestrador, detenido
Jaden lee el mensaje dos veces. Te apunta a la cara. Aprieta.

Clic.

La pistola estaba vacía. La dejaste vacía tú, en la guantera, a las 11:24.

Jaden mira el arma como si le hubiera mentido. Luego se echa a llorar con la boca abierta, como un niño.

—Me dijeron que disparara —dice—. Me lo dijeron y lo he hecho.

Por primera vez en todo el día, ves desde fuera a alguien hacer lo que le dice su teléfono.

Los francotiradores no disparan: desde el cordón solo han visto a un rehén llorar. Salís los dos. A Jaden lo abrazan. A ti te tumban en el trigo. Ninguno de los dos le cuenta nunca a nadie lo del clic.

## LE18 | 14:06 | Coche, en mitad del campo
@fin Pantalla compartida
@titular 14:06 — El secuestrador de Hertfordshire publica los mensajes del número que lo guiaba
Dos millones de personas leen un mes de chat. «Sabemos lo que mirabas a las 18:41 del 12 de marzo». «Queremos ayudarte a que te escuchen». La dirección de una pastelería.

A las 14:06 el número cumple su amenaza: publica el registro de tu teléfono del día del accidente. Un toque en la pantalla un segundo antes del choque.

Por primera vez, el país no discute si eres un monstruo. Discute quién te escribía.

A las 14:30 sales del coche con las manos en alto. Jaden sale detrás. Nadie dispara: hay demasiada gente mirando.

Billy Bauer no llama nunca. Dos días después, Smithereen publica un comunicado: el número no existe en sus servidores. Nadie sabe si creérselo.

## LE19 | 16:12 | Campo de trigo
@fin Delante
@titular 16:12 — El rehén sale primero y pide que no disparen: el secuestro termina sin heridos
Jaden te mira mucho rato. Luego abre la puerta y sale primero, con las manos atadas en alto.

—¡No disparen! —grita hacia el cordón—. ¡No disparen, ya está, ya está!

Sales detrás de él con la pistola en el suelo del coche y las manos abiertas. Jaden camina despacio para que no lo adelantes, para que nadie tenga un ángulo limpio.

Nadie dispara. Le confiaste tu vida a un chico al que esta mañana metiste una bolsa en la cabeza. Él te confió la suya. Ninguno de los dos sabe explicarlo.

## LX01 | 16:00 | Tu casa
@fin Nadie llamó a nadie
@titular Ninguna noticia sobre Chris Gillhaney
No reintentas.

[si:lib_casa] Pasas el día en tu casa con las persianas bajadas. La caja de pastelería sigue en una papelera de Ealing.
[si:lib_paddington] Jaden llega a su oficina a las doce y cuarto. No sabe que hoy era su último día de algo.
[si:lib_semaforo] Jaden corre veinte calles sin mirar atrás y no le cuenta a nadie lo del coche. Esta noche no dormirá.
[si:lib_trigo] Los dos teléfonos se quedan en el trigo. A las cuatro, Jaden y tú salen del coche con las manos en alto y nadie dispara.
[si:lib_billy] Billy cortó la línea. A las cuatro, Jaden y tú salen del coche con las manos en alto y nadie dispara.

[si:lib_casa] A Hayley empiezan a escribirle a las 12:10.
[si:lib_paddington] A Hayley empiezan a escribirle a las 12:10.
[si:lib_semaforo] A Jaden empiezan a escribirle esa misma tarde. Ahora le piden a él lo que ya no pueden pedirte a ti.
[si:lib_trigo] Esa noche, en Utah, a Billy Bauer le vibra un teléfono que no tiene registrado.
[si:lib_billy] Esa noche, en Utah, a Billy Bauer le vibra un teléfono que no tiene registrado.

A las cuatro en punto, el último mensaje del día sale hacia un teléfono que ya nadie va a leer.

## LE06 | 13:40 | Coche, en mitad del campo
@fin La encuesta
@titular 13:40 — La policía abate al secuestrador de Hertfordshire en pleno directo
«¿Lo suelto?». Sí: 48 %. No: 52 %. Cuatro millones de votos en veinte minutos.

Te ríes. Jaden llora.

Abres la puerta igual. —Vete —le dices—. No les hagas caso.

Jaden corre por el trigo. Tú te quedas en el coche con el teléfono en la mano, transmitiendo un asiento vacío.

Cuando bajas del coche con el teléfono en alto para que vean que no es un arma, un agente ve un objeto negro en tu mano y dispara.

El video del asiento vacío tiene, al día siguiente, más reproducciones que el del primer ministro.

## LE07 | 16:20 | Coche, en mitad del campo
@fin Cambio de canal
@titular 16:20 — El secuestrador de Hertfordshire confiesa en directo y se entrega; casi nadie lo ve
[si:apago_directo] Apagas el directo. En el campo, de repente, solo se oye el viento.
[si:!apago_directo] Sigues hablando para cuatrocientas mil personas que no te escuchan. Luego para doscientas mil. Luego para una.
[si:hayley_directo] Hayley siguió conectada hasta el final.
[si:madre_tamsin] Le hablas a la madre de Tamsin durante once minutos. No escribe nada. Cuando sales del coche, sigue conectada.

A las 16:20 sales del coche con las manos en alto. Nadie dispara. Casi nadie mira.

[si:password_hayley] A las 21:12, Hayley entra en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».

En las noticias de la noche, tu confesión ocupa cuarenta segundos, después de lo del primer ministro.

## LE08 | 16:30 | Coche, en mitad del campo
@fin El fundador
@titular 15:55 — Billy Bauer admite en directo que Smithereen fue diseñada para enganchar
[si:no_basta] —No basta —le dices. Billy está de acuerdo. Eso tampoco basta.

Billy Bauer confesó en directo que su aplicación estaba diseñada para que nadie pudiera soltarla. Medio millón de personas lo vieron. El resto estaba mirando lo del primer ministro.

Al día siguiente, las acciones de Smithereen bajan un 3 %. A la semana, han subido un 5 %.

Te sacan del coche esposado. Jaden sale detrás, ileso, con la marca de la cinta en las muñecas.

## LE09 | 13:10 | Coche, en mitad del campo
@fin Los dos teléfonos
@titular 13:10 — Se filtran las fotos íntimas del rehén de Hertfordshire
A las 13:10, el número cumple su amenaza con los dos.

El registro de tu teléfono del día del accidente aparece en todas partes: un toque en la pantalla un segundo antes del choque. Las fotos de Jaden, también, pixeladas por las cadenas y sin pixelar en todo lo demás.

Salís del coche juntos. Nadie dispara. A esas alturas, no hace falta.

Daniel Pike sale de la cárcel once días después. Jaden no vuelve a Smithereen. Ni a ningún sitio donde la gente lo reconozca.

Nadie muere hoy en este campo. Por todo el mundo, la gente comenta las fotos de Jaden. Luego sigue con lo suyo.

## LE10 | 16:10 | Coche, en mitad del campo
@fin Boca abajo
@titular 16:10 — Secuestrador y rehén salen juntos del coche con las manos en alto
Jaden lee el mensaje. Te lo enseña. Luego pone el teléfono boca abajo sobre el salpicadero, despacio, como quien deja una carta sobre la mesa.

Por primera vez en todo el día, Jaden no hace lo que le dice su teléfono.

Tú pones el tuyo boca abajo a su lado.

Salís con las manos en alto. Nadie dispara. Los dos teléfonos se quedan vibrando sobre el salpicadero, uno junto al otro, sin que nadie los mire.

## LE11 | 16:00 | Cafetería de una gasolinera, Hillingdon
@fin Hoy no
@titular Ninguna noticia sobre Chris Gillhaney
[si:despidio_jaden] Jaden se va a casa. Tú te quedas en la cafetería con su té frío delante.
[si:despidio_jaden] A las cuatro, la cafetería entera se queda callada mirando la tele. Tú también.
[si:!despidio_jaden] A las cuatro, la cafetería entera se queda callada mirando la tele. Jaden y tú también.

Nadie secuestra a nadie. Billy Bauer termina su retiro cuatro días después sin saber que existes.

[si:!despidio_jaden] Al salir, Jaden te da su número de verdad. —Algún día —dice.

En el coche, la caja de pastelería sigue en la guantera. Tu teléfono vibra.

## LE12 | 16:05 | Campo de trigo
@fin Era de mentira
@titular 16:05 — El rehén de Hertfordshire asegura que el secuestro era falso; nadie le cree
Salís del coche con las manos en alto. Jaden grita que era de mentira, que fue idea suya. Nadie le cree. Un becario no se inventa un secuestro.

[si:pistola_vacia] La pistola estaba vacía. En el informe pone «cargada»: alguien encontró las balas en la guantera.

A ti te condenan por secuestro. A él lo despiden por estar en un coche que no era de la empresa.

Tu teléfono está en una bolsa de pruebas. Vibra una última vez.

## LE14 | 16:11 | Coche, en mitad de un campo de trigo
@fin De mentira
@titular 16:11 — Un becario desarma a su secuestrador ante las cámaras
Jaden te arranca la pistola de las manos como le han dicho, despacio, para que se vea bien desde los drones.

Los francotiradores ven a un secuestrador forcejeando con un rehén y disparan.

[si:pistola_vacia] La pistola estaba vacía. La vaciaste tú en una cafetería de gasolinera.

Esa noche, Jaden sale en todas las portadas: el becario que desarmó a su secuestrador. Solo él sabe que la idea fue suya.

## LE15 | 12:25 | Cuneta del camino rural
@fin El volantazo
@marca sin_rehen
@titular 12:25 — Un secuestrador se detiene a socorrer a una ciclista y es arrestado
Cuando llega la policía, estás de rodillas en la cuneta, sujetando la pierna de una chica de catorce años con tu cinturón. La pistola está en el asiento de atrás, junto a Jaden.

Te esposan sin que sueltes el cinturón hasta que llega la ambulancia.

El video del amigo de la chica da la vuelta al mundo: «el secuestrador que paró a ayudar». En los comentarios no se ponen de acuerdo sobre si eres un monstruo o un héroe.

Billy Bauer no sabrá nunca que existes.

## LE16 | 12:45 | Coche, en mitad del campo
@fin El trato
@titular 12:45 — Liberado el rehén de Hertfordshire tras una negociación con Smithereen
Sueltas a Jaden. Corre por el trigo hacia las patrullas sin mirar atrás.

A las 12:45, Penelope te manda por mensaje una contraseña de once caracteres. Se la reenvías a Hayley un segundo antes de que te esposen.

Billy Bauer termina su retiro sin saber que existes. Smithereen no pierde nada que no pueda permitirse.

A las 21:12, Hayley entra en la cuenta de su hija. Encuentra cientos de mensajes de un número desconocido. El último dice: «perdón».

## LE17 | 14:41 | Campo de trigo
@fin Hayley
@titular 14:41 — Una mujer saca la pistola del coche del secuestrador de Hertfordshire
Le das la pistola por la ventanilla, con la culata por delante. Hayley la coge con dos dedos.

Camina hacia el cordón con la pistola apuntando al suelo y la otra mano en alto. Cien metros de trigo. Nadie respira.

Nadie dispara.

[si:promesa_hayley] En la furgoneta de la policía, Hayley te dice que ya no quiere entrar en la cuenta de su hija. Que lo ha pensado: hay preguntas que es mejor no abrir.

Billy Bauer termina su retiro cuatro días después sin saber que existes. Jaden le cuenta a la policía que le pediste perdón dos veces.
