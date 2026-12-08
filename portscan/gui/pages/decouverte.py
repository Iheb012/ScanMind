"""Écran Découverte d'hôtes. (Responsable : Rawen)

Version 0.1 : maquette. La liste est un EXEMPLE ; « Découvrir les hôtes » n'a aucune action.
Seul « Scanner les ports de l'hôte sélectionné » fonctionne (navigation vers l'écran Scan).
TODO semaine 3 : brancher decouvrir_hotes (ARP / ICMP / TCP ping).
"""
import tkinter as tk

from ..theme import C
from ..widgets import bouton, carte, case, champ_saisie, etiquette, segment, tableau
from .base import Page

HOTES_EXEMPLE = ["192.168.56.1", "192.168.56.10", "192.168.56.11", "192.168.56.12"]


class PageDecouverte(Page):
    def __init__(self, parent, app) -> None:
        super().__init__(parent, app)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.v_reseau, self.v_methode = tk.StringVar(value="192.168.56.0/24"), tk.StringVar(value="tcp")
        self.v_delai, self.v_auto = tk.StringVar(value="1.0"), tk.BooleanVar()

        cadre = carte(self, width=310)
        cadre.grid(row=0, column=0, sticky="ns", padx=(16, 8), pady=16)
        cadre.grid_propagate(False)
        etiquette(cadre, "Découverte d’hôtes", "titre").pack(anchor="w", pady=(0, 8))
        etiquette(cadre, "Sous-réseau", "gras").pack(anchor="w")
        champ_saisie(cadre, self.v_reseau).pack(fill="x", ipady=5, pady=(2, 8))
        etiquette(cadre, "Méthode", "gras").pack(anchor="w")
        segment(cadre, self.v_methode, [("arp", "ARP"), ("icmp", "ICMP"), ("tcp", "TCP ping")]).pack(
            fill="x", pady=(2, 8))
        etiquette(cadre, "Délai (s)", "gras").pack(anchor="w")
        champ_saisie(cadre, self.v_delai).pack(fill="x", ipady=5, pady=(2, 8))
        etiquette(cadre, "ARP et ICMP exigent les droits root ; TCP ping fonctionne sans.",
                  fg=C["doux"], wraplength=270).pack(anchor="w")
        case(cadre, "Je confirme être autorisé à scanner ce réseau", self.v_auto).pack(
            anchor="w", pady=(8, 0))
        self.b_decouvrir = bouton(cadre, "Découvrir les hôtes")         # TODO semaine 3
        self.b_decouvrir.pack(side="bottom", fill="x", ipady=4)

        droite = carte(self)
        droite.grid(row=0, column=1, sticky="nsew", padx=(8, 16), pady=16)
        etiquette(droite, "Hôtes actifs : 4 (exemple)", "titre").pack(anchor="w", pady=(0, 8))
        zone, self.tableau = tableau(
            droite, [("ip", "Adresse IP", 220), ("etat", "État", 120), ("methode", "Méthode", 140)],
            tags={"actif": (C["ok"], C["ok_bg"])})
        zone.pack(fill="both", expand=True)
        for ip in HOTES_EXEMPLE:
            self.tableau.insert("", "end", values=(ip, "actif", "TCP"), tags=("actif",))
        etiquette(droite, "Sélectionnez un hôte puis envoyez-le vers l’écran Scan.", fg=C["doux"]).pack(
            anchor="w", pady=(8, 0))
        self.b_vers_scan = bouton(droite, "Scanner les ports de l’hôte sélectionné",
                                  lambda: app.afficher("scan"))
        self.b_vers_scan.pack(anchor="w", pady=(8, 0))
