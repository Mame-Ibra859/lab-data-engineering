import numpy as np
import pandas as pd

s = pd.Series([1, 3, 5, np.nan, 6, 8])
print(s)

dates = pd.date_range("20130101", periods=6)
print(dates)

df=pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list("ABCD"))
print("-----------df---------")
print(df)

print()
df2 = pd.DataFrame(
    {
        "A": 1.0,
        "B": pd.Timestamp("20130102"),
        "C": pd.Series(1, index=list(range(4)), dtype="float32"),
        "D": np.array([3] * 4, dtype="int32"),
        "E": pd.Categorical(["test", "train", "test", "train"]),
        "F": "foo",
    }
)
print(df2)
print(df2.dtypes)




################# VIEW DATA #############

# les 5 premiers
print(df.head())
# les 3 derniers
print(df.tail(3))

print()
print("df.index")
print(df.index)

print()
print("df.columns")
print(df.columns)

#############Reprensenter data in numpy###########
df3=df.to_numpy()
print("------------------df3")
print(df3)

print(df2.to_numpy())

print("#############describe#########")
print(df.describe())

######df.T ou df.transpose() pour transformer les ligne en colonne vive versa
print("Transpose")
print(df.T)

###########TRIER PAR NOM de colonne ou ligne##########
print(df.sort_index(axis=1, ascending=False)) ## On a axis=0 ou 1, ...


##########TRIER PAR VALEUR D'UNE COLONE########
print(df.sort_values(by="B"))


################ SELECTION #########
###Getitem
print()
#Recuperer par colonne
print(df["A"])
##On peut mettre df.A si la colonne est constituer seulement de lettre, nombre, underscore
##On peut recuperer plusieurs colonne
print(df[["B", "A"]])

###Pour selectionner par ligne
print(df[0:3])

##Par valeurs des index (ligne)
print(df["20130102":"20130104"])

print()
print(dates[0])

#######SELECTION PAR LABEL
###Recupere toutes les valeurs des colonnes pour l'index
print(df.loc[dates[0]])

### Recuperer les colonne A,B avec toutes les données (:)
df.loc[:, ["A", "B"]]

####Les colonnes A,B avec un filtre les ligne de l'intervalle
print(df.loc["20130102":"20130104", ["A", "B"]])
##Une valeur
df.loc[dates[0], "A"]


####SELECTION PAR POSITION
print()
print(df.iloc[3])
print()
print(df.iloc[3:5, 0:2])
print()
print(df.iloc[[1, 2, 4], [0, 2]])
print()
print(df.iloc[1:3, :])
print()
print(df.iloc[:, 1:3])
print()
print(df.iloc[1, 1])

###les bornes sup sont exclu avec iloc??
## Avec loc les deux inclus
###Resumé de ma diff
# La diff est que loc cherche sur les valeurs des index alors que iloc cherche sur les position des index

###Boolean indexing
print(df[df["A"] > 0])

print()
print(df[df > 0]) 
# --> Renvoie toutes le df avec les valeur > 0 et remplace les negatif par NaN
#                    A         B         C         D
# 2013-01-01       NaN  1.909568       NaN       NaN
# 2013-01-02  0.870928  0.172785       NaN       NaN
# 2013-01-03       NaN       NaN  0.254056  2.292601
# 2013-01-04       NaN  1.650742  1.249967  0.535062
# 2013-01-05       NaN  0.382305  0.437406  1.306563
# 2013-01-06  0.478850  2.331632  1.212899  0.204949

#### Using isin() method for filtering:
#isin() permet de verifier si chaque valeur d'une liste apartient a une colonne d'un df
df4 = df.copy()

df4["E"] = ["one", "one", "two", "three", "four", "three"]


df4[df4["E"].isin(["two", "four"])]

##Setting at et iat
##at et iat sont un peu les équivalents de loc et iloc, mais pour accéder ou modifier une seule cellule
## le df est bien modifier
df.at[dates[0], "A"] = 0
df.iat[0, 1] = 0
df.loc[:, "D"] = np.array([5] * len(df))

###df.iloc[0, 1] = 0 ou loc permettent egalement de mofifier le vrai df mais at et iat sont preferés 
# car etant plus performant et claire meme s'il ne peuvent acceder qu'a une valeur. 
# Ils n'acceptent pas les tranches (:), listes, masques booléens, etc.



