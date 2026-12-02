# Test des liens pour Bitbucket

Fichier de test temporaire. Il sert uniquement à voir quelles formes de lien fonctionnent sur Bitbucket Server **et** sur GitHub, avant de modifier les vrais liens de l'ontologie. Aucune définition n'est concernée. Il sera supprimé une fois le test fini.

**Mode d'emploi :** ouvre ce fichier dans Bitbucket (vue rendue, pas la vue source), clique chaque lien, puis note le résultat dans la grille en bas : **OK** (la bonne page s'ouvre et, pour une ancre, elle défile jusqu'au bon titre), **Page** (la bonne page s'ouvre mais reste en haut), **KO** (erreur ou mauvaise page).

## A. Liens vers une autre page (sans ancre)

- A1. Chemin relatif simple : [ontology/foundation.md](ontology/foundation.md)
- A2. Chemin relatif avec `./` : [./ontology/foundation.md](./ontology/foundation.md)
- A3. Chemin relatif vers un sous-dossier plus profond : [domains/clearing-give-up-and-acceptance/concepts.md](domains/clearing-give-up-and-acceptance/concepts.md)
- A4. Chemin depuis la racine du dépôt (commence par `/`) : [/ontology/foundation.md](/ontology/foundation.md)

## B. Liens vers un titre d'une autre page

La page cible contient le titre `### Give-up Registration` et le titre `### Give-up / Take-up Process`.

- B1. Ancre format GitHub : [concepts.md#give-up-registration](domains/clearing-give-up-and-acceptance/concepts.md#give-up-registration)
- B2. Ancre format Bitbucket : [concepts.md#markdown-header-give-up-registration](domains/clearing-give-up-and-acceptance/concepts.md#markdown-header-give-up-registration)
- B3. Titre avec « / », format GitHub : [concepts.md#give-up--take-up-process](domains/clearing-give-up-and-acceptance/concepts.md#give-up--take-up-process)
- B4. Titre avec « / », format Bitbucket : [concepts.md#markdown-header-give-up-take-up-process](domains/clearing-give-up-and-acceptance/concepts.md#markdown-header-give-up-take-up-process)

## C. Liens vers un titre de cette même page

- C1. Format GitHub : [#titre-cible-un](#titre-cible-un)
- C2. Format Bitbucket : [#markdown-header-titre-cible-un](#markdown-header-titre-cible-un)
- C3. Titre avec « / », format GitHub : [#titre-cible--deux](#titre-cible--deux)
- C4. Titre avec « / », format Bitbucket : [#markdown-header-titre-cible-deux](#markdown-header-titre-cible-deux)

## D. Ancre HTML explicite

Les cibles `<a id="...">` et `<a name="...">` sont placées juste avant les titres « Cible HTML » plus bas.

- D1. Vers `<a id="cible-html-id">` (même page) : [#cible-html-id](#cible-html-id)
- D2. Vers `<a name="cible-html-name">` (même page) : [#cible-html-name](#cible-html-name)
- D3. Même ancre `id`, mais en passant par le nom du fichier (simule un lien depuis une autre page) : [test ancre pour bitbucket.md#cible-html-id](test%20ancre%20pour%20bitbucket.md#cible-html-id)

## E. Lien vers un dossier

- E1. Dossier : [domains/](domains/)
- E2. Dossier sans barre finale : [domains](domains)

## F. Lien absolu vers GitHub

- F1. Page : [github.com/…/ontology/foundation.md](https://github.com/GaelFrance/ontologie/blob/main/ontology/foundation.md)
- F2. Page et ancre : [github.com/…/concepts.md#give-up-registration](https://github.com/GaelFrance/ontologie/blob/main/domains/clearing-give-up-and-acceptance/concepts.md#give-up-registration)

Sur Bitbucket, F1 et F2 ne peuvent marcher que si tu as encore accès à GitHub depuis ton poste. Ils servent seulement de point de comparaison.

## Grille de résultats

Remplace le blanc par OK, Page ou KO.

| Lien | Forme | GitHub | Bitbucket |
|---|---|---|---|
| A1 | relatif simple | | |
| A2 | relatif avec `./` | | |
| A3 | relatif, sous-dossier profond | | |
| A4 | depuis la racine `/` | | |
| B1 | autre page, ancre GitHub | | |
| B2 | autre page, ancre Bitbucket | | |
| B3 | autre page, titre avec « / », GitHub | | |
| B4 | autre page, titre avec « / », Bitbucket | | |
| C1 | même page, ancre GitHub | | |
| C2 | même page, ancre Bitbucket | | |
| C3 | même page, titre avec « / », GitHub | | |
| C4 | même page, titre avec « / », Bitbucket | | |
| D1 | ancre HTML `id` | | |
| D2 | ancre HTML `name` | | |
| D3 | ancre HTML via le nom du fichier | | |
| E1 | dossier `domains/` | | |
| E2 | dossier `domains` | | |
| F1 | absolu GitHub, page | | |
| F2 | absolu GitHub, ancre | | |

Une question en plus, utile pour la suite : dans Bitbucket, si tu survoles un titre de ce fichier, un petit lien ou symbole apparaît-il ? Si oui, copie-le et colle l'adresse ici : ______

## Cibles

Du texte de remplissage pour que la page soit assez longue et qu'on voie le défilement.

Ligne 1.

Ligne 2.

Ligne 3.

Ligne 4.

Ligne 5.

Ligne 6.

Ligne 7.

Ligne 8.

Ligne 9.

Ligne 10.

### Titre cible un

Si tu lis ceci en haut de l'écran après C1 ou C2, le lien fonctionne.

Ligne 1.

Ligne 2.

Ligne 3.

Ligne 4.

Ligne 5.

Ligne 6.

Ligne 7.

Ligne 8.

Ligne 9.

Ligne 10.

### Titre cible / deux

Si tu lis ceci en haut de l'écran après C3 ou C4, le lien fonctionne.

Ligne 1.

Ligne 2.

Ligne 3.

Ligne 4.

Ligne 5.

Ligne 6.

Ligne 7.

Ligne 8.

Ligne 9.

Ligne 10.

<a id="cible-html-id"></a>
### Cible HTML avec id

Si tu lis ceci en haut de l'écran après D1 ou D3, l'ancre HTML `id` fonctionne.

Ligne 1.

Ligne 2.

Ligne 3.

Ligne 4.

Ligne 5.

Ligne 6.

Ligne 7.

Ligne 8.

Ligne 9.

Ligne 10.

<a name="cible-html-name"></a>
### Cible HTML avec name

Si tu lis ceci en haut de l'écran après D2, l'ancre HTML `name` fonctionne.

Ligne 1.

Ligne 2.

Ligne 3.

Ligne 4.

Ligne 5.

Ligne 6.

Ligne 7.

Ligne 8.

Ligne 9.

Ligne 10.

Ligne 11.

Ligne 12.

Ligne 13.

Ligne 14.

Ligne 15.

Ligne 16.

Ligne 17.

Ligne 18.

Ligne 19.

Ligne 20.
