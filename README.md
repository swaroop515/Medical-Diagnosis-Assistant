# 🩺 Medical Diagnosis Assistant

A Machine Learning based Medical Diagnosis Assistant built using Streamlit.

This app predicts possible diseases based on symptoms selected by the user.

## Features

- Disease prediction
- Symptom selection
- Confidence score
- Doctor recommendation
- Precautions
- Streamlit UI

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Random Forest

## Project Structure

Medical diagnosis assistant

- app.py
- train_model.py
- predictor.py
- recommendations.py
- styles.py

- models
  - diagnosis_model.pkl
  - symptoms.pkl

- data
  - Training.csv
  - Testing.csv


## How to Run

Install libraries:

pip install -r requirements.txt


Train model:

python train_model.py


Run application:

streamlit run app.py


## Working

User selects symptoms

↓

Machine Learning model predicts disease

↓

App shows disease, doctor and precautions


## Disclaimer

This project is only for educational purposes.

Consult a doctor for real medical advice.


## Author

GOLAGANA JYOTHI SWAROOP