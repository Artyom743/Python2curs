import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("wells_info_with_prod.csv")
df = pd.DataFrame(data)
df = df.drop(['API', 'PermitDate', 'ProdAll', 'operatorNameIHS', 'LatWGS84', 'LonWGS84', 'BottomHoleLatitude', 'BottomHoleLongitude'], axis = 1) 
df['SpudDate'] =  pd.to_datetime(df['SpudDate'])
df['CompletionDate'] =  pd.to_datetime(df['CompletionDate'])
df['FirstProductionDate'] =  pd.to_datetime(df['FirstProductionDate'])
Spud_completion = []
Completion_FirstProduction = []
for i in zip(df['SpudDate'], df['CompletionDate']):
    Spud_completion.append((i[1] - i[0]).days)
for i in zip(df['CompletionDate'], df['FirstProductionDate']):
    Completion_FirstProduction.append(float((i[1] - i[0]).days))
data2 = {'Spud_CompletionDate': Spud_completion,
          'Completion_FirstProductionDate': Completion_FirstProduction}
df1 = pd.DataFrame(data2)
df.index = df1.index
df = pd.concat([df, df1],axis = 1)
df = df.drop(['SpudDate', 'CompletionDate', 'FirstProductionDate'], axis = 1)
categorical_columns = ['formation', 'BasinName', 'StateName', 'CountyName']
df = pd.get_dummies(df, columns=categorical_columns, prefix=categorical_columns)
print(df.dtypes)
print(df)
X = df.drop('Prod1Year', axis=1)
y = df['Prod1Year']
print(df.dtypes)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
X_train = X_train.sort_index()
X_test = X_test.sort_index()
y_train = y_train.sort_index()
y_test = y_test.sort_index()
scaler_X = StandardScaler()  # (x - x.mean()) / x.std()
scaler_y = StandardScaler()
df_scaled_X_train = scaler_X.fit_transform(X_train)
df_scaled_X_test = scaler_X.transform(X_test)
df_scaled_y_train = scaler_y.fit_transform(y_train.values.reshape(-1, 1))
df_scaled_y_test  = scaler_y.transform(y_test.values.reshape(-1, 1))

y_train_scaled = pd.Series(
    df_scaled_y_train.flatten(),
    index=y_train.index,
)

y_test_scaled = pd.Series(
    df_scaled_y_test.flatten(), 
    index=y_test.index,
)

print(df_scaled_X_test)
print()
print(df_scaled_X_train)
print()
print(df_scaled_y_test)
print()
print(df_scaled_y_train)

