from quiz_generator import generate_quiz

quiz = generate_quiz(
    topic="Python Functions",
    difficulty="Beginner",
    num_questions=3
)

print(quiz)