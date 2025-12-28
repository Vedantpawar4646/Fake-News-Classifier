import streamlit as st
import joblib
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Load the saved model and vectorizer
model = joblib.load("notebooks/model.pkl")
vectorizer = joblib.load(r"notebooks\vectorizer.pkl")


# Define the same cleaning function (must match training!)
lemmatizer = WordNetLemmatizer()
# Note: In production, you'd load stopwords once, not every request
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

# Streamlit UI
st.title("🕵️‍♂️ Fake News Detector")
st.write("Enter a news article below to check if it's likely Real or Fake.")

user_input = st.text_area("Paste News Text Here:")

if st.button('Analyze'):
    if user_input:
        # 1. Clean
        cleaned_input = clean_text(user_input)
        # 2. Vectorize
        vec_input = vectorizer.transform([cleaned_input])
        # 3. Predict
        prediction = model.predict(vec_input)
        
        if prediction[0] == 1:
            st.error("🚨 Warning: This looks like FAKE News!")
        else:
            st.success("✅ This looks like REAL News.")
    else:
        st.warning("Please enter some text.")   