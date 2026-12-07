# Plan sur 5 semaines

Ce soir (**semaine 0**) : interfaces reliées entre elles, poussées sur GitHub (voir `PUSH_CE_SOIR.md`).
Les dates supposent un départ le 8 décembre ; adaptez-les à vos examens et vacances. Les tâches sont
des issues GitHub (`scripts/creer_issues.sh`), une branche et une Pull Request par tâche.

**Répartition de fond** (reprise du cahier des charges) :
- **Rawen** : laboratoire Linux/Windows, `cli/`, `export/`, bannières et services, garde-fous éthiques,
  écrans d'accès et Découverte, tests de l'interface, contrôle qualité des données.
- **Iheb** : `scanner/` (connect, SYN, UDP, moteur asyncio), `fingerprint/`, écran Scan, application et
  navigation, script de collecte, entraînement des modèles.
- **Les deux** : collecte du jeu de données, évaluation du classifieur, comparaison avec Nmap, rapport.

## Semaine 1 (8 → 14 déc) : laboratoire et scans de base

| Rawen | Iheb |
|---|---|
| VM Linux (Ubuntu/Debian, Kali de scan, Rocky) et Windows 10/11 + Server ; réseau interne `192.168.56.0/24` | VM FreeBSD, Metasploitable 2, routeur (pfSense/OpenWRT) ou Raspberry Pi |
| Vérité terrain : ports, services et OS de chaque VM (`data/cibles.csv`) | `ScanResult`, `Scanner` abstraite, `TcpConnectScanner` (BF1) |
| `cli/validation` : IP, CIDR, ports 1-65535, garde-fous (plages privées, autorisation) (BF10, BF12) | `ScanEngine` asyncio : `--workers`, `--timeout` (BF4) |
| `export/` : `JsonExporter`, `CsvExporter` (BF9) | Tests : ports identiques à `nmap -sT` |

**Fin de semaine :** `python -m portscan` scanne en TCP connect une VM et exporte en JSON.

## Semaine 2 (15 → 21 déc) : SYN, UDP, empreintes, premiers branchements

| Rawen | Iheb |
|---|---|
| Bannières et identification des services (BF5) | `SynScanner` Scapy : SYN puis RST (BF2) |
| Écrans connexion/création : comptes locaux hachés | `UdpScanner` (BF3) |
| Journal local des scans (cible, date, type) | `fingerprint/` : TTL, fenêtre, options TCP, DF (BF6) |
| Revue croisée des PR de la semaine | Écran Scan branché : thread, progression, arrêt |
| | **Script de collecte** + première collecte de test sur 1 VM Linux et 1 VM Windows |

**Fin de semaine :** le pipeline « SYN-ACK → ligne CSV étiquetée » fonctionne de bout en bout.

## Semaine 3 (22 → 28 déc) : campagne de collecte du jeu de données

C'est le cœur de la composante IA : protocole détaillé dans [DATASET.md](DATASET.md).

| Rawen | Iheb |
|---|---|
| Collecte : classes **Linux** et **Windows** (plusieurs machines, plusieurs sessions) | Collecte : classes **BSD** et **Réseau** |
| Script de contrôle qualité : effectifs par classe, doublons, valeurs manquantes | Décision documentée sur le libellé de pfSense / OpenWRT (voir DATASET.md) |
| Écran Découverte branché (BF13) | Début de `ml/` : chargement du CSV, matrice des caractéristiques |
| Exports JSON/CSV branchés dans l'interface | |

**Fin de semaine :** ≥ 30 échantillons par classe (visé : 150 et plus) et **au moins 2 machines par classe**.

## Semaine 4 (29 déc → 4 jan) : entraînement et évaluation de l'IA

| Rawen | Iheb |
|---|---|
| Évaluation (BF8) : validation croisée, séparation **par machine**, matrice de confusion, précision/rappel | `OSClassifier` : Random Forest, k-NN, arbre de décision ; sauvegarde `joblib` (BF7) |
| Graphiques pour le rapport (matplotlib) | Option `-O` et carte « Système estimé » ; modèle absent → `INCONNU`, sans plantage |
| Complément de collecte pour les classes faibles | Seuil de confiance : sous le seuil, afficher `INCONNU` |

**Critère :** taux d'identification correcte **≥ 85 %** sur des machines jamais vues à l'entraînement.
S'il est plus bas : analyser la matrice de confusion, collecter davantage, fusionner des classes
trop proches (voir DATASET.md), et le **documenter honnêtement** dans le rapport.

## Semaine 5 (5 → 11 jan) : comparaison, qualité, rapport, soutenance

| Rawen | Iheb |
|---|---|
| Tests unitaires, PEP 8, CI verte, couverture des modules clés | Comparaison avec Nmap : temps et exactitude, 3 passes chacun (BF11) |
| README final, captures, rapport (architecture, choix, résultats) | Tableau comparatif, limites et perspectives (rapport) |
| Répétition de la démonstration avec Iheb | Scénario de démonstration en laboratoire (15 min) + questions (10 min) |

**Fin de semaine :** étiquette Git `v1.0`, rapport de 10 à 15 pages, démonstration répétée et chronométrée.

## Points de contrôle

| Quand | Ce qui doit être vrai |
|---|---|
| Ce soir | 4 écrans reliés, CI verte, commits des deux membres visibles |
| Fin S1 | scan TCP connect + export JSON, ports identiques à Nmap |
| Fin S2 | SYN/UDP + empreintes extraites, première collecte réussie |
| Fin S3 | jeu de données ≥ 30 échantillons par classe, ≥ 2 machines par classe |
| Fin S4 | modèle évalué par machine, `-O` intégré, résultat documenté |
| Fin S5 | comparaison Nmap, rapport, soutenance prête |

## Risques et parades

| Risque | Parade |
|---|---|
| Pas assez de RAM pour toutes les VM | démarrer par lots, une famille à la fois, snapshots |
| Trop peu de machines BSD ou « Réseau » | ajouter OpenBSD/NetBSD, OpenWRT ; sinon fusionner des classes |
| Précision < 85 % | plus de sessions et de variété ; analyser la matrice de confusion ; documenter |
| Retard sur la collecte | elle est démarrée dès la semaine 2 ; ne pas attendre le moteur final |
| Un seul membre a tout écrit | revue croisée obligatoire ; chacun présente ses modules |
