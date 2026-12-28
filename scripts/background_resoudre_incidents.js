/*
 * À exécuter UNIQUEMENT sur votre PDI : All > System Definition > Scripts - Background
 * But : résoudre une partie des incidents importés pour alimenter le tableau de bord
 *       (mélange d'incidents résolus / en cours, SLA respectés / dépassés).
 * Faites d'abord un essai avec DRY_RUN = true : le script affiche ce qu'il ferait.
 */
var DRY_RUN = true;          // passer à false pour appliquer
var LIMITE = 12;             // nombre d'incidents à résoudre

var notes = [
  'Diagnostic effectué, correction appliquée, utilisateur a confirmé le bon fonctionnement.',
  'Contournement appliqué conformément à l\'article de connaissance, incident lié au problème.',
  'Paramétrage corrigé côté application, tests OK avec l\'utilisateur.'
];

var gr = new GlideRecord('incident');
gr.addQuery('short_description', 'STARTSWITH', '[TT]');
gr.addQuery('state', 'IN', '1,2');          // New, In Progress
gr.addQuery('priority', 'IN', '3,4,5');     // on laisse les P1/P2 ouverts pour voir des dépassements
gr.orderBy('number');
gr.setLimit(LIMITE);
gr.query();

var n = 0;
while (gr.next()) {
  if (DRY_RUN) {
    gs.info('[DRY RUN] ' + gr.number + ' - ' + gr.short_description);
  } else {
    gr.state = 6;                                  // Resolved
    gr.close_code = 'Solution provided';           // vérifier la valeur exacte dans la liste de choix
    gr.close_notes = notes[n % notes.length];
    gr.work_notes = 'Résolution en lot (script de démonstration du projet itsm-servicenow-logistique).';
    gr.update();
  }
  n++;
}
gs.info((DRY_RUN ? 'Simulation : ' : 'Résolus : ') + n + ' incident(s).');
