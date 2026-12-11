
import base64
from pathlib import Path
import streamlit as st
from groq import Groq


def show_chatbot():

    # Initialize Chat History
    if "smartkisan_messages" not in st.session_state:
        st.session_state["smartkisan_messages"] = []

    # Load Robot Logo
    logo_path = (
        Path(__file__).resolve().parent
        / "assets"
        / "crops"
        / "smartkisan_bot.png"
    )

    logo_base64 = ""

    if logo_path.is_file():
        logo_base64 = base64.b64encode(
            logo_path.read_bytes()
        ).decode("utf-8")

    # Logo Background
    logo_background = (
        f"url('data:image/png;base64,{logo_base64}')"
        if logo_base64 else "none"
    )

    # Chatbot CSS
    st.markdown(f"""
    <style>

    /* Floating Chatbot Position */
    div[data-testid="stPopover"] {{
        position: fixed !important;
        right: 25px !important;
        bottom: 25px !important;
        z-index: 999999 !important;
    }}

    /* Robot Logo Button */
    div[data-testid="stPopover"] button {{
        background-color: #0866FF !important;
        background-image: {logo_background} !important;
        background-position: center !important;
        background-repeat: no-repeat !important;
        background-size: contain !important;
        color: transparent !important;
        font-size: 0 !important;
        width: 76px !important;
        height: 76px !important;
        min-width: 76px !important;
        border-radius: 50% !important;
        border: 2px solid white !important;
        padding: 0 !important;
        animation: robotFloat 3s ease-in-out infinite,
                   robotGlow 2s ease-in-out infinite alternate !important;
        transition: transform 0.3s ease !important;
    }}

    /* Floating Animation */
    @keyframes robotFloat {{
        0%, 100% {{
            transform: translateY(0px) rotateY(-5deg);
        }}
        50% {{
            transform: translateY(-9px) rotateY(5deg);
        }}
    }}

    /* Blue Glow */
    @keyframes robotGlow {{
        from {{
            box-shadow: 0 4px 15px #0066FF55;
        }}
        to {{
            box-shadow: 0 5px 30px #0066FFCC;
        }}
    }}

    /* Chat Window */
    div[data-testid="stPopoverBody"] {{
        width: min(410px, calc(100vw - 30px)) !important;
        max-height: 80vh !important;
        overflow-y: auto !important;
        background: linear-gradient(160deg, #F8FBFF, #EAF2FF) !important;
        border: 1px solid #D5E5FF !important;
        border-radius: 22px !important;
        padding: 16px !important;
        box-shadow: 0 15px 45px #0066FF33 !important;
    }}

    /* Header */
    .smart-header {{
        background: linear-gradient(135deg, #0755D9, #087BFF, #38A5FF);
        border-radius: 18px;
        padding: 20px 12px;
        text-align: center;
        color: white;
        box-shadow: 0 5px 18px #0066FF44;
    }}

    .smart-header h2 {{
        color: white !important;
        font-size: 23px !important;
        font-weight: 750 !important;
        margin: 7px 0 3px 0 !important;
    }}

    .smart-header p {{
        color: white !important;
        font-size: 12px;
        margin: 4px 0 0;
    }}

    .smart-subtitle {{
        text-align: center;
        color: #42618D;
        font-size: 13px;
        padding: 12px 0;
    }}

    /* Chat Messages */
    div[data-testid="stChatMessage"] {{
        border-radius: 16px !important;
        border: 1px solid #DCE9FF !important;
        background: white !important;
        padding: 12px !important;
        margin-bottom: 10px !important;
        box-shadow: 0 3px 10px #0066FF11 !important;
    }}

    div[data-testid="stChatMessage"] p {{
        color: #183153 !important;
        font-size: 14px !important;
        line-height: 1.6 !important;
    }}

    /* Input */
    div[data-testid="stTextInput"] input {{
        background: white !important;
        border: 1px solid #BBD5FF !important;
        border-radius: 13px !important;
        color: #183153 !important;
        min-height: 45px !important;
    }}

    div[data-testid="stTextInput"] input:focus {{
        border-color: #087BFF !important;
        box-shadow: 0 0 0 2px #D5E5FF !important;
    }}

    /* Send Button */
    div[data-testid="stFormSubmitButton"] button {{
        background: linear-gradient(135deg, #0755D9, #087BFF) !important;
        color: white !important;
        border: none !important;
        border-radius: 13px !important;
        font-weight: 700 !important;
        min-height: 44px !important;
    }}

    /* Clear Button */
    div[data-testid="stPopoverBody"] div.stButton button {{
        border: 1px solid #BBD5FF !important;
        border-radius: 12px !important;
        color: #0755D9 !important;
        background: white !important;
    }}

    /* Mobile */
    @media(max-width: 600px) {{
        div[data-testid="stPopover"] {{
            right: 12px !important;
            bottom: 12px !important;
        }}

        div[data-testid="stPopoverBody"] {{
            width: calc(100vw - 25px) !important;
        }}
    }}

    </style>
    """, unsafe_allow_html=True)

    # Floating Chatbot Button
    with st.popover("🤖", help="Open SmartKisan AI"):

        # Chatbot Header
        st.markdown("""
        <div class="smart-header">
            <h2>SmartKisan AI</h2>
            <p>● Online · Your Smart Farming Assistant</p>
        </div>

        <div class="smart-subtitle">
            Your friendly AI farming companion 🌱
        </div>
        """, unsafe_allow_html=True)

        # Welcome Message
        if not st.session_state.smartkisan_messages:
            st.info(
                "👋 Hello! Welcome to SmartKisan AI. "
                "Ask me anything about crops, soil or farming."
            )

        # Chat History
        for msg in st.session_state.smartkisan_messages:

            avatar = "👨‍🌾" if msg["role"] == "user" else "🤖"

            with st.chat_message(msg["role"], avatar=avatar):
                st.markdown(msg["content"])

        st.divider()

        # Clear Chat
        col1, col2 = st.columns([1, 2])

        with col1:
            if st.button(
                "🗑️ Clear Chat",
                key="clear_smart_chat",
                use_container_width=True
            ):
                st.session_state.smartkisan_messages = []
                st.rerun()

        with col2:
            st.caption("✨ Powered by Groq AI")

        # Message Form
        with st.form("smartkisan_chat_form", clear_on_submit=True):

            prompt = st.text_input(
                "Message",
                placeholder="Ask anything about farming..."
            )

            send = st.form_submit_button(
                "➤ Send Message",
                use_container_width=True
            )

        # AI Response
        if send and prompt.strip():

            user_message = prompt.strip()

            st.session_state.smartkisan_messages.append({
                "role": "user",
                "content": user_message
            })

            try:
                with st.spinner("✨ SmartKisan AI is thinking..."):

                    client = Groq(
                        api_key=st.secrets["GROQ_API_KEY"]
                    )

                    messages = [{
                        "role": "system",
                        "content": (
                            "You are SmartKisan AI, a friendly "
                            "agriculture assistant. Answer in Bengali "
                            "or English according to the user's language. "
                            "Help with crops, soil, irrigation and fertilizers. "
                            "Give simple practical advice. Never invent "
                            "facts or guarantee crop results. For fertilizer "
                            "doses, recommend soil testing and local "
                            "agricultural expert guidance."
                        )
                    }]

                    messages.extend(
                        st.session_state.smartkisan_messages
                    )

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=messages,
                        max_completion_tokens=1024
                    )

                    answer = response.choices[0].message.content

                    if answer and answer.strip():
                        st.session_state.smartkisan_messages.append({
                            "role": "assistant",
                            "content": answer
                        })
                    else:
                        st.warning("No response received.")

            except Exception as error:
                st.error(f"Groq AI Error: {error}")

            st.rerun()
