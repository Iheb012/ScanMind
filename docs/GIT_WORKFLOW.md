# Workflow Git (à deux)

Le cahier des charges exige un **historique de commits de chaque membre**, des **branches par
fonctionnalité** et des **revues de code (Pull Requests)**.

## Règles

1. `main` est toujours dans un état qui fonctionne. On ne pousse jamais directement sur `main`.
2. Une branche par tâche : `feature/<sujet>` (ex. `feature/scan-syn`), `fix/<sujet>`, `docs/<sujet>`.
3. Petits commits, messages clairs en français, au présent :
   `feat: ajoute le scan TCP connect`, `fix: gère le timeout sur hôte éteint`, `test: ...`, `docs: ...`.
4. Chaque Pull Request est **relue par l'autre membre** (au moins un commentaire utile), la CI doit être verte.
5. Chacun commit avec **sa propre identité** :
   ```bash
   git config user.name  "Prénom Nom"
   git config user.email "votre-adresse-liee-a-github"
   ```
6. Chacun doit pouvoir **expliquer chaque ligne** de son code à la soutenance (15 min + 10 min de questions).

## Cycle d'une tâche

```bash
git switch main && git pull
git switch -c feature/scan-syn
# ... travail, tests ...
ruff check . && python3 -m pytest -q
git add portscan/scanner/syn.py tests/test_syn.py
git commit -m "feat: ajoute le scan TCP SYN"
git push -u origin feature/scan-syn
# puis : Pull Request sur GitHub, relecture par l'autre, fusion (Squash ou Merge), suppression de la branche
```

## Conseils

- Une issue par tâche (voir `scripts/creer_issues.sh`) ; la PR la ferme avec `Closes #12`.
- Activer la protection de `main` : *Settings → Branches → Add rule* (PR obligatoire, CI obligatoire).
- Ne jamais commiter de mot de passe, de clé, ni de données personnelles. Le jeu de données d'empreintes
  (valeurs TCP/IP des VM du laboratoire) est autorisé : il ne contient aucune donnée personnelle.
