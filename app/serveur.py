"""Mini-application de suivi d'anomalies, utilisée comme cible des tests.

Lancer à la main : python -m app.serveur  puis ouvrir http://127.0.0.1:8000
"""

import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = Path(__file__).parent / "static" / "index.html"
GRAVITES = ("mineure", "majeure", "bloquante")

# Compte de démonstration : aucune donnée réelle.
COMPTE_DEMO = {"email": "qa@demo.test", "mot_de_passe": "demo1234"}


class Serveur(ThreadingHTTPServer):
    """Chaque instance garde ses propres données en mémoire."""

    daemon_threads = True

    def __init__(self, port=0):
        super().__init__(("127.0.0.1", port), Requete)
        self.jetons = set()
        self.anomalies = []

    @property
    def url(self):
        return f"http://127.0.0.1:{self.server_port}"


class Requete(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self._repondre(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/anomalies":
            if self._autorise():
                self._json(200, self.server.anomalies)
        else:
            self._json(404, {"erreur": "Page introuvable"})

    def do_POST(self):
        corps = self._lire_json()
        if self.path == "/api/connexion":
            self._connexion(corps)
        elif self.path == "/api/anomalies":
            if self._autorise():
                self._creer_anomalie(corps)
        else:
            self._json(404, {"erreur": "Page introuvable"})

    def _connexion(self, corps):
        if corps != COMPTE_DEMO:
            self._json(401, {"erreur": "Email ou mot de passe incorrect"})
            return
        jeton = secrets.token_hex(16)
        self.server.jetons.add(jeton)
        self._json(200, {"jeton": jeton})

    def _creer_anomalie(self, corps):
        titre = str(corps.get("titre", "")).strip()
        gravite = corps.get("gravite")
        if not titre:
            self._json(400, {"erreur": "Le titre est obligatoire"})
        elif gravite not in GRAVITES:
            self._json(400, {"erreur": "Gravité inconnue"})
        else:
            anomalie = {
                "id": len(self.server.anomalies) + 1,
                "titre": titre,
                "gravite": gravite,
            }
            self.server.anomalies.append(anomalie)
            self._json(201, anomalie)

    def _autorise(self):
        jeton = self.headers.get("Authorization", "").removeprefix("Bearer ")
        if jeton in self.server.jetons:
            return True
        self._json(401, {"erreur": "Authentification requise"})
        return False

    def _lire_json(self):
        taille = int(self.headers.get("Content-Length", 0))
        try:
            corps = json.loads(self.rfile.read(taille))
        except ValueError:
            return {}
        return corps if isinstance(corps, dict) else {}

    def _json(self, statut, contenu):
        donnees = json.dumps(contenu, ensure_ascii=False).encode()
        self._repondre(statut, donnees, "application/json; charset=utf-8")

    def _repondre(self, statut, donnees, type_contenu):
        self.send_response(statut)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(donnees)))
        self.end_headers()
        self.wfile.write(donnees)

    def log_message(self, *args):
        """Silence les logs HTTP pendant les tests."""


if __name__ == "__main__":
    serveur = Serveur(port=8000)
    print(f"Application disponible sur {serveur.url} (Ctrl+C pour arrêter)")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        serveur.server_close()
