import random 
import pandas as pd
import numpy as np 

df_tit = pd.read_csv('titanic_with_labels.csv', delim_whitespace=True)
df_cin = pd.read_csv('cinema_sessions.csv', delim_whitespace=True)
df1 = pd.DataFrame(df_tit)
df2 = pd.DataFrame(df_cin)
# Более надежная фильтрация с учетом регистра и пробелов
print(df1['sex'].value_counts())
df1 = df1[(df1['label'].notnull())]
df1 = df1[(df1['sex'].str.strip() == "М") | (df1['sex'].str.strip() == "Ж") | (df1['sex'].str.strip() == "м") | (df1['sex'].str.strip() == "ж") | (df1['sex'].str.strip() == "Мужчина") | (df1['sex'].str.strip() == "Женщина")]
df1['sex'] = df1['sex'].map(lambda count: 1 if (count[0] == 'м') | (count[0] == 'М')  else 0)
df1['row_number'] = df1['row_number'].fillna(df1['row_number'].max())
print(df1['liters_drunk'].value_counts())
df1['liters_drunk'] = df1['liters_drunk'].map(lambda count: np.nan if (count < 0) | (count > 10000) else count)
df1['liters_drunk'] = df1['liters_drunk'].fillna(df1['liters_drunk'].mean())
print(df1['liters_drunk'].value_counts())
age_child = []
age_adult = []
age_grand = []
df1['age'] = pd.to_numeric(df1['age'], errors = 'coerce')
print(df1['age'].value_counts())
for i in df1['age']:
    if(i >= 0 and i < 18):
        age_child.append(True)
        age_adult.append(False)
        age_grand.append(False)
    elif(i >= 18 and i < 50):
        age_child.append(False)
        age_adult.append(True)
        age_grand.append(False)
    else:
        age_child.append(False)
        age_adult.append(False)
        age_grand.append(True)
data = {'age_child' : age_child,
        'age_adult' : age_adult,
        'age_grand' : age_grand} 
df3 = pd.DataFrame(data)
df1.index = df3.index
df1 = pd.concat([df1, df3],axis = 1)
df1 = df1.drop(labels=['age'],axis = 1)
df1['drink'] = df1['drink'].map(lambda drink: 1 if (drink == "Beerbeer") | (drink == "Bugbeer") | (drink == "Strong beer") | (drink == "Наше пиво") else 0)
morning = []
day = []
evening = []
print(df1)
df1 = df1.merge(df2, on='check_number', how='left')
df1['session_start'] = pd.to_datetime(df1['session_start'], errors = 'coerce')
for i in df1['session_start']:
    if(i.hour >= 0 and i.hour < 12):
        morning.append(True)
        day.append(False)
        evening.append(False)
    elif(i.hour >= 12 and i.hour < 16):
        morning.append(False)
        day.append(True)
        evening.append(False)
    else:
        morning.append(False)
        day.append(False)
        evening.append(True)
data = {'morning' : morning,
        'day' : day,
        'evening' : evening} 
df3 = pd.DataFrame(data)
df1.index = df3.index
df1 = pd.concat([df1, df3],axis = 1)
print(df1)
