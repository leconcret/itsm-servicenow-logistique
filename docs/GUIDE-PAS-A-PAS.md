# Guide pas à pas : ITSM ServiceNow pour TransitTrack (10 sessions de ~2 h)

> Objectif : un projet ServiceNow réel, documenté et publié sur GitHub, qui sert deux candidatures chez ASCENS SERVICES (AGL) :
> - **Chargé(e) de Support Applicatif** (réf. 2026-10734) → sessions 1 à 7 ;
> - **Expert Solution (SOLEX)** (réf. 2026-10732) → sessions 8 à 10 : spécifications, recette, intégration API/sFTP, changement.

## Calendrier conseillé (réponse Support attendue avant le 28/12)

| Date | Session | Priorité |
|------|---------|----------|
| 20-21/12 | Rattraper les sessions 1 à 3 si besoin | Support |
| 22/12 | 4 : problèmes | Support + Expert |
| 23/12 | 5 : connaissances + 6 : tableau de bord (version courte) | Support |
| 24/12 | 8 : intégration API/sFTP | **Expert (le plus différenciant)** |
| 26/12 | 9 : changement + 10 : recette | Expert |
| 27/12 | 7 : finalisation, README, rapport, push | Les deux |

Si le temps manque : sautez les sessions 5 et 6 en version courte, mais **faites la 8** : une intégration API fonctionnelle prouve bien plus qu'une capture de formulaire.

Les libellés de menus peuvent varier légèrement selon la version de l'instance. Astuce valable partout : dans le **filtre de navigation** (menu *All*), vous pouvez taper le nom d'une table suivi de `.list` (ex. `incident.list`) pour ouvrir directement sa liste.

---

## Session 0 (15 min, à faire aujourd'hui) : obtenir l'instance

1. Créer un compte sur **developer.servicenow.com** → *Request Instance* → choisir la dernière version proposée.
2. Noter l'URL (`https://devXXXXXX.service-now.com`), l'utilisateur `admin` et le mot de passe.
3. **Attention à l'inactivité** : une PDI hiberne après environ 10 jours sans activité et peut ensuite être récupérée par ServiceNow. Connectez-vous à chaque session et **sauvegardez votre travail** (voir « Sauvegarde » en fin de guide).
4. Si la demande d'instance échoue, consulter le blog développeur ServiceNow (incidents de disponibilité des PDI) et réessayer plus tard.

📸 Capture : `screenshots/01-fondations/00-pdi-accueil.png` (masquer l'URL de l'instance si vous le souhaitez).

---

## Session 1 : fondations (groupes, utilisateurs, CMDB, SLA, import)

**Pourquoi cet ordre ?** Les SLA ne s'attachent qu'aux tickets créés ou modifiés *après* leur définition. On crée donc les SLA **avant** l'import des incidents.

### 1.1 Update set (5 min)
- *All → System Update Sets → Local Update Sets → New* : nom `ITSM Logistique TransitTrack`, puis **Make this my current set**.
- Toutes vos configurations (SLA, règles, rapports…) y seront capturées. Les *données* (incidents, utilisateurs) ne le sont pas : on les exporte à part.

### 1.2 Utilisateurs (10 min)
- *All → System Import Sets → Load Data* → créer la table d'import `u_imp_users`, charger `data/users.csv`.
- *Create transform map* → table cible `sys_user` ; mapper `user_name`, `first_name`, `last_name`, `email`, `title`. **Coalesce** sur `user_name`. *Transform*.
- Alternative si l'import bloque : créer les 10 utilisateurs à la main (*User Administration → Users → New*).
- Rôle `itil` pour Inès, Jean, Fatou, Paul ; ajouter `problem_manager` à Paul (onglet *Roles → Edit*). Si un rôle n'existe pas sous ce nom, prendre `itil`.

### 1.3 Groupes (10 min)
- *User Administration → Groups → New* : créer les 3 groupes de `data/groups.csv`, renseigner le manager, ajouter les membres (onglet *Group Members*) :
  - N1 : Inès ; N2 : Jean, Paul ; Infra : Fatou.
- Donner le type `itil` / rôle `itil` aux groupes si proposé.

