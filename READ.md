# 🧠 Smart Text Summarizer

A **fast and easy AI-powered text summarizer** built with **Python, Streamlit, and Hugging Face Transformers**.  
You can **paste text or upload PDFs**, adjust summary length, and generate a short, readable summary in seconds.

---

## 🌟 Features

- **AI Summarization** using DistilGPT2 (fast and lightweight)
- **PDF Upload** — extract text from PDFs automatically
- **Text Input** — manual text entry fallback
- **Summary Length Slider** — control the size of the summary
- **Copy Summary** — easily copy the generated summary
- **Clean & Modern UI** using Streamlit

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** — quick and interactive UI
- **Hugging Face Transformers** — AI summarization
- **PyMuPDF (fitz)** — extract text from PDFs

---

## 🚀 Quick Start

1. **Clone the repository:**

```bash
git clone <your-github-repo-url>
cd smart-text-summarizer
Create a virtual environment (optional but recommended):
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
Install dependencies:
pip install -r requirements.txt
Run the app:
streamlit run app.py
Open your browser at http://localhost:8501 and start summarizing!
📷 Screenshot

(Optional: add a screenshot of your app here)

⚡ Example Usage

Input:

Artificial Intelligence is transforming industries around the world. 
Businesses are using AI systems to automate repetitive tasks, analyze large amounts of data, and make smarter decisions...

Output:

AI is revolutionizing industries by automating tasks, analyzing data, and helping businesses make smarter decisions.
📂 Project Structure
smart-text-summarizer/
│
├── app.py               # Main Streamlit app
├── requirements.txt     # Python dependencies
└── README.md
🔮 Next Improvements
Use a more powerful summarization model (like T5 or BART) for better quality
Deploy the app online using Streamlit Cloud or Hugging Face Spaces
Add multi-language support
Add dark/light mode switch
⚖️ License

MIT License


---

# Step 1 — Optional: `requirements.txt`

Create a file `requirements.txt` in your project folder with:


streamlit
transformers
torch
PyMuPDF


This makes **installation easier** for anyone who clones your repo.
