"""Fenêtre principale et navigation entre les écrans. (Responsable : Iheb)

Version 0.1 : les écrans sont reliés entre eux ; seuls les boutons de navigation fonctionnent.
"""
import tkinter as tk

from .pages.connexion import PageConnexion
from .pages.creation import PageCreation
from .pages.decouverte import PageDecouverte
from .pages.scan import PageScan
from .theme import C, F, appliquer_theme

PAGES = {"connexion": PageConnexion, "creation": PageCreation, "scan": PageScan,
         "decouverte": PageDecouverte}
PAGES_AVEC_MENU = ("scan", "decouverte")


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("PortScan-AI – Scanner de ports avancé")
        self.geometry("1180x780")
        self.minsize(1040, 700)
        self.configure(bg=C["fond"])
        appliquer_theme(self)
        self.courante: str | None = None

        self.statut = tk.Label(self, bg=C["nav"], fg=C["nav_txt"], anchor="w", padx=16, pady=5,
                               font=F["normal"],
                               text="Prototype v0.1 : seuls les boutons de navigation sont actifs.")
        self.statut.pack(side="bottom", fill="x")
        self.menu = Menu(self)
        self.zone = tk.Frame(self, bg=C["fond"])
        self.zone.pack(fill="both", expand=True)
        self.pages = {nom: classe(self.zone, self) for nom, classe in PAGES.items()}
        self.afficher("connexion")

    def afficher(self, nom: str) -> None:
        """Affiche l'écran `nom` (connexion, creation, scan ou decouverte)."""
        for page in self.pages.values():
            page.pack_forget()
        self.pages[nom].pack(fill="both", expand=True)
        self.courante = nom
        if nom in PAGES_AVEC_MENU:
            self.menu.pack(side="top", fill="x", before=self.zone)
        else:
            self.menu.pack_forget()
        self.menu.marquer(nom)


class Menu(tk.Frame):
    """Barre de navigation, visible une fois « connecté »."""

    def __init__(self, app: App) -> None:
        super().__init__(app, bg=C["nav"], height=52)
        tk.Label(self, text="PortScan-AI", bg=C["nav"], fg="white", font=F["titre"]).pack(
            side="left", padx=(20, 28), pady=12)
        self.boutons = {}
        for cle, texte in (("scan", "Scan"), ("decouverte", "Découverte d’hôtes"),
                           ("connexion", "Déconnexion")):
            self.boutons[cle] = self._bouton(texte, lambda c=cle: app.afficher(c))
        tk.Label(self, text="Réseau de laboratoire · plages privées uniquement", bg="#12392F",
                 fg="#7FE3B5", font=F["normal"], padx=12, pady=4).pack(side="right", padx=20)
        tk.Label(self, text="Utilisateur : démo", bg=C["nav"], fg=C["nav_txt"],
                 font=F["normal"]).pack(side="right", padx=8)

    def _bouton(self, texte, commande) -> tk.Button:
        b = tk.Button(self, text=texte, command=commande, bg=C["nav"], fg=C["nav_txt"],
                      activebackground=C["nav"], activeforeground="white", relief="flat", bd=0,
                      font=F["normal"], cursor="hand2", padx=10, highlightthickness=0)
        b.pack(side="left", padx=4)
        return b

    def marquer(self, nom: str) -> None:
        for cle, b in self.boutons.items():
            actif = cle == nom
            b.configure(fg="white" if actif else C["nav_txt"], font=F["gras"] if actif else F["normal"])
