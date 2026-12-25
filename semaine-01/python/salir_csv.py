#!/usr/bin/env python3
"""
salir_csv.py : salit volontairement un CSV propre pour s'entraîner au nettoyage.

Pensé pour un export de la table `orders` de Northwind, mais marche sur n'importe quel CSV.

Défauts introduits (tous réglables en ligne de commande) :
  1. Doublons        : des lignes recopiées à l'identique, mélangées dans le fichier
  2. Dates mélangées : une partie des dates passe de 1996-07-04 à 04/07/1996
  3. Cases vides     : des valeurs effacées au hasard (jamais dans la colonne identifiant)
  4. Texte sale      : espaces en trop et casse modifiée (ex. "  FRANCE", "france ")
  5. Nombres sales   : virgule décimale à la place du point (ex. 32,38 au lieu de 32.38)

Exemple :
    python python/salir_csv.py data/orders.csv data/raw.csv
    python python/salir_csv.py data/orders.csv data/raw.csv --doublons 0.10 --seed 7
"""

import argparse
import sys

import numpy as np
import pandas as pd


def parse_args():
    p = argparse.ArgumentParser(description="Salit un CSV propre pour l'exercice de nettoyage.")
    p.add_argument("entree", help="CSV propre (ex. export de Northwind)")
    p.add_argument("sortie", help="CSV sali à écrire (ex. data/raw.csv)")
    p.add_argument("--doublons", type=float, default=0.05, help="part de lignes dupliquées (défaut 0.05)")
    p.add_argument("--dates", type=float, default=0.30, help="part des dates passées en JJ/MM/AAAA (défaut 0.30)")
    p.add_argument("--vides", type=float, default=0.03, help="part des cellules vidées (défaut 0.03)")
    p.add_argument("--texte", type=float, default=0.10, help="part des textes salis (défaut 0.10)")
    p.add_argument("--nombres", type=float, default=0.10, help="part des décimaux avec virgule (défaut 0.10)")
    p.add_argument("--id", default=None, help="colonne identifiant à protéger (défaut : la 1re colonne)")
    p.add_argument("--seed", type=int, default=42, help="graine aléatoire, pour un résultat reproductible")
    return p.parse_args()


def colonnes_dates(df):
    """Colonnes de texte qui ressemblent à des dates AAAA-MM-JJ (ex. order_date)."""
    cols = []
    for c in df.columns:
        valeurs = df[c].dropna().astype(str)
        if len(valeurs) and valeurs.str.match(r"^\d{4}-\d{2}-\d{2}").mean() > 0.9:
            cols.append(c)
    return cols


def main():
    a = parse_args()
    rng = np.random.default_rng(a.seed)

    # Tout lire en texte : on veut salir les valeurs telles qu'elles sont écrites.
    df = pd.read_csv(a.entree, dtype=str, keep_default_na=False)
    if df.empty:
        sys.exit("Le fichier d'entrée est vide.")
    n_origine = len(df)
    col_id = a.id or df.columns[0]
    if col_id not in df.columns:
        sys.exit(f"Colonne identifiant introuvable : {col_id}")

    dates = colonnes_dates(df)
    autres = [c for c in df.columns if c not in dates and c != col_id]
    nombres = [c for c in autres
               if (df[c] != "").any()
               and pd.to_numeric(df[c][df[c] != ""], errors="coerce").notna().all()
               and df[c].str.contains(r"\.", regex=True).any()]
    textes = [c for c in autres if c not in nombres
              and pd.to_numeric(df[c][df[c] != ""], errors="coerce").isna().any()]
    stats = {}

    # 2. Dates en deux formats : 1996-07-04 -> 04/07/1996
    n_dates = 0
    for c in dates:
        masque = (df[c] != "") & (rng.random(n_origine) < a.dates)
        df.loc[masque, c] = pd.to_datetime(df.loc[masque, c].str[:10]).dt.strftime("%d/%m/%Y")
        n_dates += int(masque.sum())
    stats["dates passées en JJ/MM/AAAA"] = n_dates

    # 4. Texte sale : espaces autour et casse changée
    n_textes = 0
    for c in textes:
        masque = (df[c] != "") & (rng.random(n_origine) < a.texte)
        choix = rng.integers(0, 3, n_origine)
        for i in df.index[masque]:
            v = df.at[i, c]
            df.at[i, c] = ["  " + v.upper(), v.lower() + " ", " " + v + "  "][choix[i]]
        n_textes += int(masque.sum())
    stats["textes salis (espaces/casse)"] = n_textes

    # 5. Nombres avec virgule décimale
    n_nombres = 0
    for c in nombres:
        masque = (df[c] != "") & (rng.random(n_origine) < a.nombres)
        df.loc[masque, c] = df.loc[masque, c].str.replace(".", ",", regex=False)
        n_nombres += int(masque.sum())
    stats["nombres avec virgule"] = n_nombres

    # 3. Cases vides (sauf la colonne identifiant)
    n_vides = 0
    for c in df.columns:
        if c == col_id:
            continue
        masque = (df[c] != "") & (rng.random(n_origine) < a.vides)
        df.loc[masque, c] = ""
        n_vides += int(masque.sum())
    stats["cellules vidées"] = n_vides

    # 1. Doublons exacts, mélangés dans le fichier (fait en dernier pour être identiques)
    n_doublons = int(round(n_origine * a.doublons))
    if n_doublons:
        copies = df.sample(n=n_doublons, replace=n_doublons > n_origine, random_state=a.seed)
        df = pd.concat([df, copies]).sample(frac=1, random_state=a.seed).reset_index(drop=True)
    stats["doublons ajoutés"] = n_doublons

    df.to_csv(a.sortie, index=False)

    print(f"Fichier sali écrit : {a.sortie}")
    print(f"  lignes d'origine              : {n_origine}")
    print(f"  lignes écrites                : {len(df)}")
    for k, v in stats.items():
        print(f"  {k:<30}: {v}")
    print(f"  colonnes dates                : {', '.join(dates) or 'aucune'}")
    print(f"  colonnes décimales            : {', '.join(nombres) or 'aucune'}")
    print(f"  colonne protégée              : {col_id}")
    print(f"\nAprès nettoyage, clean_csv.py devrait retrouver {n_origine} lignes.")


if __name__ == "__main__":
    main()
