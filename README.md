# Gemini Knowledge-Base Chatbot

A terminal chatbot powered by Google Gemini. It uploads the files in the
`knowledge/` directory when it starts and answers questions using those files
as its source of truth.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- A Gemini API key

## Setup

1. Install the project dependencies:

	```bash
	uv sync
	```

2. Create a `.env` file in the project root:

	```env
	GEMINI_API_KEY=your_api_key_here
	```

3. Add reference documents to the `knowledge/` directory. The included
	`knowledge_london_trip.md` file can be used as a starting example.

## Run

```bash
uv run python chatbot.py
```

The chatbot prints a prompt for your questions. Type `exit` or `quit` to end
the conversation.

## Example Questions

```text
What is the recommended time to visit London?
How much does a round-trip economy flight usually cost?
What documents are needed for a UK visitor visa?
Can you suggest a five-day itinerary?
```

## How It Works

1. The application loads `GEMINI_API_KEY` from `.env`.
2. Every file in `knowledge/` is uploaded to Gemini.
3. The files are added to the current chat as reference documents.
4. Gemini answers questions using the configured support-assistant instructions.

If a question cannot be answered from the uploaded documents, the assistant is
instructed to say that the information is unavailable instead of guessing.

## Project Structure

```text
.
├── chatbot.py
├── knowledge/
│   └── knowledge_london_trip.md
├── pyproject.toml
└── README.md
```

## Security

- Do not commit `.env` or share your Gemini API key.
- Avoid placing private or sensitive documents in `knowledge/` unless you are
  comfortable uploading them to the Gemini API.
