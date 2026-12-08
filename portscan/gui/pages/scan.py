"""Écran Scan. (Responsable : Iheb)

Version 0.1 : maquette fonctionnelle. Les données du tableau sont des EXEMPLES et les boutons
« Lancer le scan », « Export » et « Rapport » n'ont volontairement aucune action.
TODO semaine 2 : brancher ScanEngine (thread + progression) ; semaine 3 : exports ; semaine 4 : OS.
"""
import tkinter as tk
from tkinter import ttk

from ..theme import C, F
from ..widgets import bouton, carte, case, champ_saisie, etiquette, segment, tableau
from .base import Page

ETATS = {"ouvert": (C["ok"], C["ok_bg"]), "fermé": (C["err"], C["err_bg"]),
         "filtré": (C["warn"], C["warn_bg"])}
EXEMPLES = [("192.168.56.10", 22, "tcp", "ouvert", "ssh", "SSH-2.0-OpenSSH_9.2p1 Debian"),
            ("192.168.56.10", 80, "tcp", "ouvert", "http", "Apache/2.4.57 (Debian)"),
            ("192.168.56.10", 445, "tcp", "ouvert", "smb", "-"),
            ("192.168.56.10", 23, "tcp", "fermé", "telnet", "-"),
            ("192.168.56.10", 3306, "tcp", "filtré", "mysql", "-")]


class PageScan(Page):
    def __init__(self, parent, app) -> None:
        super().__init__(parent, app)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.v_cible, self.v_ports = tk.StringVar(value="192.168.56.10"), tk.StringVar(value="1-1024")
        self.v_type = tk.StringVar(value="connect")
        self.v_ban, self.v_os = tk.BooleanVar(value=True), tk.BooleanVar(value=True)
        self.v_auto = tk.BooleanVar()
        self.v_timeout, self.v_workers = tk.StringVar(value="2.0"), tk.StringVar(value="100")
        self.v_export = tk.StringVar(value="/home/kali/resultats.json")
        self._configuration()
        self._principal()

    def _configuration(self) -> None:
        cadre = carte(self, width=310)
        cadre.grid(row=0, column=0, sticky="ns", padx=(16, 8), pady=16)
        cadre.grid_propagate(False)
        etiquette(cadre, "Configuration du scan", "titre").pack(anchor="w", pady=(0, 8))
        for libelle, variable in (("Cible", self.v_cible), ("Ports", self.v_ports)):
            etiquette(cadre, libelle, "gras").pack(anchor="w")
            champ_saisie(cadre, variable).pack(fill="x", ipady=5, pady=(2, 8))
        etiquette(cadre, "Type de scan", "gras").pack(anchor="w")
        segment(cadre, self.v_type, [("connect", "TCP connect"), ("syn", "SYN"), ("udp", "UDP")]).pack(
            fill="x", pady=(2, 8))
        case(cadre, "Récupérer les bannières", self.v_ban).pack(anchor="w")
        case(cadre, "Identifier l’OS (IA)", self.v_os).pack(anchor="w")
        ligne = tk.Frame(cadre, bg=C["carte"])
        ligne.pack(fill="x", pady=(8, 0))
        for colonne, (libelle, variable) in enumerate((("Délai (s)", self.v_timeout),
                                                       ("Concurrence", self.v_workers))):
            sous = tk.Frame(ligne, bg=C["carte"])
            sous.grid(row=0, column=colonne, sticky="ew", padx=(0, 8) if colonne == 0 else 0)
            ligne.columnconfigure(colonne, weight=1)
            etiquette(sous, libelle, "gras").pack(anchor="w")
            champ_saisie(sous, variable, width=8).pack(fill="x", ipady=4, pady=(2, 8))
        case(cadre, "Je confirme être autorisé à scanner cette cible", self.v_auto).pack(anchor="w")
        self.b_lancer = bouton(cadre, "Lancer le scan")          # TODO semaine 2
        self.b_lancer.pack(side="bottom", fill="x", ipady=4)

    def _principal(self) -> None:
        principal = tk.Frame(self, bg=C["fond"])
        principal.grid(row=0, column=1, sticky="nsew", padx=(8, 16), pady=16)
        principal.rowconfigure(1, weight=1)
        principal.columnconfigure(0, weight=1)

        prog = carte(principal)
        prog.grid(row=0, column=0, sticky="ew")
        etiquette(prog, "Progression : 1024 / 1024 ports · 4,2 s (exemple)", "titre").pack(
            anchor="w", pady=(0, 8))
        barre = ttk.Progressbar(prog, mode="determinate", maximum=100)
        barre["value"] = 100
        barre.pack(fill="x")

        res = carte(principal)
        res.grid(row=1, column=0, sticky="nsew", pady=12)
        etiquette(res, "Résultats", "titre").pack(anchor="w", pady=(0, 8))
        zone, self.tableau = tableau(
            res, [("hote", "Hôte", 120), ("port", "Port", 60), ("proto", "Proto", 60),
                  ("etat", "État", 100), ("service", "Service", 110), ("banniere", "Bannière", 300)],
            tags=ETATS)
        zone.pack(fill="both", expand=True)
        for ligne in EXEMPLES:
            self.tableau.insert("", "end", values=ligne, tags=(ligne[3],))
        etiquette(res, "Bilan : ouverts 3 · fermés 1 · filtrés 1", fg=C["doux"]).pack(anchor="w", pady=(8, 0))

        bas = tk.Frame(principal, bg=C["fond"])
        bas.grid(row=2, column=0, sticky="ew")
        bas.columnconfigure((0, 1), weight=1, uniform="bas")
        os_carte = carte(bas)
        os_carte.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        etiquette(os_carte, "Système estimé", "titre").pack(anchor="w")
        tk.Label(os_carte, text="Linux", font=F["os"], bg=C["carte"], fg=C["texte"], anchor="w").pack(
            anchor="w", pady=(4, 4))
        barre_os = ttk.Progressbar(os_carte, mode="determinate", maximum=100)
        barre_os["value"] = 94
        barre_os.pack(fill="x", pady=4)
        etiquette(os_carte, "Confiance 94 % · TTL 64 · Fenêtre 29200", fg=C["doux"]).pack(anchor="w")

        exp = carte(bas)
        exp.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        etiquette(exp, "Exporter", "titre").pack(anchor="w", pady=(0, 6))
        champ_saisie(exp, self.v_export).pack(fill="x", ipady=5)
        boutons = tk.Frame(exp, bg=C["carte"])
        boutons.pack(fill="x", pady=(10, 0))
        self.b_json = bouton(boutons, "Export JSON", primaire=False)    # TODO semaine 3
        self.b_csv = bouton(boutons, "Export CSV", primaire=False)      # TODO semaine 3
        self.b_rapport = bouton(boutons, "Rapport", primaire=False)     # TODO semaine 5
        for b in (self.b_json, self.b_csv, self.b_rapport):
            b.pack(side="left", expand=True, fill="x", padx=(0, 6))
