# Spanish texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8).
# No prices, Tapkasa is not certified billing software (no TicketBAI, no VeriFactu) and issues no tickets.
# No long dashes.

T = dict(
    html_lang='es', hreflang='es', og_locale='es_ES', name='Español', currency='EUR',
    gp_badge='badge-googleplay-en.png', as_alt='Descárgalo en el App Store', gp_alt='Disponible en Google Play',
    brand_sub='La caja de bolsillo', menu='Idioma',
    try_btn='Probar en el navegador',
    qr_alt='Código QR para descargar la app Tapkasa',
    qr_text='Apunta con la cámara del móvil al código para descargar Tapkasa.',
    note='Gratis hasta 10 cuentas cobradas al día. Sin registro.',
    sticky='La caja de bolsillo',
    ld_desc='Una caja sencilla en el móvil para puestos de mercado, mercadillos navideños, fiestas del colegio y '
            'asociaciones. Calcula el cambio, numera los pedidos, lleva los depósitos de vasos y funciona sin '
            'internet. Los datos se quedan en el dispositivo.',
    offer='Gratis hasta 10 cuentas cobradas al día. Tapkasa Pro es una suscripción dentro de la app (mensual o '
          'anual).',
    h_how='Cómo funciona',
    how=[
        ('Escribe tu carta', 'Cada artículo tiene nombre, precio y color. Son unos minutos en casa, o empieza con la '
                             'carta de ejemplo.'),
        ('Toca las tarjetas', 'Un toque añade una unidad y una pulsación larga la quita. Abajo ves siempre cuánto '
                              'tiene que pagar el cliente.'),
        ('Efectivo o tarjeta', 'En efectivo, Tapkasa calcula el cambio. La tarjeta la cobras en tu propio datáfono y '
                               'en Tapkasa solo marcas el pago.'),
    ],
    h_feat='Qué hace Tapkasa',
    feats=[
        ('El cambio sin cuentas de cabeza', 'Tocas el billete que te han dado y ves cuánto devolver.'),
        ('Cola de pedidos con número', 'Cada cuenta cobrada recibe un número y espera en la cola hasta que la marcas '
                                       'como entregada.'),
        ('Caja y barra en dos móviles', 'El segundo dispositivo muestra los pedidos y puede leerlos en voz alta. La '
                                        'conexión entre dispositivos forma parte de Tapkasa Pro.'),
        ('Funciona sin cobertura', 'Todo funciona en el móvil. Dos iPhone o dos móviles Android se conectan incluso '
                                   'sin internet.'),
        ('Depósitos de vasos', 'El depósito del vaso o la taza y su devolución son artículos aparte, separados de '
                               'las ventas en el resumen.'),
        ('Tus datos se quedan contigo', 'Sin cuenta y sin nube. Guardas una copia de seguridad en un archivo, donde '
                                        'quieras.'),
    ],
    h_shots='Cómo es Tapkasa',
    shot_alts=['Pantalla de venta de Tapkasa: tarjetas de colores con los precios y el importe a cobrar',
               'Cola de pedidos con número en el segundo móvil',
               'Cálculo del cambio y, detrás, el resumen de ventas del día'],
    h_not='Lo que Tapkasa no es',
    nots=[
        'No es una caja registradora homologada ni un programa de facturación certificado (TicketBAI, VeriFactu) y '
        'no envía nada a Hacienda. El resumen de ventas no es un tique ni una factura.',
        'No procesa pagos con tarjeta. La tarjeta la cobras en tu propio datáfono y Tapkasa solo anota la venta.',
        'No imprime tiques ni vales.',
    ],
    not_p='Encaja en puestos, fiestas y ventas ocasionales que no están obligados a usar un sistema de facturación '
          'certificado, o como ayuda junto a él. Consulta tus obligaciones con tu gestoría.',
    h_price='Cuánto cuesta',
    price=[
        'Gratis: toda la carta, los resúmenes, los depósitos y la copia de seguridad en un dispositivo, con 10 '
        'cuentas cobradas al día. Una cuenta que solo devuelve un depósito no cuenta para el límite.',
        'Tapkasa Pro: cuentas ilimitadas y conexión entre la caja y la barra. Es una suscripción mensual o anual a '
        'través del App Store o Google Play, con 14 días de prueba gratis para nuevos suscriptores. El precio en tu '
        'moneda lo ves en la app antes de comprar y puedes cancelarla cuando quieras en los ajustes de la tienda.',
        'Para un puesto basta una suscripción: el segundo móvil se conecta gratis al dispositivo que tiene Tapkasa '
        'Pro.',
    ],
    h_faq='Preguntas frecuentes',
    faq=[
        ('¿Tapkasa es gratis?',
         'Sí, hasta 10 cuentas cobradas al día en un dispositivo. Las cuentas ilimitadas y la conexión de dos '
         'dispositivos necesitan la suscripción Tapkasa Pro, que los nuevos suscriptores pueden probar gratis '
         'durante 14 días.'),
        ('¿Es una caja registradora homologada?',
         'No. Tapkasa cuenta y anota tus ventas, pero no es un sistema de facturación certificado, no envía datos a '
         'Hacienda y no emite tiques ni facturas.'),
        ('¿Dónde están mis datos?',
         'Solo en tu dispositivo. Tapkasa no tiene cuentas ni nube. Puedes guardar una copia de seguridad en un '
         'archivo y cargarla en un móvil nuevo.'),
        ('¿En qué idiomas y monedas funciona?',
         'En nueve idiomas (español, inglés, alemán, francés, italiano, portugués, polaco, checo y eslovaco) y en '
         '33 monedas, entre ellas el euro, el peso mexicano y el dólar.'),
    ],
    cta_h='Prueba Tapkasa antes de tu evento',
    h_more='Más guías',
    f_support='Ayuda', f_privacy='Privacidad', f_terms='Condiciones', f_app='Abrir Tapkasa en el navegador',
    f_langs='Idiomas', f_operator='Titular',
    pages=dict(
        stall=dict(
            path='es/', card='Caja para puesto de mercado',
            title='Caja para puesto de mercado en el móvil, sin cobertura | Tapkasa',
            desc='Una caja sencilla para tu puesto, en el móvil: tarjetas de colores, cambio calculado, pedidos con '
                 'número en un segundo móvil y depósitos de vasos. Funciona sin internet y sin registro.',
            h1='La caja de tu puesto cabe en el bolsillo',
            eyebrow='Para iPhone, Android y navegador',
            lede='Escribes tu carta, tocas las tarjetas de colores y Tapkasa hace las cuentas: cuánto cobrar, cuánto '
                 'cambio dar y cuánto has vendido hoy. Sin registro, sin aparatos y sin internet.',
            sections=[
                ('Cómo es en el puesto',
                 '<p>Un cliente pide dos chocolates y unos churros. Tocas dos veces el chocolate, una vez los '
                 'churros y abajo aparece el importe. Te da un billete de 20, tocas 20 y Tapkasa muestra el cambio. '
                 'Son unos segundos y nadie hace cuentas de cabeza, ni siquiera quien atiende por primera vez.</p>'),
                ('Dos móviles: caja y barra',
                 '<p>Cuando se forma cola, un móvil cobra y el otro muestra los pedidos con su número. En la barra '
                 'marcas lo que está listo y los pedidos nuevos se pueden leer en voz alta, sin mirar la pantalla '
                 'con las manos ocupadas. Dos iPhone o dos móviles Android se conectan directamente, sin internet. '
                 'Un iPhone con un Android necesita conexión.</p>'),
                ('El depósito del vaso',
                 '<p>El botón «+ Añadir depósito» crea dos artículos: Depósito y Devolución depósito. El vaso '
                 'devuelto se descuenta de la cuenta y en el resumen los depósitos cobrados y devueltos aparecen '
                 'aparte, sin mezclarse con las ventas.</p>'),
                ('Por la noche sabes cuánto has hecho de caja',
                 '<p>El resumen muestra el total vendido, efectivo y tarjeta por separado y las unidades vendidas de '
                 'cada artículo. Puedes guardar el resumen de ventas en PDF, por ejemplo para tu gestoría.</p>'),
            ],
            faq=[
                ('¿Hace falta conexión a internet?',
                 'No. La venta, los resúmenes y la copia de seguridad funcionan en el móvil. Internet solo hace '
                 'falta para descargar la app, comprar Tapkasa Pro y conectar un iPhone con un Android.'),
                ('¿Puede usarla un ayudante o un voluntario?',
                 'Sí. Una venta es un toque en una tarjeta de color y elegir Efectivo o Tarjeta. Un artículo añadido '
                 'por error se quita con una pulsación larga.'),
            ],
        ),
        xmas=dict(
            path='es/mercadillo-navideno/', card='Caja para mercadillo navideño',
            title='Caja para mercadillo navideño: depósito del vaso y cambio | Tapkasa',
            desc='Una caja en el móvil para el mercadillo navideño: cada artículo con un toque, depósito del vaso, '
                 'cambio calculado. Funciona sin cobertura y sin registro, 10 cuentas al día gratis.',
            h1='Una caja para el mercadillo navideño: chocolate, dulces y depósito del vaso',
            eyebrow='Mercadillos navideños y ferias de artesanía',
            lede='La plaza está llena, la red se satura y hay cola delante de la caseta. Tapkasa funciona en el '
                 'móvil sin internet, calcula el cambio y lleva la cuenta de los depósitos de los vasos. Se prepara '
                 'en unos minutos.',
            sections=[
                ('El depósito del vaso sin líos',
                 '<p>En Menú toca «+ Añadir depósito» y escribe el importe, por ejemplo 1 €. Tapkasa crea dos '
                 'artículos: Depósito y Devolución depósito. Con la bebida añades el depósito, cuando vuelve el '
                 'vaso tocas la devolución y el importe se descuenta de la cuenta. Si el cliente solo devuelve el '
                 'vaso, Tapkasa muestra cuánto darle.</p>'
                 '<p>En el resumen los depósitos cobrados y devueltos van aparte. Por la noche sabes cuántos vasos '
                 'siguen fuera y cuál es la venta real.</p>'),
                ('Cuando en la plaza se cae la cobertura',
                 '<p>La venta, el cambio y el resumen funcionan en el propio móvil. Tapkasa no inicia sesión en '
                 'ningún sitio ni comprueba nada en línea: una red saturada o unos datos agotados no te paran en '
                 'plena hora punta.</p>'),
                ('Artesanía y precios sueltos',
                 '<p>Guarda tus artículos habituales como tarjetas de colores. Para una pieza única que no está en '
                 'la carta, toca «+ Otro importe», escribe el precio y sigue cobrando. Al final del día el resumen '
                 'muestra qué se ha vendido y cuántas unidades.</p>'),
                ('Consejos para los días de frío',
                 '<ul><li>Redondea los precios para dar el cambio con facilidad: 3, 4, 5 €.</li>'
                 '<li>Prepara la carta en casa y pon arriba lo que más se vende.</li>'
                 '<li>Lleva una batería externa. La pantalla sigue encendida mientras vendes y con el frío la '
                 'batería dura menos.</li>'
                 '<li>Guarda una copia de seguridad en un archivo antes del primer día de mercadillo.</li></ul>'),
            ],
            faq=[
                ('¿La devolución del depósito cuenta para el límite gratuito diario?',
                 'No. Una cuenta que solo devuelve un depósito no cuenta para las 10 cuentas cobradas al día.'),
                ('¿Basta la versión gratuita para un mercadillo navideño?',
                 'Para un puesto pequeño con pocas ventas al día, sí. Para un mercadillo con mucho público conviene '
                 'Tapkasa Pro: los nuevos suscriptores tienen 14 días gratis, que cubren dos fines de semana. '
                 'Tapkasa avisa con antelación cuando se acerca el límite.'),
            ],
        ),
        club=dict(
            path='es/fiesta-del-colegio/', card='Caja para fiesta del colegio y asociación',
            title='Caja para la fiesta del colegio, AMPA y asociaciones | Tapkasa',
            desc='Una caja en el móvil para la fiesta del colegio, el AMPA, la barra de la peña o la asociación: los '
                 'voluntarios tocan los artículos, el cambio se calcula y el tesorero recibe el total en PDF.',
            h1='Una caja para la fiesta del colegio y la barra de la asociación',
            eyebrow='Fiestas del colegio, AMPA, peñas, mercadillos solidarios',
            lede='Los voluntarios se turnan en la barra y por la noche el tesorero quiere saber cuánto se ha '
                 'recaudado. Tapkasa guarda los precios, calcula el cambio y suma la recaudación en un móvil. Sin '
                 'registro y sin formación.',
            sections=[
                ('Cualquier voluntario sabe usarla',
                 '<p>Los artículos son tarjetas grandes de colores: nadie busca en una lista ni hace cuentas de '
                 'cabeza. Se toca lo que pide el cliente, se elige Efectivo o Tarjeta y en efectivo la pantalla '
                 'muestra el cambio. Para el relevo basta con pasar el móvil.</p>'),
                ('Por la noche, un total exacto para el tesorero',
                 '<p>El resumen muestra el total vendido, efectivo y tarjeta por separado y cuántas unidades se han '
                 'vendido. Envíalo en PDF al tesorero o a la junta. Después de la fiesta elige «Cerrar evento»: la '
                 'recaudación pasa al archivo y la próxima vez empiezas de cero.</p>'),
                ('Sin cuenta, sin verificación, sin comisiones',
                 '<p>Tapkasa no pide registro, CIF ni cuenta bancaria y no se queda nada de lo recaudado. El dinero '
                 'va a vuestra caja. Los datos se quedan en el móvil que se usa en la barra.</p>'),
                ('Fiestas grandes: barra y cocina separadas',
                 '<p>En una verbena o una fiesta de barrio, un móvil puede cobrar en la barra mientras otro muestra '
                 'los pedidos en la cocina. Basta una suscripción Tapkasa Pro, con 14 días de prueba gratis para '
                 'nuevos suscriptores.</p>'),
            ],
            faq=[
                ('¿Basta la versión gratuita para la fiesta del colegio?',
                 'Para una fiesta pequeña, sí: 10 cuentas cobradas al día son gratis. Si esperáis más gente, activad '
                 'antes Tapkasa Pro; los nuevos suscriptores tienen 14 días de prueba gratis.'),
                ('¿Tiene que registrarse la asociación?',
                 'No. Se descarga Tapkasa y se abre. No se crea ninguna cuenta y no se verifica nada.'),
            ],
        ),
        # Rifa (raffle) from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.es.
        raffle=dict(
            path='es/rifa-solidaria/', card='Rifa solidaria para colegio y asociación',
            title='App para rifas solidarias: papeletas numeradas y sorteo de premios | Tapkasa',
            desc='Una rifa solidaria en la fiesta del colegio, la cena de la asociación o la verbena: las papeletas '
                 'se venden como un artículo, Tapkasa las numera, sortea los ganadores y controla la entrega de '
                 'premios.',
            h1='Una app para rifas solidarias: papeletas numeradas, sorteo y lista de ganadores',
            eyebrow='Fiestas del colegio, AMPA, peñas, cenas benéficas',
            lede='Las papeletas se venden en la misma caja que la barra. Tapkasa da un número a cada papeleta '
                 'vendida, sortea los ganadores premio a premio, muestra el número en grande para toda la sala '
                 'y controla qué premios ya se han entregado.',
            avail='%AVAIL%',
            shot=('shot-tombola.png', 'La rifa en Tapkasa: papeletas vendidas, premios y sorteo'),
            sections=[
                ('Para qué sirve la rifa de Tapkasa',
                 '<p>En la fiesta del colegio, la verbena de la peña, la cena de la asociación o una gala benéfica, '
                 'la rifa siempre funciona igual: los donantes aportan premios, en la entrada o en la barra se venden '
                 'papeletas de papel y más tarde se hace el sorteo. Tapkasa pone orden. Sabe cuántas papeletas se '
                 'han vendido y con qué números, qué premios quedan por sortear y quién ha recogido ya el suyo.</p>'
                 '<p>En Tapkasa la papeleta es un artículo más de la carta. Se vende igual que una bebida o un trozo '
                 'de bizcocho, así que aparece en la recaudación, en el resumen y en el informe de ventas. Las '
                 'papeletas de papel numeradas las pones tú: Tapkasa no las imprime.</p>'),
                ('Así va una rifa con Tapkasa, paso a paso',
                 '<ol><li>En Menú toca Rifa y Activar rifa. En la carta aparece el artículo Papeleta de rifa. El '
                 'nombre, el precio de la papeleta y el primer número se cambian en Ajustes de la rifa.</li>'
                 '<li>Añade los premios: nombre, cantidad y, si quieres, el donante. Con Pegar lista de premios entra '
                 'la lista entera de una vez. Un premio por línea, la cantidad al principio y el donante después de '
                 'un punto y coma, por ejemplo «3x Vale para un café; Bar La Plaza». La estrella marca el premio '
                 'principal, que se sortea al final.</li>'
                 '<li>Vende papeletas. Tras el pago, Tapkasa muestra los números de las papeletas vendidas, por '
                 'ejemplo n.º 1 a 3, y entregas las papeletas de papel con esos mismos números. Los números van '
                 'seguidos desde el primer número, que ajustas según tu talonario.</li>'
                 '<li>Sortea. Tocas Sortear y Tapkasa saca un número para el siguiente premio. Los premios van en el '
                 'orden de la lista con el principal al final, y con Sortear otro premio puedes cambiar el orden. '
                 'Cada papeleta gana como mucho una vez.</li>'
                 '<li>Si el ganador no aparece, toca El ganador no está, sortear de nuevo. El número queda en los '
                 'resultados como ausente y no vuelve a salir.</li>'
                 '<li>Mostrar número grande pone el número premiado a pantalla completa para que lo vea toda la '
                 'sala.</li>'
                 '<li>Comprobar papeleta: escribes el número y Tapkasa dice si ha ganado, qué ha ganado y si el premio '
                 'ya se ha entregado.</li>'
                 '<li>Al entregar los premios tocas Entregar junto al ganador. En la lista de ganadores ves cuántos '
                 'premios se han entregado ya.</li>'
                 '<li>Al final compartes la lista de ganadores como texto o la guardas como PDF para imprimir, para '
                 'el tablón o para la junta.</li></ol>'),
                ('Premio al instante: la papeleta se comprueba en el momento',
                 '<p>En lugar del sorteo al final de la noche puedes elegir Premio al instante en Ajustes de la rifa. '
                 'Introduces el primer y el último número y tocas Fijar números ganadores. Tapkasa sortea de antemano '
                 'un número ganador para cada premio, entre todo el rango, también entre papeletas que aún no se han '
                 'vendido. Cuando Tapkasa numera las papeletas, justo después del pago indica si alguna de las '
                 'vendidas tiene premio, y quien compra lo recoge en el acto. Cualquier otra papeleta se comprueba '
                 'por su número.</p>'
                 '<p>Los números ganadores solo se pueden volver a fijar tras una confirmación, y solo tiene sentido '
                 'antes de publicar la lista de ganadores. Una vez fijados los ganadores, el tipo de rifa ya no se '
                 'puede cambiar.</p>'),
                ('Talonarios impresos o varias cajas',
                 '<p>Los números los asigna un solo dispositivo: el que lleva la rifa. Si vendéis talonarios ya '
                 'impresos, o si una segunda caja también vende papeletas, desactivad la numeración en Ajustes de la '
                 'rifa. Antes del sorteo introducís los rangos vendidos, por ejemplo del 1 al 150 y del 301 al 342. '
                 'Sin rangos, Tapkasa sortea desde el primer número según las papeletas que hay en las cuentas.</p>'),
                ('Qué es gratis',
                 '<p>Una rifa con hasta 10 premios es gratis. Los premios cuentan por unidades, así que «3x Vale» son '
                 'tres. Con Tapkasa Pro o con un pase de evento activo puedes añadir todos los premios que quieras. '
                 'Tapkasa nunca bloquea el sorteo, la comprobación de papeletas ni la entrega de premios: el límite '
                 'solo afecta a añadir premios.</p>'
                 '<p>Vender papeletas es un cobro normal, así que en la versión gratuita cuenta dentro de las 10 '
                 'cuentas cobradas al día. Una cuenta puede llevar tantas papeletas como quieras. Para una noche '
                 'entera de venta suele convenir Tapkasa Pro, o el pase de evento: una compra única en la app que '
                 'desbloquea Pro en este dispositivo durante 72 horas.</p>'),
                ('Lo que la rifa de Tapkasa no hace',
                 '<ul><li>Los números los asigna un solo dispositivo. Un segundo dispositivo vende papeletas pero no '
                 'las numera, y la pantalla de la rifa lo recuerda.</li>'
                 '<li>La rifa se guarda solo en este dispositivo. No se sincroniza ni pasa a un móvil emparejado, '
                 'pero forma parte de la copia de seguridad de los datos.</li>'
                 '<li>Es una ayuda para rifas con papeletas de papel en persona. Tapkasa no vende papeletas por '
                 'internet, no las imprime, no organiza tu rifa ni gestiona loterías y no paga nada. Se sortean los '
                 'premios que la organización entrega en el lugar.</li>'
                 '<li>Las normas sobre rifas varían según el país y el municipio. La organización es responsable de '
                 'cualquier comunicación o permiso.</li></ul>'),
            ],
            faq=[
                ('¿Desde qué versión tiene Tapkasa la rifa?',
                 '%AVAIL% Viene desactivada y se activa en Menú.'),
                ('¿El sorteo es justo?',
                 'Tapkasa sortea con el generador criptográfico de números aleatorios del dispositivo, sin favorecer '
                 'ningún número. Sortea entre todas las papeletas vendidas que aún no han ganado ni han quedado '
                 'fuera. Cada papeleta gana como mucho una vez y la papeleta de un ganador ausente no vuelve a '
                 'salir.'),
                ('¿Y si hay que anular una venta de papeletas?',
                 'Si reabres para editar o borras una cuenta con papeletas, los números de la última venta vuelven '
                 'y se asignan de nuevo. Los números de una venta anterior se anulan y salen del sorteo.'),
                ('¿La rifa termina al cerrar el evento?',
                 'No. El cierre no termina la rifa; números, premios y ganadores se mantienen. Cuando hayáis '
                 'acabado, tocad Terminar la rifa. Tapkasa muestra los premios aún sin sortear o sin entregar y, '
                 'tras confirmar, borra la rifa y el artículo de la papeleta de la carta. Las cuentas y la '
                 'recaudación se mantienen.'),
                ('¿Hace falta un permiso para la rifa?',
                 'Tapkasa no lo valora. Las normas sobre rifas varían según el país y el municipio, y la '
                 'organización es responsable de cualquier comunicación o permiso. Infórmate con tiempo en tu '
                 'ayuntamiento.'),
            ],
        ),
    ),
)
