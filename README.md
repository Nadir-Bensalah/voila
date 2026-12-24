# Site de Voilà

La page d'accueil de l'app Voilà et ses pages légales. Site statique, sans cookie ni mesure d'audience, servi par GitHub Pages depuis le dossier `docs/`.

- `docs/index.html` : la page d'accueil. C'est aussi la source de l'en-tête et du pied de page.
- `docs/a/` : la feuille de style, le script, les images.
- `outils/pages.py` : fabrique `aide`, `confidentialite`, `conditions`, `mentions-legales` et `404` avec l'habillage de l'accueil.

Après un changement de l'accueil ou d'un texte :

    python3 outils/pages.py

Le jour où l'app sort : dans `docs/a/site.js`, passer `enLigne` à `true`. Les boutons, le bandeau et la première question se mettent à jour seuls.

Les écrans montrés sont des captures de l'app avec des magasins inventés.
