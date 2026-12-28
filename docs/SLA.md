# Définitions SLA : TransitTrack

Planning : `8-5 weekdays excluding holidays` (heures ouvrées). Fuseau : GMT (Abidjan).
Table : `incident`. Durée de référence : *User specified duration*.

| Nom | Type | Condition de démarrage | Condition d'arrêt | Pause | Durée |
|-----|------|------------------------|-------------------|-------|-------|
| TT - P1 - Prise en charge | SLA | Priority = 1 - Critical ET Short description starts with [TT] | State = In Progress (ou Assigned to is not empty) | — | 30 min |
| TT - P1 - Résolution | SLA | Priority = 1 - Critical ET [TT] | State = Resolved | State = On Hold | 4 h |
| TT - P2 - Résolution | SLA | Priority = 2 - High ET [TT] | State = Resolved | State = On Hold | 8 h |
| TT - P3 - Résolution | SLA | Priority = 3 - Moderate ET [TT] | State = Resolved | State = On Hold | 3 jours ouvrés (27 h) |
| TT - P4 - Résolution | SLA | Priority = 4 ou 5 ET [TT] | State = Resolved | State = On Hold | 5 jours ouvrés (45 h) |

Conseils :
- *Cancel condition* : Priority changes (le SLA est remplacé par celui de la nouvelle priorité).
- *Reset condition* : State changes to In Progress after Resolved (gestion des réouvertures), si l'option est disponible.
- Justification métier (à reprendre dans le rapport) : un P1 bloque le dédouanement de tous les dossiers ; chaque heure de retard peut générer des frais de magasinage et de surestaries pour le client.
