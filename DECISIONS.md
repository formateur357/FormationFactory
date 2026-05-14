# Décisions

## 2026-05-14 — Initialisation par lots

Décision : créer uniquement le lot 0 et ne pas commencer le contenu du cours.

Raison : le plan impose de valider la structure, les skills, les agents, le plugin et les audits avant de produire les modules pédagogiques.

Impact : les dossiers de contenu existent, mais les fichiers pédagogiques des lots 1 à 15 seront créés dans les lots correspondants.

## 2026-05-14 — Audit structure en mode bootstrap

Décision : `audit_structure.py` valide par défaut les livrables du lot 0 et propose un mode `--final` pour les livrables complets.

Raison : lancer un audit final complet avant la production des lots de cours ferait échouer volontairement le bootstrap.

Impact : le lot 0 peut être validé sans créer prématurément les contenus pédagogiques.

## 2026-05-14 — Plugin local minimal

Décision : créer le plugin local avec le manifeste demandé et le répertoire `skills/` prêt à recevoir les skills publiées.

Raison : les skills opérationnelles du projet vivent dans `.agents/skills/` pendant le bootstrap.

Impact : le plugin est exposé dans `.agents/plugins/marketplace.json` sans dupliquer les skills locales.

## 2026-05-14 — Cadrage Protractor legacy dans les interdictions

Décision : l’audit Protractor legacy accepte les formulations négatives qui interdisent de présenter Protractor comme moderne.

Raison : la phrase imposée dans `AGENTS.md` est un cadrage correct, même si elle ne contient pas explicitement le mot legacy.

Impact : `audit_protractor_legacy.py` signale les mentions ambiguës, mais ne bloque pas les interdictions explicites.
