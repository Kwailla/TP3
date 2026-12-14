# Q1 : Moyenne d'âge des hommes/femmes survivants et décédés
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("titanic.csv")
df2 = df.copy()
df2["Cabin"] = df2["Cabin"].fillna("non renseigné")
df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
print(df2.groupby(["Sex", "Survived"])["Age"].mean())

# Q2 : Taux de survie selon le sexe
taux_sexe = df2.groupby("Sex")["Survived"].mean()
print(taux_sexe)
taux_sexe.plot(kind="bar")
plt.show()

# Q3 : Relation classe / taux de survie
taux_classe = df2.groupby("Pclass")["Survived"].mean()
print(taux_classe)

# Q4 : Tableau croisé sexe x classe
print(pd.crosstab(df2["Sex"], df2["Pclass"], values=df2["Survived"], aggfunc="mean"))
# Meilleur : femmes 1re classe ; plus faible : hommes 3e classe

# Q5 : Fare selon la classe
df2.boxplot(column="Fare", by="Pclass")
plt.show()

# Q6 : TrancheAge et taux de survie
bins = [0, 12, 17, 59, 100]
labels = ["enfant", "adolescent", "adulte", "senior"]
df2["TrancheAge"] = pd.cut(df2["Age"], bins=bins, labels=labels)
print(df2.groupby("TrancheAge")["Survived"].mean())

# Q7 : TailleFamille et taux de survie
df2["TailleFamille"] = df2["SibSp"] + df2["Parch"] + 1
print(df2.groupby("TailleFamille")["Survived"].mean())
# Les passagers seuls (TailleFamille=1) survivent moins bien que les familles 2-4

# Q8 : Matrice de corrélation en heatmap
num = df2.select_dtypes(include=[np.number])
sns.heatmap(num.corr(), annot=True)
plt.show()
# Variables les plus liées à Survived : Sex (encodé), Pclass, Fare
