# language: fr
Fonctionnalité: Connexion
  En tant que testeur
  Je veux me connecter
  Afin d'accéder au suivi des anomalies

  Contexte:
    Étant donné que je suis sur la page de connexion

  Scénario: Connexion réussie
    Quand je me connecte avec "qa@demo.test" et "demo1234"
    Alors je vois la page des anomalies

  Plan du scénario: Connexion refusée
    Quand je me connecte avec "<email>" et "<mot_de_passe>"
    Alors le message "Email ou mot de passe incorrect" s'affiche

    Exemples:
      | email            | mot_de_passe |
      | qa@demo.test     | mauvais      |
      | inconnu@demo.test | demo1234    |
