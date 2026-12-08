"""Composants réutilisables par toutes les pages. (Responsable : Iheb)"""
import tkinter as tk
from tkinter import ttk

from .theme import C, F


def carte(parent, **options) -> tk.Frame:
    return tk.Frame(parent, bg=C["carte"], highlightthickness=1, highlightbackground=C["bord"],
                    padx=14, pady=12, **options)


def etiquette(parent, texte, police="normal", fg=None, **options) -> tk.Label:
    return tk.Label(parent, text=texte, font=F[police], bg=parent["bg"], fg=fg or C["texte"],
                    anchor="w", justify="left", **options)


def champ_saisie(parent, variable, **options) -> tk.Entry:
    return tk.Entry(parent, textvariable=variable, font=F["normal"], relief="flat", bg="white",
                    fg=C["texte"], insertbackground=C["texte"], highlightthickness=1,
                    highlightbackground="#AEB9C3", highlightcolor=C["acc"], **options)


def bouton(parent, texte, commande=None, primaire=True, **options) -> tk.Button:
    """`commande=None` : bouton sans action (fonction à brancher plus tard)."""
    if primaire:
        style = dict(bg=C["acc"], fg="white", activebackground=C["acc2"], activeforeground="white")
    else:
        style = dict(bg="white", fg=C["acc"], activebackground="#E6F2F2", activeforeground=C["acc"])
    return tk.Button(parent, text=texte, command=commande, font=F["gras"], relief="flat", bd=0,
                     padx=14, pady=8, cursor="hand2", highlightthickness=0 if primaire else 1,
                     highlightbackground=C["acc"], **style, **options)


def lien(parent, texte, commande) -> tk.Button:
    return tk.Button(parent, text=texte, command=commande, font=F["gras"], relief="flat", bd=0,
                     bg=parent["bg"], fg=C["acc"], activebackground=parent["bg"],
                     activeforeground=C["acc2"], cursor="hand2", highlightthickness=0)


def case(parent, texte, variable, **options) -> tk.Checkbutton:
    return tk.Checkbutton(parent, text=texte, variable=variable, font=F["normal"], bg=parent["bg"],
                          fg=C["texte"], activebackground=parent["bg"], selectcolor="white",
                          anchor="w", justify="left", wraplength=250, highlightthickness=0, **options)


def segment(parent, variable, choix) -> tk.Frame:
    """Boutons côte à côte, un seul actif. `choix` : liste de (valeur, texte)."""
    cadre = tk.Frame(parent, bg=parent["bg"])
    for valeur, texte in choix:
        ttk.Radiobutton(cadre, text=texte, value=valeur, variable=variable,
                        style="Seg.Toolbutton").pack(side="left", fill="x", expand=True)
    return cadre


def tableau(parent, colonnes, hauteur=8, tags=None):
    """`colonnes` : liste de (clé, titre, largeur). Renvoie (cadre, treeview)."""
    cadre = tk.Frame(parent, bg=C["carte"])
    arbre = ttk.Treeview(cadre, columns=[c[0] for c in colonnes], show="headings", height=hauteur)
    for cle, titre, largeur in colonnes:
        arbre.heading(cle, text=titre, anchor="w")
        arbre.column(cle, width=largeur, anchor="w")
    for nom, (fg, bg) in (tags or {}).items():
        arbre.tag_configure(nom, foreground=fg, background=bg)
    defilement = ttk.Scrollbar(cadre, orient="vertical", command=arbre.yview)
    arbre.configure(yscrollcommand=defilement.set)
    arbre.pack(side="left", fill="both", expand=True)
    defilement.pack(side="right", fill="y")
    return cadre, arbre


def panneau_accueil(parent, description, puces) -> tk.Frame:
    """Panneau sombre de gauche des écrans de connexion et de création de compte."""
    gauche = tk.Frame(parent, bg=C["nav"], width=460)
    gauche.pack(side="left", fill="y")
    gauche.pack_propagate(False)
    tk.Label(gauche, text="PortScan-AI", bg=C["nav"], fg="white", font=F["grand"]).pack(
        anchor="w", padx=48, pady=(80, 6))
    tk.Label(gauche, text=description, bg=C["nav"], fg=C["nav_txt"], font=F["normal"],
             justify="left", wraplength=360, anchor="w").pack(anchor="w", padx=48)
    for ligne in puces:
        tk.Label(gauche, text="•  " + ligne, bg=C["nav"], fg="white", font=F["normal"]).pack(
            anchor="w", padx=48, pady=(10, 0))
    tk.Label(gauche, bg=C["nav"], fg="#7FE3B5", font=F["normal"], justify="left", wraplength=364,
             anchor="w", text="Usage réservé aux laboratoires et aux audits autorisés. "
                              "Chaque scan est journalisé.").pack(side="bottom", anchor="w",
                                                                 padx=48, pady=40)
    return gauche
