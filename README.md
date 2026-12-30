# Tests automatisés avec Playwright et pytest-bdd

Projet de démonstration : tests d'interface (E2E) et d'API d'une petite application de suivi d'anomalies.

L'application est incluse dans le dépôt et démarre automatiquement pendant les tests. Aucun site externe n'est nécessaire.

## Ce qui est testé

| Type | Outils | Exemples |
|------|--------|----------|
| E2E en BDD | Playwright, pytest-bdd, Gherkin en français | Connexion, déclaration d'une anomalie, messages d'erreur |
| API | Playwright (`APIRequestContext`), Pytest | Création, données invalides, authentification |
| Sécurité | Marqueur `securite` | Accès sans jeton, injection de code dans un titre |

Exemple de scénario :

```gherkin
Scénario: Connexion réussie
  Quand je me connecte avec "qa@demo.test" et "demo1234"
  Alors je vois la page des anomalies
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Lancer les tests

```bash
pytest                      # tous les tests
pytest tests/api            # API seulement
pytest -m securite          # sécurité seulement
pytest --headed --slowmo 500   # voir le navigateur
pytest --html=rapport.html --self-contained-html   # rapport HTML
```

En cas d'échec, une capture d'écran et une trace Playwright sont enregistrées dans `test-results/`.

Pour ouvrir l'application à la main : `python -m app.serveur`, puis http://127.0.0.1:8000 (compte de démo : `qa@demo.test` / `demo1234`).

## Organisation

```text
app/                  application testée
tests/features/       scénarios Gherkin
tests/step_defs/      code Python relié aux phrases Gherkin
tests/pages/          Page Objects
tests/api/            tests d'API
tests/conftest.py     fixtures partagées
.github/workflows/    exécution sur GitHub Actions
```

## Choix techniques

- **Isolation :** chaque test démarre une application neuve, sur un port libre. L'ordre des tests n'a pas d'importance.
- **Sélecteurs :** par rôle et par libellé, comme un utilisateur, plutôt que par classe CSS.
- **Attentes :** `expect` attend automatiquement le bon état, donc aucun `sleep`.
- **CI :** contrôle du code avec Ruff, tests, puis publication du rapport à chaque push et pull request.
# qa-playwright-bdd
