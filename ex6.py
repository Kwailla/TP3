# Q1 : Règle "femmes et enfants d'abord"
import pandas as pd
df = pd.read_csv("titanic.csv")
df2 = df.copy()
df2["Cabin"] = df2["Cabin"].fillna("non renseigné")
df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
bins = [0, 12, 17, 59, 100]
labels = ["enfant", "adolescent", "adulte", "senior"]
df2["TrancheAge"] = pd.cut(df2["Age"], bins=bins, labels=labels)
print(df2.groupby(["Sex", "TrancheAge"])["Survived"].mean())
# Règle globalement respectée : femmes >> hommes, enfants mieux lotis que adultes

# Q2 : Conclusion
# Les facteurs les plus influents sont le sexe (femme = forte survie),
# la classe (1re classe favorisée), et l'âge (enfants prioritaires).
# La taille de la famille et le prix du billet jouent un rôle secondaire.
