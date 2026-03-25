import streamlit as st
from transformers import pipeline
import fitz  # PyMuPDF for PDF reading

st.set_page_config(page_title="🧠 Smart Text Summarizer", layout="wide")
st.title("🧠 Smart Text Summarizer")
st.write("Upload a PDF or paste text to get a short AI-generated summary.")

# -----------------------------
# Step 1: Upload PDF or paste text
# -----------------------------
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

text = ""
if uploaded_file:
    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text()
else:
    text = st.text_area("Or paste your text here")

# -----------------------------
# Step 2: Select summary length
# -----------------------------
length = st.slider("Select summary length", 30, 150, 80)

# -----------------------------
# Step 3: Load AI model
# -----------------------------
@st.cache_resource  # Cache the model so it doesn't reload each run
def load_model():
    return pipeline("text-generation", model="distilgpt2")

generator = load_model()

# -----------------------------
# Step 4: Summarize button
# -----------------------------
if st.button("Summarize"):
    if not text.strip():
        st.warning("Please provide text via PDF upload or text area.")
    else:
        prompt = f"Summarize this text:\n{text}\nSummary:"
        result = generator(prompt, max_length=length, num_return_sequences=1)
        summary = result[0]["generated_text"].replace(prompt, "")
        st.subheader("Summary")
        st.write(summary)
        st.success("✅ Summary generated!")