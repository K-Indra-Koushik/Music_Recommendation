class ChatbotEngine:
    def __init__(self, classifier, recommender):
        self.classifier = classifier
        self.recommender = recommender
        self.emotion_responses = {
            "Happy": "I'm so glad to hear that you're having a great day! Your positive energy is contagious.",
            "Sad": "I'm sorry to hear that you're feeling a bit down. Remember that it's okay to feel this way sometimes.",
            "Angry": "I understand that you're feeling frustrated or angry. It's important to let those feelings out.",
            "Neutral": "It sounds like a steady, calm day for you. Sometimes a peaceful moment is exactly what we need.",
            "Excited": "That's wonderful! I can feel your excitement through your words.",
            "Anxious": "I'm sorry you're feeling anxious. Take a deep breath; I'm here to help you relax.",
            "Relaxed": "It's great that you're feeling relaxed. Enjoy this peaceful state!"
        }

    def get_response(self, user_text, language=None):
        # 1. Preprocess and Classify Emotion
        processed_text = self.classifier.preprocess_text(user_text)
        prediction = self.classifier.model.predict(self.classifier.vectorizer.transform([processed_text]))[0]
        
        # 2. Get Empathetic Response
        response_intro = self.emotion_responses.get(prediction, "I hear you.")
        response_text = f"{response_intro} Listening to some music might help match or improve your mood."
        
        # 3. Get Recommendations
        recommendations = self.recommender.recommend(prediction, language=language)
        
        return response_text, prediction, recommendations
