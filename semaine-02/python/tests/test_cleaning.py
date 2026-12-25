import pandas as pd
from cleaning import normalize_dates,drop_duplicates,normalize_text
def test_iso_date_keeps_month_and_day():
    s = pd.Series(["1997-06-12"])
    df= pd.DataFrame({"date": s})
    assert normalize_dates(df, col_dates=["date"]).iloc[0]["date"] == pd.Timestamp("1997-06-12")

def test_french_date_is_day_first():
    df = pd.DataFrame({"date": ["04/07/1996"]})
    out = normalize_dates(df, col_dates=["date"])
    assert out["date"].iloc[0] == pd.Timestamp("1996-07-04")

def test_empty_or_unreadable_date_becomes_nat():
    df = pd.DataFrame({"date": [None, "", "pas une date"]})
    out = normalize_dates(df, col_dates=["date"])
    assert out["date"].isna().all()

def test_doublons():
    df =pd.DataFrame({
        "customer_id": ["111","222222","111"],
        "employee_id": ["aaa","bbbbbb","aaa"]
    })
    assert len(drop_duplicates(df))==2

def test_normalize_text():
    df =pd.DataFrame({
            "ship_country": ["Dakar", "DAKAR", " dakar", 'Dakar ']
        })
    df= normalize_text(df,["ship_country"])
    assert all(x=="Dakar" for x in df["ship_country"]) #