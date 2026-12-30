"""Fixtures partagées par les tests d'interface et d'API."""

from threading import Thread

import pytest

from app.serveur import COMPTE_DEMO, Serveur
from tests.pages.page_anomalies import PageAnomalies
from tests.pages.page_connexion import PageConnexion


@pytest.fixture
def url_app():
    """Démarre une application neuve pour chaque test, puis l'arrête."""
    serveur = Serveur()
    Thread(target=serveur.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()
    yield serveur.url
    serveur.shutdown()
    serveur.server_close()


@pytest.fixture
def compte():
    return dict(COMPTE_DEMO)


@pytest.fixture
def page_connexion(page, url_app):
    return PageConnexion(page, url_app)


@pytest.fixture
def page_anomalies(page):
    return PageAnomalies(page)
