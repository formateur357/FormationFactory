---
name: source-auditor
description: Vérifie les faits techniques, sépare faits, inférences, hypothèses et incertitudes, signale l’obsolescence et impose le cadrage Protractor legacy dans une formation Angular Testing.
---

# Source Auditor

Utiliser ce skill pour contrôler les sources et l’exactitude technique.

## Procédure

1. Classer chaque affirmation technique en fait établi, inférence, hypothèse ou incertitude.
2. Identifier les éléments sensibles à l’obsolescence : versions Angular, outils de test, runners, APIs, CI/CD.
3. Exiger une source officielle ou primaire pour les faits instables.
4. Vérifier que Protractor est toujours présenté comme legacy : lecture, maintenance, diagnostic, stabilisation ou migration.
5. Signaler toute recommandation moderne ambiguë au profit de Playwright pour l’e2e.

## Sortie attendue

Produire une liste de corrections avec fichier, section, risque, correction proposée et niveau de priorité.
