# Jeu de données d'empreintes TCP/IP : protocole de collecte

Objectif : entraîner un classifieur qui identifie la **famille** du système (Linux, Windows, BSD, Réseau)
à partir du TTL, de la fenêtre et des options TCP du SYN-ACK. Tout se fait en **laboratoire isolé**
(réseau interne VirtualBox/VMware, sans accès Internet). Aucune donnée personnelle n'est collectée :
seules des valeurs d'en-têtes TCP/IP de nos propres machines virtuelles.

## 1. Classes et machines

| Classe | Machines suggérées | Échantillons visés |
|---|---|---|
| Linux | Ubuntu, Debian, Kali, Rocky/CentOS, Metasploitable 2 | 40 par machine, 200 et plus |
| Windows | Windows 10, Windows 11, Windows Server | 50 par machine, 150 et plus |
| BSD | FreeBSD + OpenBSD ou NetBSD | 75 par machine, 150 et plus |
| Réseau | OpenWRT, routeur virtuel, Raspberry Pi OS selon disponibilité | 75 par machine, 150 et plus |

Minimum exigé par le cahier : **30 échantillons par classe**. Pour une évaluation honnête, viser
**au moins 2 machines par classe** : une machine entière est mise de côté pour le test.

**Décision à prendre en semaine 1 et à noter ici :** pfSense est basé sur FreeBSD et OpenWRT sur Linux.
Leurs piles TCP ressemblent à celles de leur base. Soit on les étiquette « Réseau » (et on s'attend à de la
confusion), soit on les range dans BSD/Linux. Dans tous les cas : *une machine = une seule étiquette,
toujours la même.*

## 2. Ce qu'est un échantillon

Un échantillon = le SYN-ACK reçu d'**un port ouvert** d'une machine, pendant une **session** donnée.
Caractéristiques extraites (une ligne du CSV) :

| Colonne | Contenu |
|---|---|
| `machine` | nom de la VM (sert à la séparation entraînement/test **par machine**) |
| `os_famille` | étiquette : Linux, Windows, BSD, Réseau |
| `ttl_initial` | TTL observé ramené à 32, 64, 128 ou 255 |
| `fenetre` | taille de fenêtre TCP |
| `mss`, `wscale` | valeurs des options MSS et WScale (`wscale` = -1 si absente) |
| `sack`, `timestamps`, `bit_df` | 0 ou 1 |
| `opt1` … `opt5` | ordre des 5 premières options TCP (codes : MSS=1, NOP=2, WScale=3, SAckOK=4, Timestamp=5, EOL=6, autre=7, vide=0) |
| `horodatage` | date de la collecte |

Pour que le serveur renvoie ses options, notre SYN en propose lui-même (MSS, SACK, Timestamp, WScale).
**Toujours la même sonde pour tous**, sinon les échantillons ne sont pas comparables.

## 3. Varier les conditions (sinon le modèle apprend trop peu)

Une même VM donne des empreintes presque identiques. Pour qu'il généralise, faire varier, et noter la
condition dans le nom du fichier de la session :

- état de la VM : juste après démarrage, après 1 h d'activité ;
- pare-feu du système : activé / désactivé ;
- service sur le port ouvert : SSH, HTTP, SMB, FTP… (ports différents) ;
- charge réseau : VM au repos / transfert de fichier en cours ;
- jours et heures différents, redémarrages entre sessions.

Optionnel et à documenter : même VM avec un réglage de pile modifié (ex. `sysctl` Linux), pour voir si le
modèle reste correct.

## 4. Calendrier de collecte

| Semaine | Action |
|---|---|
| S2 | Collecte de test (1 VM Linux, 1 VM Windows) : valider le script et le format |
| S3 | **Campagne principale** : 3 à 4 sessions par machine, conditions variées. Rawen : Linux + Windows. Iheb : BSD + Réseau |
| S4 | Contrôle des effectifs ; collecte complémentaire des classes faibles ; gel du jeu de données |

Organisation des fichiers : une session = un fichier `data/brut/AAAA-MM-JJ_machine_condition.csv`
(jamais modifié à la main). Un script les fusionne en `data/empreintes.csv`. Versionner les deux sur Git.

## 5. Contrôle qualité avant l'entraînement

- [ ] au moins 30 échantillons par classe (idéalement 150 et plus) ;
- [ ] classes à peu près équilibrées (aucune classe < 50 % de la plus grosse) ;
- [ ] pas de valeurs manquantes ; pas de doublons massifs (une même VM dans la même session) ;
- [ ] au moins 2 machines par classe, ou limite assumée dans le rapport ;
- [ ] étiquettes vérifiées par rapport à la vérité terrain du laboratoire.

## 6. Entraînement et évaluation (semaine 4)

1. **Séparation par machine** : les échantillons d'une machine ne sont jamais à la fois dans l'entraînement
   et le test (sinon le score est gonflé). Valider aussi sur une **VM non vue** (exigence du cahier).
2. Comparer **Random Forest**, **k-NN** et **arbre de décision** (même jeu, mêmes séparations).
3. Rapporter : exactitude, précision/rappel par classe, **matrice de confusion**, effectifs.
4. Objectif **≥ 85 %**. Sinon, l'écrire clairement avec l'analyse des erreurs : c'est un résultat valable.
5. Sauvegarder le meilleur modèle (`models/os_classifier.joblib`). Sans modèle, l'outil renvoie `INCONNU`
   et continue sans erreur.

## 7. Limites à citer dans le rapport

Peu de machines par classe, un seul réseau de laboratoire, empreintes de VM (hyperviseur) plutôt que de
machines physiques, identification d'une **famille** et pas d'une version précise.
