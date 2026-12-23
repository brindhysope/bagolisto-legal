# Audit juridique et technique — issue 933

Date de l’audit : 2026-12-22
Dépôt : `brindhysope/bagolisto-legal`
Branche de travail : `issue-933-legal-fr-v2`
Base de travail : `de15583006095f906f5a48bdd6a6759300261f2a`
Portée : textes français uniquement. Les traductions existantes restent sur leur version précédente et doivent être revues dans #931.

> Ce document est une synthèse de travail et ne constitue pas une consultation juridique. Une revue par un juriste qualifié reste nécessaire avant publication, notamment pour les offres commerciales, le médiateur de la consommation et les marchés hors de France.

## Décisions appliquées

- Identité publiée : **BRIN D'HYSOPE**, société par actions simplifiée à capital variable, 26 Rue du Barry, 46500 Gramat, RCS Cahors 891 032 229.
- Contact données et support : **devbrindy@gmail.com**.
- Politique de confidentialité française : version **2.0**, effet **2026-12-22**.
- Conditions françaises : version **2.0**, effet **2026-12-22**.
- Aucun DPO n’est présenté comme contact : les demandes passent par l’adresse de contact de l’éditeur.
- Analytics et Crashlytics sont décrits comme désactivés par défaut et activables séparément, conformément au code V2 examiné.
- Les sauvegardes sont décrites comme facultatives, manuelles, réservées à Bagolisto Plus selon l’offre, directement vers l’espace Google Drive `appDataFolder`.
- La sauvegarde n’est pas présentée comme chiffrée par Bagolisto : le code vérifié sérialise un JSON et l’envoie à Google Drive.
- La suppression est décrite comme portant sur toutes les sauvegardes Bagolisto présentes dans l’espace concerné, conformément à `deleteRemoteBackup()`.
- La restauration est décrite comme utilisant la dernière sauvegarde disponible.
- Les rappels sont explicitement couverts, sans promettre leur délivrance : Android, permissions, alarmes exactes, batterie, constructeur, redémarrage, fuseau et changement d’heure peuvent affecter le résultat.
- Les conditions présentent Bagolisto comme un simple pense-bête : aucune garantie de voyage, de réservation, de vérification, d’exhaustivité, d’exactitude, d’absence d’oubli, de délivrance d’un rappel, de conservation des données ou de disponibilité continue n’est promise. Les seules garanties conservées sont celles que la loi interdit d’exclure.

## Matrice clause / preuve / risque / action

