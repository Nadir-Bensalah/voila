#!/usr/bin/env python3
"""Fabrique les pages de texte (aide, confidentialité, conditions, mentions, 404) avec l'en-tête et le pied de docs/index.html.
   python3 outils/pages.py     Une seule source pour l'habillage : la page d'accueil."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / 'docs'
accueil = (R / 'index.html').read_text()
tete, reste = accueil.split('<p class="annonce"', 1)
entete = reste[reste.index('<header'):reste.index('</header>') + 9].replace('href="#haut"', 'href="./"').replace('href="#', 'href="./#')
pied = accueil[accueil.index('<footer'):]
BASE = 'https://nadir-bensalah.github.io/voila/'

def page(nom, titre, desc, corps, index=True):
    t = re.sub(r'<title>.*?</title>', f'<title>{titre}</title>', tete, flags=re.S)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, t)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + titre, t)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, t)
    t = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + BASE + ('' if nom == '404' else nom), t)
    if not index: t = t.replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"')
    (R / f'{nom}.html').write_text(t + entete + f'\n<main id="contenu" class="page seme">\n  <div class="cadre">\n{corps}\n  </div>\n</main>\n' + pied)

MAJ = 'Mise à jour le 24 décembre 2026'
CONTACT = '<a href="mailto:contact@capmedia.app">contact@capmedia.app</a>'

page('aide', "Aide de l'app Voilà", "Les réponses aux questions les plus fréquentes sur Voilà : la carte à l'entrée du magasin, la caisse, les listes, le partage et Voilà Plus.", f'''
<p class="surtitre">Aide</p>
<h1>Un souci avec une carte ?</h1>
<p class="intro">Les réponses les plus utiles sont ici. Sinon, écris à {CONTACT}.</p>

<h2>À l'entrée du magasin</h2>
<h3>Ma carte n'arrive pas</h3>
<p>Ouvre Voilà, touche la roue dentée, et regarde « À l'entrée du magasin ». Il faut la position sur « Toujours », la position exacte et les notifications. S'il manque quelque chose, touche « Activer ».</p>
<p>Ensuite, touche « Essayer maintenant » et verrouille ton iPhone. Une carte doit arriver 5 secondes après.</p>
<h3>Elle arrive trop tard</h3>
<p>L'iPhone peut mettre quelques minutes à signaler ton arrivée, surtout dans une galerie ou un parking couvert. Pour être tranquille, touche « Faire mes courses » avant de partir : la carte s'affiche en direct sur l'écran verrouillé, pendant 8 heures. Ouvrir Voilà dans le magasin montre aussi la bonne carte tout de suite.</p>
<h3>Mon magasin n'est pas connu</h3>
<p>Une fois sur place, ouvre la carte, puis « Magasins proches », et touche « Ajouter l'endroit où je suis ». La liste livrée avec l'app couvre la France.</p>
<h3>Je ne veux plus être prévenu dans un magasin</h3>
<p>Garde le doigt appuyé sur la notification et touche « Ne plus m'avertir ici ». Pour revenir en arrière : la carte, « Magasins proches », glisse la ligne vers la gauche.</p>

<h2>En caisse</h2>
<h3>Le code-barres ne passe pas</h3>
<p>Ouvre la carte et touche « Plein écran ». Si le lecteur ne le lit toujours pas, dicte le numéro écrit sous le code. Vérifie aussi que ce numéro est le même que sur ta carte d'origine.</p>
<h3>L'écran est trop lumineux</h3>
<p>Voilà monte la luminosité à l'ouverture, pour que la caisse lise bien le code, et te la rend quand tu sors. Pour qu'elle ne monte que sur une carte ouverte : Réglages de Voilà, « Écran toujours lumineux ».</p>
<h3>La montre affiche un numéro au lieu du code</h3>
<p>Certains codes sont trop longs pour être lisibles sur la montre. Montre alors ton iPhone.</p>

<h2>Listes, bons et Siri</h2>
<h3>Mes listes de courses</h3>
<p>Ouvre « Listes » et choisis un magasin. Sépare tes articles par des virgules pour en ajouter plusieurs d'un coup. Pendant « Faire mes courses », touche « Liste » sur l'écran verrouillé pour cocher sans ouvrir l'app.</p>
<h3>Un bon de réduction</h3>
<p>Touche « + » puis « Bon de réduction », note la remise, le code et la date de fin. Voilà te prévient une semaine avant, la veille et le jour même.</p>
<h3>Demander ma carte à Siri</h3>
<p>Dis « Montre une carte avec Voilà ». Le nom de l'app doit faire partie de la phrase, c'est une règle d'Apple.</p>

<h2>Mes cartes</h2>
<h3>Ajouter plusieurs cartes d'un coup</h3>
<p>Touche « + », puis « Retrouver mes cartes en photo ». Choisis des photos de tes cartes ou des captures d'écran, vérifie les magasins proposés, puis ajoute.</p>
<h3>Changer l'allure de la carte ouverte</h3>
<p>Réglages de Voilà, « Carte ouverte » : « Aérée » garde la couleur de l'enseigne, « Deux tons » donne une carte blanche.</p>
<h3>Changer d'iPhone</h3>
<p>Laisse « Garder mes cartes sur iCloud » activé et connecte le nouvel iPhone au même compte Apple. Tes codes confidentiels suivent si tes mots de passe sont synchronisés avec iCloud.</p>
<h3>Partager avec quelqu'un</h3>
<p>Dans les réglages de Voilà, ouvre « Portefeuille à deux », puis « Inviter quelqu'un ». Le lien ne sert qu'une fois. L'autre personne installe Voilà avant de le toucher. Elle n'a rien à payer.</p>

<h2>Voilà Plus</h2>
<h3>Retrouver mon achat</h3>
<p>Réglages de Voilà, « Voilà Plus », puis « Restaurer mon achat », avec le compte Apple qui a payé. C'est un achat unique : il n'y a rien à renouveler.</p>
<h3>Être remboursé</h3>
<p>C'est Apple qui encaisse et rembourse. La demande se fait sur <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>

<h2>Nous écrire</h2>
<p>Dis-nous ton modèle d'iPhone, le magasin et ce qui s'est passé. N'envoie jamais ton code confidentiel.</p>
<dl><dt>E-mail</dt><dd>{CONTACT}</dd><dt>Éditeur</dt><dd>Capmedia Digital, Amiens</dd><dt>Coordonnées complètes</dt><dd><a href="mentions-legales">Mentions légales</a></dd></dl>''')

page('confidentialite', "Confidentialité de l'app Voilà", "Voilà n'a ni compte, ni publicité, ni mesure d'audience. Tes cartes, tes codes et ta position ne sont jamais envoyés à l'éditeur.", f'''
<p class="surtitre">Confidentialité</p>
<h1>Tes cartes sont à toi.</h1>
<p class="date">{MAJ}</p>
<p class="intro">Voilà n'a ni compte à créer, ni publicité, ni mesure d'audience. Tes cartes, tes tickets, tes codes et ta position ne sont jamais envoyés à Capmedia Digital, qui édite l'app.</p>

<h2>Tes cartes et tes tickets</h2>
<p>Ils sont enregistrés dans ton iPhone : nom du magasin, numéro, solde, dates, listes de courses, notes et photos que tu ajoutes.</p>
<p>L'option « Garder mes cartes sur iCloud » les copie dans <b>ton propre espace iCloud</b>, chiffrés, pour que tu les retrouves sur un autre iPhone. Nous n'avons pas accès à cet espace. Tu peux couper cette option dans les réglages de Voilà.</p>
<p>Si tu utilises une Apple Watch, l'iPhone lui envoie directement tes cartes.</p>

<h2>Tes codes confidentiels</h2>
<p>Ils sont gardés dans le trousseau d'Apple, sur ton iPhone et, si ton trousseau iCloud est activé, sur tes autres appareils Apple. Le trousseau iCloud est chiffré de bout en bout. Voilà demande Face ID, Touch ID ou le code de l'iPhone avant de montrer un code. Un code n'est jamais partagé avec une autre personne.</p>

<h2>Ta position</h2>
<p>Elle sert à une seule chose : te montrer la bonne carte dans le bon magasin. Voilà la compare, <b>dans ton iPhone</b>, à une liste de magasins livrée avec l'app. Aucun historique de tes déplacements n'est gardé et rien ne nous est envoyé. L'iPhone retient seulement, pendant une journée, les magasins où Voilà t'a prévenu, pour ne pas te déranger deux fois.</p>
<p>Avec l'accès « Toujours », la comparaison se fait aussi quand l'app est fermée. Près d'un de tes magasins, Voilà suit ta position pendant 8 minutes au plus, puis s'arrête. Pendant « Faire mes courses », elle la suit jusqu'à ce que tu termines, 8 heures au plus. Tout se passe dans l'iPhone, sans historique.</p>
<p>Si tu touches « Ajouter l'endroit où je suis », cet endroit est enregistré avec la carte, sur ton iCloud si l'option est active, et chez la personne avec qui tu partages cette carte.</p>
<p>La carte des magasins proches est affichée par Plans, le service d'Apple.</p>

<h2>Tes photos et l'appareil photo</h2>
<p>L'appareil photo lit les codes-barres et photographie tes cartes et tes tickets. Voilà ne voit que les photos que tu choisis. Elles sont lues dans ton iPhone, sans être envoyées pour analyse.</p>

<h2>Le portefeuille à deux</h2>
<p>Quand tu invites quelqu'un, les cartes, les listes et les tickets que tu choisis passent par le <b>partage d'iCloud</b>. Seule cette personne peut les voir et les modifier. Voilà lui montre ton nom, tel qu'il est enregistré sur ton compte Apple, et te montre le sien. À la fin du partage, chacun garde une copie de ce qui était partagé.</p>

<h2>Les apps des enseignes</h2>
<p>Le bouton « Ouvrir l'app » ouvre l'app de l'enseigne, ou sa page sur l'App Store. Voilà ne lui transmet rien : ni ta carte, ni ta position.</p>

<h2>L'achat de Voilà Plus</h2>
<p>Le paiement est géré par Apple. Nous ne voyons ni ton nom, ni ta carte bancaire. L'app garde seulement, dans l'iPhone, le fait que l'achat est débloqué.</p>

<h2>Ce qu'Apple peut nous transmettre</h2>
<p>Voilà ne contient aucun outil de suivi. Apple nous fournit des chiffres d'ensemble sur les téléchargements et les ventes. Si tu as accepté le partage avec les développeurs dans les réglages de ton iPhone, Apple peut aussi nous transmettre des rapports de plantage, sans ton identité.</p>

<h2>Garder, effacer, changer d'avis</h2>
<p>Tes données restent tant que tu les gardes.</p>
<p><b>Effacer une carte ou un ticket :</b> ouvre sa fiche et supprime-la. Son contenu, sa photo et son code sont effacés de l'iPhone et de ton iCloud. Il reste sur iCloud un simple repère de suppression, sans contenu, pour qu'elle ne revienne pas depuis un autre appareil.</p>
<p><b>Tout effacer :</b> supprime d'abord tes cartes et tes tickets dans Voilà, puis l'app. Pour vider aussi l'espace iCloud : Réglages de l'iPhone, ton nom, iCloud, Stockage, Voilà.</p>
<p><b>Retirer une autorisation :</b> Réglages de l'iPhone, Apps, Voilà. Sans la position ni les notifications, tes cartes restent utilisables à la main.</p>

<h2>Ce site</h2>
<p>Ce site est statique : il ne dépose aucun cookie et ne mesure pas ta visite. Il est hébergé par GitHub, qui reçoit comme tout hébergeur l'adresse IP de ton appareil pour t'envoyer les pages.</p>

<h2>Si tu nous écris</h2>
<p>Ton adresse e-mail et ton message servent uniquement à te répondre. Ils sont effacés sur simple demande.</p>
<p>Tu as un droit d'accès, de rectification et d'effacement sur ces échanges. Écris à l'adresse ci-dessous. Tu peux aussi saisir la CNIL, sur <a href="https://www.cnil.fr">cnil.fr</a>.</p>

<h2>Qui édite Voilà</h2>
<dl><dt>Éditeur</dt><dd>Capmedia Digital</dd><dt>Contact</dt><dd>{CONTACT}</dd><dt>Coordonnées complètes</dt><dd><a href="mentions-legales">Mentions légales</a></dd></dl>
<p>Si cette page change, la nouvelle date est indiquée en haut.</p>''')

page('conditions', "Conditions d'utilisation de Voilà", "Les règles d'utilisation de l'app Voilà et de l'achat Voilà Plus : ce que fait l'app, ce qu'elle ne garantit pas, le prix, le remboursement et les litiges.", f'''
<p class="surtitre">Conditions d'utilisation</p>
<h1>Les règles, en clair.</h1>
<p class="date">{MAJ}</p>
<p class="intro">Ces conditions s'appliquent à l'app Voilà pour iPhone et Apple Watch, et à l'achat Voilà Plus. En installant l'app, tu les acceptes.</p>

<h2>1. Ce que couvrent ces conditions</h2>
<p>Voilà est éditée par Capmedia Digital (voir les <a href="mentions-legales">mentions légales</a>). L'app est distribuée par l'App Store d'Apple. Le <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">contrat de licence standard d'Apple</a> s'applique aussi à ton usage de l'app. En cas de contradiction sur un point que la loi nous laisse régler, ce sont les présentes conditions qui s'appliquent.</p>

<h2>2. Ce que fait Voilà</h2>
<p>Voilà range dans ton iPhone les cartes de fidélité, les cartes cadeaux, les bons de réduction, les listes de courses et les tickets que tu y ajoutes, et te montre la bonne carte quand tu entres dans un magasin connu.</p>
<p>L'app s'utilise sans compte. Elle t'est concédée pour ton usage personnel, sur les appareils Apple qui t'appartiennent ou que tu contrôles.</p>

<h2>3. Tes cartes restent celles des enseignes</h2>
<p>Voilà affiche le numéro et le code-barres que tu as saisis. Elle n'émet aucune carte et n'est liée à aucune enseigne. Chaque carte reste soumise aux règles de son enseigne : c'est elle qui décide d'accepter ou non une carte présentée sur un téléphone, et c'est elle qui gère tes points, tes avantages et ton solde.</p>
<p>Le solde d'une carte cadeau et la date de fin d'un bon sont ceux que tu as notés. Voilà ne les vérifie pas auprès de l'enseigne. Garde les originaux tant qu'ils ont de la valeur.</p>

<h2>4. La carte à l'entrée du magasin</h2>
<p>L'arrivée de la carte dépend de ton iPhone : autorisations de position et de notifications, réception, batterie, réglages d'économie d'énergie. L'iPhone peut signaler ton arrivée avec quelques minutes de retard, ou pas du tout. Tes cartes restent toujours utilisables en ouvrant l'app.</p>
<p>La liste des magasins couvre la France et vient d'OpenStreetMap. Elle peut contenir des erreurs ou des magasins fermés.</p>

<h2>5. Gratuit, et Voilà Plus</h2>
<p>L'app est gratuite. Les cartes de fidélité et les listes de courses sont sans limite. Sans achat, tu peux garder 1 carte cadeau, 3 bons de réduction en cours et 3 tickets.</p>
<p><b>Voilà Plus</b> est un achat unique, sans abonnement. Il retire ces limites et permet d'inviter une personne dans ton portefeuille à deux. Le prix affiché dans l'app au moment de l'achat fait foi : 4,99 € TTC en France à la date de cette page. Le paiement est encaissé par Apple, sur ton compte Apple.</p>
<p>L'achat est lié à ton compte Apple. Tu le retrouves sur un autre iPhone avec « Restaurer mon achat », et il se partage avec le partage familial d'Apple.</p>

<h2>6. Rétractation et remboursement</h2>
<p>Voilà Plus est un contenu numérique fourni tout de suite après l'achat. En l'achetant, tu demandes cette fourniture immédiate et tu reconnais perdre ton droit de rétractation de quatorze jours, comme le prévoit le Code de la consommation.</p>
<p>Les remboursements sont décidés et versés par Apple. La demande se fait sur <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Si quelque chose ne marche pas, écris-nous d'abord : nous préférons corriger.</p>
<p>Tu bénéficies de la garantie légale de conformité prévue par le Code de la consommation pour les contenus numériques.</p>

<h2>7. Tes contenus et le partage</h2>
<p>Ce que tu ajoutes dans Voilà reste à toi et reste dans ton iPhone, et dans ton iCloud si tu l'actives. Dans un portefeuille à deux, la personne invitée voit et peut modifier ce que tu choisis de partager. N'ajoute que des cartes que tu as le droit d'utiliser.</p>

<h2>8. Disponibilité et responsabilité</h2>
<p>Nous faisons de notre mieux pour que l'app marche bien, et nous la corrigeons quand elle ne marche pas. Nous ne pouvons pas promettre qu'elle fonctionnera sans interruption ni erreur, ni qu'une caisse lira toujours un code affiché sur un écran.</p>
<p>Nous ne répondons pas d'un avantage perdu, d'un bon expiré ou d'une carte refusée en magasin. Rien dans ces conditions ne limite les droits que la loi te donne en tant que consommateur, ni notre responsabilité quand la loi interdit de la limiter.</p>
<p>Sauvegarde ce qui compte : active iCloud, ou utilise « Exporter mes cartes » dans les réglages.</p>

<h2>9. Marques</h2>
<p>Les noms et les logos des enseignes appartiennent à leurs propriétaires. Ils servent seulement à reconnaître les cartes que tu possèdes. Le nom Voilà, son icône, ses textes et ses écrans appartiennent à leur éditeur.</p>

<h2>10. Données personnelles</h2>
<p>Voilà ne collecte aucune donnée personnelle. Le détail est dans la <a href="confidentialite">politique de confidentialité</a>.</p>

<h2>11. Modifications</h2>
<p>Ces conditions peuvent évoluer avec l'app. La date en haut de page indique la dernière version. Un changement ne retire jamais un achat déjà fait.</p>

<h2>12. Droit applicable et litiges</h2>
<p>Ces conditions sont soumises au droit français. En cas de désaccord, écris d'abord à {CONTACT} : nous répondons.</p>
<p>Si le désaccord persiste, tu peux saisir gratuitement le médiateur de la consommation dont relève l'éditeur : CM2C, Centre de la Médiation de la Consommation de Conciliateurs de Justice, 49 rue de Ponthieu, 75008 Paris, sur <a href="https://www.cm2c.net/declarer-un-litige.php">cm2c.net</a>, au plus tard un an après ta réclamation écrite. Tu peux aussi utiliser la plateforme européenne de règlement en ligne des litiges, ou saisir le tribunal compétent.</p>''')

page('mentions-legales', "Mentions légales de Voilà", "Qui édite l'app Voilà et ce site, qui les héberge, et à qui écrire.", f'''
<p class="surtitre">Mentions légales</p>
<h1>Qui est derrière Voilà.</h1>
<p class="date">{MAJ}</p>

<h2>Éditeur du site et de l'app</h2>
<dl>
<dt>Éditeur</dt><dd>Nadir Ben Salah</dd>
<dt>Enseigne</dt><dd>Capmedia Digital</dd>
<dt>Statut</dt><dd>Entrepreneur individuel (micro-entreprise)</dd>
<dt>Adresse</dt><dd>76 rue du Professeur Christian Cabrol, 80000 Amiens, France</dd>
<dt>SIREN</dt><dd>814 051 769</dd>
<dt>TVA</dt><dd>Non applicable, article 293 B du Code général des impôts</dd>
<dt>Contact</dt><dd>{CONTACT}</dd>
<dt>Directeur de la publication</dt><dd>Nadir Ben Salah</dd>
</dl>
<p>Les coordonnées complètes de Capmedia Digital sont aussi sur <a href="https://capmedia.app/mentions">capmedia.app/mentions</a>.</p>

<h2>Hébergement</h2>
<p><b>Ce site</b> est hébergé par GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis (<a href="https://pages.github.com">GitHub Pages</a>).</p>
<p><b>L'app</b> n'a pas de serveur. Tes cartes sont dans ton iPhone et, si tu l'actives, dans ton propre espace iCloud, hébergé par Apple.</p>

<h2>Ce que montre le site</h2>
<p>Les écrans de l'app présentés ici montrent des magasins et des numéros de carte inventés.</p>

<h2>Propriété intellectuelle</h2>
<p>Le nom Voilà, son icône, les visuels et les textes de ce site appartiennent à leur éditeur. Toute reprise au-delà d'une courte citation avec lien demande son accord écrit.</p>
<p>Les noms et les logos des enseignes appartiennent à leurs propriétaires. Voilà n'est liée à aucune enseigne.</p>
<p>La liste des magasins de l'app vient d'<a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, © ses contributeurs, sous licence ODbL.</p>
<p>Apple, iPhone, Apple Watch, Face ID, Siri, iCloud et App Store sont des marques d'Apple Inc.</p>

<h2>Médiation de la consommation</h2>
<p>Le médiateur de la consommation dont relève l'éditeur est CM2C, Centre de la Médiation de la Consommation de Conciliateurs de Justice, 49 rue de Ponthieu, 75008 Paris. Tu peux le saisir gratuitement sur <a href="https://www.cm2c.net/declarer-un-litige.php">cm2c.net</a>, après avoir d'abord écrit à {CONTACT}, et au plus tard un an après cette réclamation.</p>

<h2>Cookies et données</h2>
<p>Ce site ne dépose aucun cookie et ne mesure pas ta visite. Le détail est dans la <a href="confidentialite">politique de confidentialité</a>, et les règles d'usage de l'app dans les <a href="conditions">conditions d'utilisation</a>.</p>''')

page('404', "Page introuvable · Voilà", "Cette page n'existe pas.", '''
<p class="surtitre">Erreur 404</p>
<h1>Cette carte n'est pas dans la pile.</h1>
<p class="intro">La page que tu cherches n'existe pas, ou plus.</p>
<p style="margin-top:28px"><a class="bouton" href="./">Revenir à l'accueil</a></p>''', index=False)
print('pages écrites')
