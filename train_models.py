"""
Train and save breast cancer classification models
Student: M. AWAIS (F24607019, AI-24 A)
"""

import pickle
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

print("=" * 60)
print("BREAST CANCER CLASSIFICATION - MODEL TRAINING")
print("=" * 60)

# Load dataset
print("\n1. Loading dataset...")
data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
# Relabel: 0 = benign, 1 = malignant
df['target'] = 1 - data.target

print(f"   Dataset shape: {df.shape}")
print(f"   Features: {df.shape[1] - 1}")
print(f"   Samples: {df.shape[0]}")

# Split data
print("\n2. Splitting data...")
X = df.drop('target', axis=1)
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"   Training samples: {len(X_train)}")
print(f"   Testing samples: {len(X_test)}")

# Scale features
print("\n3. Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Save scaler
with open('models/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
print("   ✓ Scaler saved")

# Train models
print("\n4. Training models...")
print("-" * 60)

models = {
    'knn': KNeighborsClassifier(n_neighbors=5),
    'naive_bayes': GaussianNB(),
    'decision_tree': DecisionTreeClassifier(random_state=42, max_depth=10),
    'random_forest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
    'svm': SVC(kernel='rbf', random_state=42, probability=True)
}

results = {}

for name, model in models.items():
    print(f"\nTraining {name.upper()}...")
    
    # Train
    model.fit(X_train_scaled, y_train)
    
    # Predict
    y_pred = model.predict(X_test_scaled)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    results[name] = accuracy
    
    # Save model
    model_path = f'models/{name}.pkl'
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"   ✓ Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    print(f"   ✓ Model saved: {model_path}")

# Summary
print("\n" + "=" * 60)
print("TRAINING COMPLETE - SUMMARY")
print("=" * 60)
for name, accuracy in results.items():
    print(f"{name.upper():20s}: {accuracy*100:.2f}%")

print("\n✓ All models saved successfully in 'models/' directory")
print("✓ Ready to use in Flask application!")
