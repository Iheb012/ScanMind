# PortScan-AI

Scanner de ports avancé avec identification du système d'exploitation par intelligence artificielle.
Mini-projet « Python pour la cybersécurité » (fiche n° 07), 4e année ingénieur – Cybersécurité.

**Équipe :** Ghanmi Rawen · Tarhouni Iheb

> ⚠️ **Usage autorisé uniquement.** L'outil est conçu pour un laboratoire isolé (machines virtuelles) ou des
> systèmes pour lesquels une autorisation écrite existe. Voir le cadre éthique dans le cahier des charges.

## État d'avancement

| Brique | Statut | Responsable |
|---|---|---|
| Interface graphique : écrans reliés (connexion, création de compte, scan, découverte) | ✅ v0.1 | Iheb + Rawen |
| Scans TCP connect / SYN / UDP, moteur asyncio | ⏳ semaines 1 à 2 | Iheb |
| Bannières, services, validation, garde-fous éthiques, export JSON/CSV | ⏳ semaines 1 à 2 | Rawen |
| Collecte des empreintes TCP/IP et jeu de données | ⏳ semaines 2 à 4 | les deux |
| Classifieur d'OS (Random Forest, k-NN, arbre) et évaluation | ⏳ semaine 4 | les deux |
| Comparaison avec Nmap, tests, rapport, soutenance | ⏳ semaine 5 | les deux |

Le détail se trouve dans [docs/PLAN_5_SEMAINES.md](docs/PLAN_5_SEMAINES.md).

## Lancer l'interface (v0.1)

```bash
sudo apt install python3-tk        # Debian / Kali / Ubuntu (Windows : tkinter est inclus)
python3 -m portscan.gui
```

Dans cette version, **seuls les boutons de navigation fonctionnent** (se connecter, créer un compte, menu
Scan / Découverte d'hôtes / Déconnexion, « Scanner les ports de l'hôte sélectionné »). Les données affichées
sont des exemples. Captures : [docs/captures/](docs/captures/).

## Structure du dépôt (conforme au diagramme de classes)

```
portscan/
├── gui/            interface tkinter : theme, widgets, app (navigation), pages/
├── scanner/        ScanEngine, Scanner, TcpConnectScanner, SynScanner, UdpScanner, ScanResult
├── fingerprint/    extraction des empreintes TCP/IP
├── ml/             OSClassifier, entraînement, évaluation
├── cli/            Cli, ScanConfig, validation (garde-fous éthiques)
└── export/         ResultExporter, JsonExporter, CsvExporter
tests/              pytest
data/               jeu de données d'empreintes (collecté en laboratoire) et cibles
docs/               plan, protocole de collecte, workflow Git
```

## Qualité

```bash
pip install -r requirements-dev.txt
ruff check .                         # PEP 8
xvfb-run -a python3 -m pytest -q     # tests (xvfb : écran virtuel ; sous Windows : python -m pytest)
```

## Travailler à deux

Voir [docs/GIT_WORKFLOW.md](docs/GIT_WORKFLOW.md) : une branche par fonctionnalité, Pull Request relue par
l'autre membre, CI verte avant la fusion.
