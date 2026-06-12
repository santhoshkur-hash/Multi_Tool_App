import streamlit as st
from google import genai

# This securely retrieves the key from your secrets.toml (local)
# or the Cloud Settings (deployed)
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)
except Exception:
    st.error("API Key not found. Please ensure GEMINI_API_KEY is set in your secrets.toml file.")
    st.stop()

st.title("🤖 GenAI Multi-Tool")

# Sidebar menu
choice = st.sidebar.selectbox("Select a tool", ["Email Generator", "Text Summarizer"])

# Application Logic
if choice == "Email Generator":
    st.subheader("Email Generator")
    topic = st.text_input("Enter the topic of the email:")
    tone = st.text_input("Enter the tone (e.g., formal, friendly):")

    if st.button("Generate Email"):
        with st.spinner('Generating...'):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Write a {tone} email about {topic}"
            )
            st.write("--- Generated Email ---")
            st.write(response.text)

elif choice == "Text Summarizer":
    st.subheader("Text Summarizer")
    text = st.text_area("Enter the text you want to summarize:")

    if st.button("Summarize"):
        with st.spinner('Summarizing...'):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Summarize the following text in short bullet points: {text}"
            )
            st.write("--- Summary ---")
            st.write(response.text)