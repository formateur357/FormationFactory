# Formation Factory — Angular Testing

Usine locale de production d’une formation intensive de deux jours sur les tests Angular.

## Objectif

Produire un kit exploitable sans NotebookLM :
- supports formateur,
- supports élèves,
- exercices,
- corrigés,
- mini-site local,
- slides HTML,
- prompts et assets gpt-image-2,
- audit final.

## Principe central

Chaque test doit produire un signal utile avec le coût minimum.

## Démarrage

Valider le bootstrap :

```bash
python3 factory/scripts/audit_structure.py
```

Consulter le mini-site :

```bash
open site/index.html
```

## Ordre de production

Suivre `PLAN.md` lot par lot. Les visuels ne doivent pas être produits avant validation des cours, exercices et corrigés.
