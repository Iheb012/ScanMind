"""Point d'entrée : python -m portscan.gui"""
import sys


def main() -> int:
    try:
        from .app import App
    except ImportError:
        print("[✗] tkinter est introuvable. Sous Debian/Kali : sudo apt install python3-tk",
              file=sys.stderr)
        return 1
    import tkinter
    try:
        App().mainloop()
    except tkinter.TclError as exc:
        print(f"[✗] Impossible d'ouvrir la fenêtre ({exc}). Un affichage graphique est requis.",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
