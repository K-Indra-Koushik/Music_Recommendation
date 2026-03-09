# EmoTune: AI Emotion Music Chatbot

EmoTune is a complete AI-powered system that detects user emotions from text conversations and recommends personalized music to match or improve their mood.

## 🚀 Features
- **Emotion Recognition**: Classifies text into 7 emotions (Happy, Sad, Angry, Relaxed, Excited, Anxious, Neutral) using a TF-IDF + Logistic Regression pipeline.
- **Music Recommendations**: Content-based filtering logic recommends songs based on detected mood.
- **Interactive Chatbot**: Empathetic conversational interface built with Streamlit.
- **Analytics Dashboard**: Visualize mood trends and emotion distribution over time.
- **FastAPI Backend**: Robust API with SQLite persistent storage for chat history.

## 🛠️ Tech Stack
- **Frontend**: Streamlit, Plotly
- **Backend**: FastAPI, SQLAlchemy (SQLite)
- **AI/NLP**: Scikit-Learn, NLTK, Joblib
- **Language**: Python 3.9+

## 📦 Installation & Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Synthetic Data & Train Model**:
   ```bash
   python datasets/generate_data.py
   python emotion_classifier/train_model.py
   ```

3. **Run the Backend**:
   ```bash
   # In one terminal
   uvicorn backend.main:app --reload --port 8000
   ```

4. **Run the Frontend**:
   ```bash
   # In another terminal
   streamlit run frontend/app.py
   ```

## 📂 Project Structure
```
├── backend/             # FastAPI server logic
├── frontend/            # Streamlit UI & Dashboard
├── models/              # Trained ML models
├── datasets/            # Data generation & CSVs
├── chatbot_engine/      # Conversational logic
├── emotion_classifier/  # ML pipeline & training
├── music_recommender/   # Recommendation logic
├── database/            # SQLite models & DB file
├── requirements.txt
└── README.md
```
