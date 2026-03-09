import pandas as pd
import os

def create_emotion_dataset():
    data = {
        'text_message': [
            "I am so happy today!", "I feel great about this.", "This is a wonderful day.", "I love this!", "Feeling very happy and energetic.",
            "I am feeling very sad.", "I feel down and lonely.", "This is so heartbreaking.", "I'm crying and feel miserable.", "I feel so depressed.",
            "I am so angry right now!", "This makes me so mad.", "I'm furious about what happened.", "I hate this situation!", "I'm very annoyed.",
            "I'm feeling very relaxed.", "This is so peaceful.", "I feel calm and steady.", "I'm at ease.", "A very chill day.",
            "I am excited for the trip!", "I can't wait to see you!", "This is so thrilling!", "I'm pumped for the game!", "So much energy and excitement!",
            "I feel very anxious about the exam.", "I'm worried about the future.", "This is very stressful.", "I'm feeling uneasy.", "I'm so nervous.",
            "The weather is okay.", "I'm just sitting here.", "Nothing much happening.", "It's an ordinary day.", "I have no strong feelings."
        ],
        'emotion_label': [
            "Happy", "Happy", "Happy", "Happy", "Happy",
            "Sad", "Sad", "Sad", "Sad", "Sad",
            "Angry", "Angry", "Angry", "Angry", "Angry",
            "Relaxed", "Relaxed", "Relaxed", "Relaxed", "Relaxed",
            "Excited", "Excited", "Excited", "Excited", "Excited",
            "Anxious", "Anxious", "Anxious", "Anxious", "Anxious",
            "Neutral", "Neutral", "Neutral", "Neutral", "Neutral"
        ]
    }
    df = pd.DataFrame(data)
    os.makedirs('datasets', exist_ok=True)
    df.to_csv('datasets/emotion_data.csv', index=False)
    print("Emotion dataset created at datasets/emotion_data.csv")

def create_music_dataset():
    data = {
        'song': [
            "Sunshine", "Happy Beats", "Joyful Night", "Summer Vibe", "Golden Hour",
            "Quiet Storm", "Lonely Road", "Rainy Window", "Soft Heart", "Deep Silence",
            "Rock Out", "Heavy Metal", "Fast Lane", "Anger Management", "Break the Wall",
            "Ocean Breeze", "Forest Path", "Zen Garden", "Quiet Mind", "Flowing River",
            "Party Time", "Electric Dream", "High Energy", "Dance Floor", "Neon Lights",
            "Calm Down", "Safe Space", "Breathe Deep", "Focus Mode", "Gentle Rain",
            "City Streets", "Morning Coffee", "Bus Ride", "Walking Fast", "Steady Beat"
        ],
        'artist': [
            "Artist A", "Artist B", "Artist C", "Artist D", "Artist E",
            "Artist F", "Artist G", "Artist H", "Artist I", "Artist J",
            "Artist K", "Artist L", "Artist M", "Artist N", "Artist O",
            "Artist P", "Artist Q", "Artist R", "Artist S", "Artist T",
            "Artist U", "Artist V", "Artist W", "Artist X", "Artist Y",
            "Artist Z", "Artist AA", "Artist BB", "Artist CC", "Artist DD",
            "Artist EE", "Artist FF", "Artist GG", "Artist HH", "Artist II"
        ],
        'genre': [
            "Pop", "Pop", "Pop", "Pop", "Acoustic",
            "Blues", "Indie", "Lofi", "Ambient", "Classical",
            "Hard Rock", "Metal", "Rock", "Alternative", "Metal",
            "Instrumental", "Nature", "New Age", "Zen", "Ambient",
            "EDM", "Techno", "Electro", "Dance", "House",
            "Meditation", "Piano", "Peaceful", "Minimal", "Jazz",
            "Lofi", "Jazz", "Ambient", "Pop", "Soul"
        ],
        'mood': [
            "Happy", "Happy", "Happy", "Happy", "Happy",
            "Sad", "Sad", "Sad", "Sad", "Sad",
            "Angry", "Angry", "Angry", "Angry", "Angry",
            "Relaxed", "Relaxed", "Relaxed", "Relaxed", "Relaxed",
            "Excited", "Excited", "Excited", "Excited", "Excited",
            "Anxious", "Anxious", "Anxious", "Anxious", "Anxious",
            "Neutral", "Neutral", "Neutral", "Neutral", "Neutral"
        ],
        'language': [
            "English", "Hindi", "English", "Spanish", "English",
            "English", "Hindi", "English", "Hindi", "Spanish",
            "English", "English", "Spanish", "Hindi", "English",
            "Instrumental", "Instrumental", "Instrumental", "Instrumental", "Instrumental",
            "English", "English", "English", "Spanish", "English",
            "English", "Hindi", "Spanish", "English", "English",
            "English", "Hindi", "Spanish", "English", "English"
        ],
        'link': [f"https://www.youtube.com/results?search_query=song+{i}" for i in range(35)],
        'energy_level': [
            0.8, 0.9, 0.7, 0.85, 0.6,
            0.3, 0.2, 0.4, 0.35, 0.1,
            0.9, 0.95, 0.85, 0.8, 0.9,
            0.2, 0.3, 0.1, 0.2, 0.25,
            0.9, 0.95, 0.85, 0.9, 0.88,
            0.4, 0.3, 0.2, 0.5, 0.45,
            0.5, 0.6, 0.4, 0.7, 0.5
        ]
    }
    df = pd.DataFrame(data)
    df.to_csv('datasets/music_data.csv', index=False)
    print("Music dataset updated with language and links at datasets/music_data.csv")

if __name__ == "__main__":
    create_emotion_dataset()
    create_music_dataset()
