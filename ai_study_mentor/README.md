# 🎓 AI Study Mentor

An AI-powered learning assistant built using **Python, Streamlit, LangChain, Groq and SQLite** to help students understand concepts, prepare for exams and improve their learning experience.

AI Study Mentor provides an interactive chatbot with conversational memory along with AI-powered study tools such as quiz generation, topic summarization, study notes and practice questions.

## ✨ Features

### 💬 AI Study Chatbot
- Ask questions and receive AI-generated answers.
- Conversational memory to maintain context across messages.
- Streaming responses for a better chat experience.
- Multiple conversation support.
- Create, rename, clear and delete conversations.
- Download conversation history.

### 🎯 Personalized Learning
- **Beginner:** Simple explanations with basic examples.
- **Intermediate:** Moderate technical explanations.
- **Advanced:** In-depth technical explanations.
- Choose subjects and customize response styles.

### 📝 AI Quiz Generator
- Generate multiple-choice questions on any topic.
- Select difficulty levels.
- Customize the number of questions.
- Submit answers and calculate scores.
- View correct answers and explanations.

### 📖 AI Topic Summarizer
- Convert lengthy topics into understandable summaries.
- Choose short, medium or detailed summaries.

### 📚 AI Study Notes Generator
- Generate structured study notes.
- Customize notes according to learning level.

### ✍️ AI Practice Questions Generator
- Generate topic-based practice questions.
- Select difficulty and number of questions.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| LangChain | LLM integration and prompt management |
| Groq | AI model inference |
| SQLite | Conversation storage |
| SQL | Database operations |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
AI-Study-Mentor/
│
├── app.py
├── database.py
├── quiz_generator.py
├── study_tools.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd AI-Study-Mentor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install
