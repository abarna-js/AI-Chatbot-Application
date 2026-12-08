# AI Chatbot Application

An intermediate-level AI-powered web chatbot created with Python, Flask, HTML, CSS, JavaScript, and the OpenAI API. It maintains recent conversation context and supports multiple response styles.

## 1. Project purpose

- Understand and respond to user questions using a Large Language Model (LLM).
- Provide interactive conversations through a web interface.
- Maintain conversation context for follow-up questions.
- Demonstrate Python programming, API integration, prompt engineering, and chatbot development.

## 2. Features

- Interactive chat interface with separate user and assistant messages.
- AI-generated answers using the OpenAI API.
- Conversation memory for follow-up questions.
- Clear chat / reset conversation option.
- Typing indicator while waiting for the AI.
- Four response styles: helpful, teacher, friendly, and professional.
- Input validation and user-friendly API error messages.
- Responsive design for desktop and mobile browsers.

## 3. Tools and technologies

- Programming language: Python 3.10+
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- AI/LLM: OpenAI API (default model: `gpt-4o-mini`)
- Libraries: Flask, OpenAI Python SDK, python-dotenv
- Conversation data: Python lists and Flask session storage
- Testing: Manual test cases in `tests/test_questions.md`

## 4. Project structure

```text
ai-chatbot-application/
├── frontend/
│   ├── index.html          # Chat interface
│   ├── style.css           # Interface styling
│   └── script.js           # Sends messages and displays responses
├── backend/
│   ├── app.py              # Flask application server
│   ├── chatbot.py          # Chatbot response logic
│   ├── llm_handler.py      # LLM API integration
│   └── memory.py           # Conversation context management
├── tests/
│   └── test_questions.md   # Test cases and result table
├── .env.example            # Example environment configuration
├── .gitignore
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## 5. Installation and setup (Windows)

1. Install Python 3.10 or newer from https://www.python.org/downloads/.
2. Extract the ZIP file.
3. Open the extracted project folder in Visual Studio Code.
4. Open the VS Code terminal.
5. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

6. Activate the environment:

   ```bash
   venv\Scripts\activate
   ```

7. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

8. Make a copy of `.env.example` and name the copy `.env`.
9. Open `.env` and add your own OpenAI API key. Do not share this key.
10. Start the server from the project root folder:

    ```bash
    python backend/app.py
    ```

11. Open this address in your browser:

    http://127.0.0.1:5000

## 6. Installation (macOS / Linux)

From the project root folder:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your API key to `.env`, then start the server:

```bash
python backend/app.py
```

Open http://127.0.0.1:5000.

## 7. How the application works

1. The user enters a question in the web chat interface.
2. JavaScript sends the question and selected response style to the Flask `/chat` endpoint.
3. Flask retrieves recent conversation history from the session.
4. `chatbot.py` prepares the system instruction and conversation messages.
5. `llm_handler.py` sends the messages to the selected LLM using the API.
6. The model response is returned to Flask and displayed in the chat interface.
7. The user and assistant messages are stored in the session for follow-up questions.
8. The Clear chat option calls `/reset` to remove the stored conversation history.

## 8. Testing

Use the test cases in `tests/test_questions.md`. Test normal questions, follow-up questions, context-based questions, unrelated questions, clearing the conversation, missing API configuration, and different response styles. Record the actual output and Pass/Fail result after performing each test.

## 9. Common challenges and tips

- **Incorrect or unexpected answers:** Improve the system instruction and ask clear questions.
- **Context loss:** Keep relevant previous messages in the conversation history.
- **API errors:** Check the API key, internet connection, model access, and API quota.
- **Slow responses:** The interface displays a typing indicator while waiting.
- **API cost:** Limit the amount of conversation history sent to the model.
- **API key exposure:** Keep the key in `.env`; never commit `.env` to GitHub.
- **Long conversations:** This project retains only the most recent 20 conversation messages.

## 10. Expected outcome

A working Python chatbot application that:
- Responds to questions using an LLM.
- Provides an interactive web-based interface.
- Maintains context for follow-up questions.
- Can clear conversation history.
- Provides multiple response styles.
- Includes test cases and project documentation.

## 11. Skills learned

- Python programming and application development.
- Large Language Model integration.
- API integration and management.
- Prompt engineering and chatbot design.
- Conversation history and context management.
- Frontend-backend communication.
- Error handling and software testing.
- Building AI-powered applications.

## Security and limitations

- An OpenAI API key is required. API access and billing are separate from a ChatGPT subscription.
- Never upload your `.env` file or expose your API key.
- The app stores recent conversation history in a Flask client-side session cookie. Do not use this simple development setup for sensitive information or production deployment without reviewing session security and storage.
- The chatbot does not access your personal files or computer.
- Run this development server locally; production deployment needs additional security, HTTPS, and rate limiting.
