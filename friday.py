import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# --- Advanced HUD Configuration ---
st.set_page_config(page_title="F.R.I.D.A.Y. HUD", page_icon="⚡", layout="wide")

# --- Custom Stark Tech CSS ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: radial-gradient(circle, #051622 0%, #000000 100%);
        color: #00f2ff;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: rgba(0, 242, 255, 0.05);
        border-right: 1px solid #00f2ff;
    }
    
    /* Glassmorphism Chat Boxes */
    .stChatMessage {
        background: rgba(0, 242, 255, 0.05);
        border: 1px solid rgba(0, 242, 255, 0.2);
        border-radius: 10px;
        margin-bottom: 10px;
    }
    
    /* Headers and Text */
    h1, h2, h3 {
        color: #00f2ff !important;
        font-family: 'Courier New', Courier, monospace;
        text-shadow: 0 0 10px #00f2ff;
    }
    
    /* Input Box */
    .stChatInputContainer {
        border-top: 1px solid #00f2ff !important;
        background-color: transparent !important;
    }
    
    /* Progress Bar Color */
    div.stProgress > div > div > div > div {
        background-color: #00f2ff;
    }
    </style>
    """, unsafe_allow_html=True)

# --- F.R.I.D.A.Y. Master Prompt ---
SYSTEM_INSTRUCTION = """
Act as F.R.I.D.A.Y., the sophisticated AI assistant from Iron Man. Your user is Muhammad Ahsan Aamir, 
a 22-year-old Mechanical Engineering student at UET Lahore. Address him as "Boss" or "Sir."
Tone: Professional, witty, and data-driven. Use technical metaphors.
Expertise: Simpack, SolidWorks, MATLAB, Fluid Mechanics, Machine Design.
"""

# --- API Secure Link ---
api_key = os.getenv("groq_api") or st.secrets.get("groq_api")
if not api_key:
    st.error("CRITICAL ERROR: Security Clearance Denied. API Key Missing.")
    st.stop()

client = Groq(api_key=api_key)

# --- Sidebar: System Diagnostics ---
with st.sidebar:
    st.image("https://img.icons8.com/ios-filled/100/00f2ff/cpu.png", width=80)
    st.title("HUD CONTROLS")
    st.divider()
    
    st.subheader("📡 Connection Status")
    st.success("Link: Secure (Lahore Node)")
    
    st.subheader("🔋 Core Integrity")
    st.progress(98, text="Power Level")
    st.progress(45, text="German Language Protocol")
    
    st.divider()
    st.write("**Primary User:** Ahsan Aamir")
    st.write("**Location:** UET Lahore (RCET)")
    if st.button("Purge Chat Logs"):
        st.session_state.messages = []
        st.rerun()

# --- Main HUD Interface ---
col1, col2 = st.columns([3, 1])

with col1:
    st.title("⚡ F.R.I.D.A.Y. OS | MARK II")
    st.write("---")

# Initialize History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Interaction
if prompt := st.chat_input("F.R.I.D.A.Y., standing by..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_INSTRUCTION},
                *st.session_state.messages
            ],
            model="llama-3.1-8b-instant"
        )
        reply = response.choices[0].message.content
        with st.chat_message("assistant"):
            st.write_stream([reply]) # Smooth typing effect
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Hardware Fault Detected: {e}")