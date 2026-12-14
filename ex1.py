# Q1 : Charger et afficher le jeu de données
import pandas as pd
df = pd.read_csv("titanic.csv")
print(df)

# Q2 : Nombre de lignes/colonnes et noms des colonnes
print("Shape:", df.shape)
print("Colonnes:", df.columns.tolist())

# Q3 : 4 premières et 5 dernières lignes
print(df.head(4))
print(df.tail(5))

# Q4 : Types de colonnes et classification
print(df.dtypes)

# Q5 : Nombre de valeurs distinctes
print(df.nunique())

