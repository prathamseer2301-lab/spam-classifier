import streamlit as st
import pickle
import re
from nltk.corpus import stopwords
import nltk

nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Load model and vectorizer
with open('spam_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return ' '.join(words)

# App layout
st.title("AI Spam Classifier")
st.write("Type a message below to check if it is spam or not.")

user_input = st.text_area("Enter your message here:", height=150)

if st.button("Check Message"):
    if user_input.strip() == "":
        st.warning("Please enter a message first!")
    else:
        cleaned = clean_text(user_input)
        vectorized = vectorizer.transform([cleaned])
        result = model.predict(vectorized)[0]
        
        if result == 1:
            st.error("SPAM - This message looks like spam!")
        else:
            st.success("HAM - This message looks normal!")