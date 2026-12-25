# %%
import pandas as pd

df=pd.read_csv("../data/raw.csv",dtype={"ship_postal_code": str, "customer_id": str})

df.head()

df["order_id"].duplicated().sum()

df_inplace=df.copy()

df_no_dup=df_inplace.drop_duplicates(ignore_index=True)

#Avec cette version on gere toutes les dates
col_dates=["order_date","required_date","shipped_date"]
for col in col_dates:
    iso = pd.to_datetime(df_no_dup[col], format="%Y-%m-%d", errors="coerce")
    fr  = pd.to_datetime(df_no_dup[col], format="%d/%m/%Y", errors="coerce")
    avant = df_no_dup[col].notna().sum()
    df_no_dup[col] = iso.fillna(fr)
    perdues = avant - df_no_dup[col].notna().sum()
    print(col, ": dates illisibles =", perdues)   # doit valoir 0

df_no_dup = df_no_dup.dropna(subset=["customer_id"])

df_no_dup["ship_country"]=df_no_dup["ship_country"].str.upper()
df_no_dup["ship_country"]=df_no_dup["ship_country"].str.strip()

df_no_dup["freight"]=pd.to_numeric(
    df_no_dup["freight"].astype(str).str.replace(",","."),
    errors="coerce"
)

df_no_dup["employee_id"]=df_no_dup["employee_id"].astype("Int64")
df_no_dup["ship_via"]=df_no_dup["ship_via"].astype("Int64")

df_no_dup.to_csv("../data/clean.csv",index=False) #index=False pour ne pas avoir l'index dans le resultat


