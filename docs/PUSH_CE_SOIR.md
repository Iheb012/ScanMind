# Pousser les interfaces ce soir : 5 étapes, environ 1 heure

**Objectif :** un dépôt GitHub avec les 4 écrans reliés entre eux (connexion, création de compte, scan,
découverte d'hôtes). Seuls les boutons de navigation fonctionnent. Chacun commite **ses propres fichiers**.
Iheb possède le dépôt ; Rawen est ajouté comme collaborateur.

| Qui | Fichiers |
|---|---|
| **Iheb** | structure du dépôt, docs, CI · `gui/theme.py`, `gui/widgets.py`, `gui/pages/base.py` · `gui/pages/scan.py` · `gui/app.py`, `gui/__main__.py` |
| **Rawen** | `gui/pages/connexion.py`, `gui/pages/creation.py` · `gui/pages/decouverte.py` · `tests/test_gui_navigation.py`, `docs/captures/` |

L'ordre compte : `app.py` importe toutes les pages, il vient donc après elles ; les tests et les captures
viennent en dernier (ils ont besoin de l'application complète).

## Étape 1 – Iheb : premier commit sur `main` (10 min)

Sur GitHub : *Settings → Collaborators → Add people* : ajouter Rawen. Le dépôt est vide.

```bash
cd portscan-ai                       # dossier décompressé de iheb_a_pousser.zip
git init -b main
git config user.name "Iheb Tarhouni" && git config user.email "<votre-email-github>"
git add README.md .gitignore requirements.txt requirements-dev.txt ruff.toml .github docs scripts data \
        portscan/__init__.py portscan/scanner portscan/fingerprint portscan/ml portscan/cli portscan/export
git status                           # le dossier portscan/gui doit rester « untracked » pour l'instant
git commit -m "chore: structure du dépôt, documentation, CI et plan sur 5 semaines"
git remote add origin git@github.com:<iheb>/portscan-ai.git      # ou l'URL https du dépôt
git push -u origin main
```
Envoyer à Rawen le fichier `rawen_a_envoyer.zip` et l'adresse du dépôt.

Cette première étape est la seule poussée directement sur `main`. Tout le reste passe par des branches.

## Étape 2 – Iheb : le socle de l'interface (10 min)

Le dossier `portscan/gui` n'a pas été commité à l'étape 1 : on le fait maintenant, en plusieurs lots.

```bash
git switch -c feature/gui-socle
git add portscan/gui/__init__.py portscan/gui/theme.py portscan/gui/widgets.py \
        portscan/gui/pages/__init__.py portscan/gui/pages/base.py
git commit -m "feat(gui): ajoute le thème, les composants réutilisables et la classe Page"
git push -u origin feature/gui-socle
```
Ouvrir la Pull Request sur GitHub. **Rawen la relit et la fusionne** (voir « Fusionner » plus bas).

## Étape 3 – en parallèle, chacun sa branche (20 min)

Les deux : `git switch main && git pull`.

**Iheb** (écran de scan) :
```bash
git switch -c feature/gui-scan
git add portscan/gui/pages/scan.py
git commit -m "feat(gui): ajoute l'écran de scan (maquette avec données d'exemple)"
git push -u origin feature/gui-scan
```

**Rawen** (écrans d'accès et découverte) : voir `LISEZ_MOI_RAWEN.md` dans son dossier.

Trois Pull Requests (1 d'Iheb, 2 de Rawen), **chacune relue et fusionnée par l'autre**.

## Étape 4 – Iheb : relier les écrans (10 min)

Quand les 4 pages sont dans `main` :

```bash
git switch main && git pull
git switch -c feature/gui-navigation
git add portscan/gui/app.py portscan/gui/__main__.py
git commit -m "feat(gui): relie les écrans entre eux avec la fenêtre principale et le menu"
git push -u origin feature/gui-navigation
```
PR relue et fusionnée par Rawen. Ensuite : `git switch main && git pull && python3 -m portscan.gui`.

## Étape 5 – Rawen : tests et captures (10 min)

Après la fusion de l'étape 4, Rawen ajoute le test de navigation et les captures (voir son `LISEZ_MOI_RAWEN.md`).
Iheb relit et fusionne.

## Fusionner une Pull Request (celui qui relit)

1. Onglet **Pull requests** → ouvrir la PR → **Files changed** : lire le code, commenter une ligne si besoin.
2. Attendre la coche verte de la CI (ruff + tests).
3. **Review changes → Approve**.
4. Bouton vert **Merge pull request** → choisir *Create a merge commit* (conserve les commits de chacun)
   → **Confirm merge** → **Delete branch**.
5. Chacun met à jour son dépôt local : `git switch main && git pull`.

Pas de conflit attendu : chaque PR touche des fichiers différents. S'il y en a un : `git pull --rebase origin main`
sur la branche, résoudre, `git push --force-with-lease` (uniquement sur **sa propre branche**, jamais sur `main`).

## Ensuite : issues et protection de `main`

```bash
./scripts/creer_issues.sh <pseudo-github-rawen> <pseudo-github-iheb>     # nécessite le GitHub CLI (gh)
```
*Settings → Branches → Add rule* sur `main` : *Require a pull request* et *Require status checks (CI)*.

## Vérifier avant de pousser

```bash
sudo apt install python3-tk xvfb
pip install -r requirements-dev.txt
ruff check . && xvfb-run -a python3 -m pytest -q
```

## Si Git refuse un push

`git pull --rebase` puis `git push`. Ne jamais forcer (`--force`) sur `main`.
