# LangGraph AI Agent

## Introduction
This project is an AI agent developed using LangGraph and Google's Gemini API. It uses three tools to search information, perform calculations, and retrieve support ticket details with human approval.

## Technologies Used
- Python
- LangGraph
- LangChain
- Google Gemini API
- python-dotenv

## Features
- AI-powered conversational agent.
- RAG-based information search.
- Calculator tool.
- Support ticket lookup with human approval.
- Conversation memory.
- Visible state trace.
- Execution-step limit.

## Tools

### 1. RAG Search
Searches sample information about government schemes such as PM-KISAN and scholarships.

### 2. Ticket Lookup
Retrieves sample support ticket details after human approval.

### 3. Calculator
Performs addition, subtraction, multiplication, and division.

## Project Structure

```text
LangGraph-Agent/
├── main.py
├── conversations.md
├── README.md
├── .env
├── .gitignore
└── .venv/
```

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install langgraph langchain langchain-google-genai python-dotenv
```

## API Configuration

Create a `.env` file and add your Gemini API key:

```text
GOOGLE_API_KEY=your_api_key_here
```

Do not upload your API key to GitHub.

## Run the Project

```powershell
python main.py
```

## Sample Inputs

- What is PM-KISAN?
- Calculate 500 multiplied by 12.
- Look up ticket 101.

Ticket lookup requires human approval before retrieving ticket information.

## Testing

The test conversations and their results are documented in `conversations.md`.

## Conclusion

This project demonstrates an AI agent using LangGraph, multiple tools, conversation memory, human approval, and state tracing.