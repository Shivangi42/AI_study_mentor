
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")


def summarize_topic(topic, detail_level):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert study assistant.

            Summarize the given topic according to the
            requested detail level.

            Use:
            - Clear headings
            - Important points
            - Simple language
            - Relevant examples when useful
            """
        ),
        (
            "human",
            """
            Topic:
            {topic}

            Detail Level:
            {detail_level}
            """
        )
    ])

    chain = prompt | model

    response = chain.invoke({
        "topic": topic,
        "detail_level": detail_level
    })

    return response.content


def generate_study_notes(topic, study_level):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert academic note-making assistant.

            Create well-organized study notes on the given topic.

            Follow this structure:
            1. Introduction
            2. Important concepts
            3. Detailed explanations
            4. Examples
            5. Key points for revision

            Use clear headings, bullet points and simple language.
            Adjust the explanation according to the student's level.
            """
        ),
        (
            "human",
            """
            Topic: {topic}
            Study Level: {study_level}
            """
        )
    ])

    chain = prompt | model

    response = chain.invoke({
        "topic": topic,
        "study_level": study_level
    })

    return response.content


def generate_practice_questions(topic, difficulty_level, num_questions):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert academic question setter.

            Generate practice questions based on the given topic
            and difficulty level.

            Include a mixture of:
            - Conceptual questions
            - Understanding-based questions
            - Application-based questions

            Number each question clearly.
            Do not provide answers unless explicitly requested.
            """
        ),
        (
            "human",
            """
            Topic: {topic}

            Difficulty Level: {difficulty_level}

            Number of Questions: {num_questions}
            """
        )
    ])

    chain = prompt | model

    response = chain.invoke({
        "topic": topic,
        "difficulty_level": difficulty_level,
        "num_questions": num_questions
    })

    return response.content
