import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Load dataset
data = pd.read_csv("Book_4_converted.csv")

print("Script started...")

# Clean column names
data.columns = data.columns.str.strip()

# Features and target
X = data[['Year', 'Month']]
y = data['Add_sion']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predictions on test data
y_pred = model.predict(X_test)

# Error
error = mean_absolute_error(y_test, y_pred)
print("Error:", error)

# Save model
joblib.dump(model, 'admission_model.pkl')

# New prediction data
new_data = pd.DataFrame({
    'Year': [2025],
    'Month': [6]
})

# Predict
prediction = model.predict(new_data)

print("Prediction:", prediction)
print("Model training completed successfully!")
print("Model saved as admission_model.pkl")