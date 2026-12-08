"""Les écrans sont reliés entre eux ; aucun autre bouton n'a d'effet.

Ignoré automatiquement sans tkinter ni affichage (en CI : xvfb-run).
"""
import pytest

tk = pytest.importorskip("tkinter")


@pytest.fixture
def app():
    from portscan.gui.app import App
    try:
        fenetre = App()
    except tk.TclError:
        pytest.skip("aucun affichage graphique disponible")
    fenetre.update()
    yield fenetre
    fenetre.destroy()


def _visible(app) -> str:
    return app.courante


def test_demarrage_sur_la_connexion_sans_menu(app):
    assert _visible(app) == "connexion"
    assert not app.menu.winfo_ismapped()


def test_connexion_vers_scan_avec_menu(app):
    app.pages["connexion"].b_connecter.invoke()
    app.update()
    assert _visible(app) == "scan" and app.menu.winfo_ismapped()


def test_connexion_creation_et_retour(app):
    app.pages["connexion"].b_creer.invoke()
    assert _visible(app) == "creation" and not app.menu.winfo_ismapped()
    app.pages["creation"].b_retour.invoke()
    assert _visible(app) == "connexion"
    app.pages["connexion"].b_creer.invoke()
    app.pages["creation"].b_creer.invoke()
    assert _visible(app) == "scan"


def test_menu_relie_scan_decouverte_et_deconnexion(app):
    app.afficher("scan")
    app.menu.boutons["decouverte"].invoke()
    assert _visible(app) == "decouverte"
    app.menu.boutons["scan"].invoke()
    assert _visible(app) == "scan"
    app.menu.boutons["connexion"].invoke()
    assert _visible(app) == "connexion" and not app.menu.winfo_ismapped()


def test_decouverte_vers_scan(app):
    app.afficher("decouverte")
    app.pages["decouverte"].b_vers_scan.invoke()
    assert _visible(app) == "scan"


@pytest.mark.parametrize("page, boutons", [
    ("scan", ["b_lancer", "b_json", "b_csv", "b_rapport"]),
    ("decouverte", ["b_decouvrir"]),
])
def test_boutons_sans_fonction_ne_font_rien(app, page, boutons):
    app.afficher(page)
    avant = len(app.pages[page].tableau.get_children())
    for nom in boutons:
        getattr(app.pages[page], nom).invoke()
        app.update()
        assert _visible(app) == page
    assert len(app.pages[page].tableau.get_children()) == avant
