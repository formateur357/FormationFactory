# Mission

Produire un kit complet, exploitable et professionnel pour une formation intensive de deux jours sur les tests Angular.

Le kit doit permettre à un formateur d’animer sans improviser :
- déroulé minute par minute,
- script oral,
- démonstrations,
- exercices,
- corrigés,
- supports élèves,
- mini-site local,
- slides HTML,
- prompts et assets gpt-image-2,
- audit qualité.

# Principe central

Chaque test doit produire un signal utile avec le coût minimum.

# Position technique

Karma/Jasmine :
Stack fréquente dans l’existant Angular. À enseigner comme compétence de lecture, écriture, maintenance et diagnostic.

Protractor :
Legacy. À enseigner uniquement pour lire, maintenir, diagnostiquer, stabiliser et préparer une migration. Jamais comme recommandation moderne.

Playwright :
Trajectoire moderne pour e2e.

CI/CD :
Mécanisme qui transforme les tests en signal automatisé hors de la machine du développeur.

# Règles pédagogiques

Chaque module doit avoir :
- objectif,
- durée,
- compétence observable,
- concepts,
- démonstration,
- script formateur,
- activité élève,
- exercice lié,
- corrigé lié,
- erreurs fréquentes,
- mini-évaluation.

Chaque séquence formateur doit avoir :
- horaire,
- durée,
- objectif,
- script oral exact,
- ce que le formateur affiche ou tape,
- ce que les élèves font,
- démonstration,
- erreur probable,
- correction guidée,
- question à poser,
- transition,
- critère de réussite.

Chaque exercice doit avoir :
- contexte,
- consigne,
- fichiers concernés,
- durée,
- compétence visée,
- résultat attendu,
- piège volontaire,
- indice minimal,
- critères de réussite.

Chaque corrigé doit avoir :
- code ou pseudo-code exact,
- explication ligne par ligne,
- utilité du test,
- limite du test,
- erreur fréquente,
- amélioration possible,
- question de vérification.

Chaque support visuel doit avoir :
- objectif pédagogique,
- audience,
- texte exact court,
- structure visuelle,
- densité,
- prompt gpt-image-2,
- interdictions.

# Interdictions

Pas de théorie vague.
Pas de slide décorative.
Pas d’exercice sans corrigé.
Pas de corrigé sans explication.
Pas de Protractor présenté comme moderne.
Pas de dépendance à NotebookLM.
Pas de prompts image qui inventent du contenu.
Pas de contenu long sans action formateur ou action élève.
Pas de fichier avec TODO non résolu.
Pas de passage aux visuels avant validation des cours, exercices et corrigés.

# Méthode obligatoire

Travailler par lots.
Mettre à jour STATUS.md après chaque lot.
Mettre à jour DECISIONS.md à chaque arbitrage.
Auditer avant de produire les visuels.
Utiliser les skills locales.
Lancer des subagents avant la publication HTML finale.
Faire tourner les scripts d’audit avant de déclarer un lot terminé.
