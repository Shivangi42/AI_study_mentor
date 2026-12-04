# 🎓 AI Study Mentor

An AI-powered study assistant built using **Python, Streamlit, LangChain, and Groq LLMs**. It helps students understand concepts, prepare for exams, generate quizzes, create study notes, and practice questions through an interactive conversational interface.

## ✨ Features

### 💬 AI Chatbot
- Ask questions about academic subjects and technical concepts.
- Get clear, structured explanations.
- Streaming AI responses.
- Conversational memory for contextual conversations.

### 📚 Personalized Learning
- Beginner, Intermediate, and Advanced learning modes.
- Subject-specific learning assistance.
- Customizable response styles.

### 📝 AI Quiz Generator
- Generate multiple-choice questions.
- Attempt quizzes interactively.
- Get scores and review answers with explanations.

### 📖 Study Tools
- Generate topic summaries.
- Create structured study notes.
- Generate practice questions for revision.

### 💾 Conversation Management
- Create multiple conversations.
- Rename, clear, and delete conversations.
- Store conversation history using SQLite.
- Download conversations as text files.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application interface |
| LangChain | LLM integration and prompt management |
| Groq | LLM inference |
| SQLite | Conversation storage |
| python-dotenv | Local environment variable management |

## 📁 Project Structure

```text
ai_study_mentor/
│
├── app.py
├── database.py
├── quiz_generator.py
├── study_tools.py
├── requirements.txt
├── .gitignore
├── README.md
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai_study_mentor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_g