### On peut modifier avec flitre
print()
df5 = df.copy()
print(df5)
print()
df5[df5 < 0] = -df5
print(df5)


#MODIFY DATA
#reindex pour fixer des index
df6 = df.reindex(index=dates[0:4], columns=list(df.columns) + ["E"])
# dropna Supprime toutes les lignes avec NaN
df6.dropna(how="any")
#df6.dropna(how="all") Supprime la ligne si toutes les colonnes sont a NaN. le default est how="any"

# fillna Remplace toutes les valeur NaN par une valeur
df6.fillna(value=5)

# isna() Renvoie le mask booleen du dataframe
pd.isna(df6)
 
#                 A      B      C      D      F      E
# 2013-01-01  False  False  False  False   True  False
# 2013-01-02  False  False  False  False  False  False
# 2013-01-03  False  False  False  False  False   True
# 2013-01-04  False  False  False  False  False   True


##Operations
#Stats
##Moyenne par colonne en ignorant les NaN
df.mean()
print(df.mean())

##Moyenne par ligne (index) en ignorant les NaN
print()
print(df.mean(axis=1))
###########################
# shift()
# Décale les valeurs d'une Series ou d'un DataFrame de n lignes (ou colonnes), en remplissant les positions vides par NaN.
# Très utilisé pour comparer une valeur à la précédente, comme le LAG() en SQL.
# s.shift(1)

# sub()
# Effectue une soustraction (subtract) entre un DataFrame/Series et une autre valeur, série ou DataFrame.
# Avec une Series, Pandas aligne par labels (index ou colonnes) avant de soustraire, pas par position.
# df.sub(1)              # df - 1
# df.sub(s, axis="index") # soustraction alignée sur les index. On peut faire aussi axis="columns"  ou axis=1



# User defined functions
# agg() = plusieurs valeurs ➜ une valeur (résumé).
# transform() = plusieurs valeurs ➜ plusieurs valeurs (même taille).
print(df.agg(lambda x: np.mean(x) * 5.6))
print()
print(df.transform(lambda x: x * 101.2))

# Value Counts
# Compte le nombre d'accurence de chaque valeur d'une serie
print()
s = pd.Series(np.random.randint(0, 7, size=10))
print(s.value_counts())
print()

#Pour un df il ajoute une colonne representant la frequece de chaque combinaison de ligne. Il compte les ligne identiques
print(df.value_counts())

# String Methods
# Series.str permet d'appliquer une operation sur l'ens des valeurs d'une serie sans utiliser de boucles.

s = pd.Series(["A", "B", "C", "Aaba", "Baca", np.nan, "CABA", "dog", "cat"])

print(s.str.lower())

# 0       a
# 1       b
# 2       c
# 3    aaba
# 4    baca
# 5     NaN
# 6    caba
# 7     dog
# 8     cat
# dtype: str


## MERGE (regrouper des df)
## pd.concat() permet de regrouper des df 
df = pd.DataFrame(np.random.randn(10, 4))
print("df==")
print(df)

pieces = [df[:3], df[3:7], df[7:]]
print()
print("pieces==")
print(pieces)

print()
print("ddd")
d=pd.concat(pieces)
print(d)
print()
##Jointure de deux df a l'aide d'une clée (meme chose que jointure SQL)
left = pd.DataFrame({"key": ["foo", "bar"], "lval": [1, 2]})
print(left)
print()
right = pd.DataFrame({"key": ["foo", "bar"], "rval": [4, 5]})
print(right)
print()
print(pd.merge(left, right, on="key"))

# On peut ajouter un champs validate pour controller l'unicité des des coté de la jointure, la valeur par defaut est None
# pd.merge(left, right, on="key", validate=None); On peut avoir
# one_to_one   # unique à gauche et à droite
# one_to_many  # unique à gauche
# many_to_one  # unique à droite
# many_to_many # aucune vérification
# Si une validation preciser n'est pas respecter par les données la fonction echoue avec une exception

# GROUPING (Meme chose que le group by SQL)

df = pd.DataFrame(
    {
        "A": ["foo", "bar", "foo", "bar", "foo", "bar", "foo", "foo"],
        "B": ["one", "one", "two", "three", "two", "two", "one", "three"],
        "C": np.random.randn(8),
        "D": np.random.randn(8),
    }
)

