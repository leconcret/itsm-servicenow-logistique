# Problèmes à créer (motifs A, B, C de l'import)

## PRB-A : Échec récurrent du flux nocturne vers la douane
- **CI** : TT-Douane-Interface
- **Incidents liés** : 5 (indice `A`)
- **Énoncé** : chaque nuit, une partie ou la totalité des déclarations n'est pas transmise.
- **Analyse (5 pourquoi)** :
  1. Pourquoi les déclarations ne partent pas ? Le fichier XML est rejeté.
  2. Pourquoi est-il rejeté ? Il contient des caractères invalides.
  3. Pourquoi ? Les noms d'expéditeurs contiennent apostrophes, accents, « & ».
  4. Pourquoi ne sont-ils pas échappés ? Le script Python construit le XML par concaténation de chaînes.
  5. Pourquoi aucune alerte ? Le cron ne contrôle pas le code retour.
- **Cause racine** : génération XML sans échappement + absence de supervision du job.
- **Workaround** : corriger manuellement le nom de l'expéditeur puis relancer `envoi_douane.py --dossier <n°>`.
- **Solution définitive** : utiliser une bibliothèque XML (échappement automatique), validation XSD avant envoi, alerte e-mail si code retour ≠ 0.

## PRB-B : Statuts conteneurs non synchronisés le matin
- **CI** : TT-Suivi-Conteneurs, srv-tt-db01
- **Incidents liés** : 4 (indice `B`)
- **Cause racine** : la synchronisation du flux terminal (06h) tourne en même temps que la sauvegarde MySQL ; verrous de table → `Lock wait timeout exceeded`.
- **Workaround** : relancer manuellement la synchronisation après 07h.
- **Solution définitive** : décaler la sauvegarde à 04h, sauvegarde à chaud (`--single-transaction`), traitement par lots de 500 lignes.

## PRB-C : Timeouts de facturation en clôture mensuelle
- **CI** : TT-Facturation
- **Incidents liés** : 3 (indice `C`)
- **Cause racine** : génération PDF synchrone de tout le lot dans une seule requête PHP (`max_execution_time = 60`).
- **Workaround** : générer les factures par tranches de 50.
- **Solution définitive** : file d'attente asynchrone (tâche Python), notification à la fin du traitement. → Ouvrir une **demande de changement** (bonus).
