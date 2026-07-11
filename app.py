import streamlit as st
import time
import io
import random
import json

# ==========================================
# PAGE CONFIGURATION & THEME STYLING
# ==========================================
st.set_page_config(page_title="THE.AI - Ultra Edition", page_icon="🚀", layout="centered")

# Initialize critical tracking sessions
if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()
if "loaded" not in st.session_state:
    st.session_state.loaded = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None
if "user_notes" not in st.session_state:
    st.session_state.user_notes = {"admin": "Admin blueprints...", "guest": "Guest ideas..."}

# Feature 11: Multi-language Greeting System
greetings = ["¡Hola!", "Bonjour !", "Hello!", "こんにちは!", "안녕하세요!", "Olá!", "Namaste!"]
if "greeting" not in st.session_state:
    st.session_state.greeting = random.choice(greetings)

# 5-Second Splash Screen Sequence
if not st.session_state.loaded:
    st.markdown("<h1 style='text-align: center; font-size: 65px; color: #38BDF8; margin-top: 100px;'>THE.AI</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; color: #A7F3D0; font-weight: bold; letter-spacing: 2px;'>{st.session_state.greeting} WELCOME TO ULTRA MODE</p>", unsafe_allow_html=True)
    progress_bar = st.progress(0)
    for percent in range(100):
        time.sleep(0.01) 
        progress_bar.progress(percent + 1)
    st.session_state.loaded = True
    st.rerun()

# ==========================================
# FEATURE: SECURE LOGIN GATEWAY
# ==========================================
if not st.session_state.logged_in:
    st.markdown("<h2 style='text-align: center;'>🔐 Access Gateway</h2>", unsafe_allow_html=True)
    st.write("Please sign in with one of the developer preview accounts:")
    
    # Showcase credentials clearly for previewers
    st.info("💡 **Demo Credentials:**\n* Username: `admin` | Password: `password123` (Full Access)\n* Username: `guest` | Password: `welcome` (Standard Access)")
    
    login_username = st.text_input("Username")
    login_password = st.text_input("Password", type="password")
    
    if st.button("Authenticate", type="primary", use_container_width=True):
        # Simulated User Database Check
        if login_username == "admin" and login_password == "password123":
            st.session_state.logged_in = True
            st.session_state.current_user = "admin"
            st.success("Authentication successful! Loading main console...")
            time.sleep(1)
            st.rerun()
        elif login_username == "guest" and login_password == "welcome":
            st.session_state.logged_in = True
            st.session_state.current_user = "guest"
            st.success("Authentication successful! Loading guest console...")
            time.sleep(1)
            st.rerun()
        else:
            st.error("Invalid credentials. Please verify username and password entries.")
            
    st.stop() # Stops execution here so unauthenticated users can't see the app below

