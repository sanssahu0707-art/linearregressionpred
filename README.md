# Hospital Admission & Bed Occupancy Prediction

This project is a mini machine learning prototype that uses Linear Regression to predict:

- Hospital Admissions
- Bed Occupancy

based on:
- Year
- Month

The system is developed using Python, FastAPI, Scikit-learn, HTML, CSS, and JavaScript.

---

## Features

- Predicts hospital admissions
- Predicts hospital bed occupancy
- Simple and interactive frontend
- FastAPI backend integration
- Machine Learning based prediction system
- Real-time prediction output

---

## Technologies Used

- Python
- FastAPI
- NumPy
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS
- JavaScript

---

## Project Structure

```plaintext
project/
│
├── main.py
├── admission_model.pkl
├── bed_model.pkl
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
├── dataset.csv
└── requirements.txt
```

---

## How It Works

1. User enters:
   - Year
   - Month

2. Frontend sends the input data to the FastAPI backend.

3. Linear Regression models process the input.

4. The system returns:
   - Predicted Admissions
   - Predicted Bed Occupancy

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/repository-name.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI server:

```bash
uvicorn main:app --reload
```

Open in browser:

```plaintext
http://127.0.0.1:8000
```

---

## Future Improvements

- Improve prediction accuracy
- Add data visualization
- Use advanced ML algorithms
- Deploy the application online
- Add database integration

---

## Author

Developed by Sanskriti Sahu.
