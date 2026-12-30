from playwright.sync_api import expect
from pytest_bdd import parsers, scenarios, then, when

scenarios("../features/connexion.feature")


@when(parsers.parse('je me connecte avec "{email}" et "{mot_de_passe}"'))
def se_connecter(page_connexion, email, mot_de_passe):
    page_connexion.se_connecter(email, mot_de_passe)


@then("je vois la page des anomalies")
def verifier_page_anomalies(page_anomalies):
    expect(page_anomalies.titre_page).to_be_visible()
