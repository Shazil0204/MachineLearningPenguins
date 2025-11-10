import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Import dataset
print("Loading penguin dataset...")
data = sns.load_dataset("penguins")

# 2. Explore data
print("\n=== DATA EXPLORATION ===")
print("Dataset shape:", data.shape)
print("\nFirst 5 rows:")
print(data.head())
print("\nMissing values:")
print(data.isna().sum())
print("\nSpecies counts:")
print(data['species'].value_counts())

# 3. Clean data
print("\n=== DATA CLEANING ===")
# Remove missing values
data_clean = data.dropna()
print(f"Removed {len(data) - len(data_clean)} rows with missing values")

# Keep only relevant columns
data_clean = data_clean[['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex', 'species']]

# 4. One-hot encode categorical variables
print("\n=== ONE-HOT ENCODING ===")
data_encoded = pd.get_dummies(data_clean, columns=['sex'], drop_first=True)
print("Encoded sex column")

# 5. Split data
print("\n=== SPLITTING DATA ===")
X = data_encoded.drop('species', axis=1)
y = data_encoded['species']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
print(f"Training set: {len(X_train)} samples")
print(f"Test set: {len(X_test)} samples")

# 6. Train models
print("\n=== TRAINING MODELS ===")
# Decision Tree
dt_model = DecisionTreeClassifier(max_depth=3, random_state=42)
dt_model.fit(X_train, y_train)

# KNN
knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train, y_train)

# 7. Evaluate models
print("\n=== MODEL EVALUATION ===")
dt_pred = dt_model.predict(X_test)
knn_pred = knn_model.predict(X_test)

print("Decision Tree Accuracy:", round(accuracy_score(y_test, dt_pred), 3))
print("KNN Accuracy:", round(accuracy_score(y_test, knn_pred), 3))

print("\nDecision Tree Classification Report:")
print(classification_report(y_test, dt_pred))

# 8. Feature importance
print("\n=== FEATURE IMPORTANCE ===")
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': dt_model.feature_importances_
}).sort_values('importance', ascending=False)

print("Most important features:")
print(feature_importance)

print("\n=== ANALYSIS COMPLETE ===")
print("Check README.md for detailed answers to reflection questions.")