### 1.4 CMDB (15 min)
- `cmdb_ci_service.list` → New : **TransitTrack** (service métier).
- `cmdb_ci_appl.list` → New : les 5 modules `TT-…` de `data/configuration_items.csv`.
- `cmdb_ci_linux_server.list` → New : `srv-tt-app01`, `srv-tt-db01`.
- Bonus (5 min) : sur le service TransitTrack, ajouter les relations « Depends on » vers les modules et serveurs → belle capture de carte de dépendances.

### 1.5 Définitions SLA (20 min) : voir le détail dans `docs/SLA.md`
- *All → Service Level Management → SLA Definitions → New*.
- Créer les 4 SLA de résolution (P1 à P4) + 1 SLA de prise en charge P1.
- Planning : `8-5 weekdays excluding holidays` (existe par défaut). Pause : état *On Hold*.

### 1.6 Import des 30 incidents (20 min)
- *Load Data* → table `u_imp_incidents`, fichier `data/incidents.csv`.
- Transform map vers `incident` : mapper `short_description`, `description`, `caller_id`, `category`, `impact`, `urgency`, `assignment_group`, `cmdb_ci`, `business_service`, `contact_type`.
- **Ne pas mapper** `u_pattern_note` : c'est votre « indice » (A, B, C = futurs problèmes).
- Vérifier que *Run business rules* est coché (sinon pas de priorité calculée, pas de SLA).
- Contrôle : `incident.list`, filtre *Short description starts with [TT]* → 30 lignes, priorités calculées (matrice impact × urgence), onglet **Task SLAs** rempli.

📸 Captures : update set, liste des groupes, CI TransitTrack, liste des SLA, liste des 30 incidents.

✅ **Fin de session 1 : `git init`, premier commit, dépôt public sur GitHub avec le README.**

---

## Session 2 : cycle de vie d'un incident (le cœur du poste)

Vivre 5 incidents de bout en bout, en changeant de rôle grâce à l'**impersonation** (menu utilisateur → *Impersonate user*).

| # | Scénario | Ce que vous montrez |
|---|----------|---------------------|
| 1 | En tant qu'Aya (utilisatrice), créer un incident depuis le **Service Portal** (`/sp`) : « Dossier TR-2026-1301 introuvable » | Point de contact utilisateur |
| 2 | En tant qu'Inès (N1) : qualifier (catégorie, CI, impact/urgence), *work note*, **commentaire visible client**, résoudre au N1 | Qualification, communication |
| 3 | Incident « erreur 502 » (P1) : Inès l'**escalade** au groupe Infra, Fatou le passe *In Progress*, puis *Resolved* avec code et note de résolution | Escalade fonctionnelle, P1 |
| 4 | Incident « Montant TVA » : passer en **On Hold** (motif *Awaiting Caller*) puis reprendre | Pause SLA |
| 5 | En tant qu'Aya : rouvrir un incident résolu (commentaire « toujours KO »), puis Jean le résout définitivement | Réouverture |

Pour chacun : remplir *Work notes* comme dans la vraie vie (diagnostic, tests, action). C'est ce qui sera lu par un recruteur sur la capture.

Ensuite, pour donner du volume au tableau de bord : lancer `scripts/background_resoudre_incidents.js` (voir commentaires dans le script).

📸 Captures : formulaire incident rempli, flux d'activité (work notes + commentaires), onglet Task SLAs, vue portail.

---

## Session 3 : SLA en action + candidature

1. Ouvrir `task_sla.list` : filtrer *Has breached = true* → les P1/P2 restés ouverts ont dépassé leur délai.
2. Sur un incident P1, montrer l'onglet **Task SLAs** : temps écoulé, % consommé, état *Breached*.
3. Si un incident n'a pas de SLA (créé avant la définition) : sur la liste des incidents, utiliser l'action **Repair SLAs** si elle est disponible.
4. Remplir la section SLA du rapport (`docs/RAPPORT.md`).

🚀 **Postuler aujourd'hui** : CV + lettre avec le lien GitHub (« projet en cours, mises à jour quotidiennes »).

---

## Session 4 : gestion des problèmes

Les indices A, B, C de l'import correspondent aux 3 problèmes décrits dans `docs/PROBLEMES.md`.

