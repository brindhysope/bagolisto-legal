# Matrice de relecture des pages juridiques — issue 931

## Périmètre et référence

La matrice couvre les pages V2 rendues dans les 37 locales du dépôt, soit les
conditions d’utilisation (12 sections) et la politique de confidentialité
(14 sections). Elle comprend aussi les préambules, menus de langue et
métadonnées des 74 pages.

La référence est la version française V2 en vigueur au 22 décembre 2026 et les
traductions présentes dans les pages rendues par le dépôt. Les colonnes de texte
avant/après reprennent intégralement chaque élément corrigé et comparent l’état
de référence à la V2 courante.

Fichiers français de référence dans le commit `8376518beccedb817791dc7a51052f57af032084` :

- Confidentialité : `privacy-policy/index.html`, blob `a1bc4429ab3952fee7e8cfec7d8dd0c57427570f`.
- Conditions : `terms/index.html`, blob `d330244912fd18bd2067893921b5e977ef1df3e8`.

## Résultat

- 1 184 lignes : 962 sections, 74 préambules, 74 menus de langue et
  74 ensembles de métadonnées.
- 992 éléments conservés après relecture comparative.
- 192 corrections linguistiques ou de clarté appliquées.
- Aucun point en attente d’arbitrage dans cette matrice.

Le fichier CSV contient, pour chaque document, locale et élément, la décision,
le texte actuel complet, les textes avant/après les corrections et le constat.
Les destinations des liens présents dans les sections et les liens entre les
deux documents sont indiqués.

[Matrice exhaustive au format CSV](issue-931-localization-matrix.csv)

Pour les conditions §5, « restauration d’un achat » est conservé comme
rétablissement d’un achat : le code V2 expose l’action `restorePurchases()`
([implémentation](https://github.com/brindhysope/bagolisto/blob/31550729c7e1a98df50494c9e9d0a4a3d4cedcd5/lib/data/repositories/play_billing_repository.dart)). Le remboursement est distinct et mentionné séparément dans le texte français.

## Portée

« Conserver » signifie qu’aucun écart linguistique ou de sens n’a été relevé
lors de cette relecture comparative. Cela ne vaut pas validation juridique par
pays. La matrice ne certifie pas la conformité locale et ne remplace pas l’avis
d’un juriste ou d’un spécialiste local. Une telle validation reste à effectuer
pour les marchés concernés avant publication.
