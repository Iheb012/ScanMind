"""Contrat commun des pages : chaque écran hérite de Page et reçoit l'application."""
import tkinter as tk

from ..theme import C


class Page(tk.Frame):
    """Pour changer d'écran : self.app.afficher("scan") (noms : connexion, creation, scan, decouverte)."""

    def __init__(self, parent, app) -> None:
        super().__init__(parent, bg=C["fond"])
        self.app = app
