# Rapport de projet : ITSM ServiceNow pour une application de suivi transit

**Auteur** : ANON AMONCOU DIOM Sébastien · **Date** : décembre 2026
**Environnement** : ServiceNow Personal Developer Instance (version : _à compléter_)

## 1. Contexte
TransitTrack est une application **fictive** de suivi des dossiers de transit (PHP/Python/MySQL), inspirée de 15 ans d'expérience en responsabilité informatique dans le transit et la logistique. Elle couvre : dossiers de transit, interface douane, suivi conteneurs, facturation, portail client.
Problème de départ : le support était assuré « à la main » (appels, e-mails), sans traçabilité, sans priorisation formelle ni mesure des délais.

## 2. Objectifs
- Mettre en œuvre les processus ITIL de gestion des incidents, des problèmes, des niveaux de service et des connaissances dans ServiceNow.
- Mesurer la qualité du support par des indicateurs et un tableau de bord.

## 2 bis. Démarche
Analyse du besoin → spécifications fonctionnelles (`docs/SPECIFICATIONS-FONCTIONNELLES.md`) → paramétrage → intégration → recette (`docs/CAHIER-DE-RECETTE.md`) → mise en production par un changement → suivi par indicateurs.

## 3. Modélisation
- 3 groupes de support (N1, N2 applicatif, Infra/BD), 10 utilisateurs, rôles `itil`.
- CMDB : 1 service métier, 5 modules applicatifs, 2 serveurs, relations de dépendance.
- Matrice de priorité impact × urgence (standard ServiceNow).
_Capture : CMDB / carte de dépendances_

## 4. Gestion des incidents
- 30 incidents importés + 5 scénarios vécus de bout en bout (portail, qualification, escalade, mise en attente, réouverture).
_Capture : formulaire incident + flux d'activité_

## 5. Niveaux de service (SLA)
- 5 définitions (voir `docs/SLA.md`), planning heures ouvrées, pause en attente.
- Résultat : ___ % de SLA respectés, ___ dépassements (principalement P1/P2 laissés ouverts).
_Capture : Task SLAs d'un P1_

## 6. Gestion des problèmes
- 3 problèmes issus de l'analyse des tendances, 12 incidents liés, analyse des 5 pourquoi, erreurs connues publiées.
_Capture : problème avec incidents liés_

## 6 bis. Gestion des changements
- Changement normal issu du problème PRB-C (`docs/CHANGEMENT-PRB-C.md`) : risque, plans de mise en œuvre, de test et de retour arrière, approbation, revue post-implémentation.
_Capture : changement et approbation_

## 6 ter. Intégration API REST et sFTP
- Script Python qui surveille le dépôt sFTP des déclarations et crée un incident par l'API Table de ServiceNow, avec anti-doublon (`correlation_id`) et compte de service dédié.
- Résultat des tests d'intégration : ___ / 6 conformes.
_Capture : incident [TT][AUTO] et note ajoutée à la 2e exécution_

## 7. Base de connaissances
- 5 articles (procédures N1 + erreurs connues), réutilisés pour résoudre des incidents.

## 8. Tableau de bord
- 6 rapports : priorité, charge par groupe, CI les plus touchés, états, SLA dépassés, taux de respect.
_Capture pleine page_

## 9. Indicateurs obtenus (à compléter avec vos chiffres)
| Indicateur | Valeur |
|------------|--------|
| Incidents traités | |
| Taux de résolution au N1 | |
| Respect des SLA | |
| Délai moyen de résolution (MTTR) | |
| Incidents rattachés à un problème | |
| Changements réussis sans retour arrière | |
| Tests de recette conformes | /17 |

## 10. Difficultés et enseignements
_Ex. : l'ordre de création (SLA avant import), les transform maps, la différence entre workaround et solution définitive…_

## 11. Compétences démontrées par rapport aux postes visés
| Attendu | Preuve dans le projet |
|---------|-----------------------|
| Suivi des tickets jusqu'à résolution, respect des engagements de service | Sections 4 et 5 |
| Diagnostic N1/N2, escalade, documentation | Sections 4 et 7 |
| Analyse du besoin, spécifications fonctionnelles | Section 2 bis |
| Jeux de données pour tests unitaires et d'intégration | Cahier de recette, `data/` |
| Intégration par API et sFTP | Section 6 ter |
| Changements maîtrisés, indicateurs qualité de mise en production | Sections 6 bis et 9 |
| Processus ITIL | Ensemble du projet |

## 12. Perspectives
Catalogue de services, notifications automatiques (Flow Designer), certification ServiceNow CSA.
