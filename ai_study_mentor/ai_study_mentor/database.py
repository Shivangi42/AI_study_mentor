import sqlite3

# Connect to database
def get_connection():
    conn = sqlite3.connect(
        "study_mentor.db",
        timeout=30
    )
    return conn
# Create database tables
def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Store conversations
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id TEXT PRIMARY KEY,
            title TEXT
        )
    """)

    # Store messages
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT,
            role TEXT,
            content TEXT,
            FOREIGN KEY (conversation_id)
            REFERENCES conversations(id)
        )
    """)

    # Save a new conversation
def save_conversation(chat_id, title):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO conversations (id, title) VALUES (?, ?)",
        (chat_id, title)
    )

    conn.commit()
    conn.close()


# Save a message
def save_message(chat_id, role, content):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            (chat_id, role, content)
        )

        conn.commit()

    finally:
        conn.close()
# Get all conversations
def get_conversations():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, title FROM conversations ORDER BY rowid DESC"
    )

    conversations = cursor.fetchall()

    conn.close()

    return conversations


# Get messages of a particular conversation
def get_messages(chat_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT role, content
        FROM messages
        WHERE conversation_id = ?
        ORDER BY id
        """,
        (chat_id,)
    )

    messages = cursor.fetchall()

    conn.close()

    return [
        {"role": role, "content": content}
        for role, content in messages
    ]

# Delete a conversation
def delete_conversation(chat_id):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        # First delete all messages of this conversation
        cursor.execute(
            "DELETE FROM messages WHERE conversation_id = ?",
            (chat_id,)
        )

        # Then delete the conversation
        cursor.execute(
            "DELETE FROM conversations WHERE id = ?",
            (chat_id,)
        )

        conn.commit()

    finally:
        conn.close()

    # Rename a conversation
def rename_conversation(chat_id, new_title):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE conversations
            SET title = ?
            WHERE id = ?
            """,
            (new_title, chat_id)
        )

        conn.commit()

    finally:
        conn.close()

# Clear messages but keep the conversation
def clear_conversation(chat_id):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        # Delete all messages of this conversation
        cursor.execute(
            """
            DELETE FROM messages
            WHERE conversation_id = ?
            """,
            (chat_id,)
        )

        # Reset conversation title
        cursor.execute(
            """
            UPDATE conversations
            SET title = ?
            WHERE id = ?
            """,
            ("New Conversation", chat_id)
        )

        conn.commit()

    finally:
        conn.close()




