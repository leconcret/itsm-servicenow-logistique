# Spécifications fonctionnelles : solution ITSM ServiceNow pour TransitTrack

| Version | Date | Auteur | Statut |
|---------|------|--------|--------|
| 1.0 | 12/2026 | ANON AMONCOU DIOM Sébastien | Validée (projet de démonstration) |

## 1. Contexte et besoin
TransitTrack (application fictive) gère les dossiers de transit : création des dossiers, échanges avec la douane par fichiers XML déposés sur un serveur sFTP, synchronisation des statuts conteneurs avec le terminal portuaire, facturation, portail client.
**Besoin exprimé par les métiers (Opérations, Facturation, Service client)** :
- un point d'entrée unique pour signaler un dysfonctionnement ;
- des délais de traitement connus et tenus ;
- la fin des incidents à répétition sur le flux douane ;
- de la visibilité pour la direction.

## 2. Périmètre
| Inclus | Exclu (lot 2) |
|--------|---------------|
| Incidents, problèmes, changements, SLA, base de connaissances, tableau de bord, intégration supervision → ServiceNow | Catalogue de services, gestion des actifs, intégration avec un outil de messagerie |

## 3. Acteurs et rôles
| Acteur | Rôle ServiceNow | Actions |
|--------|-----------------|---------|
| Utilisateur métier | (aucun, portail) | Déclare et suit ses incidents |
| Support N1 | itil | Qualifie, résout ou escalade |
| Support N2 applicatif | itil | Diagnostique, résout, ouvre les problèmes |
| Infra / BD | itil | Traite serveurs, base, réseau |
| Gestionnaire des problèmes | itil, problem_manager | Analyse les causes, publie les erreurs connues |
| Supervision TransitTrack | compte d'intégration (API) | Crée les incidents automatiquement |
| CAB (comité des changements) | approbateur | Approuve les changements normaux |

## 4. Règles de gestion
| Réf. | Règle |
|------|-------|
| RG01 | Priorité = matrice impact × urgence standard. Un incident qui bloque le dédouanement de plusieurs dossiers a l'impact 1. |
| RG02 | Tout incident est rattaché au service TransitTrack et à un CI (module ou serveur). |
| RG03 | Délais de résolution en heures ouvrées : P1 4 h, P2 8 h, P3 3 j, P4 5 j ; prise en charge P1 en 30 min. Le délai est suspendu en état « En attente ». |
| RG04 | Au-delà de 3 incidents de même cause en 30 jours, un problème est ouvert. |
| RG05 | Toute erreur connue donne lieu à un article de connaissance avec un contournement. |
| RG06 | La supervision ne crée jamais de doublon : un seul incident ouvert par type d'alerte (correlation_id). |
| RG07 | Toute correction définitive en production passe par un changement normal avec plan de test et plan de retour arrière, approuvé par le CAB. |

## 5. Données
- Groupes, utilisateurs, CI : voir `data/`.
- Champs incident utilisés : short_description, description, caller_id, category, impact, urgency, priority (calculée), assignment_group, cmdb_ci, business_service, contact_type, correlation_id, close_code, close_notes.

## 6. Intégration supervision → ServiceNow (API REST + sFTP)
```
TransitTrack ──XML──> serveur sFTP /outbox ──(collecte douane)──> Douane
                              │
              script de supervision (toutes les 15 min)
                              │ fichiers > 60 min ?
                              ▼
         API REST ServiceNow /api/now/table/incident
           GET (incident ouvert avec le même correlation_id ?)
             ├─ oui → PATCH : note de travail
             └─ non → POST : nouvel incident P2, groupe N2, CI TT-Douane-Interface
```
- Authentification : utilisateur d'intégration dédié (pas le compte admin), mot de passe en variable d'environnement.
- Script : `scripts/tt_monitor_to_servicenow.py`.

## 7. Critères d'acceptation
Les tests sont décrits et tracés dans `docs/CAHIER-DE-RECETTE.md`. La solution est acceptée si 100 % des tests bloquants sont conformes.

## 8. Indicateurs de qualité de la mise en production
- Taux de changements réussis sans retour arrière (cible ≥ 90 %).
- Nombre d'incidents créés dans les 7 jours suivant une mise en production (cible : 0 P1).
- Respect des SLA (cible ≥ 85 %).
- Taux de réouverture des incidents (cible < 5 %).
