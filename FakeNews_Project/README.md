🕵️‍♂️ Fake News Classifier with NLP

A Machine Learning application that classifies news articles as Fake or Real using Natural Language Processing (NLP).

📖 Project Overview

Fake news spreads rapidly in the digital era and can mislead users.
This project uses Natural Language Processing and Machine Learning to automatically detect fake news articles based on text patterns.

The system is trained on a large dataset of real and fake news articles and deployed using a Streamlit web application for real-time predictions.

🎯 Features

Text preprocessing (cleaning, stopword removal, lemmatization)

TF-IDF vectorization with unigrams & bigrams

Logistic Regression classification

Streamlit-based interactive web app

Pre-trained model loading using joblib

🛠️ Tech Stack

Programming Language: Python

Libraries: Pandas, NumPy

NLP: NLTK

Machine Learning: Scikit-learn

Deployment: Streamlit


📂 Project Structure

FakeNews_Project/
│
├── data/
│   ├── Fake.csv
│   └── True.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md


🚀 How to Run the Project Locally
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/Fake-News-Classifier.git
cd Fake-News-Classifier

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the Streamlit app
streamlit run app.py



📊 Model Performance
Metric	        Score
Accuracy	98.5%
Precision	98.2%
Recall	        98.7%

The model minimizes false negatives, reducing the risk of fake news being classified as real.


🔮 Future Enhancements

Use deep learning models (LSTM / BERT)

Add URL-based news scraping

Explain predictions using SHAP or LIME



👤 Author

Vedant Pawar
📍 India
💼 Aspiring Data Scientist



🤝 Contributions

Contributions are welcome.
Feel free to fork this repository and submit a pull request.