print()
print(df)
#Choisi en meme temps les colonnes à garder
dfa=df.groupby("A")[["C", "D"]].sum()
print()
print(dfa)

#On regroupe par deux colonnes
dfb=df.groupby(["A", "B"]).sum()
print()
print(dfb)

print()
print(dfb.dtypes)


#Reshaping; c'est changer la forme d'un DataFrame sans changer les données.
##STACK
#Creation d'un df avec un index a plusieurs niveaux;
#L'objectif c'est d'approfondir les niveaux avec stack() en délaçant les colonnes vers les index
#ou diminuer le la profondeur des index en deplaçant les index vers les colonnes

arrays = [
   ["bar", "bar", "baz", "baz", "foo", "foo", "qux", "qux"],
   ["one", "two", "one", "two", "one", "two", "one", "two"],
]
index = pd.MultiIndex.from_arrays(arrays, names=["first", "second"])

df = pd.DataFrame(np.random.randn(8, 2), index=index, columns=["A", "B"])

df2 = df[:4]

print()
print(df2)

#On deplace les colonnes vers les indexes. Résultats: plus de colonnes; on obtient une serie
stacked = df2.stack()
print()
print(stacked)

#On diminue la profondeur en deplaçant le niveaux le plus profond des index vers les colonnes
stacked.unstack()
##On peut preciser un parametre entier dans stack ou unstack
#Le paramètre de unstack() indique quel niveau de l'index tu veux déplacer vers les colonnes.

##PIVOT
#Objectif: Réorganiser les données en choisissant :
# # ce qui devient les lignes (index)
# # ce qui devient les colonnes (columns)
# # quelle valeur afficher (values)

df = pd.DataFrame(
    {
        "A": ["one", "one", "two", "three"] * 3,
        "B": ["A", "B", "C"] * 4,
        "C": ["foo", "foo", "foo", "bar", "bar", "bar"] * 2,
        "D": np.random.randn(12),
        "E": np.random.randn(12),
    }
)

print()
print(df)
print()

r=pd.pivot_table(df, values="D", index=["A", "B"], columns=["C"])
print(r)

#Pour acceder aux diff valeurs avec le MultiIndex. On utilise
#df2.loc["bar"]
#              A      B
# second
# one       ...
# two       ...

# df2.loc[("bar", "one")] qui donne:
# A   -0.72
# B   -0.58

# Ou
# df2.loc[("bar", "one"), "A"]
# Resultat:
# -0.72


# Time series  Série chronologique#

# date_range génère un index de dates/horodatages selon une fréquence donnée (D, h, min, s, ...).
# date_range permet de générer une série de dates.
# La fréquence par défaut est "D" (jour).

rng = pd.date_range("1/1/2012", periods=100, freq="s")
print()
print(rng)
ts = pd.Series(np.random.randint(0, 500, len(rng)), index=rng)
print()
print(ts)
print()
# resample regroupe les données par intervalles temporels
# puis applique une agrégation (sum, mean, max, min, ...)

print(ts.resample("5Min").sum())
print(ts.resample("3Min").sum())
print(ts.resample("1Min").sum())


rng = pd.date_range("3/6/2012 00:00", periods=5, freq="D")
ts = pd.Series(np.random.randn(len(rng)), rng)
print()
print(ts)


# tz_localize Ajoute un fuseau horaire à une série de dates "naïves" (sans timezone).
# Ne modifie pas l'heure affichée, seulement son interprétation.

ts_utc = ts.tz_localize("UTC")
print()
print(ts_utc)


# Convertit une série déjà localisée vers un autre fuseau horaire.
# Le moment reste le même, l'heure affichée change.

# tz_convert() s'applique normalement à une série déjà localisée (timezone-aware).
# tz_convert() sur une série dont les dates n'ont pas de fuseau horaire, Pandas lève une erreur du genre :
# TypeError: Cannot convert tz-naive timestamps, use tz_localize to localize

ts_c= ts_utc.tz_convert("US/Eastern")
print()
print(ts_c)
# Valeurs possibles pour tz_localize() et tz_convert()
# "UTC"
# "Europe/Paris"
# "Africa/Dakar"
# "Asia/Shanghai"
# ts.tz_localize("Africa/Dakar")


