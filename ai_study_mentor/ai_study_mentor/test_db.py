from database import (
    create_tables,
    save_conversation,
    save_message,
    get_conversations,
    get_messages
)

create_tables()

save_conversation("chat_101", "Learn Python")

save_message("chat_101", "user", "What is Python?")
save_message(
    "chat_101",
    "assistant",
    "Python is a programming language."
)

print("All conversations:")
print(get_conversations())

print("\nMessages:")
print(get_messages("chat_101"))