1. Ouvrir l'incident « Déclarations du jour non transmises » → menu du formulaire (⋯ ou clic droit sur l'en-tête) → **Create Problem**.
2. Sur le problème (connecté en Paul) : renseigner *Problem statement*, CI, groupe ; passer les états *Assess → Root Cause Analysis*.
3. Onglet *Incidents* : **lier** les 4 autres incidents du motif A (champ *Problem* sur chaque incident ou bouton *Add*).
4. Renseigner **cause racine** et **workaround**, marquer en **Known Error** / *Communicate workaround*.
5. Passer à *Fix in Progress* puis *Resolved* avec la solution définitive.
6. Refaire pour B et C (plus vite).

📸 Captures : problème avec incidents liés, cause racine, statut Known Error.

---

## Session 5 : base de connaissances

1. *Knowledge → Articles → Create New* ; base **IT** ; catégorie à créer « TransitTrack ».
2. Copier-coller les 5 articles du dossier `kb/` (format : symptôme, cause, résolution).
3. Publier (si un circuit d'approbation se déclenche, l'approuver en admin).
4. Montrer la **réutilisation** : sur un nouvel incident « mot de passe oublié », chercher l'article depuis le formulaire (icône recherche de connaissance / *Related Search*), l'**attacher**, résoudre.
5. Depuis le problème A : créer un article de type *Known Error* (action *Create Knowledge* si disponible).

📸 Captures : article publié, article attaché à un incident.

---

## Session 6 : rapports et tableau de bord

*All → Reports → Create New* (table `incident`, filtre *Short description starts with [TT]*) :

| Rapport | Type | Paramètres |
|---------|------|------------|
| Incidents ouverts par priorité | Pie / Donut | Group by Priority, Active = true |
| Charge par groupe d'affectation | Bar | Group by Assignment group |
| Incidents par CI (module) | Horizontal bar | Group by Configuration item |
| Incidents par état | Single score ou bar | Group by State |
| SLA dépassés | List | Table `task_sla`, Has breached = true |
| Taux de respect SLA | Pie | Table `task_sla`, Group by Has breached |

