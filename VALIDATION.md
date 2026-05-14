# Validation

## Contrôles du lot 0

- Vérifier l’arborescence attendue.
- Vérifier que chaque skill locale possède un `SKILL.md` avec frontmatter `name` et `description`.
- Vérifier que chaque agent TOML possède `name`, `description` et `developer_instructions`.
- Vérifier que le plugin local existe avec son manifeste.
- Exécuter `python3 factory/scripts/audit_structure.py`.

## Contrôles des lots suivants

- `python3 factory/scripts/audit_duration.py`
- `python3 factory/scripts/audit_exercises_corriges.py`
- `python3 factory/scripts/audit_protractor_legacy.py`
- `python3 factory/scripts/audit_site_links.py`

## Critère de clôture final

Le kit est clôturable uniquement si les audits passent, si les deux journées totalisent quatorze heures pauses incluses, si chaque exercice possède un corrigé explicite, et si Protractor reste cadré comme legacy uniquement.
