from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
import joblib
import nltk
from chatbot_engine.logic import ChatbotEngine
from music_recommender.recommender import MusicRecommender
from database.models import SessionLocal, ChatSession, init_db
from emotion_classifier.train_model import EmotionClassifier
import datetime

app = FastAPI()

# Initialize components
init_db()
classifier = EmotionClassifier()
# Load pre-trained models
classifier.model = joblib.load('models/emotion_model.pkl')
classifier.vectorizer = joblib.load('models/tfidf_vectorizer.pkl')

recommender = MusicRecommender()
engine_logic = ChatbotEngine(classifier, recommender)

class ChatRequest(BaseModel):
    message: str
    language: str = "Any"

class ChatResponse(BaseModel):
    response: str
    emotion: str
    recommendations: list

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    message = request.message
    language = request.language
    
    # Process through chatbot engine
    response_text, emotion, recommendations = engine_logic.get_response(message, language=language)
    
    # Log to database
    chat_entry = ChatSession(
        user_message=message,
        detected_emotion=emotion,
        timestamp=datetime.datetime.utcnow()
    )
    db.add(chat_entry)
    db.commit()
    
    return {
        "response": response_text,
        "emotion": emotion,
        "recommendations": recommendations
    }

@app.get("/analytics")
def get_analytics(db: Session = Depends(get_db)):
    history = db.query(ChatSession).all()
    # Simple aggregation for analytics
    emotion_counts = {}
    for entry in history:
        emotion_counts[entry.detected_emotion] = emotion_counts.get(entry.detected_emotion, 0) + 1
    
    return {
        "emotion_distribution": emotion_counts,
        "history": [{"message": h.user_message, "emotion": h.detected_emotion, "time": h.timestamp} for h in history]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