Puis créer un **tableau de bord** « Support Applicatif TransitTrack » et y ajouter les 6 rapports (le menu s'appelle *Dashboards* ou *Platform Analytics* selon la version).

📸 Capture pleine page du tableau de bord : c'est l'image principale du README.

---

## Session 7 : finalisation

1. Exporter l'update set : *Local Update Sets* → passer à *Complete* → **Export to XML** → `servicenow/update-set-itsm-logistique.xml`.
2. Exporter les données : sur chaque liste (incident, problem, kb_knowledge, task_sla) → clic droit en-tête → *Export → CSV* → dossier `exports/`.
3. Compléter `docs/RAPPORT.md` avec vos chiffres réels (nb incidents, % SLA respectés, MTTR…).
4. Mettre les captures dans le README, commit, push. Épingler le dépôt sur votre profil GitHub.
5. Ajouter le projet au CV et sur LinkedIn.

---

## Session 8 : intégration API REST + sFTP (volet Expert Solution)

Spécification de référence : `docs/SPECIFICATIONS-FONCTIONNELLES.md` §6.

1. **Utilisateur d'intégration** : créer `svc.transittrack` (*User Administration → Users*), cocher *Web service access only* si l'option existe, lui donner le rôle `itil`. Ne jamais utiliser `admin` pour une intégration.
2. Créer aussi l'utilisateur **Supervision TransitTrack** (appelant des incidents automatiques).
3. **Tester l'API dans l'instance** : *System Web Services → REST → REST API Explorer* → Table API, table `incident`, `GET` avec `sysparm_limit=1`. Code 200 attendu (test TI01). 📸
4. Sur votre PC (Python 3) :
   ```bash
   pip install requests
   python scripts/tt_monitor_to_servicenow.py --dry-run --dossier data/outbox_exemple --seuil 0
   ```
   Le script repère le fichier de déclaration bloqué et affiche l'incident qu'il créerait.
5. Définir les variables d'environnement, puis lancer **sans** `--dry-run` :
   - Windows PowerShell : `$env:SN_INSTANCE="dev123456"; $env:SN_USER="svc.transittrack"; $env:SN_PASSWORD="..."`
   - Linux/macOS : `export SN_INSTANCE=dev123456 SN_USER=svc.transittrack SN_PASSWORD=...`
6. Vérifier dans ServiceNow l'incident `[TT][AUTO]` (P2, groupe N2, CI renseigné). Relancer : aucun doublon, une note de travail s'ajoute (test TI04). 📸
7. Si un champ référence (groupe, CI, appelant) reste vide, c'est que le nom ne correspond pas exactement : corrigez le nom ou utilisez le `sys_id`. Notez-le dans le rapport, c'est un vrai point d'apprentissage.
8. Optionnel (sFTP réel) : `pip install paramiko`, définir `SFTP_HOST`, `SFTP_USER`, `SFTP_PASSWORD`, `SFTP_DIR`, lancer avec `--source sftp`.

⚠️ Ne commitez jamais de mot de passe. Vérifiez avec `git diff` avant chaque commit.

## Session 9 : gestion des changements

1. Ouvrir le problème PRB-C, créer un **changement normal** (détail : `docs/CHANGEMENT-PRB-C.md`).
2. Renseigner justification, risque, plans de mise en œuvre, de test et de retour arrière, fenêtre de déploiement.
3. Faire avancer les états (*Assess → Authorize → Scheduled → Implement → Review → Closed*). Si une approbation est demandée, l'approuver en impersonant l'approbateur ou en admin.
4. Clôturer avec le code « réussi », puis résoudre PRB-C.
5. Ajouter au tableau de bord un rapport « Changements par résultat de clôture » (indicateur qualité de mise en production).

📸 Captures : changement avec plans, approbation, problème lié.

## Session 10 : recette

1. Dérouler `docs/CAHIER-DE-RECETTE.md` : tests unitaires, d'intégration et de bout en bout.
2. Remplir la colonne Résultat, une capture par test bloquant dans `screenshots/07-recette/`.
3. Compléter le procès-verbal. Un KO bien documenté (cause, correction, re-test) vaut mieux qu'un tableau tout vert.

---

## Sauvegarde (à chaque fin de session, 3 min)

- Exporter l'update set en cours (même incomplet).
- `git add . && git commit -m "Session N : …" && git push`.
- Votre PDI peut disparaître ; votre dépôt GitHub, non.

## Préparer l'entretien (en parallèle)

Savoir expliquer avec **vos** mots et **votre** exemple TransitTrack :
- Incident vs problème vs demande de service vs changement.
- Priorité = impact × urgence ; pourquoi un P1 n'est pas « ce qui énerve le plus l'utilisateur ».
- SLA vs OLA vs contrat de sous-traitance ; pause SLA ; dépassement.
- Escalade fonctionnelle (N1 → N2) vs hiérarchique.
- Workaround vs solution définitive ; erreur connue.
- Indicateurs : MTTR, taux de résolution au N1, respect SLA, backlog, taux de réouverture.
- Lier à 15 ans d'expérience : « chez Prestige Groupe, je faisais déjà ce métier sans l'outil ; ce projet montre que je le fais avec ServiceNow ».

**Spécifique à l'entretien Expert Solution** (poste orienté applications RH, conformité, QHSE et juridique, en SaaS et on-premise) :
- Montrer que la méthode est **indépendante de l'application** : recueil du besoin → spécification → jeux de test → recette → mise en production par un changement → indicateurs. Elle s'applique aussi bien à TransitTrack qu'à un progiciel RH ou QHSE.
- Coordination métiers / éditeur / intégrateur : vous l'avez vécue chez Prestige Groupe ; préparez un exemple concret (STAR : situation, tâche, action, résultat).
- Intégrations API et sFTP : expliquer votre script (anti-doublon, compte de service, secrets hors du code).
- Points à combler honnêtement (Azure, Windows Server, anglais) : dire ce que vous savez et comment vous progressez (par exemple, les parcours gratuits Microsoft Learn sur les fondamentaux d'Azure). Préparez une présentation du projet de 2 minutes en anglais (`README` → section *English summary*).
