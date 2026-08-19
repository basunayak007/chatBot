"""
Gemini chatbot with a built-in knowledge base.

How it works:
    Put all your reference documents (PDF, DOCX, TXT, etc.) inside the
    "knowledge" folder next to this script. Every time you start the bot,
    it uploads and reads all of them, then answers your questions using
    that content as its source of truth.

Setup:
    uv add google-genai python-dotenv

.env file (same folder) must contain:
    GEMINI_API_KEY=your_api_key_here

Run:
    uv run python chatbot.py
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Make sure it's set in your .env file.")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash"
KNOWLEDGE_DIR = "knowledge"

SYSTEM_INSTRUCTION = (
    "You are a helpful support assistant. Answer questions using ONLY the "
    "reference documents provided to you. If the answer isn't in the "
    "documents, say you don't have that information instead of guessing. "
    "Be concise and cite which document you got the answer from when possible."
)


def load_knowledge_base():
    """Upload every file in the knowledge folder and return the list of uploaded files."""
    if not os.path.isdir(KNOWLEDGE_DIR):
        os.makedirs(KNOWLEDGE_DIR)
        print(f"Created '{KNOWLEDGE_DIR}' folder — add your documents there and restart.\n")
        return []

    files = [
        f for f in os.listdir(KNOWLEDGE_DIR)
        if os.path.isfile(os.path.join(KNOWLEDGE_DIR, f))
    ]

    if not files:
        print(f"No documents found in '{KNOWLEDGE_DIR}'. Add files there and restart.\n")
        return []

    uploaded = []
    for filename in files:
        path = os.path.join(KNOWLEDGE_DIR, filename)
        try:
            print(f"Loading knowledge base file: {filename} ...")
            uploaded_file = client.files.upload(file=path)
            uploaded.append(uploaded_file)
        except Exception as e:
            print(f"Failed to load {filename}: {e}")

    return uploaded


# --- Startup: load knowledge base ---
knowledge_files = load_knowledge_base()

chat = client.chats.create(
    model=MODEL,
    config={"system_instruction": SYSTEM_INSTRUCTION},
)

if knowledge_files:
    print("Indexing knowledge base, please wait...")
    intro_message = ["Here are the reference documents for this conversation."] + knowledge_files
    chat.send_message(intro_message)
    print(f"Loaded {len(knowledge_files)} document(s) into the knowledge base.\n")

print("Gemini Support Bot — type 'exit' or 'quit' to stop.\n")

# --- Chat loop ---
while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("Goodbye!")
        break

    if not user_input:
        continue

    try:
        response = chat.send_message(user_input)
        print(f"Gemini: {response.text}\n")
    except Exception as e:
        print(f"Error: {e}\n")