# 🗣️ PersonaChat AI

PersonaChat is an interactive, multi-personality AI assistant built with Python and Streamlit. Powered by Google's Gemini 2.0 Flash model, this app allows users to chat with 20 distinct AI personalities—ranging from a Grumpy Fitness Coach to an Anxious Time Traveler.

All conversations are securely saved to a local MySQL database, allowing the AI to remember your past interactions and maintain the context of the conversation.

## ✨ Features

- **20 Unique Personalities:** System instructions dynamically alter the AI's tone, vocabulary, and behavior.
- **Persistent Memory:** Chat histories are saved to a MySQL database and reloaded instantly when switching characters.
- **Context-Aware Responses:** The AI remembers what you said earlier in the conversation.
- **Modern UI:** Built with Streamlit's native chat UI elements for a clean, messaging-app feel.

## 🛠️ Technology Stack

- **Frontend:** [Streamlit](https://streamlit.io/)
- **AI Model:** Google Gemini API (`google-genai` SDK)
- **Database:** MySQL (`mysql-connector-python`)

## 💻 Local Setup Instructions

### 1. Install Dependencies

Open your terminal and install the required Python libraries:

```bash
pip install streamlit google-genai mysql-connector-python


# Database Setup
CREATE DATABASE ai_assistant_db;
USE ai_assistant_db;

CREATE TABLE chat_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    personality VARCHAR(100),
    role VARCHAR(50),
    content TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

# Add Your Secrets
# .streamlit/secrets.toml
GEMINI_API_KEY = "your_google_ai_studio_api_key_here"
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your_mysql_password"
DB_NAME = "ai_assistant_db"

# Run the App
streamlit run app.py
```
