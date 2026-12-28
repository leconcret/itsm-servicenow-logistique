# KB02 : Déclarations bloquées « En attente d'envoi » (erreur connue PRB-A)

**Public** : Support N1/N2 · **CI** : TT-Douane-Interface · **Type** : Erreur connue

## Symptôme
Les déclarations saisies la veille restent au statut « En attente d'envoi » ; le client n'a pas son bon à enlever.

## Cause
Caractère spécial (apostrophe, accent, &) dans le nom de l'expéditeur : le fichier XML est rejeté.

## Contournement (N1)
1. Ouvrir le journal `/var/log/transittrack/envoi_douane.log`, repérer le dossier en erreur.
2. Corriger le nom de l'expéditeur (supprimer le caractère spécial).
3. Demander au N2 de relancer l'envoi pour ce dossier.
4. Lier l'incident au problème PRB-A.

## Solution définitive
En cours (problème PRB-A) : échappement XML automatique + validation avant envoi.
