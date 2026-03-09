import pandas as pd
import numpy as np
import joblib
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import os

# Download NLTK resources
nltk.download('stopwords')
nltk.download('wordnet')

class EmotionClassifier:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.vectorizer = TfidfVectorizer()
        self.model = None

    def preprocess_text(self, text):
        # Tokenization & Lowercasing
        tokens = nltk.word_tokenize(text.lower())
        # Stopword removal & Lemmatization
        cleaned_tokens = [self.lemmatizer.lemmatize(word) for word in tokens if word not in self.stop_words and word.isalnum()]
        return " ".join(cleaned_tokens)

    def train(self, data_path):
        df = pd.read_csv(data_path)
        df['processed_text'] = df['text_message'].apply(self.preprocess_text)
        
        X = self.vectorizer.fit_transform(df['processed_text'])
        y = df['emotion_label']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Hyperparameter tuning using GridSearchCV
        params = [
            {
                'model': [LogisticRegression(max_iter=1000)],
                'params': {'C': [0.1, 1, 10]}
            },
            {
                'model': [RandomForestClassifier()],
                'params': {'n_estimators': [50, 100], 'max_depth': [None, 10]}
            }
        ]
        
        best_model = None
        best_score = 0
        
        for entry in params:
            grid = GridSearchCV(entry['model'][0], entry['params'], cv=3)
            grid.fit(X_train, y_train)
            if grid.best_score_ > best_score:
                best_score = grid.best_score_
                best_model = grid.best_estimator_
        
        self.model = best_model
        print(f"Best Model Score: {best_score}")
        
        # Evaluation
        y_pred = self.model.predict(X_test)
        print("Model Evaluation:")
        print(classification_report(y_test, y_pred))
        
        # Save model and vectorizer
        os.makedirs('models', exist_ok=True)
        joblib.dump(self.model, 'models/emotion_model.pkl')
        joblib.dump(self.vectorizer, 'models/tfidf_vectorizer.pkl')
        print("Model and vectorizer saved to models/")

if __name__ == "__main__":
    # Ensure punkt is downloaded (often needed for tokenize)
    nltk.download('punkt')
    classifier = EmotionClassifier()
    classifier.train('datasets/emotion_data.csv')
