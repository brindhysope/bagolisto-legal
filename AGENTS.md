# AGENTS.md — bagolisto-legal

## Référentiel commun — lecture conditionnelle obligatoire

Avant toute intervention, lire AGENTS.md de la branche autorisée, vérifier le HEAD réel et les règles locales applicables. Pour ChatGPT, Codex, Watchdog et tout autre agent autorisé, appliquer les fiches Memento selon le besoin, sans charger le référentiel entier :

- Travail sur une issue : [issues et labels — référence ChooPet](https://github.com/brindhysope/memento/blob/main/procedures/agents/issues-et-labels.md) avant analyse, création, commentaire ou traitement. Jamais développer une issue `nouveau` ; respecter les labels cumulatifs et les statuts/fermetures réservés aux humains.
- Références visuelles : détecter spontanément images et SVG pertinents, avec ou sans issue. Dès détection, appliquer [vision réelle](https://github.com/brindhysope/memento/blob/main/procedures/watchdog-visualisation-images-github-base64.md) ; observer effectivement les pixels, conserver les originaux, signaler toute impossibilité. Un lien, XML ou une description ne vaut pas vision.
- Développement/correctif/push : [exécution et autonomie](https://github.com/brindhysope/memento/blob/main/procedures/agents/execution-et-autonomie.md) et [CI par lots](https://github.com/brindhysope/memento/blob/main/procedures/agents/ci-par-lots.md). Regrouper les corrections autorisées en lots qualifiables, éviter les micro-pushs, conserver les validations locales et CI requises. Aucun déclenchement ou runner nouveau par ce renvoi.
- Validation, revue ou sécurité : [qualification et sécurité](https://github.com/brindhysope/memento/blob/main/procedures/agents/qualification-et-securite.md) ; revue directe ChatGPT, pas de revue Codex. Ne jamais inventer de preuve ni affaiblir les protections.
- Nouvelle fonctionnalité, données/format ou livraison : [migrations](https://github.com/brindhysope/memento/blob/main/procedures/migrations-et-compatibilite-donnees/REGLES_AGENTS.md), selon la persistance réelle ; préserver les données et les contrôles applicables.
- Reprise/session longue : [contexte et reprise](https://github.com/brindhysope/memento/blob/main/procedures/agents/contexte-et-reprise.md) ; diagnostic CI : [logs et preuves](https://github.com/brindhysope/memento/blob/main/procedures/agents/logs-et-preuves-ci.md). Autre besoin : [catalogue](https://github.com/brindhysope/memento/blob/main/procedures/agents/README.md).

Lire la fiche directement utile ; ne pas suivre récursivement tous les liens. Si inaccessible, signaler la limite et poursuivre seulement les tâches indépendantes autorisées. La règle commune d'issues et labels prévaut sur les anciennes instructions incompatibles sur ce sujet. Toutes les autres obligations locales restent impératives. Ne pas transposer une configuration Android, un workflow de branche, de livraison ou de runner d'un autre dépôt. Ce fichier n'autorise ni nouvelle mission, ni publication, ni modification d'un autre dépôt.

## Périmètre local

Dépôt public de pages juridiques Bagolisto. Préserver les formulations validées et leurs traductions ; vérifier les sources officielles et la cohérence des versions avant modification. Ne publier aucune donnée privée, aucun secret ou extrait du référentiel privé. Aucune modification des conditions ou politiques juridiques, ni publication non autorisée par ce chantier. L'accès aux fiches Memento requiert les droits appropriés.

Respecter les documents et décisions en vigueur, les contrôles réellement disponibles, les autorisations de branche et les travaux concurrents. Préserver les fichiers non concernés.
