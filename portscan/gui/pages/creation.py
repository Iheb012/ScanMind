"""Écran de création de compte. (Responsable : Rawen)

Version 0.1 : seul le passage vers les autres écrans fonctionne.
TODO semaine 2 : créer le compte local (mot de passe salé et haché, jamais en clair).
"""
import tkinter as tk

from ..theme import C, F
from ..widgets import bouton, case, champ_saisie, etiquette, lien, panneau_accueil
from .base import Page


class PageCreation(Page):
    def __init__(self, parent, app) -> None:
        super().__init__(parent, app)
        panneau_accueil(self, "Première utilisation : créez votre compte local pour accéder au scanner.",
                        ["Identifiant de 3 à 32 caractères", "Mot de passe de 8 caractères minimum",
                         "Le mot de passe n’est jamais stocké en clair"])
        droite = tk.Frame(self, bg=C["fond"])
        droite.pack(side="left", fill="both", expand=True)
        form = tk.Frame(droite, bg=C["fond"])
        form.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(form, text="Créer le compte", bg=C["fond"], fg=C["texte"], font=F["grand"]).grid(
            row=0, column=0, sticky="w")
        etiquette(form, "Compte local, utilisé uniquement par cet outil.", fg=C["doux"]).grid(
            row=1, column=0, sticky="w", pady=(2, 18))
        self.v_id, self.v_mdp = tk.StringVar(), tk.StringVar()
        self.v_conf, self.v_engage = tk.StringVar(), tk.BooleanVar()
        lignes = (("Identifiant", self.v_id, ""), ("Mot de passe", self.v_mdp, "•"),
                  ("Confirmer le mot de passe", self.v_conf, "•"))
        for i, (libelle, variable, masque) in enumerate(lignes):
            etiquette(form, libelle, "gras").grid(row=2 + 2 * i, column=0, sticky="w")
            champ_saisie(form, variable, show=masque, width=36).grid(
                row=3 + 2 * i, column=0, sticky="ew", ipady=6, pady=(3, 12))
        case(form, "Je m’engage à scanner uniquement des systèmes autorisés", self.v_engage).grid(
            row=8, column=0, sticky="w", pady=(0, 10))
        self.b_creer = bouton(form, "Créer le compte et entrer", lambda: app.afficher("scan"))
        self.b_creer.grid(row=9, column=0, sticky="ew", ipady=4)
        self.b_retour = lien(form, "J’ai déjà un compte", lambda: app.afficher("connexion"))
        self.b_retour.grid(row=10, column=0, pady=(10, 0))
