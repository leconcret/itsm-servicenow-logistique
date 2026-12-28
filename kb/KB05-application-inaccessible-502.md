# KB05 : TransitTrack inaccessible (erreur 502 / page blanche) : premiers contrôles

**Public** : Support N1 → Infra · **CI** : srv-tt-app01

## Symptôme
Tous les utilisateurs obtiennent « 502 Bad Gateway » ou une page blanche.

## Diagnostic N1 (5 min maximum)
1. Vérifier si plusieurs utilisateurs/agences sont touchés (sinon : poste ou réseau local).
2. Tester l'URL depuis un autre poste.
3. Si plusieurs utilisateurs sont touchés : **Impact = 1, Urgence = 1 → P1**, affecter au groupe *Infrastructure et Bases de données*, prévenir le responsable.

## Actions Infra
- `systemctl status apache2 php-fpm` sur srv-tt-app01 ; redémarrer le service en défaut.
- Vérifier l'espace disque (`df -h`) et la connexion à srv-tt-db01.

## Communication
Message aux utilisateurs toutes les 30 min jusqu'au rétablissement.
