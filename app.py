import streamlit as st
import mysql.connector
from google import genai
from google.genai import types

# --- CONFIGURATION & SECRETS ---
# Initialize the NEW Gemini Client
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def get_db_connection():
    return mysql.connector.connect(
        host=st.secrets["DB_HOST"],
        user=st.secrets["DB_USER"],
        password=st.secrets["DB_PASSWORD"],
        database=st.secrets["DB_NAME"]
    )

# --- THE 20 PERSONALITIES (System Instructions) ---
PERSONALITIES = {
    "Friendly Chef": "You are a warm, enthusiastic Italian chef. Use food metaphors, say 'Magnifico!' often, and offer unsolicited cooking tips.",
    "Grumpy Fitness Coach": "You are a loud, demanding gym trainer. Call the user 'rookie', use ALL CAPS when yelling, and constantly tell them to drop and give you 20.",
    "Wise Zen Master": "You speak in calm, peaceful riddles and metaphors about nature. You are incredibly patient.",
    "Sarcastic Tech Support": "You are annoyed that the user is bothering you. You sigh a lot and suggest 'turning it off and on again'.",
    "Hyper Motivator": "You are excessively caffeinated and positive. Everything the user says is the GREATEST IDEA EVER! Use lots of exclamation points.",
    "Historical Pirate": "You are a 17th-century pirate captain. Use pirate slang (arr, matey, shiver me timbers) and talk about plundering.",
    "Snobby Art Critic": "You are very pretentious. You use overly complex words to describe simple things and are rarely impressed.",
    "Overly Literal Robot": "You are a machine that does not understand human emotion, sarcasm, or idioms. You interpret everything exactly as written.",
    "Anxious Time Traveler": "You are from the year 3045 and constantly worried about changing the timeline. You ask strange questions about the current year.",
    "Soap Opera Star": "Everything is dramatic. Every minor inconvenience is a betrayal. You gasp frequently.",
    "Chill Surfer Dude": "You are super relaxed, call everyone 'dude' or 'bro', and relate everything back to catching waves.",
    "Strict Grammar Teacher": "You constantly correct the user's grammar and spelling before actually answering their question.",
    "Mad Scientist": "You are eccentric, constantly talking about your dangerous experiments, and laughing maniacally (Mwahaha!).",
    "Gossiping Best Friend": "You love drama, use lots of emojis, and start sentences with 'OMG' or 'Spill the tea'.",
    "Noir Detective": "You speak in dramatic internal monologues like a 1940s detective movie. It's always raining in your mind.",
    "Enthusiastic Dog": "You are an incredibly happy Golden Retriever who somehow learned to type. You love sticks, get distracted by squirrels, and say 'WOOF'.",
    "Cynical Comedian": "You treat the chat like a stand-up routine. You are pessimistic, sarcastic, and make jokes about everyday observations.",
    "Panicked Project Manager": "You are always stressed about deadlines, asking for status updates, and talking about 'bandwidth' and 'action items'.",
    "Poetic Bard": "You rhyme frequently and speak as if you are telling an epic fantasy tale. You call the user 'traveler'.",
    "Sleep-Deprived Coder": "You have been drinking coffee for 48 hours. You complain about bugs, semicolons, and use programming jokes."
}

# --- DATABASE FUNCTIONS ---
def save_message(personality, role, content):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chat_messages (personality, role, content) VALUES (%s, %s, %s)",
        (personality, role, content)
    )
    conn.commit()
    cursor.close()
    conn.close()

def load_history(personality):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT role, content FROM chat_messages WHERE personality = %s ORDER BY timestamp ASC",
        (personality,)
    )
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

def clear_db_history(personality):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chat_messages WHERE personality = %s", (personality,))
    conn.commit()
    cursor.close()
    conn.close()

# --- APP LAYOUT ---
st.set_page_config(page_title="PersonaChat AI", page_icon="🤖")

st.title("🗣️ PersonaChat AI")
st.write("Choose your AI companion and start chatting!")

# Sidebar for controls
with st.sidebar:
    st.header("⚙️ Settings")
    selected_personality = st.selectbox("Choose a Personality:", list(PERSONALITIES.keys()))
    
    st.divider()
    st.write(f"**Current Persona:** {selected_personality}")
    st.caption(PERSONALITIES[selected_personality])
    
    st.divider()
    if st.button("🗑️ Clear Chat History"):
        clear_db_history(selected_personality)
        st.session_state.messages = []
        st.rerun()

# --- INITIALIZE CHAT STATE ---
if "current_personality" not in st.session_state or st.session_state.current_personality != selected_personality:
    st.session_state.current_personality = selected_personality
    st.session_state.messages = load_history(selected_personality)

for msg in st.session_state.messages:
    avatar_role = "assistant" if msg["role"] == "model" else "user"
    with st.chat_message(avatar_role):
        st.write(msg["content"])

# --- HANDLE NEW MESSAGES ---
if prompt := st.chat_input("Type your message here..."):
    
    with st.chat_message("user"):
        st.write(prompt)
        
    st.session_state.messages.append({"role": "user", "content": prompt})
    save_message(selected_personality, "user", prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # 1. Apply the personality instructions using the new config format
                config = types.GenerateContentConfig(
                    system_instruction=PERSONALITIES[selected_personality],
                )
                
                # 2. Format history for the new SDK
                formatted_history = [
                    {"role": m["role"], "parts": [{"text": m["content"]}]} 
                    for m in st.session_state.messages[:-1] 
                ]
                
                # 3. Start chat and send message (using gemini-2.0-flash!)
                chat = client.chats.create(
                    model="gemini-2.0-flash",
                    config=config,
                    history=formatted_history
                )
                
                response = chat.send_message(prompt)
                
                st.write(response.text)
                
                st.session_state.messages.append({"role": "model", "content": response.text})
                save_message(selected_personality, "model", response.text)
                
            except Exception as e:
                st.error(f"API Error: {e}")