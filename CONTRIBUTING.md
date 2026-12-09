# Contribuer à notes-app

## Workflow

1. Toute modification part d'une **issue** (utiliser les templates).
2. Une branche par issue en respectant le format `type/numero-description` :
   - **`feat/`** pour l'ajout de nouvelles fonctionnalités (ex. `feat/docs/adr`)
   - **`fix/`** pour les corrections de bugs (ex. `fix/1-pagination`, `fix/2-recherche-front`)
   - **`docs/`** pour la documentation (ex. `docs/workflow-et-gouvernance`, `docs/1-readme`)
   - **`chore/`** pour la maintenance et la configuration (ex. `chore/issue-template`)
3. Commits au format Conventional Commits, avec la partie concernée. Exemple:
   `fix(api): corrige la pagination (#4)`, `feat(web): bouton supprimer (#9)`.
4. Pull request vers `main` avec le template rempli et `Closes #n`.
5. **Aucun push direct sur `main`.**

## Review

- Au moins **1 approbation** avant merge ; les reviewers sont proposés par `CODEOWNERS`.
- Commentaires étiquetés (Conventional Comments : `issue`, `suggestion`, `question`, `nitpick`, `praise`).
- Délai de review visé : 24 h ouvrées.
- L'auteur de la PR merge, en **Squash and merge**, puis supprime la branche.

## Documentation

- Une PR qui change un comportement met à jour le README **dans la même PR**.
- Toute décision d'architecture fait l'objet d'un ADR dans `docs/adr/`.

## Où trouver quoi

- Organisation de l'équipe, rôles (RACI) : Wiki → page « Qui fait quoi »
- Suivi des tâches : onglet Projects