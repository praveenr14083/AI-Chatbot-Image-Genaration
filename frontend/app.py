import streamlit as st
import requests
from PIL import Image
import io
import time

BACKEND_URL = "http://localhost:8000"

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Chatbot and Image generation", page_icon="🔹", layout="centered"
)


# ---------------- DEFAULT DARK THEME WITH AZURE ACCENTS ----------------
def apply_streamlit_dark_azure():
    st.markdown(
        """
    <style>
        /* 1. Set background to Streamlit Default Dark (#0E1117) */
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            background-color: #0E1117 !important;
            color: #E0EFFF;
        }

        /* 2. Fix sticky chat input container background */
        [data-testid="stChatInputContainer"] {
            background-color: #0E1117 !important;
            padding-bottom: 20px;
        }

        /* 3. Project Header & Labels */
        .project-label {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.2rem;
            color: #00D4FF;
            font-weight: 800;
            margin-bottom: 5px;
            text-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
        }

        /* 4. Chat Input Styling */
        section[data-testid="stChatInput"] {
            border: 1px solid #1E3A8A !important;
            border-radius: 14px;
            background: #161B22 !important; /* Slightly lighter for input depth */
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        }
        
        section[data-testid="stChatInput"] textarea {
            color: #E0EFFF !important;
        }

        /* 5. Button & Pill Styling */
        .stButton>button {
            border-radius: 10px;
            background-color: #112240;
            color: #00D4FF;
            border: 1px solid #00D4FF;
            height: 42px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .stButton>button:hover {
            background-color: #00D4FF;
            color: #0E1117;
            box-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        }

        /* 6. Message Bubbles */
        [data-testid="stChatMessage"] {
            background-color: rgba(22, 27, 34, 0.8);
            border: 1px solid #30363D;
            border-radius: 18px;
        }

        /* Hide specific widget labels */
        [data-testid="stWidgetLabel"] p {
            display: none;
        }
        
        hr {
            border-color: #30363D !important;
            opacity: 0.6;
        }
    </style>
    """,
        unsafe_allow_html=True,
    )


apply_streamlit_dark_azure()

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []
if "mode" not in st.session_state:
    st.session_state.mode = "Chat"

# ---------------- UI LAYOUT ----------------
with st.container():

    st.header("AI Chat + Image generation")

    col1, col2 = st.columns([4, 1])

    with col1:
        mode = st.pills(
            "Selection",
            ["Chat", "Image"],
            selection_mode="single",
            default=st.session_state.mode,
            key="mode_pills",
        )
        st.session_state.mode = mode

    with col2:
        if st.button("🗑 Clear", use_container_width=True):
            st.session_state.history = []
            st.rerun()

st.divider()

# ---------------- RENDER HISTORY ----------------
for idx, item in enumerate(st.session_state.history):
    if item["type"].startswith("chat"):
        role = "user" if "user" in item["type"] else "assistant"
        st.chat_message(role).write(item["content"])

    elif item["type"] == "image_user":
        st.chat_message("user").write(f"🎨 **Prompt:** {item['content']}")

    elif item["type"] == "image_ai":
        with st.chat_message("assistant"):
            st.image(item["content"], use_container_width=True)

            img_bytes_io = io.BytesIO()
            item["content"].save(img_bytes_io, format="PNG")

            st.download_button(
                label="📥 Download Asset",
                data=img_bytes_io.getvalue(),
                file_name=f"image{idx}.png",
                mime="image/png",
                use_container_width=True,
            )

# ---------------- INPUT LOGIC ----------------
user_input = st.chat_input("Type your message or prompt...")

if user_input:
    u_type = "chat_user" if st.session_state.mode == "Chat" else "image_user"
    st.session_state.history.append({"type": u_type, "content": user_input})

    with st.spinner(" "):
        try:
            if st.session_state.mode == "Chat":
                res = requests.post(
                    f"{BACKEND_URL}/chat/ask", json={"message": user_input}, timeout=60
                )
                if res.status_code == 200:
                    st.session_state.history.append(
                        {"type": "chat_ai", "content": res.json()["reply"]}
                    )
            else:
                res = requests.post(
                    f"{BACKEND_URL}/image/generate",
                    json={"prompt": user_input},
                    timeout=120,
                )
                if res.status_code == 200:
                    image = Image.open(io.BytesIO(res.content))
                    st.session_state.history.append(
                        {"type": "image_ai", "content": image}
                    )
        except Exception as e:
            st.error(f"Error: {str(e)}")

    st.rerun()
