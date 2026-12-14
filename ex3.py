# Q1 : Min, max, étendue
import pandas as pd
df = pd.read_csv("titanic.csv")
df2 = df.copy()
df2["Cabin"] = df2["Cabin"].fillna("non renseigné")
df2["Embarked"] = df2["Embarked"].fillna(df2["Embarked"].mode()[0])
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
age = df2["Age"]
print("Min:", age.min(), "Max:", age.max())
print("Étendue:", age.max() - age.min())

# Q2 : Moyenne
print("Moyenne:", age.mean())

# Q3 : Mode et médiane
print("Mode:", age.mode().tolist())
print("Médiane:", age.median())

# Q4 : Variance et écart type
print("Variance:", age.var())
print("Écart type:", age.std())

# Q5 : Quartiles
print("Quartiles:", age.quantile([0.25, 0.5, 0.75]).tolist())

# Q6 : Déciles
print("Déciles:", age.quantile([i/10 for i in range(1, 10)]).tolist())

# Q7 : Résumé complet
print(age.describe())

# Q8 : IQR et valeurs aberrantes
Q1 = age.quantile(0.25)
Q3 = age.quantile(0.75)
IQR = Q3 - Q1
outliers = age[(age < Q1 - 1.5*IQR) | (age > Q3 + 1.5*IQR)]
print("IQR:", IQR, "Nb aberrants:", len(outliers))

# Q9 : Recalcul sur données d'origine et comparaison
age_orig = df["Age"]
print("Origine - Moyenne:", age_orig.mean())
print("Origine - Médiane:", age_orig.median())
print("Origine - Mode:", age_orig.mode().tolist())
print("Origine - Écart type:", age_orig.std())
# Le mode reste souvent inchangé, l'écart type diminue après remplacement par la moyenne
