# ITSM ServiceNow : support et intégration d'une solution de suivi transit

![ServiceNow](https://img.shields.io/badge/ServiceNow-PDI-62d84e) ![ITIL 4](https://img.shields.io/badge/ITIL%204-Incident%20%7C%20Problem%20%7C%20Change%20%7C%20SLM%20%7C%20Knowledge-blue) ![Python](https://img.shields.io/badge/Python-REST%20API%20%2B%20sFTP-yellow) ![Statut](https://img.shields.io/badge/statut-conception%20termin%C3%A9e%20%7C%20param%C3%A9trage%20janvier%202027-orange)

Conception, paramétrage, intégration et recette d'une solution **ITSM sur ServiceNow** pour **TransitTrack**, une application *fictive* de suivi de dossiers de transit (PHP / Python / MySQL) : incidents, problèmes, changements, SLA, base de connaissances, tableau de bord et **intégration automatique par API REST et sFTP**.

> Projet personnel conçu pour une instance développeur ServiceNow gratuite. Toutes les données (utilisateurs, entreprise, dossiers) sont fictives.

## Avancement
| Phase | État |
|-------|------|
| Analyse du besoin et spécifications fonctionnelles | ✅ Terminé |
| Jeux de données de test (utilisateurs, groupes, CI, 30 incidents, fichier sFTP) | ✅ Terminé |
| SLA, problèmes, changement, base de connaissances (conception) | ✅ Terminé |
| Script d'intégration API REST + sFTP | ✅ Développé et testé en simulation (tests TI02 et TI06 conformes) |
| Cahier de recette | ✅ Rédigé |
| Paramétrage dans ServiceNow, recette, captures, tableau de bord | ⏳ Prévu dès la réouverture des instances développeur ServiceNow (création suspendue par l'éditeur pendant les fêtes, reprise annoncée début janvier 2027) |

## Premier résultat : l'intégration testée en simulation
Le script de supervision détecte une déclaration douanière restée bloquée sur le dépôt sFTP et prépare l'incident ServiceNow correspondant (priorité, groupe, CI, identifiant anti-doublon). Tests de recette TI02 et TI06 conformes le 28/12/2026.

![Script d'intégration en simulation](screenshots/08-integration-changement/TI02-script-dry-run.png)

## En 30 secondes
| Vous cherchez… | Où regarder |
|----------------|-------------|
| **Exploitation et support** : tickets, SLA, escalade, base de connaissances | [Incidents](screenshots/02-incidents) · [SLA](docs/SLA.md) · [KB](kb/) · [Tableau de bord](screenshots/06-dashboard) |
| **Conception et mise en œuvre** : spécifications, intégration, recette, changement | [Spécifications](docs/SPECIFICATIONS-FONCTIONNELLES.md) · [Script API/sFTP](scripts/tt_monitor_to_servicenow.py) · [Cahier de recette](docs/CAHIER-DE-RECETTE.md) · [Changement](docs/CHANGEMENT-PRB-C.md) |
| Le bilan complet | [Rapport de projet](docs/RAPPORT.md) |

## Pourquoi ce projet
Responsable informatique pendant 15 ans dans le transit et la logistique, j'ai assuré le support et l'évolution d'une application de suivi transit, en lien avec les métiers et les prestataires, sans outil ITSM. Ce projet transpose cette expérience dans ServiceNow : chaque incident, problème et changement s'inspire de situations réelles du métier (flux douane, statuts conteneurs, facturation de fin de mois).

## Périmètre du projet
✅ = livré dans ce dépôt · ⏳ = paramétrage dans ServiceNow prévu en janvier 2027

| Domaine | Contenu | État |
|---------|---------|------|
| Analyse et conception | Spécifications fonctionnelles : acteurs, 7 règles de gestion, flux d'intégration, critères d'acceptation | ✅ |
| Fondations | 3 groupes de support (N1, N2, Infra), 10 utilisateurs, rôles ITIL, update set | ✅ données · ⏳ paramétrage |
| CMDB | Service TransitTrack, 5 modules, 2 serveurs, carte de dépendances | ✅ données · ⏳ paramétrage |
| Incidents | 30 incidents à importer + 5 scénarios de bout en bout (portail, escalade, attente, réouverture) | ✅ données · ⏳ paramétrage |
| SLA | 5 définitions en heures ouvrées, pause en attente, suivi des dépassements | ✅ conception · ⏳ paramétrage |
| Problèmes | 3 problèmes, 12 incidents liés, analyse des 5 pourquoi, erreurs connues | ✅ analyse · ⏳ paramétrage |
| Changements | Changement normal avec plans de mise en œuvre, de test et de retour arrière, revue post-implémentation | ✅ dossier · ⏳ paramétrage |
| Intégration | Script Python : contrôle du dépôt sFTP → création d'incident par l'API REST, anti-doublon par `correlation_id`, compte de service dédié | ✅ testé en simulation · ⏳ test réel |
| Recette | 8 tests unitaires, 6 tests d'intégration, 3 tests de bout en bout, procès-verbal | ✅ cahier rédigé · ⏳ exécution |
| Connaissances | 5 articles rédigés, à publier et réutiliser à la résolution | ✅ rédaction · ⏳ publication |
| Pilotage | Tableau de bord : priorités, charge, SLA, CI, résultat des changements | ⏳ |

## Indicateurs
Ils seront mesurés dans ServiceNow après le paramétrage : respect des SLA, taux de résolution au N1, délai moyen de résolution, incidents rattachés à un problème, changements réussis, tests de recette conformes sur 17.

## Structure du dépôt
```
data/         Jeux de données fictifs (utilisateurs, groupes, CI, incidents) + fichier de test sFTP
docs/         Spécifications, guide de réalisation, SLA, problèmes, changement, recette, rapport
kb/           Articles de la base de connaissances
scripts/      Intégration Python (API REST + sFTP), script background ServiceNow
screenshots/  Captures par étape
servicenow/   Export XML de l'update set
exports/      Exports CSV des enregistrements
```

## Reproduire le projet
1. Demander une instance sur developer.servicenow.com.
2. Suivre `docs/GUIDE-PAS-A-PAS.md` (10 sessions d'environ 2 h).
3. Optionnel : importer `servicenow/update-set-itsm-logistique.xml` (*Retrieved Update Sets → Import Update Set from XML*), puis *Preview* et *Commit*.
4. Intégration : `pip install requests`, puis `python scripts/tt_monitor_to_servicenow.py --dry-run --dossier data/outbox_exemple --seuil 0`.

## Compétences mobilisées
ServiceNow (ITSM, SLM, Change, Knowledge, Reports, Import Sets, Update Sets, REST API Explorer, Service Portal) · ITIL 4 · analyse du besoin et spécifications · jeux de test et recette · intégration API REST et sFTP (Python) · support applicatif N1/N2 · diagnostic PHP/Python/MySQL · documentation · pilotage par indicateurs.

## English summary
*Status: design, specifications, test data, integration script and test plan completed; ServiceNow configuration scheduled for early January 2027, when ServiceNow reopens new developer instances.*

End-to-end **ServiceNow ITSM** project for *TransitTrack*, a fictional freight-forwarding tracking application. The project covers requirements and functional specifications, incident, problem and change management, SLAs based on business hours, a knowledge base, a reporting dashboard, and a **Python integration** that checks an sFTP drop folder and opens incidents through the ServiceNow REST Table API, with de-duplication via `correlation_id`. A written test plan (unit, integration and end-to-end tests) will be used to validate the configuration. It builds on 15 years of IT management experience in transit and logistics.

## Auteur
**ANON AMONCOU DIOM Sébastien** : 15 ans de responsabilité informatique en transit et logistique · Master 2 BDGL (en cours).
E-mail : [leconcret@gmail.com](mailto:leconcret@gmail.com) · Démonstrations vidéo de mes projets : [chaîne YouTube @Guizoleconcret](https://www.youtube.com/@Guizoleconcret)
