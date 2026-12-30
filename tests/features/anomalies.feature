# language: fr
Fonctionnalité: Déclaration d'anomalies
  En tant que testeur connecté
  Je veux déclarer une anomalie
  Afin que l'équipe de développement puisse la corriger

  Contexte:
    Étant donné que je suis connecté

  Plan du scénario: Déclarer une anomalie
    Quand je déclare l'anomalie "<titre>" de gravité "<gravite>"
    Alors l'anomalie "<titre>" de gravité "<gravite>" est dans la liste

    Exemples:
      | titre                 | gravite   |
      | Faute dans le menu    | mineure   |
      | Paiement impossible   | bloquante |

  Scénario: Refuser une anomalie sans titre
    Quand je déclare l'anomalie " " de gravité "majeure"
    Alors le message "Le titre est obligatoire" s'affiche
    Et la liste des anomalies est vide

  @securite
  Scénario: Afficher un titre contenant du code sans l'exécuter
    Quand je déclare l'anomalie "<img src=x onerror=document.title='pirate'>" de gravité "bloquante"
    Alors l'anomalie "<img src=x onerror=document.title='pirate'>" de gravité "bloquante" est dans la liste
    Et aucune image n'est ajoutée à la page
