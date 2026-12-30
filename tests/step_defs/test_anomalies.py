from playwright.sync_api import expect
from pytest_bdd import parsers, scenarios, then, when

scenarios("../features/anomalies.feature")


@when(parsers.parse('je déclare l\'anomalie "{titre}" de gravité "{gravite}"'))
def declarer(page_anomalies, titre, gravite):
    page_anomalies.declarer(titre, gravite)


@then(parsers.parse('l\'anomalie "{titre}" de gravité "{gravite}" est dans la liste'))
def verifier_anomalie(page_anomalies, titre, gravite):
    expect(page_anomalies.lignes).to_have_text([f"#1 {titre} ({gravite})"])


@then("la liste des anomalies est vide")
def verifier_liste_vide(page_anomalies):
    expect(page_anomalies.lignes).to_have_count(0)


@then("aucune image n'est ajoutée à la page")
def verifier_absence_image(page):
    expect(page.locator("img")).to_have_count(0)
