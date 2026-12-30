"""Étapes utilisées par plusieurs fichiers .feature."""

from playwright.sync_api import expect
from pytest_bdd import given, parsers, then


@given("je suis sur la page de connexion")
def ouvrir_connexion(page_connexion):
    page_connexion.ouvrir()


@given("je suis connecté")
def etre_connecte(page_connexion, page_anomalies, compte):
    page_connexion.ouvrir()
    page_connexion.se_connecter(**compte)
    expect(page_anomalies.titre_page).to_be_visible()


@then(parsers.parse('le message "{message}" s\'affiche'))
def verifier_message(page, message):
    expect(page.get_by_role("alert")).to_have_text(message)
