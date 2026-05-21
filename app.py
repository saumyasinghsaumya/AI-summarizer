import streamlit as st
from google import genai

# Must be the very first Streamlit command
st.set_page_config(page_title="AI Text Summarizer", page_icon="📝")

st.title("📝 AI Text Summarizer")
st.write("If you can see this, your Streamlit environment is working perfectly!")

# Sidebar config
with st.sidebar:
    api_key = st.text_input("Enter Google Gemini API Key", type="password")
    st.info("Get a free key from Google AI Studio.")

# UI Layout
text_to_summarize = st.text_area("Paste your article here:", height=250)
summary_length = st.select_slider(
    "Select summary length:",
    options=["Short (1-2 sentences)", "Medium (1 paragraph)", "Detailed bullet points"]
)

if st.button("Generate Summary"):
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar!")
    elif not text_to_summarize.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("AI is reading..."):
            try:
                client = genai.Client(api_key=api_key)
                prompt = f"Summarize the following text. Format: {summary_length}.\n\nText:\n{text_to_summarize}"
                
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt,
                )
                st.success("Done!")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
