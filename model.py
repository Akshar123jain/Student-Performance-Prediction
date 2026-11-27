
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load dataset
data = pd.read_csv("student_data.csv")

print("Dataset loaded successfully!")
print(data.head())

# 2. Separate input and output
X = data[["Study_Hours"]]
y = data["Exam_Score"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 4. Create ML model
model = LinearRegression()

# 5. Train the model
model.fit(X_train, y_train)

print("\nModel training completed!")

# 6. Test the model
predictions = model.predict(X_test)

# 7. Evaluate the model
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation")
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 2))

# 8. Save trained model
joblib.dump(model, "student_model.pkl")

print("\nModel saved successfully!")
