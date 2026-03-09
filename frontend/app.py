import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(page_title="EmoTune - AI Emotion Music Bott", layout="wide")

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #ff4b2b 0%, #ff416c 100%);
        color: white;
        border: none;
    }
    .chat-message {
        padding: 1.5rem; border-radius: 0.5rem; margin-bottom: 1rem; display: flex
    }
    .chat-message.user {
        background-color: #2b313e
    }
    .chat-message.bot {
        background-color: #475063
    }
    </style>
    """, unsafe_allow_html=True)

# Navigation
st.sidebar.title("🎵 EmoTune")
page = st.sidebar.radio("Navigate", ["Chatbot", "Emotion Analytics"])

# Language Preference
st.sidebar.subheader("Preferences")
language = st.sidebar.selectbox("Preferred Song Language", ["Any", "English", "Hindi", "Spanish", "Instrumental"])

BACKEND_URL = "http://localhost:8000"

if page == "Chatbot":
    st.title("💬 Chat with EmoTune")
    st.write(f"How are you feeling today? I'll recommend some **{language if language != 'Any' else ''}** music to match your mood.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Tell me how you feel..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        try:
            response = requests.post(f"{BACKEND_URL}/chat", json={"message": prompt, "language": language})
            if response.status_code == 200:
                data = response.json()
                bot_response = data["response"]
                emotion = data["emotion"]
                recommendations = data["recommendations"]

                full_response = f"**Detected Emotion: {emotion}**\n\n{bot_response}\n\n"
                full_response += "### 🎵 Your Recommendations:\n"
                for song in recommendations:
                    full_response += f"- **[{song['song']}]({song['link']})** by *{song['artist']}* ({song['genre']}, {song['language']})\n"

                with st.chat_message("assistant"):
                    st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            else:
                st.error("Error communicating with backend. Make sure the server is running.")
        except Exception as e:
            st.error(f"Error: {e}")

elif page == "Emotion Analytics":
    st.title("📊 Emotion Analytics Dashboard")
    
    try:
        response = requests.get(f"{BACKEND_URL}/analytics")
        if response.status_code == 200:
            data = response.json()
            dist = data["emotion_distribution"]
            history = data["history"]

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Emotion Distribution")
                if dist:
                    df_dist = pd.DataFrame(list(dist.items()), columns=["Emotion", "Count"])
                    fig = px.pie(df_dist, values="Count", names="Emotion", hole=0.3, 
                                 color_discrete_sequence=px.colors.sequential.RdBu)
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.write("No data yet.")

            with col2:
                st.subheader("Mood Trends")
                if history:
                    df_hist = pd.DataFrame(history)
                    df_hist['time'] = pd.to_datetime(df_hist['time'])
                    df_hist = df_hist.sort_values('time')
                    fig = px.line(df_hist, x="time", y="emotion", markers=True, 
                                 title="Mood Over Time")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.write("No data yet.")

            st.subheader("Recent Conversations")
            if history:
                st.table(df_hist[["time", "message", "emotion"]].tail(10))
            else:
                st.write("No conversations recorded yet.")

        else:
            st.error("Could not fetch analytics.")
    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
