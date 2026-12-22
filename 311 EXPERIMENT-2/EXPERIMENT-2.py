import pandas as pd
import numpy as np

df=pd.read_csv("titanic.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())

df=df.drop_duplicates()

df["Age"]=df["Age"].fillna(df["Age"].median())
df["Embarked"]=df["Embarked"].fillna(df["Embarked"].mode()[0])

df=df.drop(columns=["Cabin"])

df["Age"]=pd.to_numeric(df["Age"], errors="coerce")
df["Fare"]=pd.to_numeric(df["Fare"], errors="coerce")

adults=df[df["Age"] > 18]
print(adults.head())
print(df.sort_values(by="Age", ascending=False).head())
print(df.groupby("Sex")["Age"].mean())
print(df.groupby("Survived")["PassengerId"].count())

ages=np.array(df["Age"])

numpy_result=ages*2
print(numpy_result[:5])

loop_result=[]
for age in ages:
    loop_result.append(age*2)
print(loop_result[:5])
print(np.array_equal(numpy_result, loop_result))

df.to_csv("cleaned_titanic.csv", index=False)

print("Cleaned dataset saved successfully!")
