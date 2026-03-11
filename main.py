import streamlit as st
import pandas as pd

from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier


print('type de données :', type(datasets))
# Test
st.write('''
# Application to predict the type of iris flower based on its features.
         Cette application utilise un modèle de classification pour prédire le type de fleur d'iris en fonction de ses caractéristiques. Les utilisateurs peuvent ajuster les paramètres du modèle et visualiser les résultats de la prédiction.
''')
st.sidebar.header("Chercher une fleur:")


def user_input():
    sepal_length = st.sidebar.slider('Longueur du sépale', 4.3, 7.9, 5.4)
    sepal_width = st.sidebar.slider('Largeur du sépale', 2.0, 4.4, 3.4)
    petal_length = st.sidebar.slider('Longueur du pétale', 1.0, 6.9, 1.3)
    petal_width = st.sidebar.slider('Largeur du pétale', 0.1, 2.5, 0.2)
    data = {'sepal_length': sepal_length,
            'sepal_width': sepal_width,
            'petal_length': petal_length,
            'petal_width': petal_width}
    input_parametres = pd.DataFrame(data, index=[0])
    return input_parametres

df = user_input()

st.subheader('Paramètres d\'entrée')
st.write(df)

iris = datasets.load_iris()
X = iris.data
Y = iris.target
model = RandomForestClassifier()
model.fit(X, Y)
def decoder_prediction(prediction):
    if prediction == 0:
        return 'Iris-setosa'
    elif prediction == 1:
        return 'Iris-versicolor'
    else:
        return 'Iris-virginica'
    
prediction = model.predict(df)
st.subheader('Prédiction')
st.write(decoder_prediction(prediction))

