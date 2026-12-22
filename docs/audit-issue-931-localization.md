# Audit de localisation — issue 931

## État constaté

Le dépôt contient 37 variantes de locale et 74 pages publiques : deux documents
(confidentialité et conditions) pour chaque locale.

La source française V2 est la référence actuelle :

- confidentialité : 14 sections, version 2.0, effet le 2026-12-22 ;
- conditions : 12 sections, version 2.0, effet le 2026-12-22.

Les 72 pages non françaises existantes restent toutefois sur la génération
précédente :

- confidentialité : 12 sections, version 1.1, effet le 2026-07-30 ;
- conditions : 6 sections, version 1.0, effet le 2026-07-09.

Elles ne peuvent donc pas être considérées comme une traduction exhaustive de
la V2. La version française ne mentionne pas de médiateur dans son texte public,
et cette absence doit être conservée dans les traductions.

## Modification préparatoire

Le générateur utilise désormais la version et la date de la source canonique
dans sa clé de cache. Une modification de la source française ne peut plus
réutiliser silencieusement une traduction issue d’une ancienne version.

Le nouveau contrôle `tools/check_legal_localization.py` impose l’alignement des
74 pages sur la V2. Le contrôle existant reste permissif pendant la transition
afin de ne pas présenter l’état intermédiaire comme final.

Le service de traduction initialement configuré dans le dépôt répond désormais
HTTP 404. Un générateur de remplacement conserve les balises HTML et utilise
des lots contrôlés ; son quota quotidien a été atteint pendant l’essai. Aucun
contournement d’identité n’est utilisé et aucune page partiellement générée
n’est conservée.

## Conditions de clôture

L’issue ne sera considérée comme terminée qu’après :

1. régénération des 72 pages à partir des textes français V2 ;
2. relecture linguistique par une personne maîtrisant chaque langue concernée,
   en particulier pour les clauses de responsabilité, de confidentialité,
   d’achats et de sauvegarde ;
3. exécution réussie de `python3 tools/check_legal_pages.py` et
   `python3 tools/check_legal_localization.py` ;
4. revue finale avant toute publication.

Cette note est un suivi technique et ne constitue pas une validation juridique.
Une validation par un juriste reste nécessaire avant de présenter les textes
comme définitifs dans les pays concernés.
