# French texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8).
# No prices, Tapkasa is not a certified cash register software. The build adds no-break spaces before : ; ? !
# No long dashes.

T = dict(
    html_lang='fr', hreflang='fr', og_locale='fr_FR', name='Français', currency='EUR',
    gp_badge='badge-googleplay-en.png', as_alt="Télécharger dans l'App Store", gp_alt='Disponible sur Google Play',
    brand_sub='La caisse de poche', menu='Langue',
    try_btn='Essayer dans le navigateur',
    qr_alt="Code QR pour télécharger l'application Tapkasa",
    qr_text="Visez le code avec l'appareil photo de votre téléphone pour télécharger Tapkasa.",
    note='Gratuit pour 10 notes payées par jour. Sans inscription.',
    sticky='La caisse de poche',
    ld_desc="Une caisse simple sur téléphone pour les stands de marché, marchés de Noël, kermesses et fêtes "
            "d'association. Elle calcule la monnaie à rendre, numérote les commandes, gère les consignes et "
            "fonctionne sans internet et sans compte.",
    offer="Gratuit pour 10 notes payées par jour. Tapkasa Pro est un abonnement dans l'application (mensuel ou "
          "annuel).",
    h_how='Comment ça marche',
    how=[
        ('Saisissez votre carte', 'Chaque article a un nom, un prix et une couleur. Quelques minutes suffisent à la '
                                  "maison, ou partez de la carte d'exemple."),
        ('Touchez les cartes', "Un appui ajoute un article, un appui long en retire un. Le montant à payer reste "
                               "affiché en bas de l'écran."),
        ('Espèces ou carte', 'En espèces, Tapkasa calcule la monnaie à rendre. La carte bancaire passe sur votre '
                             'propre terminal et vous indiquez simplement le paiement dans Tapkasa.'),
    ],
    h_feat='Ce que fait Tapkasa',
    feats=[
        ('La monnaie sans calcul mental', 'Touchez le billet que vous avez reçu et vous voyez combien rendre.'),
        ('File de commandes numérotées', "Chaque note payée reçoit un numéro et attend dans la file jusqu'à ce que "
                                         'vous la marquiez comme servie.'),
        ('Caisse et comptoir sur deux téléphones', 'Le second appareil affiche les commandes et peut les lire à voix '
                                                   'haute. La liaison fait partie de Tapkasa Pro.'),
        ('Fonctionne sans réseau', 'Tout tourne sur le téléphone. Deux iPhone ou deux téléphones Android se relient '
                                   'même sans internet.'),
        ('Consignes', 'La consigne du gobelet ou de la tasse et son retour sont des articles à part, séparés des '
                      'ventes dans le récapitulatif.'),
        ('Vos données restent chez vous', 'Pas de compte obligatoire. Vous enregistrez une sauvegarde dans un '
                                          'fichier, où vous voulez, ou vous vous connectez et vos appareils se '
                                          'synchronisent tout seuls.'),
    ],
    h_shots='À quoi ressemble Tapkasa',
    shot_alts=["Écran de vente de Tapkasa : cartes d'articles en couleur avec les prix et le montant à payer",
               'File de commandes numérotées sur le second téléphone',
               'Calcul de la monnaie à rendre et, derrière, le récapitulatif des ventes du jour'],
    h_not="Ce que Tapkasa n'est pas",
    nots=[
        "Ce n'est pas un logiciel de caisse certifié (NF525 ou équivalent) et il ne transmet rien à l'administration "
        "fiscale. Le récapitulatif des ventes n'est ni un ticket de caisse ni une facture.",
        "Il n'encaisse pas les paiements par carte. Vous prenez la carte sur votre propre terminal, Tapkasa note "
        "seulement la vente.",
        "Il n'imprime ni tickets ni jetons.",
    ],
    not_p="Il convient aux associations, aux kermesses et aux ventes occasionnelles qui n'ont pas l'obligation "
          "d'utiliser un logiciel de caisse certifié, ou comme aide à côté de celui-ci. Vérifiez vos obligations "
          "auprès de votre comptable ou du service des impôts.",
    h_price='Combien ça coûte',
    price=[
        'Gratuit : toute la carte, les récapitulatifs, les consignes et la sauvegarde sur un appareil, avec 10 notes '
        'payées par jour. Une note qui ne fait que rendre une consigne ne compte pas dans la limite.',
        "Tapkasa Pro : notes illimitées et liaison entre la caisse et le comptoir. C'est un abonnement mensuel ou "
        "annuel via l'App Store ou Google Play, avec 14 jours d'essai gratuit pour les nouveaux abonnés. Le prix "
        "dans votre devise s'affiche dans l'application avant l'achat et vous pouvez résilier à tout moment dans "
        "les réglages de la boutique.",
        "Un seul abonnement suffit pour un stand : le second téléphone se relie gratuitement à l'appareil qui a "
        "Tapkasa Pro.",
    ],
    h_faq='Questions fréquentes',
    faq=[
        ('Tapkasa est-il gratuit ?',
         "Oui, jusqu'à 10 notes payées par jour sur un appareil. Les notes illimitées et la liaison de deux "
         "appareils demandent l'abonnement Tapkasa Pro, que les nouveaux abonnés peuvent essayer gratuitement "
         "pendant 14 jours."),
        ('Est-ce un logiciel de caisse certifié ?',
         "Non. Tapkasa compte et enregistre vos ventes, mais ce n'est pas un logiciel de caisse certifié, il ne "
         "transmet rien à l'administration et n'émet ni tickets ni factures."),
        ('Où sont mes données ?',
         "Sur votre appareil. Tapkasa fonctionne sans compte : vous pouvez enregistrer une sauvegarde dans un "
         "fichier et la charger sur un nouveau téléphone. Si vous vous connectez, ce qui est facultatif, les "
         "données sont aussi conservées sur nos serveurs dans l'UE pour que vos appareils restent synchronisés."),
        ('Quelles langues et quelles devises ?',
         'Neuf langues (français, anglais, allemand, espagnol, italien, portugais, polonais, tchèque et slovaque) et '
         "33 devises, dont l'euro et le franc suisse."),
    ],
    cta_h='Essayez Tapkasa avant votre événement',
    h_more='Autres guides',
    f_support='Assistance', f_privacy='Confidentialité', f_terms="Conditions d'utilisation",
    f_app='Ouvrir Tapkasa dans le navigateur', f_langs='Langues', f_operator='Éditeur',
    pages=dict(
        stall=dict(
            path='fr/', card='Caisse pour stand de marché',
            title='Caisse pour stand de marché sur téléphone, sans réseau | Tapkasa',
            desc="Une caisse simple pour votre stand, sur votre téléphone : cartes d'articles en couleur, monnaie "
                 "calculée, commandes numérotées sur un second téléphone, consignes. Fonctionne sans internet.",
            h1='La caisse de votre stand tient dans la poche',
            eyebrow='Pour iPhone, Android et navigateur',
            lede="Vous saisissez votre carte, vous touchez les cartes de couleur et Tapkasa compte : le montant à "
                 "payer, la monnaie à rendre et la recette de la journée. Sans inscription, sans matériel et sans "
                 "internet.",
            sections=[
                ('Sur le stand, concrètement',
                 "<p>Un client demande deux vins chauds et une crêpe. Vous touchez deux fois le vin chaud, une fois "
                 "la crêpe, et le montant s'affiche en bas. Il vous tend un billet de 20, vous touchez 20 et Tapkasa "
                 "indique la monnaie à rendre. Cela prend quelques secondes et personne ne calcule de tête, pas même "
                 "le bénévole qui tient la caisse pour la première fois.</p>"),
                ('Deux téléphones : caisse et comptoir',
                 "<p>Quand la file s'allonge, un téléphone encaisse et l'autre affiche les commandes avec leur "
                 "numéro. Au comptoir, vous cochez ce qui est prêt et les nouvelles commandes peuvent être lues à "
                 "voix haute, sans regarder l'écran les mains pleines. Deux iPhone ou deux téléphones Android se "
                 "relient directement, sans internet. Un iPhone avec un Android a besoin d'une connexion.</p>"),
                ('La consigne du gobelet',
                 "<p>Le bouton « + Ajouter une consigne » crée deux articles : Consigne et Retour consigne. Le "
                 "gobelet rendu est déduit de la note et le récapitulatif affiche à part les consignes encaissées "
                 "et rendues, sans les mélanger aux ventes.</p>"),
                ('Le soir, vous connaissez votre recette',
                 "<p>Le récapitulatif donne le total des ventes, les espèces et la carte séparément, et le nombre "
                 "d'articles vendus. Vous pouvez enregistrer le récapitulatif en PDF, par exemple pour votre "
                 "comptable.</p>"),
            ],
            faq=[
                ('Faut-il une connexion internet ?',
                 "Non. La vente, les récapitulatifs et la sauvegarde fonctionnent sur le téléphone. Internet ne sert "
                 "qu'à télécharger l'application, à acheter Tapkasa Pro et à relier un iPhone à un Android."),
                ('Un bénévole peut-il tenir la caisse ?',
                 "Oui. Une vente, c'est un appui sur une carte de couleur puis le choix Espèces ou Carte. Un article "
                 "ajouté par erreur s'enlève par un appui long."),
            ],
        ),
        xmas=dict(
            path='fr/marche-de-noel/', card='Caisse pour marché de Noël',
            title='Caisse pour marché de Noël : consigne et monnaie | Tapkasa',
            desc="Une caisse sur téléphone pour le marché de Noël : vin chaud en un geste, consigne du gobelet, "
                 "monnaie calculée. Fonctionne sans réseau et sans inscription, 10 notes par jour gratuites.",
            h1='Une caisse pour le marché de Noël : vin chaud, crêpes et consigne',
            eyebrow="Marchés de Noël et marchés de l'Avent",
            lede="La place est noire de monde, le réseau sature et la file s'allonge devant le chalet. Tapkasa "
                 "fonctionne sur votre téléphone sans internet, calcule la monnaie et suit les consignes des "
                 "gobelets. La préparation prend quelques minutes.",
            sections=[
                ('La consigne du gobelet sans pagaille',
                 "<p>Dans Menu, touchez « + Ajouter une consigne » et saisissez le montant, par exemple 1 €. Tapkasa "
                 "crée deux articles : Consigne et Retour consigne. Vous ajoutez la consigne avec le vin chaud, vous "
                 "touchez le retour quand le gobelet revient et le montant est déduit de la note. Si le client rend "
                 "seulement son gobelet, Tapkasa indique combien lui rendre.</p>"
                 "<p>Le récapitulatif sépare les consignes encaissées et rendues. Le soir, vous savez combien de "
                 "gobelets sont encore dehors et quelle est la vraie recette.</p>"),
                ('Quand le réseau tombe sur la place',
                 "<p>La vente, la monnaie et le récapitulatif tournent sur le téléphone lui-même. Tapkasa ne se "
                 "connecte nulle part et ne vérifie rien en ligne : un réseau saturé ou un forfait épuisé ne vous "
                 "arrête pas en plein coup de feu.</p>"),
                ('La file devant le vin chaud',
                 "<p>Un téléphone encaisse, le second affiche au comptoir les commandes numérotées et les lit à "
                 "voix haute. Le client reçoit un numéro et personne ne crie d'un bout à l'autre du chalet. Deux "
                 "iPhone ou deux téléphones Android se relient directement, sans Wi-Fi ni données mobiles.</p>"),
                ('Conseils pour les jours de froid',
                 "<ul><li>Arrondissez vos prix pour rendre la monnaie facilement : 3, 4, 5 €.</li>"
                 "<li>Préparez la carte chez vous, au chaud, et placez les meilleures ventes en haut.</li>"
                 "<li>Prenez une batterie externe. L'écran reste allumé pendant la vente et le froid vide plus vite "
                 "la batterie.</li>"
                 "<li>Enregistrez une sauvegarde dans un fichier avant le premier jour de marché.</li></ul>"),
            ],
            faq=[
                ('Le retour de consigne compte-t-il dans la limite gratuite ?',
                 'Non. Une note qui ne fait que rendre une consigne ne compte pas dans les 10 notes payées par '
                 'jour.'),
                ('La version gratuite suffit-elle pour un marché de Noël ?',
                 "Pour un petit stand avec quelques ventes par jour, oui. Pour un marché très fréquenté, Tapkasa Pro "
                 "est plus adapté : les nouveaux abonnés ont 14 jours gratuits, soit deux week-ends de l'Avent. "
                 "Tapkasa vous prévient avant que la limite soit atteinte."),
            ],
        ),
        club=dict(
            path='fr/kermesse/', card="Caisse pour kermesse et fête d'association",
            title="Caisse pour kermesse et fête d'association sur téléphone | Tapkasa",
            desc="Une caisse sur téléphone pour la kermesse de l'école, la buvette ou la fête de l'association : les "
                 "bénévoles touchent les articles, la monnaie est calculée, le trésorier reçoit le total en PDF.",
            h1="Une caisse pour la kermesse et la fête de l'association",
            eyebrow='Kermesses, buvettes, lotos, vide-greniers',
            lede="Les bénévoles se relaient à la buvette et le soir, le trésorier veut savoir ce qui est rentré. "
                 "Tapkasa garde les prix, calcule la monnaie et additionne la recette sur un téléphone. Sans "
                 "inscription et sans formation.",
            sections=[
                ('Tous les bénévoles savent s’en servir',
                 "<p>Les articles sont de grandes cartes de couleur : personne ne cherche dans une liste ni ne "
                 "calcule de tête. On touche ce que le client demande, on choisit Espèces ou Carte, et en espèces "
                 "l'écran indique la monnaie à rendre. Pour la relève, il suffit de passer le téléphone.</p>"),
                ('Le soir, un total exact pour le trésorier',
                 "<p>Le récapitulatif donne le total des ventes, les espèces et la carte séparément, et le nombre "
                 "d'articles vendus. Envoyez-le en PDF au trésorier ou au bureau. Après la fête, choisissez "
                 "« Clôturer l’événement » : la recette part dans les archives et vous repartez de zéro la fois "
                 "suivante.</p>"),
                ('Ni inscription, ni vérification, ni commission',
                 "<p>Tapkasa ne demande ni inscription, ni numéro d'association, ni coordonnées bancaires, et ne "
                 "prélève rien sur la recette. L'argent va dans votre caisse. Sans compte, les données restent sur le téléphone "
                 "utilisé à la buvette.</p>"),
                ('Grande fête : buvette et cuisine séparées',
                 "<p>Pour un bal ou une fête de village, un téléphone peut encaisser à la buvette pendant qu'un "
                 "autre affiche les commandes en cuisine. Un seul abonnement Tapkasa Pro suffit, avec 14 jours "
                 "d'essai gratuit pour les nouveaux abonnés.</p>"),
            ],
            faq=[
                ("La version gratuite suffit-elle pour la kermesse de l'école ?",
                 "Pour une petite fête, oui : 10 notes payées par jour sont gratuites. Si vous attendez plus de "
                 "monde, activez Tapkasa Pro à l'avance ; les nouveaux abonnés ont 14 jours d'essai gratuit."),
                ("L'association doit-elle s'inscrire ?",
                 "Non. Vous téléchargez Tapkasa et vous l'ouvrez. Vous n'avez aucun compte à créer et rien n'est vérifié."),
            ],
        ),
        # Tombola from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.fr.
        raffle=dict(
            path='fr/tombola/', card="Tombola pour association et kermesse",
            title="Application tombola pour association : billets numérotés et tirage | Tapkasa",
            desc="Une tombola pour la kermesse, le bal ou la fête de l'association sur téléphone : les billets se "
                 "vendent comme un article, Tapkasa les numérote, tire les gagnants et suit la remise des lots.",
            h1="Une application de tombola : billets numérotés, tirage et liste des gagnants",
            eyebrow="Kermesses, bals, fêtes d'association, soirées caritatives",
            lede="Les billets se vendent à la même caisse que la buvette. Tapkasa donne un numéro à chaque billet "
                 "vendu, tire les gagnants lot après lot, affiche le numéro en grand pour toute la salle et suit les "
                 "lots déjà remis.",
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', "La tombola dans Tapkasa : billets vendus, lots et tirage"),
            sections=[
                ("À quoi sert la tombola dans Tapkasa",
                 "<p>À la kermesse de l'école, au bal des pompiers, à la fête de l'association ou lors d'une soirée "
                 "caritative, la tombola se passe toujours de la même façon : des donateurs offrent des lots, on vend "
                 "des billets papier à l'entrée ou à la buvette, puis on procède au tirage. Tapkasa y met de l'ordre. "
                 "L'application sait combien de billets ont été vendus et avec quels numéros, quels lots restent à "
                 "tirer et qui est déjà reparti avec le sien.</p>"
                 "<p>Dans Tapkasa, un billet de tombola est un article comme un autre. Il se vend comme une boisson "
                 "ou une part de gâteau et apparaît donc dans la recette, le récapitulatif et le résumé des ventes. "
                 "Les billets papier numérotés, c'est vous qui les fournissez : Tapkasa ne les imprime pas.</p>"),
                ("Une tombola avec Tapkasa, étape par étape",
                 "<ol><li>Dans Menu, touchez Tombola puis Activer la tombola. L'article Billet de tombola apparaît "
                 "dans votre carte. Le nom, le prix du billet et le premier numéro se changent dans les Réglages de "
                 "la tombola.</li>"
                 "<li>Saisissez les lots : un nom, une quantité et, si vous voulez, le donateur. Coller la liste des "
                 "lots reprend toute la liste d'un coup. Un lot par ligne, la quantité au début et le donateur après "
                 "un point-virgule, par exemple « 3x Bon pour un café ; Café de la Place ». L'étoile désigne le gros "
                 "lot, tiré en dernier.</li>"
                 "<li>Vendez les billets. Après le paiement, Tapkasa affiche les numéros des billets vendus, par "
                 "exemple n° 1 à 3, et vous remettez les billets papier portant les mêmes numéros. Les numéros se "
                 "suivent à partir du premier numéro, que vous réglez selon votre carnet.</li>"
                 "<li>Tirez. Vous touchez Tirer et Tapkasa tire un numéro pour le lot suivant. Les lots suivent "
                 "l'ordre de la liste, le gros lot à la fin, et Tirer pour un autre lot permet de changer l'ordre. "
                 "Chaque billet gagne au plus une fois.</li>"
                 "<li>Si personne ne se présente, touchez Gagnant absent, tirer à nouveau. Le numéro reste dans les "
                 "résultats comme absent et n'est plus tiré.</li>"
                 "<li>Afficher en grand met le numéro tiré sur tout l'écran, pour que toute la salle le voie.</li>"
                 "<li>Vérifier un billet : vous tapez le numéro et Tapkasa indique s'il a gagné, ce qu'il a gagné et "
                 "si le lot a déjà été remis.</li>"
                 "<li>À la remise des lots, touchez Remettre à côté du gagnant. La liste des gagnants indique combien "
                 "de lots sont déjà remis.</li>"
                 "<li>Pour finir, partagez la liste des gagnants en texte ou enregistrez-la en PDF à imprimer, pour "
                 "le panneau d'affichage ou le bureau de l'association.</li></ol>"),
                ("Gain immédiat : le billet vérifié sur place",
                 "<p>Au lieu d'un tirage en fin de soirée, vous pouvez choisir Gain immédiat dans les Réglages de la "
                 "tombola. Vous saisissez le premier et le dernier numéro, puis touchez Fixer les numéros gagnants. "
                 "Tapkasa tire à l'avance un numéro gagnant pour chaque lot, sur toute la plage, y compris les "
                 "billets pas encore vendus. Quand Tapkasa numérote les billets, l'application indique juste après "
                 "le paiement si l'un des billets vendus gagne, et l'acheteur repart tout de suite avec son lot. "
                 "Tout autre billet se vérifie par son numéro.</p>"
                 "<p>Les numéros gagnants ne peuvent être refaits qu'après confirmation, et seulement avant de "
                 "publier la liste des gagnants. Une fois les gagnants fixés, le type de tombola ne peut plus "
                 "changer.</p>"),
                ("Carnets préimprimés ou plusieurs caisses",
                 "<p>Un seul appareil attribue les numéros : celui sur lequel tourne la tombola. Si vous vendez des "
                 "carnets préimprimés, ou si une deuxième caisse vend aussi des billets, désactivez la numérotation "
                 "dans les Réglages de la tombola. Avant le tirage, vous saisissez alors les plages vendues, par "
                 "exemple 1 à 150 et 301 à 342. Sans plages, Tapkasa tire à partir du premier numéro selon le "
                 "nombre de billets sur les notes.</p>"),
                ("Ce qui est gratuit",
                 "<p>Une tombola de 10 lots au plus est gratuite. Les lots se comptent à l'unité : « 3x Bon » en fait "
                 "trois. Avec Tapkasa Pro ou un pass événement en cours, vous ajoutez autant de lots que vous "
                 "voulez. Tapkasa ne bloque jamais le tirage, la vérification des billets ni la remise des lots, la "
                 "limite ne porte que sur l'ajout de lots.</p>"
                 "<p>La vente de billets est un paiement normal : dans la version gratuite, elle compte dans les 10 "
                 "notes payées par jour. Une note peut contenir autant de billets qu'on veut. Pour une soirée entière "
                 "de vente, Tapkasa Pro convient donc mieux en général, ou le pass événement : un achat unique dans "
                 "l'application qui débloque Pro sur cet appareil pendant 72 heures.</p>"),
                ("Ce que la tombola de Tapkasa ne fait pas",
                 "<ul><li>Un seul appareil attribue les numéros. Un deuxième appareil vend des billets sans les "
                 "numéroter, et l'écran de la tombola le rappelle.</li>"
                 "<li>La tombola est enregistrée sur cet appareil uniquement. Elle n'est pas synchronisée et ne passe "
                 "pas sur un téléphone associé, mais elle fait partie de la sauvegarde des données.</li>"
                 "<li>C'est une aide pour les tombolas avec billets papier sur place. Tapkasa ne vend pas de billets "
                 "en ligne, ne les imprime pas, n'est ni l'organisateur de votre tombola ni un opérateur de loterie, "
                 "et ne verse rien. Le tirage porte sur les lots que l'organisateur remet sur place.</li>"
                 "<li>Les règles des tombolas varient selon le pays et la commune. L'organisateur est responsable de "
                 "toute déclaration ou autorisation.</li></ul>"),
            ],
            faq=[
                ("Depuis quelle version Tapkasa propose-t-elle la tombola ?",
                 "%AVAIL% Elle est désactivée par défaut et s'active dans Menu."),
                ("Le tirage est-il équitable ?",
                 "Tapkasa tire au sort avec le générateur cryptographique de nombres aléatoires de l'appareil, sans "
                 "favoriser aucun numéro. Le tirage se fait parmi tous les billets vendus qui n'ont pas encore gagné "
                 "ni été écartés. Chaque billet gagne au plus une fois et le billet d'un gagnant absent n'est pas "
                 "tiré une seconde fois."),
                ("Et si une vente de billets doit être annulée ?",
                 "Si vous rouvrez une note avec des billets pour la modifier ou si vous la supprimez, les numéros de "
                 "la dernière vente reviennent et sont réattribués. Les numéros d'une vente plus ancienne sont "
                 "annulés et sortent du tirage."),
                ("La tombola se termine-t-elle à la clôture de l'événement ?",
                 "Non. La clôture ne termine pas la tombola ; numéros, lots et gagnants restent. Une fois tout remis, "
                 "touchez Terminer la tombola. Tapkasa liste les lots pas encore tirés ou pas encore remis et, après "
                 "confirmation, supprime la tombola et l'article Billet de la carte. Les notes et la recette "
                 "restent."),
                ("Faut-il une autorisation pour organiser une tombola ?",
                 "Tapkasa n'en juge pas. Les règles des tombolas varient selon le pays et la commune, et "
                 "l'organisateur est responsable de toute déclaration ou autorisation. Renseignez-vous à temps "
                 "auprès de votre mairie."),
            ],
        ),
        # Buvette of a club or association, French only (no hreflang). Google autocomplete fr-FR, client=chrome,
        # measured 6 Dec 2026: "caisse buvette" -> caisse buvette association, application caisse buvette, caisse
        # enregistreuse buvette, fond de caisse buvette (association); "appli buvette" -> application buvette
        # association; "logiciel caisse buvette" -> logiciel buvette, logiciel gestion buvette; "caisse enregistreuse
        # association" -> caisse enregistreuse association gratuit, application caisse enregistreuse pour association;
        # "fond de caisse" -> fond de caisse vide grenier, fond de caisse brocante, fond de caisse calcul.
        # Facts: no opening float in the app (no field for it, index.html has none); the Bilan tab ("Ce qui s'est
        # vendu") lists every item with quantity and amount (renderHistory/ckSalesStats); two tills on one pairing
        # code receive each other's receipts (onMessage, branch "druhá kasa"); a till that joins without Pro keeps its
        # own 10 bills a day (limitHit uses the device's own isPro). Button names as in I18N.fr.
        buvette=dict(
            path='fr/buvette/', card="Caisse pour la buvette d'une association",
            title="Application caisse pour buvette d'association, sans réseau | Tapkasa",
            desc="Une caisse sur téléphone pour la buvette du club ou de l'association : les prix sur des boutons, la "
                 "monnaie calculée, la recette par article le soir. Fonctionne sans internet, sans inscription.",
            h1="Une caisse pour la buvette de l'association",
            eyebrow='Buvette du club, match, tournoi, fête de village, vide-greniers',
            lede="Les bénévoles se relaient derrière le comptoir et le trésorier veut savoir ce qui est rentré. "
                 "Tapkasa met les prix sur des boutons de couleur, calcule la monnaie à rendre et donne le soir la "
                 "recette article par article. Sur le téléphone, sans réseau et sans inscription.",
            sections=[
                ('Les prix sur des boutons',
                 "<p>Vous saisissez une fois ce que vend la buvette : bière, soda, café, crêpe, sandwich, chacun avec "
                 "son prix et sa couleur. Au comptoir, on touche ce que le client demande et le total s'affiche en "
                 "bas. Un article ajouté par erreur s'enlève par un appui long. Pour un prix qui n'est pas sur la "
                 "carte, « + Autre montant » ouvre le pavé numérique.</p>"),
                ('La monnaie à rendre',
                 "<p>Le client doit 7 € et tend un billet de 20 : vous choisissez Espèces, vous touchez 20 et Tapkasa "
                 "affiche ce qu'il faut rendre. La carte bancaire passe sur votre propre terminal ; dans Tapkasa, vous "
                 "choisissez simplement Carte pour que les totaux restent justes.</p>"),
                ('Et le fond de caisse ?',
                 "<p>Le fond de caisse, c'est la monnaie qu'on met dans la caisse avant d'ouvrir, pour pouvoir rendre "
                 "dès le premier client : quelques pièces et petits billets. Tapkasa ne le gère pas, il n'y a pas de "
                 "champ pour le saisir. Comptez-le à la main au début et notez le montant sur papier.</p>"
                 "<p>Le soir, l'onglet Bilan donne les espèces encaissées. Dans la caisse, il doit donc y avoir le "
                 "fond de caisse plus ces espèces. Des prix ronds (1, 2, 3 €) demandent moins de petite monnaie.</p>"),
                ('Plusieurs bénévoles, un ou deux téléphones',
                 "<p>À la relève, on passe le téléphone : les notes restent dessus. Quand la buvette sert aussi à "
                 "manger, un téléphone peut encaisser pendant qu'un second, en Comptoir, affiche les commandes "
                 "numérotées en cuisine.</p>"
                 "<p>Deux bénévoles peuvent aussi encaisser chacun sur son téléphone, avec la même carte saisie sur "
                 "les deux. Chaque téléphone garde alors ses notes et sa recette : le soir, on additionne les deux "
                 "bilans. La limite gratuite de 10 notes payées par jour compte séparément sur chaque téléphone.</p>"),
                ('Gobelets consignés',
                 "<p>Le bouton « + Ajouter une consigne » crée deux articles : Consigne et Retour consigne. Le "
                 "gobelet rendu est déduit de la note et le bilan affiche à part les consignes encaissées et rendues, "
                 "sans les mélanger aux ventes.</p>"),
                ('Le soir, la recette article par article',
                 "<p>Le Bilan donne la recette totale, les espèces et la carte séparément, et pour chaque article le "
                 "nombre vendu et le montant. Vous voyez combien de bières et de crêpes sont parties. Envoyez le "
                 "récapitulatif des ventes en PDF au trésorier, puis choisissez « Clôturer l’événement » : la recette "
                 "part dans les archives et le match suivant repart de zéro.</p>"),
            ],
            faq=[
                ("Existe-t-il une application de caisse gratuite pour une buvette d'association ?",
                 "Tapkasa est gratuit jusqu'à 10 notes payées par jour sur un appareil, sans inscription. Une buvette "
                 "qui tourne tout l'après-midi dépasse vite cette limite. Il faut alors Tapkasa Pro, que les nouveaux "
                 "abonnés essaient gratuitement pendant 14 jours, ou le pass événement : un achat unique dans "
                 "l'application qui débloque Pro sur cet appareil pendant 72 heures."),
                ('Comment gérer le fond de caisse avec Tapkasa ?',
                 "Tapkasa n'enregistre pas de fond de caisse. Comptez-le à la main avant d'ouvrir et notez-le. Le "
                 "soir, la caisse doit contenir ce fond plus les espèces affichées dans le Bilan."),
                ('Tapkasa remplace-t-il une caisse enregistreuse à la buvette ?',
                 "Il fait le calcul : prix, total, monnaie à rendre et recette. Ce n'est pas un logiciel de caisse "
                 "certifié et il n'imprime ni tickets ni jetons. Vérifiez vos obligations auprès de votre comptable "
                 "ou du service des impôts."),
                ('Faut-il du réseau à la buvette du stade ?',
                 "Non. La vente, le bilan et la sauvegarde fonctionnent sur le téléphone. Internet ne sert qu'à "
                 "télécharger l'application, à acheter Tapkasa Pro et à relier un iPhone à un Android."),
            ],
        ),
    ),
)

