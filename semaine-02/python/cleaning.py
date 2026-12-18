# %%
import pandas as pd


def load_data(path: str, columns: dict [str, type]) -> pd.DataFrame:
    """Load data from a CSV file."""
    return pd.read_csv(path, dtype= columns)

def drop_duplicates(df: pd.DataFrame):
    return df.drop_duplicates(ignore_index=True)

#Avec cette version on gere toutes les dates
def convert_date(df: pd.DataFrame, col_dates:list[str]):
    for col in col_dates:
        iso = pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce")
        fr  = pd.to_datetime(df[col], format="%d/%m/%Y", errors="coerce")
        avant = df[col].notna().sum()
        df[col] = iso.fillna(fr)
        perdues = avant - df[col].notna().sum()
        print(col, ": dates illisibles =", perdues)   # doit valoir 0
    return df


def drop_na(df:pd.DataFrame, cols:list[str]):
    return df.dropna(subset=cols)


def upper(df:pd.DataFrame, cols:list[str]):
    for col in cols:
        df[col]=df[col].str.upper()
    return df


def strip(df:pd.DataFrame, cols:list[str]):
    for col in cols:
        df[col]=df[col].str.strip()
    return df

def normalize_decimal_separator(df: pd.DataFrame, cols: list [str]):
    for col in cols:
        df[col]=pd.to_numeric(
            df[col].astype(str).str.replace(",","."),
            errors="coerce"
        )    
    return df


def convert_columns_to_int(df: pd.DataFrame, cols: list[str]):
    for col in cols:
        df[col]=df[col].astype("Int64")
    return df

def to_csv(df: pd.DataFrame, name: str):
    df.to_csv(name, index=False) #index=False pour ne pas avoir l'index dans le resultat


