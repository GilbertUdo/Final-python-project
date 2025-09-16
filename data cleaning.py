import pandas as pd
#importing ddata frame in my project folder
df= pd.read_csv("data.csv")

print(df.head())
print(df.info())
# Count missing values per column
print(df.isnull().sum())
