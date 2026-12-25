from cleaning import load_data, drop_duplicates, convert_date, normalize_text, split_missing, upper,strip,normalize_decimal_separator,convert_columns_to_int,to_csv

df= load_data("../data/raw.csv", {"ship_postal_code": str, "customer_id": str})

n_lues=len(df)
df=drop_duplicates(df)
n_doublons=n_lues-len(df)

df, rejects=split_missing(df, cols=["customer_id"], raison="customer_id manquant")

col_dates=["order_date","required_date","shipped_date"]

df=convert_date(df, col_dates=["order_date","required_date","shipped_date"])


df=normalize_text(df, cols=["ship_country"])

df=normalize_decimal_separator(df, cols=["freight"])

df= convert_columns_to_int(df, cols=["employee_id","ship_via"])
rejects= convert_columns_to_int(rejects, cols=["employee_id","ship_via"])

to_csv(df,name="../data/clean.csv")
to_csv(rejects,name="../data/rejects.csv")

assert n_lues == len(df)+len(rejects)+n_doublons, f"Des lignes ont été perdues: {n_lues} != {len(df)} + {len(rejects)} + {n_doublons}"
print(f"Nombre de lignes lues : {n_lues}")
print(f"Nombre de doublons supprimés : {n_doublons}")
print(f"Nombre de lignes rejetées : {len(rejects)}")


