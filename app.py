import streamlit as st
import time
import io
import random

# ==========================================
# PAGE CONFIGURATION & THEME STYLING
# ==========================================
st.set_page_config(page_title="THE.AI - Developer Preview", page_icon="⚡", layout="centered")

# Initialize tracking sessions
if "loaded" not in st.session_state:
    st.session_state.loaded = False
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5-Second Splash Screen Sequence
if not st.session_state.loaded:
    st.markdown("<h1 style='text-align: center; font-size: 65px; color: #38BDF8; margin-top: 100px;'>THE.AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #94A3B8; font-weight: bold; letter-spacing: 2px;'>DEVELOPER PREVIEW MODE</p>", unsafe_allow_html=True)
    progress_bar = st.progress(0)
    for percent in range(100):
        time.sleep(0.02) 
        progress_bar.progress(percent + 1)
    st.session_state.loaded = True
    st.rerun()

# ==========================================
# SIDEBAR CONTROLS (PERSONAS & SETTINGS)
# ==========================================
with st.sidebar:
    st.header("⚡ THE.AI Control Panel")
    
    # Custom Profile Name Configuration
    user_name = st.text_input("👤 Your Profile Name", value="Developer")
    
    st.divider()
    
    # Advanced Model Selection Switcher
    selected_model = st.selectbox(
        "🧠 Core AI Engine",
        ["Local-Simulator-v1", "Mock-Reasoning-v2"]
    )
    
    # System Persona Rules 
    persona_choice = st.selectbox(
        "🎭 AI Persona Type",
        ["Standard Assistant", "Senior Software Developer", "Sarcastic Intellectual Mentor"]
    )
    
    # Response Randomness (Temperature) Slider
    ai_temperature = st.slider("🔥 Creativity Level (Temperature)", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
    
    st.divider()
    
    # Chat History Exporter Engine
    if st.session_state.messages:
        chat_transcript = ""
        for msg in st.session_state.messages:
            chat_transcript += f"### {msg['role'].upper()}:\n{msg['content']}\n\n"
        
        st.download_button(
            label="📥 Export Chat Log",
            data=io.BytesIO(chat_transcript.encode()),
            file_name="the_ai_transcript.md",
            mime="text/markdown"
        )
        
    # Reset Chat History Matrix
    if st.button("🗑️ Reset Chat Matrix", type="primary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ==========================================
# MAIN INTERFACE DISPLAY
# ==========================================
st.title("THE.AI")
st.caption(f"Engine: {selected_model} | Persona: {persona_choice} | Active User: {user_name}")

st.info("ℹ️ App running in Local Simulation Mode. No API key needed!")

# Quick Interaction Macros
st.write("✨ Quick Actions:")
col1, col2, col3 = st.columns(3)
quick_prompt = None
with col1:
    if st.button("💡 Brainstorm Ideas"):
        quick_prompt = "Give me 5 unique, high-potential viral startup app ideas combining AI with everyday life."
with col2:
    if st.button("💻 Optimize Code"):
        quick_prompt = "Explain how to optimize a nested Python loop layout to run at maximum efficiency."
with col3:
    if st.button("🔍 Explain Complex"):
        quick_prompt = "Explain how quantum computing logic works using a simple metaphor an 8-year-old would understand."

if quick_prompt:
    st.session_state.messages.append({"role": "user", "content": quick_prompt})

# Render Conversation Logs
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        st.caption(f"🔢 Characters: {len(message['content'])}")

# ==========================================
# SIMULATED RESPONSE ENGINE
# ==========================================
def generate_mock_response(user_text, persona):
    """Simulates realistic responses based on the selected persona."""
    responses = {
        "Standard Assistant": [
            f"I have received your request regarding '{user_text}'. As your standard technical companion, I'm analyzing the data patterns to provide a complete solution.",
            f"Processing complete! That is an interesting query. In a production environment, I would execute a full query search to answer this instantly."
        ],
        "Senior Software Developer": [
            f"Looking at your input: '{user_text}'. From an engineering perspective, this looks like an $O(N)$ time complexity problem. We should design a clean function to parse this layout.",
            "Code structure verified. Make sure to implement proper environment variables to secure your endpoints here!"
        ],
        "Sarcastic Intellectual Mentor": [
            f"Oh, you want to know about '{user_text}'? Fascinating. Truly groundbreaking stuff. Let me drop some brilliant knowledge on you once you plug in a real API key!",
            "I could answer that perfectly, but where is the fun in making it easy for you? Go ahead and ask me another one."
        ]
    }
    return random.choice(responses[persona])

# Input Field
prompt_container = st.chat_input("Ask THE.AI anything...")

if prompt_container:
    st.session_state.messages.append({"role": "user", "content": prompt_container})
    st.rerun()

# Run Simulated Execution Loop
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    latest_user_message = st.session_state.messages[-1]["content"]
    
    try:
        with St.spinner("THE.AI is simulating a response..."):
            time.sleep(1.5) # Simulates network lag
            mock_reply = generate_mock_response(latest_user_message, persona_choice)
            
        st.session_state.messages.append({"role": "assistant", "content": mock_reply})
        st.rerun()
        
    except Exception as run_err:
        st.error(f"Operational pipeline failure: {run_err}")
