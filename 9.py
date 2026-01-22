import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from xgboost import XGBClassifier

data = pd.read_csv("train.csv")
df = pd.DataFrame(data)
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].value_counts()[0])
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
df = df.drop(['PassengerId', 'Name', 'Ticket', 'Cabin'], axis = 1)
df['Sex']  = df['Sex'].map(lambda sex: 0 if sex == 'male' else 1)
df.loc[df['Embarked'] == 'S', 'Embarked'] = 1
df.loc[df['Embarked'] == 'C', 'Embarked'] = 2
df.loc[df['Embarked'] == 'Q', 'Embarked'] = 3
df['Embarked'] = pd.to_numeric(df['Embarked'])
print(df)

# Масштабирование
scale_columns = ['Age','Fare', 'FamilySize']
scaler = StandardScaler()
df[scale_columns] = scaler.fit_transform(df[scale_columns])
print(df)

# Разделение на выборки
X = df.drop('Survived', axis=1)
y = df['Survived']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state = 42)
X_train, X_valid, y_train, y_valid = train_test_split(X_train, y_train, test_size=0.2, random_state = 42)
rows, columns = X_train.shape
X_train.index = [i for i in range(rows)]
rows = y_train.shape[0]
y_train.index = [i for i in range(rows)]
rows, columns = X_test.shape
X_test.index = [i for i in range(rows)]
rows = y_test.shape[0]
y_test.index = [i for i in range(rows)]
rows, columns = X_valid.shape
X_valid.index = [i for i in range(rows)]
rows = y_valid.shape[0]
y_valid.index = [i for i in range(rows)]

#RandomForest
def accuracy_randomforest(param, X_train, y_train, X_valid, y_valid):
    model = RandomForestClassifier(**param)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, y_pred)
    return accuracy 

best_score = 0 
best_params = {}

for n_estimators in [100, 200, 300]:
    for max_depth in [5, 10, None]:
        params = {
            'n_estimators': n_estimators,
            'max_depth': max_depth,
            'random_state': 42
        }
        
        score = accuracy_randomforest(params, X_train, y_train, X_valid, y_valid)
        
        if score > best_score:
            best_score = score
            best_params = params
print(best_params)

#XGBoost
def accuracy_xgboost(param, X_train, y_train, X_valid, y_valid):
    model = XGBClassifier(**param)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, y_pred)
    return accuracy

best_score_xg = 0
best_params_xg = {}

for n_estimators in [100, 200, 300]:
    for max_depth in [3, 5, 7]:
        for learning_rate in [0.01, 0.1, 0.2]:
            params = {
                'n_estimators': n_estimators,
                'max_depth': max_depth,
                'learning_rate': learning_rate,
                'random_state': 42
            }
            
            score = accuracy_xgboost(params, X_train, y_train, X_valid, y_valid)
            
            if score > best_score_xg:
                best_score_xg = score
                best_params_xg = params
print(best_params_xg)

#LogisticRegression
def accuracy_logistic(param, X_train, y_train, X_valid, y_valid):
    model = LogisticRegression(**param)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, y_pred)
    return accuracy

best_score_logistic = 0
best_params_logistic = {}

for C in [0.1, 1.0, 10.0]:
    for penalty in ['l1', 'l2', 'elasticnet']:
        for solver in ['liblinear', 'saga']:
            # Проверяем совместимость параметров
            if penalty == 'l1' and solver not in ['liblinear', 'saga']:
                continue
            if penalty == 'elasticnet' and solver != 'saga':
                continue
                
            params = {
                'C': C,
                'penalty': penalty,
                'solver': solver,
                'max_iter': 2000, 
                'random_state': 42
            }
            if penalty == 'elasticnet':
                for l1_ratio in [0.1, 0.5, 0.9]:
                    params['l1_ratio'] = l1_ratio
                    score = accuracy_logistic(params, X_train, y_train, X_valid, y_valid)
                    if score > best_score_logistic:
                        best_score_logistic = score
                        best_params_logistic = params
            else:
                score = accuracy_logistic(params, X_train, y_train, X_valid, y_valid)
                if score > best_score_logistic:
                    best_score_logistic = score
                    best_params_logistic = params

print(best_params_logistic)

#KNN
def accuracy_knn(param, X_train, y_train, X_valid, y_valid):
    model = KNeighborsClassifier(**param)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, y_pred)
    return accuracy

best_score_knn = 0
best_params_knn = {}

for n_neighbors in [3, 5, 7, 9, 11, 15]:
    for weights in ['uniform', 'distance']:
        for metric in ['euclidean', 'manhattan', 'minkowski']:
            params = {
                'n_neighbors': n_neighbors,
                'weights': weights,
                'metric': metric
            }
            
            score = accuracy_knn(params, X_train, y_train, X_valid, y_valid)
            
            if score > best_score_knn:
                best_score_knn = score
                best_params_knn = params

print(best_score, best_score_xg, best_score_logistic, best_score_knn)

model = RandomForestClassifier(**best_params)
model.fit(X_train,y_train)
importances = model.feature_importances_
features = X_train.columns
indices = np.argsort(importances)
feature_importance = pd.DataFrame({
    'feature': X_train.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)
imp2 = feature_importance['feature'][2:]
imp2 = imp2.to_list()
print(imp2)
imp4 = feature_importance['feature'][4:]
imp4 = imp4.to_list()
X_train2 = X_train.drop(imp2, axis = 1)
X_test2 = X_test.drop(imp2, axis = 1)
X_valid2 = X_valid.drop(imp2, axis = 1)
best_score2 = accuracy_randomforest(best_params, X_train2, y_train, X_valid2, y_valid)
best_score_xg2 = accuracy_xgboost(best_params_xg, X_train2, y_train, X_valid2, y_valid)
best_score_logistic2 = accuracy_logistic(best_params_logistic, X_train2, y_train, X_valid2, y_valid)
best_score_knn2 = accuracy_knn(best_params_knn, X_train2, y_train, X_valid2, y_valid)
print(best_score2, best_score_xg2, best_score_logistic2, best_score_knn2)
X_train4 = X_train.drop(imp4, axis = 1)
X_test4 = X_test.drop(imp4, axis = 1)
X_valid4 = X_valid.drop(imp4, axis = 1)
best_score4 = accuracy_randomforest(best_params, X_train4, y_train, X_valid4, y_valid)
best_score_xg4 = accuracy_xgboost(best_params_xg, X_train4, y_train, X_valid4, y_valid)
best_score_logistic4 = accuracy_logistic(best_params_logistic, X_train4, y_train, X_valid4, y_valid)
best_score_knn4 = accuracy_knn(best_params_knn, X_train4, y_train, X_valid4, y_valid)
print(best_score4, best_score_xg4, best_score_logistic4, best_score_knn4)





