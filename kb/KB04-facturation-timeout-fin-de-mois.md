# KB04 : Factures PDF en timeout lors de la clôture mensuelle

**Public** : Support N2 · **CI** : TT-Facturation · **Type** : Erreur connue (PRB-C)

## Symptôme
« Maximum execution time of 60 seconds exceeded » ou PDF vide lors de la génération d'un lot de factures.

## Contournement
Générer les factures par tranches de 50 : *Facturation → Lot → Filtrer par client / plage de numéros*.

## Solution définitive
Génération asynchrone (demande de changement liée au problème PRB-C).
