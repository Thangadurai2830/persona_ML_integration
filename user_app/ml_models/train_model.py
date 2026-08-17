import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Step 1: Load the dataset
df = pd.read_csv("Mall_Customers.csv")

# Step 2: Drop unnecessary columns
df = df.drop('CustomerID', axis=1)

# Step 3: Encode the 'Gender' column (Male → 1, Female → 0)
le = LabelEncoder()
df['Gender'] = le.fit_transform(df['Gender'])

# Step 4: Define input features
X = df[['Age', 'Gender', 'Annual Income (k$)', 'Spending Score (1-100)']]

# Step 5: Apply KMeans clustering to label the data
kmeans = KMeans(n_clusters=5, random_state=42)
df['Cluster'] = kmeans.fit_predict(X)

# ✅ Save the KMeans model
joblib.dump(kmeans, 'kmeans_model.pkl')

# Step 6: Prepare data for classification
y = df['Cluster']  # Target is the cluster

# Split into train/test for classification model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 7: Train a Random Forest Classifier
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# ✅ Save the Random Forest model
joblib.dump(clf, 'random_forest_model.pkl')

# Step 8: Test the classifier
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# Final Output
print(f"✅ Random Forest Classifier Accuracy: {accuracy * 100:.2f}%")
print("✅ Models trained and saved successfully.")
