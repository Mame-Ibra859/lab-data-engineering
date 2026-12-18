from cleaning import load_data, drop_duplicates, convert_date,drop_na, upper,strip,normalize_decimal_separator,convert_columns_to_int,to_csv

df= load_data("../data/raw.csv", {"ship_postal_code": str, "customer_id": str})

df=drop_duplicates(df)

col_dates=["order_date","required_date","shipped_date"]

df=convert_date(df, col_dates=["order_date","required_date","shipped_date"])

df= drop_na(df,cols=["customer_id"])

df=upper(df, cols=["ship_country"])
df=strip(df, cols=["ship_country"])

df=normalize_decimal_separator(df, cols=["freight"])

df= convert_columns_to_int(df, cols=["employee_id","ship_via"])

df= to_csv(df,name="../data/clean.csv")


