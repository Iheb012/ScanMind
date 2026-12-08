"""Écran d'accueil et de connexion. (Responsable : Rawen)

Version 0.1 : seul le passage vers les autres écrans fonctionne.
TODO semaine 2 : vérifier l'identifiant et le mot de passe (comptes locaux hachés).
"""
import tkinter as tk

from ..theme import C, F
from ..widgets import bouton, case, champ_saisie, etiquette, lien, panneau_accueil
from .base import Page


class PageConnexion(Page):
    def __init__(self, parent, app) -> None:
        super().__init__(parent, app)
        panneau_accueil(self, "Scanner de ports avancé avec identification du système d’exploitation "
                              "par intelligence artificielle.",
                        ["Scans TCP connect, SYN et UDP", "Bannières et identification des services",
                         "Système estimé par un classifieur d’apprentissage",
                         "Export des résultats en JSON et CSV"])
        droite = tk.Frame(self, bg=C["fond"])
        droite.pack(side="left", fill="both", expand=True)
        form = tk.Frame(droite, bg=C["fond"])
        form.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(form, text="Bienvenue", bg=C["fond"], fg=C["texte"], font=F["grand"]).grid(
            row=0, column=0, sticky="w")
        etiquette(form, "Connectez-vous pour accéder au scanner.", fg=C["doux"]).grid(
            row=1, column=0, sticky="w", pady=(2, 18))
        self.v_id, self.v_mdp, self.v_engage = tk.StringVar(), tk.StringVar(), tk.BooleanVar()
        etiquette(form, "Identifiant", "gras").grid(row=2, column=0, sticky="w")
        champ_saisie(form, self.v_id, width=36).grid(row=3, column=0, sticky="ew", ipady=6, pady=(3, 12))
        etiquette(form, "Mot de passe", "gras").grid(row=4, column=0, sticky="w")
        champ_saisie(form, self.v_mdp, show="•", width=36).grid(
            row=5, column=0, sticky="ew", ipady=6, pady=(3, 12))
        case(form, "Je m’engage à scanner uniquement des systèmes autorisés", self.v_engage).grid(
            row=6, column=0, sticky="w", pady=(0, 10))
        self.b_connecter = bouton(form, "Se connecter", lambda: app.afficher("scan"))
        self.b_connecter.grid(row=7, column=0, sticky="ew", ipady=4)
        self.b_creer = lien(form, "Créer un compte", lambda: app.afficher("creation"))
        self.b_creer.grid(row=8, column=0, pady=(10, 0))
