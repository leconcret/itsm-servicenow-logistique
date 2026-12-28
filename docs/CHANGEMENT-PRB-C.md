# Changement normal : facturation asynchrone (correction du problème PRB-C)

À saisir dans ServiceNow : depuis le problème PRB-C, action de création d'un changement si elle est proposée ; sinon *Change → Create New → Normal*, puis lier le problème.

| Champ | Valeur |
|-------|--------|
| Type | Normal |
| Titre | TransitTrack : génération asynchrone des factures PDF |
| CI | TT-Facturation |
| Problème lié | PRB-C |
| Justification | 3 incidents en clôture mensuelle ; risque de retard de facturation et de trésorerie |
| Risque / impact | Moyen / Moyen (module facturation indisponible pendant le déploiement) |
| Fenêtre | Samedi 08h00-10h00 (hors clôture mensuelle) |

## Plan de mise en œuvre
1. Annoncer l'indisponibilité aux utilisateurs Facturation (J-2).
2. Sauvegarder la base et le code de l'application (tag de version).
3. Déployer la tâche Python de génération en file d'attente.
4. Modifier l'écran de génération par lot pour qu'il crée une tâche au lieu de générer les PDF directement.
5. Redémarrer le service et contrôler les journaux.

## Plan de test
- Générer un lot de 450 factures fictives : aucun dépassement de délai, notification reçue à la fin.
- Vérifier 5 factures au hasard (montants, TVA 18 %, nombre de lignes).
- Test de non-régression : facture unitaire, proforma.

## Plan de retour arrière
Si un test échoue ou si le déploiement dépasse 09h30 : restaurer la version taguée et la sauvegarde, redémarrer, informer les utilisateurs. Durée estimée : 20 min.

## Revue post-implémentation
- Résultat : réussi / réussi avec incidents / échec.
- Incidents dans les 7 jours suivants : ___.
- Clôturer le problème PRB-C si aucune récidive lors de la clôture mensuelle suivante.
