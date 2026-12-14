# Q1 : Nombre de passagers selon le sexe
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("titanic.csv")
df2 = df.copy()
df2["Cabin"] = df2["Cabin"].fillna("non renseigné")
df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
print(df2["Sex"].value_counts())

# Q2 : Graphiques Sex et Survived
df2["Sex"].value_counts().plot(kind="bar")
plt.show()
df2["Survived"].value_counts().plot(kind="bar")
plt.show()

# Q3 : Histogramme Age et boîte à moustaches
df2["Age"].plot(kind="hist", bins=20)
plt.show()
df2.boxplot(column="Age")
plt.show()

# Q4 : Description des classes tarifaires
print(df2["Pclass"].value_counts())

# Q5 : Distribution selon la classe
df2["Pclass"].value_counts().plot(kind="bar")
plt.show()

# Q6 : Répartition selon le port d'embarquement
df2["Embarked"].value_counts().plot(kind="bar")
plt.show()

# Q7 : Histogramme Fare et interprétation
df2["Fare"].plot(kind="hist", bins=20)
plt.show()
print("Moyenne Fare:", df2["Fare"].mean())
print("Médiane Fare:", df2["Fare"].median())
# Distribution asymétrique à droite : moyenne > médiane
