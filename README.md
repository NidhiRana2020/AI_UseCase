**AI Engineer Use Case – Multi-Provider Chatbot (Streamlit)

A fully functional AI chatbot application built with Streamlit, capable of using OpenAI, Groq, or Gemini models (based on your configuration).
This project demonstrates:

✅ Retrieval-Augmented Generation (RAG)
✅ Multiple AI provider support
✅ Clean UI built in Streamlit
✅ Environment-safe API key handling
✅ Extendable LLM architecture

📌 Features
🤖 Multi-Provider LLM Support

OpenAI (GPT-4o, GPT-4o mini, GPT-3.5)

Groq (LLaMA-3 variants, Mixtral)

Google Gemini (1.5 Pro, Flash)

📄 RAG (Retrieval-Augmented Generation)

Upload local documents

Automatic chunking + embeddings

Context-aware chat responses

🌐 Web Search Integration (Optional)

Supports API-based search (e.g., Tavily Search API)

🧠 System Prompt Customization

Concise or Detailed answer mode

🗂️ Clean Architecture
project/
│── app.py
│── requirements.txt
│── .streamlit/secrets.toml  (for API keys)
│
├── config/
│   └── config.py
├── models/
│   ├── llm.py
│   └── embeddings.py
└── utils/
    ├── rag_utils.py
    └── web_search_utils.py

**🛠️ Installation
1️⃣ Clone the repository
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

**2️⃣ Create & activate virtual environment
python -m venv venv
.\venv\Scripts\activate    # Windows
source venv/bin/activate   # Mac/Linux

**3️⃣ Install dependencies
pip install -r requirements.txt

🔑 Setting API Keys
Option 1 (Recommended) — Using Streamlit Secrets

Create a file:

project/.streamlit/secrets.toml


Add:

OPENAI_API_KEY = "your-key-here"
GROQ_API_KEY = "your-key-here"
GEMINI_API_KEY = "your-key-here"
TAVILY_API_KEY = "your-key-here"

Option 2 — Environment variable (Windows PowerShell):

Persistent:

[Environment]::SetEnvironmentVariable("OPENAI_API_KEY","sk-...", "User")


Temporary:

$env:OPENAI_API_KEY = "sk-..."

Verify variable is set:
python -c "import os; print(os.environ.get('OPENAI_API_KEY'))"

**▶️ Run the App
python -m streamlit run app.py


Your browser will open at:

http://localhost:8501

**🧪 How to Use
Chat Page

Type messages to interact with the AI.

Clear chat anytime from the sidebar.

Instructions Page

Contains full setup guide.

Explains how API keys, models, and environment variables work.

📤 Deployment Guide (Streamlit Cloud)
Step 1 — Push Code to GitHub

Ensure repo contains:

app.py
requirements.txt
.streamlit/secrets.toml  (optional but recommended)

Step 2 — Visit

🌐 https://share.streamlit.io/

Step 3 — Deploy

Click "New app"

Select your GitHub repo

Set main file = app.py

Add API keys in Streamlit Cloud → Secrets

Step 4 — Deploy

Click "Deploy"
Your hosted URL will appear.

🧩 Requirements

Example:

streamlit==1.51.0
langchain==1.1.0
openai>=1.0.0
langchain-openai
langchain-groq
langchain-google-genai
python-dotenv
tavily-python


Adjust based on your project.

**📚 Project Explanation (For Hiring / Submission)

This project demonstrates:

Understanding of LLM provider abstractions

Use of modern OpenAI SDK

Handling of environment variables & secrets

Implementing RAG indexing & retrieval

Streamlit UI development skills

Clean modular architecture

**🏁 Future Improvements

Add conversation memory persistence

Add cosine similarity visualization

Add support for embeddings selection

Add caching for web search

🧑‍💻 Author

Your Name
Nidhi Rana
