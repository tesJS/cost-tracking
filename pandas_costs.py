from sklearn.datasets import load_iris
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib_chatgpt import visualize_data

df=pd.read_csv('finance.csv',sep=';'
               ,on_bad_lines='skip')

df=df.rename(columns={'Määrä':'Amount','Kirjauspäivä':'Date','Otsikko':'Customers'})
df["Saldo"] = df["Saldo"].str.replace(",", ".", regex=False)
df['Saldo'] = df['Saldo'].fillna(807.28)
df["Amount"] = df["Amount"].str.replace(",", ".", regex=False)
df["Date"] = pd.to_datetime(df["Date"],errors='coerce')
df["Saldo"] = pd.to_numeric(df["Saldo"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

april_2026 = df[
    (df["Date"] >= "2026-01-01") &
    (df["Date"] < "2026-02-01")     
]
result=april_2026.groupby('Customers',as_index=False)['Amount'].sum()
result=result.sort_values('Amount',ascending=True)
result=result.rename(columns={'Amount':'Total Cost'})
major_costs=result[(result['Total Cost']<-20)]
x=major_costs.iloc[:,0]
y=major_costs.iloc[:,1]

print(major_costs)