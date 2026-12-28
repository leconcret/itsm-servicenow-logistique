# KB03 : Statut conteneur non mis à jour (« En mer » alors que débarqué)

**Public** : Support N1/N2 · **CI** : TT-Suivi-Conteneurs · **Type** : Erreur connue (PRB-B)

## Symptôme
Entre 06h et 07h, les statuts des conteneurs ne changent pas ; l'écran de suivi est lent.

## Cause
La synchronisation avec le terminal portuaire entre en conflit avec la sauvegarde de la base.

## Contournement
1. Attendre 07h30 et vérifier si le statut s'est mis à jour.
2. Sinon, le N2 relance `sync_terminal.py`.
3. Informer le client via un commentaire visible sur l'incident.

## Solution définitive
Décalage de la sauvegarde à 04h (problème PRB-B).
