# Agente de reels @tiempofinancierok

Cuenta de Instagram nueva de juan (creada 2026-11-14, foto: el toro de Wall Street). Reels de ~60 s en castellano rioplatense con dos tipos de pieza:

1. **Historias de la bolsa** contadas en un minuto: casos reales (Madoff, GameStop, Newton y los Mares del Sur, Enron, Lehman, tulipanes, Buffett, Livermore, Long-Term Capital, FTX, YPF en Nueva York, el corralito...).
2. **La cuenta**: enseñanzas con números reales (100 USD por mes en el SPY durante 20 años, interés compuesto, el costo de no invertir, dólar colchón contra plazo fijo, cuánto rinde esperar, comisiones).

Meta: **2 reels por día**, publicados solos por Buffer cuando juan lo autorice. Hasta entonces, nada sale sin su ok.

## Reglas heredadas de @eltoroagro (no negociables)
- 60 s aprox. (55-75). Gancho en 2ª persona en la frase 1; mito roto o dato que choca en la frase 2.
- La imagen cambia cada 3-5 s; nada quieto más de 2-3 s. Alternar video real, foto de archivo y gráfico animado.
- Sin zoom excesivo ni cuadros cortados: la imagen se tiene que entender entera.
- No repetir clips ni fotos entre reels. Nada de tomas con subtítulos en inglés.
- Subtítulos palabra por palabra, carteles cortos en mayúscula, barra de progreso.
- **Cierre** (juan 2026-11-14, 19:19Z): SIN encuesta ni "Comentá 1 o 2" (juan: "si no podemos poner botones, no tiene ningún sentido"). El reel termina con la idea final ("Ya sabés X") y la placa de marca. El caption tampoco pide comentar 1 o 2.
- Portada diseñada (1080x1920, lo clave en el centro 1080x1440).
- Fuentes y créditos de todo video o foto de terceros en el caption.

