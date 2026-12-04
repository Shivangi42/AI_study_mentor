
import streamlit as st
import uuid
import os

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage

from database import (
    create_tables,
    save_conversation,
    save_message,
    get_conversations,
    get_messages,
    delete_conversation,
    rename_conversation,
    clear_conversation
)

from quiz_generator import generate_quiz

from study_tools import (
    summarize_topic,
    generate_study_notes,
    generate_practice_questions
)
# =====================================
# INITIALIZATION
# =====================================

try:
    from dotenv import load_dotenv
    load_dotenv()
except ModuleNotFoundError:
    pass

try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass
create_tables()

st.set_page_config(
    page_title="AI Study Mentor",
    page_icon="🎓",
    layout="wide"
)

model = init_chat_model("groq:openai/gpt-oss-120b")


# =====================================
# SESSION STATE
# =====================================

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "student_answers" not in st.session_state:
    st.session_state.student_answers = {}

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# =====================================
# STUDY MODE INSTRUCTIONS
# =====================================

study_modes = {
    "Beginner": "Explain concepts in very simple language with basic examples.",
    "Intermediate": "Explain concepts with moderate technical depth and practical examples.",
    "Advanced": "Explain concepts in technical depth with industry-level examples."
}

subjects = {
    "General": "Answer questions from general subjects.",
    "Python": "Focus on Python programming.",
    "Machine Learning": "Focus on Machine Learning concepts and algorithms.",
    "Data Science": "Focus on Data Science concepts and applications.",
    "SQL": "Focus on SQL and database concepts.",
    "GenAI": "Focus on Generative AI, LLMs, LangChain and RAG.",
    "Deep Learning": "Focus on Deep Learning and neural networks.",
    "Computer Networks": "Focus on Computer Networks.",
    "Operating System": "Focus on Operating System concepts."
}

response_styles = {
    "Detailed Explanation": "Provide a detailed explanation.",
    "Step-by-Step": "Explain the answer step by step.",
    "Real-World Examples": "Use practical real-world examples.",
    "Interview Preparation": "Explain like an interviewer expects in a technical interview.",
    "Quick Revision": "Give a short and clear revision-style answer."
}


