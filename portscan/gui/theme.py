"""Thème graphique partagé : couleurs, polices et styles ttk. (Responsable : Iheb)"""
from tkinter import font as tkfont
from tkinter import ttk

C = {"nav": "#14212B", "acc": "#0B6E70", "acc2": "#0A5A5C", "fond": "#EEF2F5", "carte": "#FFFFFF",
     "bord": "#D3DBE2", "texte": "#14212B", "doux": "#4B5B68", "nav_txt": "#B7C4CF",
     "ok": "#0C5A3B", "ok_bg": "#D8F3E7", "err": "#8E2A21", "err_bg": "#FBE0DD",
     "warn": "#6B4F00", "warn_bg": "#FBEFC8", "gris": "#3B4A56", "gris_bg": "#E6EAEE"}
F: dict = {}


def appliquer_theme(racine) -> None:
    """Crée les polices (dictionnaire F) et configure les styles ttk. À appeler une fois."""
    base = tkfont.nametofont("TkDefaultFont")
    base.configure(size=10)
    famille = base.actual("family")
    F["normal"] = tkfont.Font(family=famille, size=10)
    F["gras"] = tkfont.Font(family=famille, size=10, weight="bold")
    F["titre"] = tkfont.Font(family=famille, size=12, weight="bold")
    F["grand"] = tkfont.Font(family=famille, size=24, weight="bold")
    F["os"] = tkfont.Font(family=famille, size=18, weight="bold")

    style = ttk.Style(racine)
    style.theme_use("clam")
    style.configure("Treeview", rowheight=26, font=F["normal"], background="white",
                    fieldbackground="white", bordercolor=C["bord"], borderwidth=0)
    style.configure("Treeview.Heading", font=F["gras"], background="#E2E8ED",
                    foreground=C["texte"], relief="flat", padding=6)
    style.map("Treeview", background=[("selected", "#CFE7E8")], foreground=[("selected", C["texte"])])
    style.configure("Horizontal.TProgressbar", troughcolor="#DDE4EA", background=C["acc"],
                    bordercolor="#DDE4EA", lightcolor=C["acc"], darkcolor=C["acc"])
    style.configure("Seg.Toolbutton", padding=(10, 7), background="white", foreground=C["texte"],
                    font=F["normal"], bordercolor="#AEB9C3", relief="solid", borderwidth=1)
    style.map("Seg.Toolbutton", background=[("selected", C["acc"]), ("active", "#E6F2F2")],
              foreground=[("selected", "white")])