# ==========================================
# SIDEBAR CONTROLS (PACKED WITH FEATURES)
# ==========================================
with st.sidebar:
    st.header("⚡ THE.AI Control Panel")
    
    # Display Active User Identity
    st.write(f"🟢 Authenticated as: **{st.session_state.current_user.upper()}**")
    if st.button("🔒 Log Out", type="secondary"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()
        
    st.divider()
    
    # Feature 1: Avatar & Profile Customization
    user_name = st.text_input("👤 Profile Display Name", value=st.session_state.current_user.capitalize())
    user_avatar = st.selectbox("🎭 Choose Your Avatar Icon", ["🧑‍💻", "🤖", "🥷", "👨‍🚀", "🦊"])
    
    st.divider()
    
    # Core Dropdowns & Feature 3: Coding Language Scope
    selected_model = st.selectbox("🧠 Core AI Engine", ["Local-Simulator-v1", "Mock-Reasoning-v2"])
    persona_choice = st.selectbox("🎭 AI Persona Type", ["Standard Assistant", "Senior Software Developer", "Sarcastic Intellectual Mentor"])
    target_lang = st.selectbox("💻 Target Language (For Dev Persona)", ["Python", "JavaScript", "C++", "HTML/CSS"])
    
    # Feature 2 & 5: Speed & Temperature Sliders
    ai_temperature = st.slider("🔥 Creativity Level (Temperature)", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
    type_speed = st.slider("⚡ Text Typewriter Speed", min_value=0.01, max_value=0.1, value=0.03, step=0.01)
    
    # Feature 12: UI Typography Sizing
    font_size = st.slider("🔤 Chat Font Size (px)", min_value=14, max_value=24, value=16)
    
    # Feature 9: Dynamic Mood Logic
    if ai_temperature < 0.5:
        ai_mood = "🎯 Highly Logical & Strict"
    elif ai_temperature <= 1.2:
        ai_mood = "😊 Balanced & Friendly"
    else:
        ai_mood = "🤪 Totally Chaotic & Wild"
    st.caption(f"**AI Current Mood:** {ai_mood}")
    
    st.divider()
    
    # Feature 4: Interactive Feature Poll
    st.write("📊 **Quick Community Poll**")
    poll_vote = st.radio("What feature should we add next?", ["Image Generation Simulation", "Achievement Badges", "Custom App Sound FX"])
    if st.button("Submit Vote"):
        st.success(f"Registered vote for '{poll_vote}'!")

    st.divider()
    
    # Feature 15: Config Profile Exporter (JSON)
    config_profile = {
        "username": user_name, "avatar": user_avatar, "engine": selected_model,
        "persona": persona_choice, "language": target_lang, "creativity": ai_temperature
    }
    st.download_button(
        label="⚙️ Export Config Profile",
        data=json.dumps(config_profile, indent=4),
        file_name="the_ai_config.json",
        mime="application/json"
    )

    # Chat Transcript Exporter
    if st.session_state.messages:
        chat_transcript = "".join([f"### {m['role'].upper()}:\n{m['content']}\n\n" for m in st.session_state.messages])
        st.download_button(label="📥 Export Chat Log", data=io.BytesIO(chat_transcript.encode()), file_name="the_ai_transcript.md", mime="text/markdown")
        
    if st.button("🗑️ Reset Chat Matrix", type="primary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Apply Dynamic Font Size Styling
st.markdown(f"<style>.stChatMessage {{ font-size: {font_size}px !important; }}</style>", unsafe_allow_html=True)

# ==========================================
# MAIN INTERFACE DISPLAY
# ==========================================
elapsed_time = int(time.time() - st.session_state.start_time)
st.title("THE.AI Ultra Suite")
st.caption(f"Engine: {selected_model} | Active User: {user_avatar} {user_name} | Session Uptime: {elapsed_time}s")

st.markdown("<div style='background-color: #1E293B; padding: 10px; border-radius: 5px; border-left: 5px solid #38BDF8;'>⚙️ Secure Developer Local Simulation Environment Enabled</div>", unsafe_allow_html=True)
st.write("")

# Feature 7: Cheesy Code Joke Machine
if st.button("🤡 Tell Me a Coding Joke"):
    jokes = [
        "Why do programmers wear glasses? Because they can't C#!",
        "There are 10 types of people in the world: those who understand binary, and those who don't.",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
        "['hip', 'hip'] (hip hip array!)"
    ]
    st.toast(random.choice(jokes), icon="😂")

# Quick Interaction Macros
st.write("✨ Quick Actions:")
col1, col2, col3 = st.columns(3)
quick_prompt = None
with col1:
    if st.button("💡 Brainstorm Ideas"): quick_prompt = "Give me 5 unique, high-potential viral startup app ideas."
with col2:
    if st.button("💻 Optimize Code"): quick_prompt = "Explain how to optimize a structural system function wrapper layout."
with col3:
    if st.button("⚡ Test System Ping"):
        with st.spinner("Pinging simulated matrix loops..."):
            time.sleep(1)
            st.toast(f"Simulated Ping: {random.randint(12, 48)}ms (Excellent Link!)", icon="📶")

if quick_prompt:
    st.session_state.messages.append({"role": "user", "content": quick_prompt})

# Render Logs with Custom Avatars
for message in st.session_state.messages:
    current_avatar = user_avatar if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=current_avatar):
        st.markdown(message["content"])
        st.caption(f"🔢 Length: {len(message['content'])} characters")

# ==========================================
# SIMULATED RESPONSE GENERATION
# ==========================================
def generate_mock_response(user_text, persona, lang):
    responses = {
        "Standard Assistant": [
            f"Analyzing data stream regarding: '{user_text}'. All metrics look optimal.",
            f"Simulation complete! Processing your query inside the simulation loop yielded a 100% success matrix output."
        ],
        "Senior Software Developer": [
            f"Reviewing query: '{user_text}'. Let's mock up a clean deployment script written completely in **{lang}** to process this task dynamically.",
            f"Architecture review complete. In **{lang}**, always make sure your functions are fully modularized to prevent performance leakage."
        ],
        "Sarcastic Intellectual Mentor": [
            f"Oh wow, asking about '{user_text}'? Fascinating. Let me look that up in my infinite digital archive of things you can unlock once you insert a real API key!",
            "I could give you an incredibly detailed solution, but struggling builds character. Try typing another prompt instead!"
        ]
    }
    return random.choice(responses[persona])

# Input Field & Feature 10: Word Count Goal Check
prompt_container = st.chat_input("Ask THE.AI anything...")

if prompt_container:
    st.session_state.messages.append({"role": "user", "content": prompt_container})
    if len(prompt_container.split()) >= 10:
        st.toast("🎯 Target word count achieved! Long query bonus active.", icon="🏆")
    st.rerun()

# Run Simulated Typewriter Effect Engine
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    latest_user_message = st.session_state.messages[-1]["content"]
    
    with st.spinner("THE.AI is processing local simulation matrix..."):
        time.sleep(1.2)
        raw_reply = generate_mock_response(latest_user_message, persona_choice, target_lang)
        
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        full_response = ""
        for chunk in raw_reply.split(" "):
            full_response += chunk + " "
            time.sleep(type_speed * 2)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": raw_reply})
    st.rerun()

st.divider()

# Layout Split: User Specific Scratchpad & Role-Gated Terminal System Logs
bottom_col1, bottom_col2 = st.columns(2)

with bottom_col1:
    st.write("📝 **User Note Scratchpad**")
    # Dynamically pull and save notes for the specific logged-in user account
    current_notes = st.session_state.user_notes.get(st.session_state.current_user, "")
    updated_notes = st.text_area("Notes stay saved during session:", value=current_notes, height=100)
    st.session_state.user_notes[st.session_state.current_user] = updated_notes

with bottom_col2:
    st.write("📟 **System Logs Terminal**")
    # Role-Gating: Only allow admin user to open the logs expander container
    if st.session_state.current_user == "admin":
        with st.expander("View Active Server Logs (Admin Only)"):
            st.code(f"""
[SYS_LOG] Logged Account: {st.session_state.current_user.upper()}
[SYS_LOG] App active runtime: {elapsed_time} seconds
[SYS_LOG] UI Font scale preset: {font_size}px
[SYS_LOG] Simulation Multiplier: Temperature {ai_temperature}
            """, language="bash")
    else:
        st.warning("🔒 Access Denied. System Logs require Admin privilege level authorization.")
