# Application de Prédiction des Fleurs d'Iris

## Description

Cette application Streamlit permet de prédire le type de fleur d'iris en fonction de ses caractéristiques morphologiques. Elle utilise un modèle de classification basé sur l'algorithme Random Forest de scikit-learn, entraîné sur le célèbre dataset Iris.

L'application offre une interface interactive où les utilisateurs peuvent ajuster les paramètres des fleurs (longueur et largeur des sépales et pétales) via des curseurs, et obtenir une prédiction instantanée du type d'iris : Iris-setosa, Iris-versicolor ou Iris-virginica.

## Fonctionnalités

- **Interface interactive** : Utilisez des curseurs pour ajuster les caractéristiques de la fleur.
- **Prédiction en temps réel** : Obtenez immédiatement le type prédit de la fleur.
- **Visualisation des paramètres** : Affichez les valeurs saisies sous forme de tableau.
- **Modèle pré-entraîné** : Utilise un classificateur Random Forest pour des prédictions fiables.

## Installation

1. Clonez ce dépôt ou téléchargez les fichiers.
2. Assurez-vous d'avoir Python installé (version 3.7 ou supérieure).
3. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```
4. Lancez l'application :
   ```
   streamlit run main.py
   ```

## Utilisation

1. Ouvrez l'application dans votre navigateur (Streamlit la lance automatiquement).
2. Dans la barre latérale, ajustez les valeurs des caractéristiques de la fleur :
   - Longueur du sépale (4.3 à 7.9 cm)
   - Largeur du sépale (2.0 à 4.4 cm)
   - Longueur du pétale (1.0 à 6.9 cm)
   - Largeur du pétale (0.1 à 2.5 cm)
3. Observez la prédiction affichée sous "Prédiction".

## Exigences

- Python 3.7+
- Streamlit
- Pandas
- Scikit-learn

Voir `requirements.txt` pour les versions exactes.

## Licence

Ce projet est sous licence MIT. Vous êtes libre de l'utiliser, le modifier et le distribuer.