# Page du générateur de billets de tombola (tapkasa/raffle-tickets.js). Mots d'après les suggestions Google du
# 7 décembre 2026, voir RAFFLE-KEYWORDS.md. Même structure que texts_en.py.
T['tickets'] = dict(
    path='fr/billets-de-tombola-a-imprimer/', card='Billets de tombola à imprimer',
    title='Billets de tombola à imprimer gratuits, numérotés avec souche | Tapkasa',
    desc="Billets de tombola gratuits : saisissez votre fête, choisissez les numéros et imprimez des billets numérotés "
         "avec souche, ou enregistrez-les en PDF. A4 ou Letter, dans le navigateur.",
    h1='Billets de tombola à imprimer, numérotés et avec souche',
    lede="Saisissez le nom de votre tombola, choisissez le premier et le dernier numéro, puis imprimez. Chaque billet "
         "a son propre numéro et la souche le reprend pour le tirage. Gratuit, sans inscription, et rien ne quitte "
         "votre navigateur.",
    rules="Renseignez-vous sur les règles locales des tombolas avant de vendre les billets.",
    form=dict(
        g_text='Texte du billet', ev='Nom de la fête ou de la tombola', org='Organisateur (facultatif)',
        when='Date et lieu (facultatif)', price='Prix du billet (facultatif)', g_no='Numéros',
        **{'from': 'Premier numéro'}, to='Dernier numéro', prefix='Préfixe ou lettre de série (facultatif)',
        pad='Tous les numéros de même longueur (001, 002, 003)', g_layout='Mise en page', layout='Billets par page',
        layouts={5: '5 grands billets par page', 10: '10 billets par page', 20: '20 petits billets par page'},
        stub='Souche détachable avec le même numéro', lines='Lignes nom et téléphone sur la souche',
        blanks='Billets perdants (sans lot)',
        blanks_help="Pour une tombola où chaque billet gagne ou perd : les numéros ci-dessus sont les billets "
                    "gagnants, les perdants s'impriment après. Laissez 0 pour un tirage classique.",
        print='Imprimer ou enregistrer en PDF', reset="Revenir à l'exemple",
        noscript='Le générateur a besoin de JavaScript. Activez-le pour créer vos billets.',
        preview='Aperçu de la première page',
        preview_note="Convient au A4 et au US Letter. Dans la fenêtre d'impression, gardez l'échelle à 100 %."),
    ex=dict(ev='Tombola de la kermesse', org="Association des parents d'élèves", when="19 juin 2027, cour de l'école",
            price='2 € le billet, 5 € les 3'),
    ui=dict(no='N°', name='Nom', phone='Téléphone', blank='Pas de lot', status='Billets : {n} · Pages : {p}',
            err_num='Saisissez des nombres entiers de 0 à 999999.',
            err_range='Le dernier numéro ne peut pas être inférieur au premier.',
            err_cap="2 000 billets au plus à la fois, perdants compris. Imprimez le reste en une deuxième fois, "
                    "par exemple à partir de 2001."),
    sections=[
        ('Imprimer et découper les billets',
         "<ul><li>Cliquez sur Imprimer ou enregistrer en PDF. Le navigateur imprime sur le papier choisi dans la "
         "fenêtre d'impression, A4 ou US Letter. Gardez l'échelle à 100 % et désactivez l'ajustement à la "
         "page.</li>"
         "<li>Pour garder un fichier, choisissez Enregistrer au format PDF comme imprimante. Vous pourrez "
         "l'imprimer plus tard ou le confier à une imprimerie de quartier.</li>"
         "<li>Découpez le long des traits en tirets. La ligne en pointillés sépare la souche : pliez-la plusieurs "
         "fois avant la fête et elle se détache proprement.</li>"
         "<li>Un papier plus épais (120 à 160 g/m²) se tient mieux, et une couleur de papier par soirée ou par prix "
         "de billet évite les mélanges.</li>"
         "<li>Plus de 2 000 billets ? Imprimez en plusieurs fois : 1 à 2000, puis 2001 à 4000.</li></ul>"),
        ('Billets de tombola avec billets perdants',
         "<p>Certaines tombolas se passent de tirage : on déplie le billet et on voit tout de suite s'il gagne. Dans "
         "ce cas, saisissez les billets gagnants comme plage de numéros, par exemple 1 à 60 pour 60 lots, et le "
         "nombre de billets perdants, par exemple 440. Les perdants portent le nom de la fête et « Pas de lot » à la "
         "place du numéro, sans souche. Découpez, pliez et mélangez bien tous les billets dans une boîte ou une "
         "urne.</p>"),
    ],
    app=('Billets imprimés et tombola dans Tapkasa',
         "<p>Tapkasa est notre application de caisse pour stands, kermesses et fêtes d'association. Elle gère aussi "
         "la tombola : les billets se vendent à la caisse comme n'importe quel article, Tapkasa tire les numéros "
         "gagnants lot par lot et suit la remise des lots. Tapkasa n'imprime pas de billets, ceux en papier se font "
         "sur cette page.</p>"
         "<p>Vente à une seule caisse : dans les Réglages de la tombola, réglez le premier numéro sur le premier "
         "numéro de vos billets imprimés. Après chaque paiement, Tapkasa affiche les numéros des billets vendus et "
         "vous remettez les billets portant les mêmes numéros. Vente à l'avance ou à plusieurs caisses : désactivez "
         "la numérotation dans les Réglages de la tombola et, avant le tirage, saisissez les plages vendues, par "
         "exemple 1 à 150 et 301 à 342. Laissez le préfixe vide si les billets doivent porter exactement les numéros "
         "avec lesquels Tapkasa travaille.</p>"
         '<p>%AVAIL% <a href="%RAFFLE%">Comment fonctionne la tombola dans Tapkasa</a></p>'),
    faq=[
        ('Le générateur de billets de tombola est-il gratuit ?',
         "Oui. Sans inscription et sans filigrane. Les billets sont créés dans votre navigateur et rien n'est "
         "envoyé. Seul ce navigateur garde le formulaire en mémoire, vous pouvez donc revenir en imprimer d'autres."),
        ('Comment enregistrer les billets de tombola en PDF ?',
         "Cliquez sur Imprimer ou enregistrer en PDF et choisissez Enregistrer au format PDF comme imprimante dans "
         "la fenêtre d'impression (sous Windows, Microsoft Print to PDF fonctionne aussi)."),
        ('Les billets tiennent-ils sur A4 et sur US Letter ?',
         "Oui. Chaque page de billets mesure 186 × 250 mm et tient donc sur A4 comme sur le format américain Letter. "
         "Choisissez le papier dans la fenêtre d'impression et gardez l'échelle à 100 %. Aucun billet n'est "
         "coupé entre deux pages."),
        ('Combien de billets puis-je imprimer à la fois ?',
         "Jusqu'à 2 000 billets par impression, avec des numéros jusqu'à 999999. Pour une tombola plus grande, "
         "commencez l'impression suivante au numéro suivant. Avec 20 petits billets par page, les billets 1 à 1000 "
         "tiennent sur 50 pages."),
        ('Les acheteurs peuvent-ils écrire leur nom sur la souche ?',
         "Oui. Activez les lignes nom et téléphone et la souche reçoit deux lignes à remplir. Gardez les souches "
         "dans une boîte : vous saurez qui appeler si un gagnant est déjà parti."),
    ],
)
