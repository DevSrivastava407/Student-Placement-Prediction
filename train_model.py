# Import pandas library
import pandas as pd

# Import LabelEncoder
from sklearn.preprocessing import LabelEncoder

# Import train_test_split
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("datasets/student_placement_dataset.csv")

# Show first 5 rows
print("\nFirst 5 Rows\n")
print(df.head())

# Create LabelEncoder object
encoder = LabelEncoder()

# Convert categorical columns into numbers
df["Internship"] = encoder.fit_transform(df["Internship"])
df["Placement"] = encoder.fit_transform(df["Placement"])

# Separate features and target
X = df.drop("Placement", axis=1)
y = df["Placement"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Print shapes
print("\nTraining Shape :", X_train.shape)
print("Testing Shape  :", X_test.shape)

# Import Random Forest Classifier
from sklearn.ensemble import RandomForestClassifier

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# Predict on test data
y_pred = model.predict(X_test)

print("\nPrediction Completed!")

# Import accuracy score
from sklearn.metrics import accuracy_score

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy :", round(accuracy * 100, 2), "%")

# Import confusion matrix
from sklearn.metrics import confusion_matrix

# Calculate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix\n")
print(cm)

# Import classification report
from sklearn.metrics import classification_report

# Print report
print("\nClassification Report\n")
print(classification_report(y_test, y_pred))

# Import joblib
import joblib

# Save trained model
joblib.dump(model, "models/random_forest_model.pkl")

print("\nModel Saved Successfully!")

# Predict probability

probability = model.predict_proba(X_test)

print("\nFirst 5 Prediction Probabilities\n")

print(probability[:5])

joblib.dump(model, "models/random_forest_model.pkl")

print("Model Saved Successfully!")