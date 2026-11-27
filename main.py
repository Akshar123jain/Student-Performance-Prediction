
import joblib
import pandas as pd

# Load trained model
model = joblib.load("student_model.pkl")

print("=" * 40)
print(" STUDENT PERFORMANCE PREDICTION SYSTEM")
print("=" * 40)

while True:

    try:
        hours = float(input(
            "\nEnter student study hours (1-10): "
        ))

        if hours < 1 or hours > 10:
            print("Please enter hours between 1 and 10.")
            continue

        # Prepare input
        new_data = pd.DataFrame({
            "Study_Hours": [hours]
        })

        # Predict score
        prediction = model.predict(new_data)

        print("\nPrediction Result")
        print("-------------------------")
        print("Study Hours:", hours)
        print("Predicted Exam Score:",
              round(prediction[0], 2))

        break

    except ValueError:
        print("Please enter a valid number.")
