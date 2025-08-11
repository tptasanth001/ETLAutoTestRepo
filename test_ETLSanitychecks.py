import pandas as pd
import pytest

def test_duplicatecheck():
    df = pd.read_csv("SalesData_target.csv")
    dcount = df.duplicated().sum()
    assert dcount==0, "no duplicates"

def test_datacomplete():
    df = pd.read_csv("SalesData_target.csv")
    assert not df.empty, "target has data"

def test_nullvaluecheck():
    df = pd.read_csv("SalesData_target.csv")
    companycheck = df["Company"].isnull().any()
    assert companycheck == False, "No null values"

def test_uniquevaluecheck():
    df = pd.read_csv("SalesData_target.csv")
    uniquecheck = df['Sale2018'].count()
    uniquev = len(df['Sale2018'].unique())
    assert uniquecheck == uniquev, "Sale2018 column is not unique"
