import pandas as pd

def transform_data(df):
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    df['Amount'] = df['Amount'].round(2)
    return df
