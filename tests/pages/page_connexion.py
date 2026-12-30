from playwright.sync_api import Page


class PageConnexion:
    def __init__(self, page: Page, url: str):
        self.page = page
        self.url = url
        self.email = page.get_by_label("Email")
        self.mot_de_passe = page.get_by_label("Mot de passe")
        self.bouton = page.get_by_role("button", name="Se connecter")

    def ouvrir(self):
        self.page.goto(self.url)

    def se_connecter(self, email: str, mot_de_passe: str):
        self.email.fill(email)
        self.mot_de_passe.fill(mot_de_passe)
        self.bouton.click()
