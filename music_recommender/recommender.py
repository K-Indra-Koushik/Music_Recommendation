import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

class MusicRecommender:
    def __init__(self, data_path='datasets/music_data.csv'):
        self.df = pd.read_csv(data_path)
        self.vectorizer = TfidfVectorizer()
        # Create a combined feature string for content-based filtering
        self.df['features'] = self.df['genre'] + " " + self.df['mood']
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['features'])

    def recommend(self, emotion, language=None, top_n=5):
        # Filter songs that match the emotion/mood
        mask = (self.df['mood'].str.lower() == emotion.lower())
        
        if language and language != "Any":
            mask &= (self.df['language'].str.lower() == language.lower())
            
        recommendations = self.df[mask]
        
        if recommendations.empty:
            # If no matches with language, try without language filter as fallback
            fallback_mask = (self.df['mood'].str.lower() == emotion.lower())
            recommendations = self.df[fallback_mask]
            
        if recommendations.empty:
            # Final fallback: random sample
            return self.df.sample(top_n)[['song', 'artist', 'genre', 'mood', 'language', 'link']].to_dict(orient='records')
            
        return recommendations.sample(min(len(recommendations), top_n))[['song', 'artist', 'genre', 'mood', 'language', 'link']].to_dict(orient='records')

if __name__ == "__main__":
    recommender = MusicRecommender()
    print(recommender.recommend("Happy"))
