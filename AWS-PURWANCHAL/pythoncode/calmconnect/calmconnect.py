import streamlit as st
import google.generativeai as genai
import base64

# Configure Gemini API Key
genai.configure(api_key="AIzaSyBEWOC1UVl5nv5YfHbdEYztXn0UW_VM-4w")  # Replace with your actual API key

# Streamlit Page Config
st.set_page_config(page_title="Mental Health Chatbot")

# Background Image Function
def get_base64(background):
    with open(background, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

bin_str = get_base64("E:/pythoncode/calmconnect/background.png")

st.markdown(f"""
        <style>
            .main {{
            background-image: url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            height: 100vh;
            }}
        </style>
        """, unsafe_allow_html=True)

# Initialize Chat History
st.session_state.setdefault('conversation_history', [])

# Generate Response from Gemini
def generate_response(user_input):
    st.session_state['conversation_history'].append({"role": "user", "content": user_input})

    model = genai.GenerativeModel("gemini-pro")  # Using Gemini-Pro model
    response = model.generate_content(user_input)  # Generate AI response
    ai_response = response.text

    st.session_state['conversation_history'].append({"role": "assistant", "content": ai_response})
    return ai_response

# Generate Positive Affirmations
def generate_affirmation():
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content("Provide a positive affirmation for someone feeling stressed.")
    return response.text

# Generate Meditation Guide
def generate_meditation_guide():
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content("Provide a 5-minute guided meditation script to help someone relax.")
    return response.text

# Streamlit UI
st.title("Mental Health Support Agent")

# Display Chat History
for msg in st.session_state['conversation_history']:
    role = "You" if msg['role'] == "user" else "AI"
    st.markdown(f"**{role}:** {msg['content']}")

# User Input
user_message = st.text_input("How can I help you today?")

if user_message:
    with st.spinner("Thinking..."):
        ai_response = generate_response(user_message)
        st.markdown(f"**AI:** {ai_response}")

# Buttons for Affirmation and Meditation Guide
col1, col2 = st.columns(2)

with col1:
    if st.button("Give me a Positive Affirmation"):
        affirmation = generate_affirmation()
        st.markdown(f"**Affirmation:** {affirmation}")

with col2:
    if st.button("Give me a Guided Meditation"):
        meditation_guide = generate_meditation_guide()
        st.markdown(f"**Guided Meditation:** {meditation_guide}")
