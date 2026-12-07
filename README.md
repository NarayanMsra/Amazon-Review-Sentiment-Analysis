# 🛒 Amazon Product Review Sentiment Analysis

A Machine Learning web application that analyzes Amazon product reviews and predicts whether a review expresses **Positive** or **Negative** sentiment.
The aim of the project is to analyze sentiment from Amazon reviews sourced from UCI Machine Learning Repository.

Dataset Link: [UCI Data](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)

## Live Demo

**Streamlit Application:**  
[Try the Sentiment Analyzer](https://narayanmsra-amazon-review-sentiment-analys-streamlit-app-bamn6a.streamlit.app/)

**Backend API:** Deployed using Render.

##  Project Overview

This project uses Machine Learning to classify Amazon product reviews.
The application processes user-submitted reviews, converts text into numerical features using TF-IDF, and predicts the sentiment.

## Technologies Used

- Python
- Scikit-learn
- NLTK
- TF-IDF Vectorization
- Logistic Regression
- Flask (REST API)
- Streamlit (Frontend)
- Joblib (Model Serialization)
- Render (Backend Deployment)
- Streamlit Community Cloud (Frontend Deployment)

## Machine Learning Workflow

1. Data Collection – Amazon labelled product reviews.
2. Text Preprocessing – Lowercasing, tokenization, stopword removal, and lemmatization.
3. Feature Extraction – TF-IDF Vectorization.
4. Model Training – Logistic Regression.
5. Model Evaluation – Training and testing model performance.
6. Deployment – Flask API hosted on Render and Streamlit application hosted on Streamlit Community Cloud.

## Project Structure

```text
Amazon-Review-Sentiment-Analysis/
│
├── app.py
├── streamlit_app.py
├── preprocess.py
├── logistic_model.joblib
├── vectorizer.joblib
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Amazon-Review-Sentiment-Analysis
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Flask backend:

```bash
python app.py
```

Start Streamlit frontend in another terminal:

```bash
streamlit run streamlit_app.py
```

## Project Goal

The goal of this project is to demonstrate how machine learning can be used to understand customer feedback and automate sentiment classification into Positive and Negative.

## Outcomes of this project:

- Machine Learning models like Naive Bayes and Logistic Regression was trained on the dataset.
- Flask framework was used as the backend and Streamlit was used for the frontend.
- The backend was deployed on ([render.com](https://render.com/)) and frontend was deployed on ([streamlit.io](https://streamlit.io/playground))
- Logistic Regression model achieved about 80% accuracy on training.

## Images

### Positive Review
<img width="823" height="586" alt="Positive_review" src="https://github.com/user-attachments/assets/bc56ba6d-d561-4d4e-a1c6-40f82675c049" />


### Negative Review
<img width="773" height="580" alt="Negative_review" src="https://github.com/user-attachments/assets/6c8321fe-7174-4049-88a6-0b511f02bf56" />