# =====================================
# CHAT PROMPT
# =====================================

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a helpful AI Study Mentor.

        Study level: {study_instruction}
        Subject: {subject_instruction}
        Response style: {style_instruction}

        Help students understand concepts clearly.
        Use simple language when needed.
        Give examples wherever useful.
        """
    ),
    ("placeholder", "{history}"),
    ("human", "{question}")
])

chain = prompt | model


# =====================================
# ERROR HANDLING
# =====================================

def handle_ai_error(error, feature_name="AI feature"):

    error_type = type(error).__name__

    if error_type == "RateLimitError":
        st.error(
            "API rate limit reached. Please wait a little "
            "and try again."
        )

    elif error_type == "AuthenticationError":
        st.error(
            "API authentication failed. Please check your "
            "Groq API key in your .env file."
        )

    elif error_type in ["APIConnectionError", "ConnectionError"]:
        st.error(
            "Unable to connect to the AI service. "
            "Please check your internet connection."
        )

    elif error_type in ["APITimeoutError", "TimeoutError"]:
        st.error(
            "The AI service took too long to respond. "
            "Please try again."
        )

    else:
        st.error(
            f"{feature_name} failed. Please try again."
        )

        # Technical details for debugging
        with st.expander("Technical error details"):
            st.code(str(error))



# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🎓 AI Study Mentor")

st.sidebar.subheader("Personalize Your Learning")

study_mode = st.sidebar.selectbox(
    "Select Study Mode",
    list(study_modes.keys())
)

subject = st.sidebar.selectbox(
    "Select Subject",
    list(subjects.keys())
)

response_style = st.sidebar.selectbox(
    "Select Response Style",
    list(response_styles.keys())
)

study_instruction = study_modes[study_mode]
subject_instruction = subjects[subject]
style_instruction = response_styles[response_style]

st.sidebar.divider()

st.sidebar.subheader("💬 Your Conversations")


# =====================================
# CREATE NEW CHAT
# =====================================

if st.sidebar.button("➕ New Chat", use_container_width=True):

    new_chat_id = str(uuid.uuid4())

    save_conversation(
        new_chat_id,
        "New Conversation"
    )

    st.session_state.active_chat_id = new_chat_id

    st.rerun()


# =====================================
# DISPLAY PREVIOUS CONVERSATIONS
# =====================================

conversations = get_conversations()

for conversation in conversations:

    chat_id = conversation[0]
    chat_title = conversation[1]

    col1, col2 = st.sidebar.columns([4, 1])

    with col1:

        if st.button(
            chat_title,
            key=f"chat_{chat_id}",
            use_container_width=True
        ):

            st.session_state.active_chat_id = chat_id

            st.rerun()

    with col2:

        if st.button(
            "🗑️",
            key=f"delete_{chat_id}"
        ):

            delete_conversation(chat_id)

            if st.session_state.active_chat_id == chat_id:
                st.session_state.active_chat_id = None

            st.rerun()


# =====================================
# RENAME AND CLEAR CHAT
# =====================================

if st.session_state.active_chat_id:

    st.sidebar.divider()

    new_title = st.sidebar.text_input(
        "Rename Conversation"
    )

    if st.sidebar.button("Rename Chat"):

        if new_title.strip():

            rename_conversation(
                st.session_state.active_chat_id,
                new_title.strip()
            )

            st.rerun()

    if st.sidebar.button("Clear Chat"):

        clear_conversation(
            st.session_state.active_chat_id
        )

        st.rerun()



# =====================================
# MAIN CHATBOT SECTION
# =====================================

st.title("🎓 AI Study Mentor")

st.write(
    "Your personal AI assistant for learning, "
    "understanding concepts and preparing for interviews."
)

messages = []

if st.session_state.active_chat_id is None:

    st.info("Click 'New Chat' in the sidebar to start a conversation.")

else:

    active_chat_id = st.session_state.active_chat_id

    messages = get_messages(active_chat_id)

    # =====================================
    # DISPLAY PREVIOUS MESSAGES
    # =====================================

    for message in messages:
        role = message["role"]
        content = message["content"]

        with st.chat_message(role):
            st.markdown(content)

    # =====================================
    # CHAT INPUT
    # =====================================

    user_question = st.chat_input(
        "Ask me anything about your studies..."
    )

    if user_question:

        with st.chat_message("user"):
            st.markdown(user_question)

        # Build history BEFORE saving the current question
        history = []

        for message in messages:
            role = message["role"]
            content = message["content"]

            if role == "user":
                history.append(HumanMessage(content=content))

            elif role == "assistant":
                history.append(AIMessage(content=content))

        save_message(active_chat_id, "user", user_question)

        # =====================================
        # GENERATE AI RESPONSE
        # =====================================

        with st.chat_message("assistant"):

            try:
                response_placeholder = st.empty()
                answer = ""

                for chunk in chain.stream({
                    "study_instruction": study_instruction,
                    "subject_instruction": subject_instruction,
                    "style_instruction": style_instruction,
                    "history": history,
                    "question": user_question
                }):

                    if chunk.content:
                        answer += chunk.content
                        response_placeholder.markdown(answer + "▌")

                response_placeholder.markdown(answer)

                if answer.strip():

                    save_message(
                        active_chat_id,
                        "assistant",
                        answer
                    )

                    if len(messages) == 0:
                        save_conversation(
                            active_chat_id,
                            user_question[:40]
                        )

                else:
                    st.warning("The model returned an empty response.")

            except Exception as e:
                handle_ai_error(e, "Chatbot response")

        st.rerun()

    # =====================================
    # EXPORT CONVERSATION
    # =====================================

    if messages:

        export_text = ""

        for message in messages:
            role = message["role"]
            content = message["content"]

            if role == "user":
                export_text += f"\nYou:\n{content}\n"

            elif role == "assistant":
                export_text += f"\nAI Study Mentor:\n{content}\n"

            export_text += "\n" + "-" * 50 + "\n"

        st.download_button(
            label="📥 Download Conversation",
            data=export_text,
            file_name="AI_Study_Mentor_Conversation.txt",
            mime="text/plain"
        )

# =====================================
# AI QUIZ GENERATOR
# =====================================

st.divider()

st.header("📝 AI Quiz Generator")

st.write(
    "Generate multiple-choice questions and test your knowledge."
)

topic = st.text_input(
    "Enter Quiz Topic",
    key="quiz_topic"
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced"],
    key="quiz_difficulty"
)

num_questions = st.number_input(
    "Number of Questions",
    min_value=1,
    max_value=10,
    value=5,
    key="num_questions"
)


# =====================================
# GENERATE QUIZ
# =====================================

if st.button("Generate Quiz"):

    if topic.strip():

        with st.spinner("Generating your quiz..."):

            try:

                quiz = generate_quiz(
                    topic,
                    difficulty,
                    num_questions
                )

                st.session_state.quiz = quiz

                st.session_state.student_answers = {}

                st.session_state.quiz_submitted = False

                st.session_state.quiz_id = str(uuid.uuid4())

            except Exception as e:

                st.error(f"Quiz generation failed: {e}")

    else:

        st.warning("Please enter a topic.")


# =====================================
# DISPLAY QUIZ
# =====================================

if st.session_state.quiz:

    st.subheader("📚 Your Generated Quiz")

    questions = st.session_state.quiz["questions"]

    # Show questions before submission
    if not st.session_state.quiz_submitted:

        for i, question in enumerate(questions):

            st.markdown(f"### Question {i + 1}")

            st.write(question["question"])

            options = question["options"]

            st.radio(
                "Select your answer:",
                options=list(options.keys()),
                format_func=lambda key, opts=options: (
                    f"{key}. {opts[key]}"
                ),
                index=None,
                key=f"quiz_{st.session_state.quiz_id}_{i}"
            )

            st.divider()

        # Submit quiz
        if st.button("Submit Quiz"):

            student_answers = {}

            for i in range(len(questions)):

                selected_answer = st.session_state.get(
                    f"quiz_{st.session_state.quiz_id}_{i}"
                )

                student_answers[i] = selected_answer

            st.session_state.student_answers = student_answers

            # Calculate score
            score = 0

            for i, question in enumerate(questions):

                if student_answers[i] == question["correct_answer"]:
                    score += 1

            st.session_state.score = score

            st.session_state.total_questions = len(questions)

            st.session_state.quiz_submitted = True

            st.rerun()


    # =====================================
    # QUIZ RESULTS
    # =====================================

    if st.session_state.quiz_submitted:

        st.success("Your quiz has been submitted!")

        score = st.session_state.score

        total = st.session_state.total_questions

        percentage = (score / total) * 100

        st.subheader("🏆 Quiz Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Your Score",
                f"{score}/{total}"
            )

        with col2:
            st.metric(
                "Percentage",
                f"{percentage:.1f}%"
            )

        st.write(f"Correct Answers: {score}")

        st.write(f"Incorrect Answers: {total - score}")

        st.divider()

        # Answer review
        st.subheader("📖 Answer Review")

        for i, question in enumerate(questions):

            correct_answer = question["correct_answer"]

            student_answer = st.session_state.student_answers[i]

            st.markdown(f"### Question {i + 1}")

            st.write(question["question"])

            if student_answer == correct_answer:

                st.success(
                    f"Correct! Your answer: {student_answer}"
                )

            else:

                st.error(
                    "Incorrect! Your answer: "
                    f"{student_answer if student_answer else 'Not answered'}"
                )

                st.info(
                    f"Correct answer: {correct_answer}"
                )

            st.write(
                f"**Explanation:** {question['explanation']}"
            )

            st.divider()

        # Generate another quiz
        if st.button("Generate New Quiz"):

            st.session_state.quiz = None

            st.session_state.student_answers = {}

            st.session_state.quiz_submitted = False

            st.rerun()


# =====================================
# AI TOPIC SUMMARIZER
# =====================================

st.divider()

st.header("📖 AI Topic Summarizer")

st.write(
    "Convert lengthy topics into clear and easy-to-understand summaries."
)

summary_topic = st.text_input(
    "Enter a topic to summarize",
    key="summary_topic"
)

detail_level = st.selectbox(
    "Select Summary Detail",
    ["Short", "Medium", "Detailed"],
    key="summary_detail"
)

if st.button("Generate Summary"):

    if summary_topic.strip():

        with st.spinner("Creating your summary..."):

            try:

                summary = summarize_topic(
                    topic=summary_topic,
                    detail_level=detail_level
                )

                st.session_state.summary = summary

            except Exception as e:

                st.error(f"Summary generation failed: {e}")

    else:

        st.warning("Please enter a topic.")

# Display summary
if st.session_state.get("summary"):

    st.subheader("Your Topic Summary")

    st.markdown(st.session_state.summary)


# =====================================
# AI STUDY NOTES GENERATOR
# =====================================

st.divider()

st.header("📝 AI Study Notes Generator")

notes_topic = st.text_input(
    "Enter topic for study notes",
    key="notes_topic"
)

study_level = st.selectbox(
    "Select Study Level",
    ["Beginner", "Intermediate", "Advanced"],
    key="notes_level"
)

if st.button("Generate Study Notes"):

    if notes_topic.strip():

        with st.spinner("Preparing your study notes..."):

            try:

                notes = generate_study_notes(
                    topic=notes_topic,
                    study_level=study_level
                )

                st.session_state.study_notes = notes

            except Exception as e:
                handle_ai_error(e, "Chatbot response")
    else:

        st.warning("Please enter a topic.")

# Display generated notes
if st.session_state.get("study_notes"):

    st.subheader("Your Study Notes")

    st.markdown(st.session_state.study_notes)


# =====================================
# AI PRACTICE QUESTIONS GENERATOR
# =====================================

st.divider()

st.header("✍️ AI Practice Questions Generator")

practice_topic = st.text_input(
    "Enter a topic for practice",
    key="practice_topic"
)

practice_difficulty = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"],
    key="practice_difficulty"
)

practice_num = st.number_input(
    "Number of Questions",
    min_value=1,
    max_value=15,
    value=5,
    key="practice_num"
)

if st.button("Generate Practice Questions"):

    if practice_topic.strip():

        with st.spinner("Generating practice questions..."):

            try:

                questions = generate_practice_questions(
                    topic=practice_topic,
                    difficulty_level=practice_difficulty,
                    num_questions=practice_num
                )

                st.session_state.practice_questions = questions

            except Exception as e:

                st.error(f"Question generation failed: {e}")

    else:

        st.warning("Please enter a topic.")

# Display questions
if st.session_state.get("practice_questions"):

    st.subheader("📚 Your Practice Questions")

    st.markdown(st.session_state.practice_questions)
