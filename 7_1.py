import random 
import pandas as pd
import numpy as np

# 7_1
# data = np.random.random(size = (10, 5))
# df = pd.DataFrame(data)
# for i in df.values:
#     print(i[i>0.3].mean())

#7_2
# data = pd.read_csv('wells_info.csv')
# df = pd.DataFrame(data)
# df['CompletionDate'] = pd.to_datetime(df['CompletionDate']) 
# df['SpudDate'] = pd.to_datetime(df['SpudDate'])
# for i in zip(df.SpudDate, df.CompletionDate):
#     print(f"{((i[1] - i[0]).days)//30} monthes") 

#7_3 
data = pd.read_csv('wells_info_na.csv')
df = pd.DataFrame(data)
for i in df.columns:
    if(df[i].dtypes == "int64" or df[i].dtypes == "float64"):
        df[i] = df[i].fillna(df[i].median())
    else:
        df[i] = df[i].fillna(df[i].value_counts().index[0])
print(df)

     
    
