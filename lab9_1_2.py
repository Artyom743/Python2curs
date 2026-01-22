import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

data = pd.read_csv("titanic_prepared.csv")
df = pd.DataFrame(data)
df = df.drop(['Unnamed: 0'], axis=1)
print(df)

# Разделение на выборки
X = df.drop('label', axis=1)
y = df['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state = 42)
rows, columns = X_train.shape
X_train.index = [i for i in range(rows)]
rows = y_train.shape[0]
y_train.index = [i for i in range(rows)]
rows, columns = X_test.shape
X_test.index = [i for i in range(rows)]
rows = y_test.shape[0]
y_test.index = [i for i in range(rows)]

model = DecisionTreeClassifier(max_depth=5,min_samples_split=20, min_samples_leaf=10,random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy_decision = accuracy_score(y_test, y_pred)

model = XGBClassifier(random_state=42, eval_metric='logloss')
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy_xgb = accuracy_score(y_test, y_pred)

model = LogisticRegression(C=0.1, solver='lbfgs')
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy_logistic = accuracy_score(y_test, y_pred)
print(accuracy_decision, accuracy_xgb, accuracy_logistic)

model = DecisionTreeClassifier(max_depth=5,min_samples_split=20, min_samples_leaf=10,random_state=42)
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
X_train2 = X_train.drop(imp2, axis = 1)
X_test2 = X_test.drop(imp2, axis = 1)

model = DecisionTreeClassifier(max_depth=5,min_samples_split=20, min_samples_leaf=10,random_state=42)
model.fit(X_train2, y_train)
y_pred = model.predict(X_test2)
accuracy_decision2 = accuracy_score(y_test, y_pred)

model = XGBClassifier(random_state=42, eval_metric='logloss')
model.fit(X_train2, y_train)
y_pred = model.predict(X_test2)
accuracy_xgb2 = accuracy_score(y_test, y_pred)

model = LogisticRegression(C=0.1, solver='lbfgs')
model.fit(X_train2, y_train)
y_pred = model.predict(X_test2)
accuracy_logistic2 = accuracy_score(y_test, y_pred)
print(accuracy_decision2, accuracy_xgb2, accuracy_logistic2)

from sklearn.tree import DecisionTreeClassifier
from collections import Counter

class MyRandomForest:
    def __init__(self, n_estimators=100, max_depth=None, criterion='gini', 
                 min_samples_split=2, min_samples_leaf=1, random_state=None):
        """
        Параметры аналогичные RandomForestClassifier из sklearn:
        n_estimators: количество деревьев в лесу
        max_depth: максимальная глубина деревьев
        criterion: критерий для разделения ('gini' или 'entropy')
        min_samples_split: минимальное количество samples для разделения узла
        min_samples_leaf: минимальное количество samples в листе
        random_state: seed для воспроизводимости
        """
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.criterion = criterion
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.random_state = random_state
        self.trees = []
        self.feature_indices = []
    
    def fit(self, X, y):
        """
        Обучение случайного леса
        """
        n_samples, n_features = X.shape
        
        if self.random_state is not None:
            np.random.seed(self.random_state)
            
        self.trees = []
        self.feature_indices = []
        
        for i in range(self.n_estimators):
            bootstrap_indices = np.random.choice(n_samples, n_samples, replace=True)
            X_bootstrap = X[bootstrap_indices]
            y_bootstrap = y[bootstrap_indices]
        
            n_features_subset = int(0.8 * (n_features))
            feature_indices = np.random.choice(n_features, n_features_subset, replace=False)
            self.feature_indices.append(feature_indices)
            
            X_tree = X_bootstrap[:, feature_indices]
            
            tree = DecisionTreeClassifier(
                max_depth=self.max_depth,
                criterion=self.criterion,
                min_samples_split=self.min_samples_split,
                min_samples_leaf=self.min_samples_leaf,
                random_state=self.random_state + i if self.random_state is not None else None
            )
            tree.fit(X_tree, y_bootstrap)
            self.trees.append(tree)
            
        return self
    
    def predict(self, X):
        """
        Предсказание для новых данных
        """
        all_predictions = []
        for tree, feature_indices in zip(self.trees, self.feature_indices):
            X_subset = X[:, feature_indices]
            tree_predictions = tree.predict(X_subset)
            all_predictions.append(tree_predictions)
        
        all_predictions = np.array(all_predictions)
        
        final_predictions = []
        for i in range(X.shape[0]):
            sample_predictions = all_predictions[:, i]
            most_common = Counter(sample_predictions).most_common(1)[0][0]
            final_predictions.append(most_common)
            
        return np.array(final_predictions)

configs = [
    {'n_estimators': 50, 'max_depth': None},
    {'n_estimators': 100, 'max_depth': 6},
    {'n_estimators': 150, 'max_depth': 8},
    {'n_estimators': 100, 'max_depth': 4},
    {'n_estimators': 190, 'max_depth': 20},  # 80% признаков
    {'n_estimators': 100, 'max_depth': 4}  # 50% признаков
]

best_accuracy = 0
best_config = None

for config in configs:
    model = MyRandomForest(**config, random_state=42)
    model.fit(X_train.values, y_train.values)
    predict = model.predict(X_test.values)
    accuracy = accuracy_score(y_test, predict)
    
    print(f"Конфигурация {config}: {accuracy:.4f}")
    
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_config = config

print(f"Лучшая точность: {best_accuracy:.4f}")


single_tree = DecisionTreeClassifier(max_depth=20, criterion='entropy', random_state=42)
single_tree.fit(X_train, y_train)
single_predict = single_tree.predict(X_test)
single_accuracy = accuracy_score(y_test, single_predict)

print(f"Точность одиночного дерева: {single_accuracy:.4f}")
print(f"Улучшение: {best_accuracy - single_accuracy:.4f}")