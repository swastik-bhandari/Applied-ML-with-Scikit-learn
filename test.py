import pandas as pd

df = pd.read_csv("te_st.csv")
print(df.select_dtypes(include='number').corr())