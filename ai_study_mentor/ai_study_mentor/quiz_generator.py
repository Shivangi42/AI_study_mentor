
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")

parser = JsonOutputParser()


def generate_quiz(topic, difficulty, num_questions):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
(
    "system",
    "You are an expert quiz generator. "
    "Generate multiple-choice questions based on the given topic. "
    "Follow the requested difficulty level. "
    "Each question must have four options and exactly one correct answer. "

    "Return the result in JSON format with this structure: "
    "{{"
    "  \"questions\": ["
    "    {{"
    "      \"question\": \"Question text\","
    "      \"options\": {{"
    "        \"A\": \"Option A\","
    "        \"B\": \"Option B\","
    "        \"C\": \"Option C\","
    "        \"D\": \"Option D\""
    "      }},"
    "      \"correct_answer\": \"A\","
    "      \"explanation\": \"Explanation of the correct answer\""
    "    }}"
    "  ]"
    "}}"
)        ),
        (
            "human",
            "Topic: {topic}\n"
            "Difficulty: {difficulty}\n"
            "Number of questions: {num_questions}"
        )
    ])

    chain = prompt | model | parser

    response = chain.invoke({
        "topic": topic,
        "difficulty": difficulty,
        "num_questions": num_questions
    })

    return response
