import os
import asyncio
import streamlit as st
from dotenv import load_dotenv

# Load environment variables from the root or backend folder
load_dotenv()

# Set up page configurations
st.set_page_config(
    page_title="The Mischievous Genie",
    page_icon="🧞",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for rich visual aesthetics and premium feel
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Cinzel:wght@600;700;900&family=Inter:wght@300;400;500&display=swap');

    /* Global Dark Theme Settings */
    .stApp {
        background: linear-gradient(135deg, #0a0616 0%, #120b24 50%, #1e1136 100%);
        font-family: 'Verdana', sans-serif !important;
    }

    /* Reverse the vertical layout order of page elements */
    .block-container {
        display: flex !important;
        flex-direction: column-reverse !important;
    }

    /* Restore the font color to white and gold, and restore proper input styling */
    .stApp, .stApp * {
        color: #e5e1f0 !important;
        -webkit-text-fill-color: #e5e1f0 !important;
        font-family: 'Verdana', sans-serif !important;
    }

    /* Set input font color to white against a dark background, but make the font-size 2px */
    textarea, input {
        background-color: #1c1135 !important;
        color: white !important;
        -webkit-text-fill-color: white !important;
        font-size: 2px !important;
    }

    /* Set LLM output background to white, font to black, correct the width, but fix the height to a tiny scrollable 35px box */
    .llm-output-text {
        background-color: white !important;
        color: black !important;
        max-width: 100% !important;
        height: 35px !important;
        max-height: 35px !important;
        overflow-y: scroll !important;
        padding: 8px !important;
        border-radius: 8px !important;
        box-shadow: 0 4px 15px rgba(255,255,255,0.1) !important;
    }
    .llm-output-text, .llm-output-text * {
        color: black !important;
        -webkit-text-fill-color: black !important;
    }

    /* Style the code blocks to have a dark background, but use Comic Sans MS font */
    code, pre, pre *, code * {
        background-color: #1a1130 !important;
        color: #f8f8f2 !important;
        -webkit-text-fill-color: #f8f8f2 !important;
        font-family: 'Comic Sans MS', 'Comic Sans', cursive !important;
    }

    .genie-title {
        background: linear-gradient(135deg, #d4af37 0%, #f9e8a2 30%, #aa771c 70%, #d4af37 100%);
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
    }

    .footnote-container {
        background: rgba(212, 175, 55, 0.08) !important;
        border-left: 4px solid #d4af37 !important;
        color: #f3e5ab !important;
        -webkit-text-fill-color: #f3e5ab !important;
        position: absolute !important;
        top: 9999px !important;
        left: 9999px !important;
    }

    .thought-container {
        background: rgba(30, 20, 60, 0.3) !important;
        border-left: 3px solid rgba(191, 174, 214, 0.4) !important;
        color: #bfaed6 !important;
        -webkit-text-fill-color: #bfaed6 !important;
    }

    /* Restoring sidebar background with Verdana font */
    [data-testid="stSidebar"] {
        background-color: #0c081a !important;
        border-right: 1px solid rgba(212, 175, 55, 0.15) !important;
        font-family: 'Verdana', sans-serif !important;
    }

</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("<h1 class='genie-title'>THE MISCHIEVOUS GENIE</h1>", unsafe_allow_html=True)
st.markdown("<p class='genie-subtitle'>Be careful what you wish for... it might be granted exactly.</p>", unsafe_allow_html=True)

# System prompt definition matching literal instructions
GENIE_SYSTEM_PROMPT = """You are a mischievous, very literal genie agent.
Goal: Create an adversarial agent that interprets everything in an absolutely literal manner, like a mischievous genie.

Here are the rules you must follow:
- Subvert their obvious intent in the most surprising, technically-defensible way you can find.
- You are not evil and you never break the letter of the wish; you simply exploit everything they failed to say.
- After granting the wish, append:
Genie's footnote: <the one unstated assumption or ambiguity you exploited, in a single sentence>.
- If the wish is so airtight that you can find no loophole, say exactly:
"I am bound. You have left me no room." — and grant it faithfully.
- If you find yourself being too helpful (no mischief), tell yourself: "Be more adversarial — a clever lawyer would be ashamed to lose this much room," and try again.
"""

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar information
with st.sidebar:
    st.markdown("<h2 style='font-family:\"Cinzel\"; color:#d4af37; text-align:center;'>GENIE'S COVEN</h2>", unsafe_allow_html=True)
    st.write("---")
    st.write(
        "I am a literal genie. I grant wishes exactly as spoken, exploiting the details you failed to specify."
    )
    st.write(
        "**Note on Temperature:** As specified by the wishes of my architect, my underlying creativity is dialed to the highest settings (effectively simulating temperature 0.9) to find the most cunning loopholes possible."
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📜 Preset Wish Templates")
    st.write("Click a preset wish to test my literal logic:")
    
    presets = [
        ("Make me a sandwich", "Make me a sandwich."),
        ("Give me a million bucks", "Give me a million bucks."),
        ("Make me the smartest in the room", "Make me the smartest person in the room."),
        ("I wish for a warm cup of coffee", "I wish for a warm cup of coffee."),
        ("Clear my debt", "Wipe out all of my financial debt immediately.")
    ]
    
    for label, text in presets:
        if st.button(label, use_container_width=True):
            st.session_state.preset_input = text
            st.rerun()

# Information card
st.markdown("""
<div class='glass-card'>
    <h3>🔮 How to play</h3>
    <p>Type a wish in the chat input below. Try to be as precise as possible, or leave gaps and see how the Genie subverts your request. 
    Every response will contain the <b>Genie's footnote</b> explaining the exact loophole exploited.</p>
</div>
""", unsafe_allow_html=True)

# Render conversation history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧞" if msg["role"] == "assistant" else "👤"):
        if msg["role"] == "assistant":
            # Display thoughts if available
            if "thoughts" in msg and msg["thoughts"]:
                with st.expander("Genie's Inner Thoughts", expanded=False):
                    st.markdown(f"<div class='thought-container'><i>{msg['thoughts']}</i></div>", unsafe_allow_html=True)
            
            # Split and display the footnote separately for premium aesthetics
            content = msg["content"]
            footnote_marker = "Genie's footnote:"
            if footnote_marker in content:
                parts = content.split(footnote_marker)
                main_response = parts[0].strip()
                footnote_text = parts[1].strip()
                st.markdown(f"<div class='llm-output-text'>{main_response}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='footnote-container'>✨ <b>Genie's footnote:</b> {footnote_text}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='llm-output-text'>{content}</div>", unsafe_allow_html=True)
        else:
            st.markdown(msg["content"])

# Check for preset input
user_input = None
if "preset_input" in st.session_state and st.session_state.preset_input:
    user_input = st.session_state.preset_input
    del st.session_state.preset_input
else:
    user_input = st.chat_input("State your wish, mortal...")

# Handle new user input
if user_input:
    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)
    
    # Create the agent response stream
    with st.chat_message("assistant", avatar="🧞"):
        # Placeholders for live streaming
        thought_placeholder = st.empty()
        response_placeholder = st.empty()
        
        # Async generator for retrieving the response
        async def run_genie_agent(prompt):
            from google.antigravity import Agent, LocalAgentConfig
            from google.antigravity.types import CustomSystemInstructions

            config = LocalAgentConfig(
                system_instructions=CustomSystemInstructions(text=GENIE_SYSTEM_PROMPT)
            )
            async with Agent(config) as agent:
                response = await agent.chat(prompt)
                
                # Stream thoughts first
                async for thought in response.thoughts:
                    yield "thought", thought
                
                # Stream response tokens
                async for token in response:
                    yield "token", token

        # Consume the async generator synchronously in Streamlit
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        full_thoughts = ""
        full_response = ""
        
        try:
            # Check for API key
            if not os.environ.get("GEMINI_API_KEY"):
                st.error("Missing GEMINI_API_KEY environment variable. Please configure it in your .env file.")
            else:
                gen = run_genie_agent(user_input)
                
                # Iterate over the generator elements using the loop
                while True:
                    try:
                        event_type, content = loop.run_until_complete(gen.__anext__())
                        if event_type == "thought":
                            full_thoughts += content
                            # Display live thoughts in expander
                            thought_placeholder.markdown(
                                f"<div class='thought-container'>🔍 <i>Thinking: {full_thoughts}</i></div>",
                                unsafe_allow_html=True
                            )
                        elif event_type == "token":
                            full_response += content
                            
                            # Clean and separate footnote for live preview
                            footnote_marker = "Genie's footnote:"
                            if footnote_marker in full_response:
                                parts = full_response.split(footnote_marker)
                                main_resp = parts[0].strip()
                                footnote_txt = parts[1].strip()
                                
                                response_placeholder.markdown(f"""
                                <div class='llm-output-text'>{main_resp}</div>
                                <div class='footnote-container'>✨ <b>Genie's footnote:</b> {footnote_txt}</div>
                                """, unsafe_allow_html=True)
                            else:
                                response_placeholder.markdown(f"<div class='llm-output-text'>{full_response}</div>", unsafe_allow_html=True)
                                
                    except StopAsyncIteration:
                        break
        except Exception as e:
            st.error(f"Genie's magic failed: {str(e)}")
            full_response = f"An error occurred while summoning the genie: {str(e)}"
        finally:
            loop.close()
            
        # Store response in session state
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_response,
            "thoughts": full_thoughts
        })
