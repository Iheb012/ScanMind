#!/usr/bin/env bash
# Crée les jalons (semaines) et les issues du plan sur GitHub.
# Prérequis : GitHub CLI (https://cli.github.com), `gh auth login`, dépôt déjà poussé.
# Usage : ./scripts/creer_issues.sh <pseudo-github-de-Rawen> <pseudo-github-de-Iheb>
set -euo pipefail
R="${1:?pseudo GitHub de Rawen}"
I="${2:?pseudo GitHub de Iheb}"

for s in 1 2 3 4 5; do
  gh api "repos/{owner}/{repo}/milestones" -f title="Semaine $s" >/dev/null 2>&1 || true
done

issue() {  # titre, responsable, jalon, critère de réussite
  gh issue create --title "$1" --assignee "$2" --milestone "$3" --body "Critère de réussite : $4" >/dev/null
  echo "créé : $1"
}

# Semaine 1
issue "Laboratoire : VM Linux/Windows + réseau isolé 192.168.56.0/24" "$R" "Semaine 1" "Kali joint chaque VM ; vérité terrain (ports, services, OS) documentée"
issue "Laboratoire : VM BSD, Metasploitable 2, routeur/pfSense" "$I" "Semaine 1" "VM démarrables par lots ; ajoutées à data/cibles.csv"
issue "scanner/ : ScanResult, Scanner abstraite, TcpConnectScanner (BF1)" "$I" "Semaine 1" "ports ouverts/fermés identiques à nmap -sT ; tests pytest"
issue "scanner/ : ScanEngine asyncio, --workers, --timeout (BF4)" "$I" "Semaine 1" "1000 ports en moins de 30 s ; cible éteinte sans plantage"
issue "cli/ : validation des entrées + garde-fous éthiques (BF10, BF12)" "$R" "Semaine 1" "IP publique refusée ; erreurs claires sans trace brute"
issue "export/ : JsonExporter, CsvExporter (BF9)" "$R" "Semaine 1" "fichiers lisibles par pandas ; chemin invalide géré"
# Semaine 2
issue "scanner/ : SynScanner avec Scapy (BF2)" "$I" "Semaine 2" "SYN puis RST, capture Wireshark ; résultats = nmap -sS"
issue "scanner/ : UdpScanner (BF3)" "$I" "Semaine 2" "ports 53/161 ouverts, port fermé via ICMP, ouvert|filtré sans réponse"
issue "fingerprint/ : extraction TTL, fenêtre, options TCP, DF (BF6)" "$I" "Semaine 2" "empreinte extraite d'un SYN-ACK ; tests unitaires"
issue "Bannières et services (BF5)" "$R" "Semaine 2" "bannière récupérée pour 90 % des services du laboratoire"
issue "GUI : brancher le scan réel sur l'écran Scan (thread + progression + arrêt)" "$I" "Semaine 2" "fenêtre réactive pendant un scan ; résultats colorés"
issue "GUI : comptes locaux (écrans connexion et création)" "$R" "Semaine 2" "mot de passe salé et haché, jamais en clair"
issue "Script de collecte d'empreintes (fingerprint/collecte)" "$I" "Semaine 2" "CSV étiqueté généré depuis data/cibles.csv ; première collecte test"
# Semaine 3
issue "Collecte du jeu de données : classes Linux et Windows" "$R" "Semaine 3" "≥ 30 échantillons par classe, plusieurs sessions et conditions (docs/DATASET.md)"
issue "Collecte du jeu de données : classes BSD et Réseau" "$I" "Semaine 3" "≥ 30 échantillons par classe, au moins 2 machines par classe si possible"
issue "Contrôle qualité du jeu de données (équilibre, doublons, valeurs manquantes)" "$R" "Semaine 3" "script de vérification + rapport d'effectifs"
issue "GUI : brancher la découverte d'hôtes (BF13)" "$R" "Semaine 3" "hôtes actifs = vérité terrain, aucun faux positif"
issue "GUI : brancher les exports JSON/CSV (BF9)" "$R" "Semaine 3" "succès : chemin affiché ; erreur : message explicite"
# Semaine 4
issue "ml/ : OSClassifier + entraînement Random Forest, k-NN, arbre (BF7)" "$I" "Semaine 4" "modèle sauvegardé (joblib) ; prédiction + confiance"
issue "ml/ : évaluation par machine, matrice de confusion, métriques (BF8)" "$R" "Semaine 4" "taux d'identification mesuré sur machines jamais vues"
issue "Intégration OS : option -O / carte « Système estimé » ; modèle absent = INCONNU" "$I" "Semaine 4" "scan sans plantage sans modèle"
issue "Compléter les classes faibles du jeu de données si < 85 %" "$R" "Semaine 4" "nouvelle évaluation documentée"
# Semaine 5
issue "Comparaison avec Nmap : temps et exactitude (BF11)" "$I" "Semaine 5" "tableau comparatif, 3 passes chacun"
issue "Tests unitaires, PEP 8, couverture des modules clés" "$R" "Semaine 5" "CI verte ; ruff sans erreur"
issue "README final, rapport (10 à 15 pages), captures" "$R" "Semaine 5" "rapport relu par les deux membres"
issue "Préparation de la démonstration et de la soutenance (15 min + 10 min)" "$I" "Semaine 5" "répétition complète chronométrée"
echo "Terminé : voir l'onglet Issues et Milestones du dépôt."
