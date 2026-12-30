"""Tests de l'API, sans navigateur."""

import pytest

ANOMALIE = {"titre": "Paiement impossible", "gravite": "bloquante"}


@pytest.fixture
def api(playwright, url_app):
    contexte = playwright.request.new_context(base_url=url_app)
    yield contexte
    contexte.dispose()


@pytest.fixture
def entetes(api, compte):
    """En-têtes d'un utilisateur authentifié."""
    reponse = api.post("/api/connexion", data=compte)
    assert reponse.status == 200
    return {"Authorization": f"Bearer {reponse.json()['jeton']}"}


def test_creer_puis_lister_une_anomalie(api, entetes):
    creation = api.post("/api/anomalies", data=ANOMALIE, headers=entetes)
    assert creation.status == 201

    liste = api.get("/api/anomalies", headers=entetes)
    assert liste.status == 200
    assert liste.json() == [{"id": 1, **ANOMALIE}]


@pytest.mark.parametrize(
    ("donnees", "erreur"),
    [
        ({"titre": "", "gravite": "majeure"}, "Le titre est obligatoire"),
        ({"gravite": "majeure"}, "Le titre est obligatoire"),
        ({"titre": "Test", "gravite": "énorme"}, "Gravité inconnue"),
    ],
)
def test_refuser_une_anomalie_invalide(api, entetes, donnees, erreur):
    reponse = api.post("/api/anomalies", data=donnees, headers=entetes)
    assert reponse.status == 400
    assert reponse.json() == {"erreur": erreur}


def test_refuser_un_mauvais_mot_de_passe(api, compte):
    reponse = api.post("/api/connexion", data={**compte, "mot_de_passe": "mauvais"})
    assert reponse.status == 401
    assert "jeton" not in reponse.json()


@pytest.mark.securite
@pytest.mark.parametrize("entete", [{}, {"Authorization": "Bearer faux-jeton"}])
def test_refuser_un_acces_sans_jeton_valide(api, entete):
    assert api.get("/api/anomalies", headers=entete).status == 401
    assert api.post("/api/anomalies", data=ANOMALIE, headers=entete).status == 401
