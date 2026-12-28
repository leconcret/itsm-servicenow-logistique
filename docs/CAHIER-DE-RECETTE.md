# Cahier de recette : solution ITSM TransitTrack

Jeu de données de test : `data/` (30 incidents, 10 utilisateurs, 3 groupes, 8 CI) et `data/outbox_exemple/` (fichier de test pour l'intégration).
Résultat : **OK** / **KO** / **NT** (non testé). Joindre la capture correspondante dans `screenshots/07-recette/`.

## Tests unitaires (configuration)
| ID | Exigence | Étapes | Résultat attendu | Bloquant | Résultat |
|----|----------|--------|------------------|----------|----------|
| TU01 | RG01 | Créer un incident impact 1, urgence 1 | Priorité = 1 - Critical | Oui | |
| TU02 | RG01 | Impact 3, urgence 3 | Priorité = 5 - Planning (ou 4 selon matrice) | Non | |
| TU03 | RG03 | Créer un P1 [TT] | 2 Task SLAs attachés : prise en charge 30 min et résolution 4 h | Oui | |
| TU04 | RG03 | Passer un P2 en On Hold 1 h puis le reprendre | Le SLA est en pause pendant l'attente | Oui | |
| TU05 | RG03 | Passer un P3 en P1 | Le SLA P3 est annulé, le SLA P1 démarre | Non | |
| TU06 | RG02 | Importer `incidents.csv` | 30 incidents avec CI et service renseignés | Oui | |
| TU07 | RG05 | Rechercher « verrouillé » depuis un incident | KB01 proposé et attachable | Non | |
| TU08 | Rôles | Impersonate Aya (sans rôle) | Accès portail uniquement, pas à la liste des incidents | Oui | |

## Tests d'intégration (API REST + sFTP)
| ID | Exigence | Étapes | Résultat attendu | Bloquant | Résultat |
|----|----------|--------|------------------|----------|----------|
| TI01 | §6 | Tester `GET /api/now/table/incident?sysparm_limit=1` dans le REST API Explorer | Code 200 | Oui | |
| TI02 | §6 | `python scripts/tt_monitor_to_servicenow.py --dry-run --dossier data/outbox_exemple --seuil 0` | Payload affiché, aucun appel API | Oui | **OK** le 28/12/2026 · [capture](../screenshots/08-integration-changement/TI02-script-dry-run.png) · [trace](../screenshots/08-integration-changement/TI02-script-dry-run.txt) |
| TI03 | §6 | Même commande sans `--dry-run` (variables SN_INSTANCE, SN_USER, SN_PASSWORD définies) | Incident [TT][AUTO] créé, P2, groupe N2, CI TT-Douane-Interface | Oui | |
| TI04 | RG06 | Relancer le script une 2e fois | Pas de nouvel incident, note de travail ajoutée sur le premier | Oui | |
| TI05 | §6 | Lancer avec un mauvais mot de passe | Erreur 401 explicite, aucun incident créé | Non | |
| TI06 | §6 | Dossier d'envoi vide : `--dry-run --dossier "%TEMP%\outbox_vide"` | Message « OK : aucun fichier en retard » | Non | **OK** le 28/12/2026 · [capture](../screenshots/08-integration-changement/TI06-dossier-vide.png) |

## Tests de bout en bout (processus)
| ID | Scénario | Résultat attendu | Résultat |
|----|----------|------------------|----------|
| TE01 | Incident portail → N1 → escalade N2 → résolution → clôture | Historique complet, SLA respecté | |
| TE02 | 5 incidents flux douane → problème PRB-A → erreur connue → KB02 | 5 incidents liés, KB publiée | |
| TE03 | PRB-C → changement normal → approbation → mise en œuvre → revue | Changement clôturé « réussi », problème résolu | |

## Journal d'exécution
| Date | Environnement | Tests exécutés | Résultat |
|------|---------------|----------------|----------|
| 28/12/2026 | Poste Windows 10, Python 3.14.3, sans instance ServiceNow (mode simulation) | TI02, TI06 | 2/2 conformes |
| Janvier 2027 | Instance développeur ServiceNow | Tests restants | À venir |

## Procès-verbal
| Tests bloquants | Conformes | Non conformes | Décision |
|-----------------|-----------|---------------|----------|
| | | | Recette prononcée / avec réserves / refusée |
