from playwright.sync_api import Page


class PageAnomalies:
    def __init__(self, page: Page):
        self.titre_page = page.get_by_role("heading", name="Anomalies")
        self.titre = page.get_by_label("Titre")
        self.gravite = page.get_by_label("Gravité")
        self.bouton = page.get_by_role("button", name="Déclarer")
        self.liste = page.get_by_role("list", name="Liste des anomalies")
        self.lignes = self.liste.get_by_role("listitem")

    def declarer(self, titre: str, gravite: str):
        self.titre.fill(titre)
        self.gravite.select_option(gravite)
        self.bouton.click()