| Domaine | Preuve technique ou décision | Risque résiduel | Traitement dans la V2 |
|---|---|---|---|
| Responsable | Kbis confirmé par l’utilisateur | Adresse ou statut pouvant évoluer | Identité, RCS, siège et email publiés ; à maintenir à jour |
| Stockage local | Base locale : voyages, bagages, articles, notes, tâches, modèles, favoris, préférences | L’éditeur ne peut pas accéder ni supprimer à distance les données locales | Section 2 et section 10 de la politique |
| Rappels | `checklistTaskReminders` est exporté et restauré ; replanification selon l’état et les permissions | Notification non délivrée ou retardée | Section 2 de la politique et section 3 des conditions |
| Sauvegarde | JSON direct vers Google Drive `appDataFolder`, scope Drive applicatif | Dépendance Google et compte utilisateur ; pas de chiffrement applicatif Bagolisto démontré | Section 3 et section 11 de la politique |
| Restauration | `downloadLatestBackupJson()` sélectionne la dernière sauvegarde | Une seule version est restaurable par l’interface examinée | Sections 3 et 4 des conditions |
| Suppression | `deleteRemoteBackup()` parcourt et supprime toutes les sauvegardes listées | L’utilisateur peut croire qu’une seule version est supprimée | Formulation explicite « toutes les sauvegardes » |
| Déconnexion | La déconnexion/révocation empêche les accès futurs | Les fichiers existants ne sont pas supprimés automatiquement | Formulation séparant déconnexion et suppression |
| Préférences | Le snapshot comprend notamment langue, thème, affichage des éléments/tâches, vibration et format PDF | Les réglages propres à Android ne sont pas dans le snapshot | Politique : préférences de l’application ; conditions : précautions utilisateur |
| Diagnostics | Configuration V2 : Crashlytics désactivé par défaut ; activation distincte | La configuration de l’APK réellement distribué doit être contrôlée | Sections 5 et 8 ; vérification de release obligatoire |
| Analytics | Configuration V2 : Analytics désactivé par défaut ; activation distincte | Événements et rétention dépendent de Firebase et de la configuration réelle | Section 6 ; ne pas présenter cette version comme preuve de la console de production |
| Achats | Google Play traite paiement, abonnement et restauration ; l’application traite l’état d’accès | Les modalités exactes dépendent de chaque offre affichée dans Play | Section 7 de la politique et section 5 des conditions |
| Exports/PDF/partage | Génération locale et action explicite de partage | Le service choisi par l’utilisateur devient destinataire du fichier | Section 4 de la politique |
| Publicité | Aucun flux publicitaire identifié dans le périmètre examiné | Vérifier les configurations finales et la déclaration Play Data Safety | Sections 5 et 9 de la politique |
| Droits RGPD | Contact email disponible ; données locales non détenues par l’éditeur | L’accès/suppression à distance est impossible pour le local | Sections 12 et 13 de la politique |
| Transferts | Services Google susceptibles de traitements hors EEE | Mécanisme exact selon service et configuration Google | Formulation prudente, sans inventer de localisation |
| Médiation | Aucun médiateur n’a été communiqué dans les éléments disponibles | Coordonnées à renseigner dans les informations précontractuelles avant publication si applicable | Section 10 des conditions + blocage de publication ci-dessous |
| Acceptation | La simple utilisation ne prouve pas une acceptation expresse universelle | Le parcours d’acceptation doit être adapté aux cas où la loi l’exige | Section 1 des conditions |

## Sources techniques contrôlées

- `lib/data/backup/drift_backup_snapshot_repository.dart` :
  export/restauration des voyages, tâches, rappels, modèles, favoris et préférences.
- `lib/data/backup/backup_snapshot.dart` :
  structure portable et clés du snapshot.
- `lib/data/backup/google_drive_backup_provider.dart` :
  OAuth Google, scope `drive.appdata`, fichiers JSON dans `appDataFolder`, dernière sauvegarde et suppression de toutes les sauvegardes.
- `lib/features/tasks/data/task_reminder_notification_service.dart` :
  permissions Android, alarmes exactes et reprogrammation des rappels.
- Manifest Android et initialisation Firebase V2 :
  désactivation par défaut et consentements séparés à confirmer sur l’artefact effectivement distribué.
- Kbis fourni par l’éditeur :
  identité, forme sociale, siège et RCS confirmés par l’utilisateur comme toujours valables.

## Sources juridiques à relire avant publication

- [RGPD — EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [CNIL — droits et information](https://www.cnil.fr/)
- [Code de la consommation — Légifrance](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069565/)
- [DGCCRF — médiation de la consommation](https://www.economie.gouv.fr/dgccrf)
- [Google Play — données utilisateur](https://support.google.com/googleplay/android-developer/answer/10144311)
- [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy)

## Handover vers #931 et #932

1. Faire relire juridiquement les deux textes français, en particulier les garanties numériques, la rétractation, la médiation, les transferts et les offres Plus.
2. Figer le SHA de cette version française après revue.
3. Le travail de traduction et de relecture comparative des 36 locales est terminé dans #931 ; les corrections relevées sont consignées dans `docs/audit-issue-931-localization.md`.
4. Les contrôles `check_legal_pages.py` et `check_legal_localization.py` passent sur les 74 pages.
5. Seulement après #931, traiter la publication/migration des liens dans #932.
6. Avant toute publication, comparer l’APK/AAB V2, les réglages Firebase/Play Data Safety et les offres Google Play à ces textes.

## Points bloquants avant publication

- Revue par un juriste qualifié.
- Confirmation du médiateur de la consommation compétent et de ses coordonnées si la médiation est applicable.
- Vérification de l’artefact V2 réellement distribué et des consoles Google.
- Revue linguistique et juridique par des spécialistes locaux avant publication ; la relecture comparative ne constitue pas une certification.
- Validation séparée de la publication et de la migration des liens dans #932.
