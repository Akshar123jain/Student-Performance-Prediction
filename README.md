# 🎓 Student Performance Prediction

## 📌 Project Overview
Student Performance Prediction is a Machine Learning project that predicts a student's exam score based on the number of hours they study.

The project uses Linear Regression to understand the relationship between study hours and exam scores. It also provides an interactive web interface using Streamlit.

## 🎯 Project Objectives
- Predict exam scores based on study hours.
- Understand the basic Machine Learning workflow.
- Train and evaluate a Linear Regression model.
- Display predictions through an interactive web application.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit

## 🤖 Machine Learning Algorithm
**Linear Regression**

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

## ✨ Key Features
- Study hours input using an interactive slider.
- Predicts student exam scores.
- Displays the student dataset.
- Visualizes the relationship between study hours and exam scores.
- Evaluates model performance using MAE and R² Score.

## 📂 Project Structure
```text
Student_Performance_Prediction/
│
├── app.py
├── model.py
├── main.py
├── student_data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/Akshar123jain/Student-Performance-Prediction.git
```

2. Open the project folder:
```bash
cd Student-Performance-Prediction
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Train the Machine Learning model:
```bash
python model.py
```

5. Run the Streamlit application:
```bash
streamlit run app.py
```

6. Open the local URL displayed in your terminal.

## 📊 Model Evaluation
The model is evaluated using:
- Mean Absolute Error (MAE)
- R² Score

## 🔮 Future Improvements
- Use a larger real-world student dataset.
- Include more student-related features.
- Compare different Machine Learning algorithms.
- Improve model performance and visualization.

## ⚠️ Dataset Note
This project currently uses a small sample dataset created for learning and demonstration purposes. Predictions should not be treated as validated real-world student performance estimates.

## 👩‍💻 Author
**Akshara Jain**

GitHub: https://github.com/Akshar123jain
