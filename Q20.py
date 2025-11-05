""" Q20. Using Scikit-learn, load a sample dataset (e.g., Iris), split it into training and testing sets, train a simple Logistic Regression model, and report accuracy."""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
import numpy as np

# Load dataset
iris = load_iris()
X, y = iris.data, iris.target

# Train/test split (stratify for class balance)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scale features (good practice for LR)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s  = scaler.transform(X_test)

# Train Logistic Regression
clf = LogisticRegression(max_iter=1000, multi_class='auto')  # lbfgs default ok
clf.fit(X_train_s, y_train)

# Evaluate
y_pred = clf.predict(X_test_s)
acc = accuracy_score(y_test, y_pred)

print(f"Test Accuracy: {acc:.3f}")
