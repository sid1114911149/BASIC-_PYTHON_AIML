
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, mean_squared_error
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LinearRegression

iris = load_iris()

print("Total samples:", iris.data.shape[0])
print("Number of features:", iris.data.shape[1])
print("Target classes:", iris.target_names)

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target
print("\nFirst 5 rows of the dataset:")
print(df.head())


X = iris.data      
y_class = iris.target
y_reg = df['petal length (cm)']  

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_class, test_size=0.2, random_state=42
)

Xr_train, Xr_test, yr_train, yr_test = train_test_split(
    X_scaled, y_reg, test_size=0.2, random_state=42
)

dt = DecisionTreeClassifier(criterion='gini', max_depth=3, random_state=42)
dt.fit(X_train, y_train)


knn_models = {}
for k in [3, 5, 7]:
    knn = KNeighborsClassifier(n_neighbors=k, metric='minkowski')
    knn.fit(X_train, y_train)
    knn_models[k] = knn


lr = LinearRegression()
lr.fit(Xr_train, yr_train)


y_pred_dt = dt.predict(X_test)
acc_dt = accuracy_score(y_test, y_pred_dt)
cm_dt = confusion_matrix(y_test, y_pred_dt)

print("\nDecision Tree Classifier")
print("------------------------")
print("Accuracy:", acc_dt)
print("Confusion Matrix:\n", cm_dt)


for k, model in knn_models.items():
    y_pred_knn = model.predict(X_test)
    acc_knn = accuracy_score(y_test, y_pred_knn)
    cm_knn = confusion_matrix(y_test, y_pred_knn)
    print(f"\nKNN (k={k})")
    print("Accuracy:", acc_knn)
    print("Confusion Matrix:\n", cm_knn)

yr_pred = lr.predict(Xr_test)
mse_lr = mean_squared_error(yr_test, yr_pred)
print("\nLinear Regression")
print("-----------------")
print("Mean Squared Error:", mse_lr)

new_sample = np.array([[5.1, 3.5, 1.4, 0.2]])  
new_sample_scaled = scaler.transform(new_sample)


pred_dt = dt.predict(new_sample_scaled)[0]
pred_knn = knn_models[5].predict(new_sample_scaled)[0]
pred_lr = lr.predict(new_sample_scaled)[0]

print("\nPredictions for new sample [5.1, 3.5, 1.4, 0.2]:")
print("Decision Tree class:", iris.target_names[pred_dt])
print("KNN class (k=5):", iris.target_names[pred_knn])
print("Linear Regression petal length prediction:", round(pred_lr, 2))


print("\nModel Comparison Summary:")
print(f"Decision Tree Accuracy: {acc_dt:.2f}")
for k, model in knn_models.items():
    print(f"KNN (k={k}) Accuracy: {accuracy_score(y_test, model.predict(X_test)):.2f}")
print(f"Linear Regression MSE: {mse_lr:.2f}")