# BusinessDay(n) = ajouter n jours de travail (lun→ven), les week-ends ne sont jamais comptés.

# In [115]: rng
# Out[115]: 
# DatetimeIndex(['2012-03-06', '2012-03-07', '2012-03-08', '2012-03-09',
#                '2012-03-10'],
#               dtype='datetime64[us]', freq='D')

# In [116]: rng + pd.offsets.BusinessDay(5)
# Out[116]: 
# DatetimeIndex(['2012-03-13', '2012-03-14', '2012-03-15', '2012-03-16',
#                '2012-03-16'],
#               dtype='datetime64[us]', freq=None)

# Category
# L'idée des catégories (category) est de dire à Pandas : Cette colonne ne contient qu'un nombre limité de valeurs possibles.
print()
df = pd.DataFrame(
    {"id": [1, 2, 3, 4, 5, 6], "raw_grade": ["a", "b", "b", "a", "a", "e"]}
)
print(df)
#astype("category")
# Transforme une colonne en variable catégorielle : ensemble fini de valeurs possibles.
# Économise souvent de la mémoire et permet de gérer un ordre métier.

df["grade"] = df["raw_grade"].astype("category")
print()
print(df["grade"])

print()
print(df)

new_categories = ["very good", "good", "very bad"]
#remplace simplement les noms
df["grade"] = df["grade"].cat.rename_categories(new_categories)

print()
print(df["grade"])


#set_categories() 
# Ici on définit explicitement :
# les catégories autorisées ;
# leur ordre.

df["grade"] = df["grade"].cat.set_categories(
    ["very bad", "bad", "medium", "good", "very good"]
)

#trie suivant l'ordre des categorie (pas alphabetique)
# In [124]: df.sort_values(by="grade")
# Out[124]: 
#    id raw_grade      grade
# 5   6         e   very bad
# 1   2         b       good
# 2   3         b       good
# 0   1         a  very good
# 3   4         a  very good
# 4   5         a  very good

df.groupby("grade", observed=False).size()
# Affiche aussi les catégories qui ne sont pas observées dans les données.
# Out[125]: 
# grade
# very bad     1
# bad          0
# medium       0
# good         2
# very good    3
# dtype: int64



# Plotting
import matplotlib.pyplot as plt

#Ferme toutes les figures Matplotlib ouvertes et libère leur mémoire.
plt.close("all")

ts = pd.Series(np.random.randn(1000), index=pd.date_range("1/1/2000", periods=1000))
print(ts)
print()
ts = ts.cumsum()
print(ts)

ts.plot=();

#############################
##np.random.randn(1000, 4) tableau numpy 1000 ligne 4 colonnes
df = pd.DataFrame(
    np.random.randn(1000, 4), index=ts.index, columns=["A", "B", "C", "D"]
)

print()
print(df)
### par defaut cumsum prend par defaut axis=0; la somme cumulée se fait par colonne
df = df.cumsum()
print()
print(df)
plt.figure();

df.plot();

plt.legend(loc='best');

# Importing and exporting data

# Ecrire sur un CSV
df = pd.DataFrame(np.random.randint(0, 5, (10, 5)))
df.to_csv("foo.csv")

#Charger un csv
pd.read_csv("foo.csv")

# Ecrire sur un parquet file (format binaire, beaucoup plus rapide)
df.to_parquet("foo.parquet")

# Lire un parquet
pd.read_parquet("foo.parquet")


#Ecrire sur Excel
df.to_excel("foo.xlsx", sheet_name="Sheet1")

#Read Excel
pd.read_excel("foo.xlsx", "Sheet1", index_col=None, na_values=["NA"], engine="openpyxl")
## engine désigne le moteur (la bibliothèque) chargé de lire ou d'écrire le format de fichier demandé.


##GOTCHA
# Avec 
s = pd.Series([False, True, False])
# Pandas refuse de deviner ce que signifie "vrai" pour plusieurs valeurs booléennes.
#  Utiliser explicitement any(), all() ou empty.

# if s:          # ❌ Erreur

# if s.any():    # ✅ au moins un True
# if s.all():    # ✅ tous True
# if s.empty:    # ✅ aucune ligne