# Audit de localisation — issue 931

## État de la localisation

Le dépôt contient 37 locales et 74 pages publiques : les conditions et la
politique de confidentialité pour chaque locale. Les 36 locales non françaises
sont alignées sur les textes français V2 : confidentialité en 14 sections,
conditions en 12 sections, version 2.0, date d’effet 2026-12-22.

Une relecture croisée des traductions a conduit aux corrections suivantes :

- distinction entre la révocation de l’accès Google Drive et la suppression des
  sauvegardes, selon le flux `GoogleSignIn.disconnect()` de l’application ;
- correction de « captures d’écran » en « écrans/vues » en danois et en islandais ;
- clarification des conditions §4 sur la déconnexion du compte ou la révocation de l’autorisation dans les 37 locales, et précision des sauvegardes enregistrées dans Google Drive en estonien et en allemand ;
- correction de l’adresse de réclamation en islandais ;
- réalignement des préambules de confidentialité roumain et hindi sur la V2 ;
- harmonisation des calques espagnols sur les services de tiers et clarification des rôles des parties en espagnol, portugais et catalan ;
- reformulation en portugais du droit d’accès aux données et en italien des voyages manqués ou perturbés ;
- correction du terme Android « widgets » en norvégien bokmål et en hongrois ;
- précision du caractère français du Code de la consommation en roumain, hindi
  et turc ;
- clarification de plusieurs formulations sur la responsabilité, les garanties
  légales, les notes de sauvegarde et l’usage de l’application ;
- localisation des libellés accessibles et visibles du menu des langues.

Aucune mention de médiateur n’a été ajoutée aux pages publiques.

## Génération et contrôles

Le générateur emploie la version et la date de la source française dans les clés
de cache. Les 72 traductions V2 sont enregistrées sous leur révision
`2.0-2026-12-22`, afin qu’une régénération ne réutilise pas les anciennes pages.
Le générateur conserve également les libellés localisés du menu des langues.
`python3 tools/generate_legal_pages.py` a été exécuté ; les pages V2 existantes
ont été conservées par le contrôle de version du générateur.

Contrôles exécutés après les corrections :

- `python3 tools/check_legal_pages.py` : OK ;
- `python3 tools/check_legal_localization.py` : OK, 74 pages alignées ;
- `git diff --check` : OK.

## Portée et limites

Cette relecture compare la fidélité des traductions à la source française et
contrôle la structure des pages. Elle ne constitue ni une certification
juridique dans chaque pays ni une validation par un traducteur assermenté ou un
juriste local. Une revue juridique des textes français et des marchés visés
reste nécessaire avant publication.

## Matrice exhaustive — issue 931

La matrice document × locale × élément est disponible dans
[Matrice de relecture des pages juridiques](issue-931-localization-matrix.md)
et en [CSV exhaustif](issue-931-localization-matrix.csv). Elle couvre les
1 184 éléments des 74 pages : 992 éléments conservés et 192 corrections
appliquées. Les lignes corrigées montrent le texte avant correction et le texte retenu ;
toutes les lignes donnent aussi le texte complet courant.

Cette matrice atteste l’étendue de la relecture linguistique comparative. Elle
ne constitue pas une validation juridique locale, qui reste à faire pour les
marchés concernés.
