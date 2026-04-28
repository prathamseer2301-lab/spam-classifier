# AI Spam Classifier

An AI-powered SMS spam classifier built with Python, scikit-learn, NLTK and Streamlit.

## Results
- Naive Bayes Accuracy: 97.85%
- SVM Accuracy: 98.92%

## Dataset
UCI SMS Spam Collection — 5,572 real SMS messages labelled as spam or ham.

## How it works
1. Text is cleaned and tokenised using NLTK
2. Messages are converted to numbers using TF-IDF vectorisation
3. Two models are trained — Naive Bayes and SVM
4. The Streamlit app lets users type any message and get an instant prediction

## Tech Stack
- Python 3.12, scikit-learn, NLTK, pandas, matplotlib, Streamlit

## How to run
streamlit run app.py

## Portfolio
Built as part of COS6031 Applied AI Professional module.