## Reglas propias de esta cuenta
- **Voz: siempre gratis.** NUNCA Mauricio ni ElevenLabs. Voz elegida por juan: **Justo** (HeyGen gratis, voice_id 49d1050d0a764f1394587a6d2409ea80). Muestras (https://claude.ai/artifact/KFQYKBPJEAv61rQkDxAaZA).
- **Revisión financiera obligatoria**: cada guion pasa por el agente financiero (hilo "Agente financiero", cmsg_012iAc6VdP7eYJXjbazkX5KbADCKJgTiF33bho4iEiQ4Td; desde el 14/11 el hilo de IOL ya no revisa reels) antes de grabar. Revisa datos, fechas, cuentas y que la enseñanza tenga sentido. Si marca algo, se corrige antes de armar.
- Números calculados con datos reales (Yahoo con period1/period2, dividendos reinvertidos cuando corresponda) y con la fecha del cálculo en el guion.
- Nunca recomendar comprar o vender algo. Caption con: "Contenido educativo. No es recomendación de inversión. Rendimientos pasados no garantizan rendimientos futuros."
- Lo dudoso o atribuido se dice como tal ("se le atribuye", "según...").
- Vos, che, guita con moderación: argentino natural, no caricatura. Cifras dichas como se dicen ("ciento once mil dólares").
- Ángulo argentino cuando sume (CEDEAR, dólar colchón, plazo fijo, Merval), sin forzarlo.

## Flujo de cada reel
1. Idea de la lista (abajo) → guion en `guiones/tf-NN-tema.md` con texto, segmentos visuales, caption y fuentes.
2. Revisión del agente financiero → correcciones.
3. Voz gratis (Edge TTS o HeyGen free) con tiempos por palabra.
4. Armado con el motor del toro (`contenido/reels-stock/armar3.py`: voz + subtítulos + clips Pixabay/Mixkit + gráficos HTML) con la paleta de esta cuenta.
5. Video y portada al NAS (`nas:contenido/tiempofinanciero/`) y al repo `videos/tiempofinanciero/` (URL pública para Buffer).
6. juan lo ve y da ok → programado en Buffer (canal IG @tiempofinancierok, 2 por día).

## Publicación
- Buffer plan gratis: 3 canales (2 ocupados por @eltoroagro IG y TikTok; el tercero es para esta cuenta) y hasta 10 posts programados por canal (5 días de cola).
- Requisito: @tiempofinancierok como cuenta profesional (Creador o Empresa) y conectada en Buffer por juan.
- Metricool está al límite de cuentas hasta 2026-12-01.

## Identidad visual (propuesta)
- Fondo azul tinta #0B1426, bronce del toro #E8B64C, verde suba #2BD67B, rojo baja #FF5A5F, blanco #F4F6FA.
- Tipografías del toro disponibles: Anton / Bebas Neue para carteles, Montserrat para textos.

## Banco de 100 guiones (2026-11-15)
Ya están escritos los 100 guiones que no son de noticias: tf-01 a tf-34 y tf-37 a tf-102 en `guiones/` (tf-35 y tf-36 son de noticias). Los tf-37 a tf-102 están en borrador: cada uno trae una sección "Datos a verificar (juez)" y no se graba la voz hasta que el juez los apruebe. Orden de uso para el reel de las 19:00: primero los que ya tienen voz grabada, después los aprobados por el juez. Los que dependen de un precio o de un estado actual (YPF, Terra Luna, Microsoft, Apple, Buffett, Mt. Gox) se actualizan el día que se graban. No hace falta escribir más guiones de historia por día; solo sumar si aparece una idea mejor.

## Lista de ideas (ir sumando)
Historias: Madoff, GameStop 2021, Newton y los Mares del Sur (1720), tulipanes (1637), crack del 29, lunes negro 1987, Long-Term Capital (1998), burbuja puntocom, Enron, Lehman 2008, Jesse Livermore, Buffett compra Coca-Cola, Michael Burry y la gran apuesta, FTX y SBF, Archegos, Nick Leeson y la quiebra del Barings, Hetty Green, el corralito 2001, YPF en Nueva York, el Merval en dólares desde 2001.
La cuenta: 100 USD por mes en el SPY 20 años, 100 USD una vez en 1990, el costo de esperar 10 años para empezar, regla del 72, comisiones de 2% en 30 años, perderse los 10 mejores días, dólar colchón vs inflación de EE. UU., Apple vs iPhone (comprar la acción o el teléfono), Coca-Cola y sus dividendos, el Merval vs el SPY en dólares.

## Música y velocidad de la voz (juan 2026-11-14, 19:43Z)
- SIN música de fondo en los reels (rechazó la de los tres primeros y, después de escuchar opciones, eligió no poner). En el spec no va la clave `musica`.
- Voz 10 % más rápida que en los tres primeros reels: `"tempo": 1.21` (antes 1.1).

## Plan diario (juan 2026-11-14, 21:02Z)
Dos reels por día, todos los días:
1. **Reel de la noticia del día**, a las 10:00 de Buenos Aires: la noticia financiera o de negocios más relevante del día, verificada en 2 fuentes, máximo 58 s. El mismo reel se sube también a la historia (reemplaza a la placa de noticia).
2. **Reel de historia o enseñanza** (historias famosas, cuentas con números, cosas del mercado), a las 19:00: los guiones de la lista.
Las historias de precios siguen igual. La tarea diaria arranca 7:07 para llegar a las 10:00 con el aprobado del juez.

## Reel de noticias: prueba 1 contra 3, tono y diseño (juan 2026-11-14, 21:15Z)
- **Prueba**: un día 1 noticia, al otro día 3 noticias, alternando (2026-11-15 = una). Registro y métricas en `noticias-prueba.csv`. Con 5 de cada formato, decirle a juan cuál rinde más.
- **Tono**: contarlo distinto y con gracia, con vuelta de rosca. Abrir con un gancho: refrán, verso o comparación de la calle. Nada de tono de noticiero. El humor no cambia los hechos ni se burla de personas.
- **Diseño**: gráficos muy dinámicos, estética cuidada, imágenes en HD o Ultra HD. Encargado al hilo de diseño ("Probar diseños nuevos para reels"); lo que entregue va en `diseno/`.
- juan: "Dedicale": calidad antes que apuro.

## Diseño: look Matriz (juan 2026-11-15, 01:46Z)
juan eligió el estilo "Matriz" (negro, blanco y rojo, números en puntos, material real en blanco y negro) para TODA la cuenta: reels de noticia, de historia y los ya publicados, que se rehacen para que él los borre y los vuelva a subir. El motor arma en Matriz por defecto (ver motor/README.md). Los tres publicados (Madoff, SPY, Nvidia) los rehace el lab de diseño; republicar solo con ok de juan.

## Referencia que le gustó a juan (2026-11-15): @lacartabursatil, reel DfwoJDhqVlD
"Alguien apostó 8 millones contra Nvidia" (80 s, 1.785 me gusta el mismo día). Copia en NAS `tiempofinanciero/referencias/ig-DfwoJDhqVlD/`. Qué tomar (sin copiar el reel):
- Una sola historia con misterio en la primera frase ("nadie sabe quién es") y un número que crece (8 M a 196 M).
- Un mismo gráfico que acompaña todo el reel: la línea del precio vuelve una y otra vez con una marca nueva (la apuesta, el escándalo, la renuncia). No son placas sueltas.
- Cada concepto difícil se explica con una comparación de la vida ("un put es como un seguro") y una placa propia.
- Material real mínimo y puntual: logo de la empresa, tapa del diario, foto de la persona. El resto es gráfico.
- Cierra bajando el titular ("¿Sabía algo? No hay ninguna prueba") y el caption trae un bloque "Ojo con los titulares" con lo que no se puede afirmar, más las fuentes con fecha.
- Subtítulos chicos, en una línea, abajo; pantalla limpia.

## Tono picante (juan 2026-11-26)
juan pidió una vuelta de rosca: reels más atrevidos, con chistes y arranques un poco "border" y analogías picantes, siempre de finanzas y dentro de las normas de Instagram. Vale para todos los guiones nuevos (informativos y generales) desde hoy.

**Sí**
- Gancho que pica en la frase 1: analogías de la vida real con doble sentido leve. Ex, primera cita, boliche, resaca, suegra, tarjeta del viejo, dieta del lunes, el que "viene a tomar un mate" y se queda a cenar.
- Chicanas al mercado, a las empresas y a los gobiernos como instituciones. Ironía con el dólar, la inflación y Wall Street.
- Remate con moraleja canchera en vez de cierre de manual.
- Un chiste picante por reel, a lo sumo dos. El resto, datos firmes.
- Contadores (juez 1/12): que terminen al menos 1 s antes del cambio de escena.
- Warren Buffett murió el 2026-12-01 (juez 2/12): todo guion sobre él va en pasado y no se publica ningún chiste sobre él hasta el 2026-12-09 como mínimo (tf-50, tf-51, tf-54, tf-101: revisar antes de grabar).
- Variar las analogías (juez 28/11): no repetir la misma figura (ex, suegra, tarjeta del viejo) en reels de días seguidos ni dos veces en el mismo reel.

**No (normas de IG y reglas de la cuenta)**
- Nada sexual explícito, desnudos, insultos ni malas palabras fuertes.
- Nada de burlas por género, religión, origen, cuerpo, edad o discapacidad.
- Nada de drogas, armas ni violencia, ni como chiste.
- A las personas reales se las critica por lo que hicieron y está documentado, sin acusar de lo que no se probó.
- El chiste nunca cambia ni exagera un dato, ni se ríe de los que perdieron plata. No es recomendación.
- Sin emojis, sin música, sin encuesta, igual que siempre.

**Ejemplos**
- Chips (antes "cuanto más alto se sube, más dura es la caída"): "Los chips tuvieron el viernes que todos tuvimos alguna vez: arrancaron arriba de todo y terminaron abrazados al inodoro." Remate: "En la bolsa, como en el boliche, el que sube muy rápido después no se acuerda de nada."
- Riesgo país en 1.000: "El riesgo país volvió a los 1.000 puntos. Como tu ex: cuando creías que lo habías superado, te escribe de nuevo a las tres de la mañana."
- Nick Leeson: "Escondió las pérdidas en una cuenta como quien esconde el resumen de la tarjeta. Hasta que llegó el resumen: 1.400 millones de dólares y un banco de 233 años fundido."
- Ronald Wayne: "Vendió su 10 % de Apple por 800 dólares. Es como cortar en la primera cita porque el pibe no tenía auto, y que después se compre la concesionaria."
- Buffett y Coca-Cola: "Mientras el mercado cambiaba de pareja cada verano, Buffett compró Coca-Cola en 1988 y no la soltó nunca más." (Buffett murió el 2026-12-01: siempre en pasado.)
- Inflación: "La inflación es como el que te dice 'paso a tomar un mate nomás' y se queda a cenar, a dormir y te pide la clave del wifi."
- Apalancamiento: "Apalancarse es salir a bailar con la tarjeta del viejo: la noche es espectacular hasta que llega el resumen."
- Dólar: "El dólar en Argentina es ese amor tóxico: jurás que no lo mirás más y a la semana estás chequeando cómo le va."
