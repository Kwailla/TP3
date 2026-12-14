# Q1 : Identifier les valeurs manquantes et leur pourcentage
import pandas as pd

df = pd.read_csv("titanic.csv")

missing = df.isnull().sum()
pct = (missing / len(df)) * 100
print(pd.DataFrame({"manquants": missing, "pourcentage": pct}))

# Q2 : Lignes restantes après suppression
print("Lignes restantes:", len(df.dropna()))

# Réponse : il reste 109 lignes sur 891, soit environ 12 %.
# Cette stratégie n'est pas raisonnable car elle supprime 782 lignes
# (environ 88 %) principalement à cause de la colonne Cabin qui contient
# 687 valeurs manquantes. On perdrait trop d'informations.

# Q3 : Stratégies proposées
# - Colonne Cabin : elle contient environ 77 % de valeurs manquantes.
#   On ne peut pas la supprimer sans perdre une information potentielle,
#   mais on ne peut pas non plus la remplacer par une valeur numérique.
#   Stratégie : remplacer les valeurs manquantes par la chaîne "non renseigné"
#   (ou supprimer la colonne si elle n'est pas utile pour l'analyse).
#
# - Colonne Embarked : elle contient seulement 2 valeurs manquantes (0,22 %).
#   Stratégie : remplacer par le mode (valeur la plus fréquente), qui est "S"
#   (Southampton), car c'est une variable qualitative et le mode est
#   la mesure de tendance centrale adaptée.
#
# - Colonne Age : elle contient 177 valeurs manquantes (19,87 %).
#   Stratégie : remplacer par la moyenne (ou la médiane) de l'âge.

# Q4 : Copie et traitement
df2 = df.copy()

df2["Cabin"] = df2["Cabin"].fillna("non renseigné")
df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())

print(df2.isnull().sum())
