// Francouzština (fr-FR v App Store i v Google Play).
const LINKS = `Conditions d’utilisation : https://www.deriverge.com/tapkasa/terms.html
Politique de confidentialité : https://www.deriverge.com/tapkasa/privacy.html`;
export default {
  stores: { as: 'l’App Store', gp: 'Google Play' },
  as: {
    locale: 'fr-FR',
    name: 'Tapkasa : caisse pour stands',
    subtitle: 'Marché de Noël, kermesse, bar',
    keywords: 'buvette,association,enregistreuse,brocante,vide-grenier,consigne,monnaie,fête,tombola,tirage,lot',
  },
  play: {
    locale: 'fr-FR',
    title: 'Tapkasa : caisse pour stands',
    shortXmas: 'Caisse pour marché de Noël et kermesse : consignes, commandes, sans internet.',
    shortYear: 'Caisse pour stand, kermesse et buvette : consignes, commandes, sans internet.',
  },
  promoXmas: 'Marché de Noël, kermesse ou vin chaud ? Saisissez le menu et encaissez sans inscription ni internet. Consigne en un geste, commandes numérotées sur un second téléphone.',
  promoYear: 'Marché, kermesse ou buvette de club ? Saisissez le menu et encaissez sans inscription ni internet. Consigne en un geste, commandes numérotées sur un second téléphone.',
  // Saison des bals (janvier à mars), seulement avec la version 1.4.0 (tombola).
  promoBall: 'Bal, soirée d’association ou kermesse : vendez les billets de tombola comme un article, l’app les numérote et tire les gagnants, le gros lot en dernier. Sans internet.',
  wn108: `• Consignes : la consigne d’un gobelet ou d’une tasse devient un article, le retour se fait d’un geste. Le bilan affiche séparément les consignes encaissées et rendues.
• Pas de surprise à la limite : la version gratuite vous prévient avant la limite du jour.
• Pas de réseau sur le stand ? Vous terminez quand même l’addition en cours et recevez une seule fois une réserve de 10 paiements.`,
  wn109: `Corrections et finitions pour la saison des marchés.

Nouveau depuis la 1.0.8 :
• Consignes : la consigne d’un gobelet ou d’une tasse devient un article, le retour se fait d’un geste.
• La version gratuite vous prévient avant la limite du jour.
• Pas de réseau sur le stand ? Vous terminez quand même l’addition en cours et recevez une seule fois une réserve de 10 paiements.`,
  desc: (store) => `La caisse pour stand, marché de Noël, kermesse, buvette et fête d’association. Saisissez votre menu et encaissez en deux minutes : sans inscription, sans compte, sans internet.

Tapkasa calcule et enregistre vos ventes, mais ne traite aucun paiement. Rien n’est donc bloqué ni vérifié, et il n’y a aucune commission sur les paiements. Les espèces vont dans votre caisse, la carte passe par votre propre terminal.

Un second téléphone affiche les commandes numérotées et les lit à voix haute. La consigne des gobelets et des tasses se gère d’un geste. Gratuit : 10 paiements par jour. Pour tout un marché, essayez Tapkasa Pro gratuitement pendant 14 jours.

UNE VENTE EN TROIS GESTES
• Chaque article est une carte de couleur. L’équipe la reconnaît avant même de lire le nom.
• Un appui ajoute l’article à l’addition, un appui long en retire un.
• « + Autre montant » pour tout ce qui n’est pas au menu.

ESPÈCES ET CARTE
• En espèces, saisissez ce que le client vous donne et Tapkasa affiche la monnaie à rendre.
• Par carte, vous encaissez sur votre propre terminal et confirmez simplement le montant.

CONSIGNES
• La consigne d’un gobelet ou d’une tasse de vin chaud est une carte comme les autres, le retour de consigne une carte à prix négatif.
• Le retour est déduit de l’addition. Une addition qui ne contient que des retours ne compte pas dans la limite du jour et n’apparaît pas dans les commandes.

COMMANDES ET COMPTOIR
• Chaque addition payée devient une commande numérotée.
• Un second téléphone ou une tablette passe en rôle Comptoir : les commandes y arrivent toutes seules, vous cochez les articles et « Servie » clôt la commande.
• Deux iPhone ou deux téléphones Android (Android 13 ou plus récent) s’appairent même sans internet. Un iPhone et un Android ont besoin d’internet pour s’appairer.

BILAN ET CLÔTURE
• Recette totale, espèces et carte, quantités vendues par article.
• Récapitulatif des ventes en PDF pour n’importe quelle période, avec vos coordonnées et, au besoin, le détail de la TVA.
• Plusieurs événements en parallèle, clôture avec archive.
• 9 langues et 33 devises.

TOMBOLA
• Les billets se vendent comme un article normal. L’application les numérote et indique après le paiement quels billets remettre.
• En fin de soirée, elle tire les gagnants lot par lot, le gros lot en dernier. Gagnant absent ? Tirez à nouveau.
• Le numéro gagnant s’affiche en grand pour toute la salle.
• Gain immédiat et vérification d’un billet par numéro.
• La remise des lots se coche, la liste des gagnants se partage en texte ou s’imprime en PDF.
• Gratuit jusqu’à 10 lots, sans limite avec Tapkasa Pro ou un pass événement.
• Tapkasa est une aide pour les tombolas avec billets papier sur place : aucun billet vendu en ligne, rien n’est versé.

VOS DONNÉES VOUS APPARTIENNENT
• Sans compte, tout reste sur l’appareil. Pas d’analytique, pas de publicité.
• Sauvegarde gratuite dans un fichier, y compris pour un nouveau téléphone. Ou un compte gratuit et facultatif qui synchronise vos appareils.

GRATUIT ET PRO
Gratuit : la caisse complète sur un appareil, 10 additions payées par jour. L’application vous prévient avant d’atteindre la limite.
Tapkasa Pro (abonnement) : encaissements illimités et appairage d’un second appareil. Un seul abonnement suffit pour le stand, le comptoir se connecte gratuitement. Les nouveaux abonnés profitent de 14 jours d’essai gratuit. Facturé via ${store}, résiliable à tout moment dans les réglages de votre compte.

CE QUE TAPKASA N’EST PAS
• Elle ne traite pas les paiements et n’est pas un terminal de paiement.
• Ce n’est pas un logiciel de caisse certifié (NF525). Utilisez-la là où la réglementation le permet : associations, kermesses, ventes caritatives, suivi interne.
• Pas de gestion de stock ni de comptabilité.

${LINKS}`,
};
