# 🤖 TaskBuddy – AI-Powered Personal Task Manager

TaskBuddy is a conversational AI-powered personal productivity assistant built using Python and OpenRouter. It helps users organize their daily tasks, manage priorities, and track completed activities through natural language conversations.

Instead of manually maintaining a to-do list, users can simply tell TaskBuddy what they need to do, what they've completed, or what they want to remove. The assistant interprets these instructions and maintains an updated task list throughout the conversation.

## 🚀 Project Overview

TaskBuddy is designed to make everyday task management simple through conversational AI.

Users can interact with the assistant using natural language:

- Add new tasks.
- Mark existing tasks as completed.
- Remove tasks when they are no longer required.
- Automatically categorize tasks into logical categories.
- Identify high-priority tasks.
- Maintain conversational context.
- Display an updated to-do list after every response.

### Example Interaction

**User:** I need to complete Python assignments and buy groceries.

**TaskBuddy:** Both tasks have been added to your list.

📋 CURRENT TO-DO LIST

**Remaining**
- [ ] Complete Python assignments (Work)
- [ ] Buy groceries (Errands)

**User:** I completed my Python assignment.

**TaskBuddy:** Great! I've marked your Python assignment as completed.

📋 CURRENT TO-DO LIST

**Remaining**
- [ ] Buy groceries (Errands)

**Completed today**
- [x] Complete Python assignments (Work)

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenAI Python SDK | Communicating with the LLM API |
| OpenRouter | API gateway for accessing AI models |
| NVIDIA Nemotron 3.5 Super | Language model used for conversational task management |
| python-dotenv | Loading environment variables |
| Git & GitHub | Version control and project hosting |

## 🧠 LLM Selection: NVIDIA Nemotron 3.5 Super

TaskBuddy currently uses the following model:

`nvidia/nemotron-3.5-super-vl:free`

The model is accessed through OpenRouter.

### Why NVIDIA Nemotron?

The NVIDIA Nemotron model was selected for the initial implementation because:

1. **Free-tier access:** The `:free` offering makes it suitable for experimentation and development without initially incurring model inference costs.
2. **Conversational interaction:** TaskBuddy needs a model capable of interpreting natural-language instructions and generating structured conversational responses.
3. **Instruction following:** The system prompt guides the model to interpret task-related instructions and maintain a consistent to-do list format.
4. **Experimentation:** Using an accessible model makes it easier to experiment with prompt engineering, conversation history, and agent behaviour.

The model can be changed in the future depending on response quality, latency, availability, and cost.

*Note: Free model availability, rate limits, and usage restrictions are controlled by the provider and may change.*

## 🌐 Why OpenRouter?

Instead of integrating directly with an individual model provider, TaskBuddy uses OpenRouter as its AI API gateway.

OpenRouter provides a unified API interface to access models from different AI providers.

### Advantages of using OpenRouter

- **Multiple model access:** Access models from different providers through a common API.
- **Simplified integration:** Use an OpenAI-compatible API interface.
- **Model flexibility:** Switch between supported models without completely changing the application architecture.
- **Experimentation:** Compare different models based on response quality, speed, and availability.
- **Free model options:** Experiment with available free-tier models.

### How TaskBuddy connects to OpenRouter

TaskBuddy uses the OpenAI Python SDK with a customized API endpoint.

```python
from openai import OpenAI
import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
```

Although the OpenAI SDK is used, the requests are sent to OpenRouter rather than directly to OpenAI.

The selected model is specified in the chat completion request:

```python
response = client.chat.completions.create(
    model="nvidia/nemotron-3.5-super-vl:free",
    messages=messages
)
```

OpenRouter routes the request to the selected model.

---

## 🏗️ Current Architecture

The initial implementation follows a simple conversational architecture.

```text
             User
               |
               v
        Python CLI Interface
               |
               v
        Conversation History
               |
               v
          System Prompt
               |
               v
        OpenAI Python SDK
               |
               v
           OpenRouter
               |
               v
    NVIDIA Nemotron Model
               |
               v
       Generated Response
               |
               v
        Updated Task List
```

### Conversation Context Management

TaskBuddy maintains a conversation history using a Python list named `messages`.

The conversation begins with a system prompt, followed by user messages and assistant responses.

The complete message history is passed to the model with each request, allowing it to understand previous interactions.

Currently, conversation history is maintained in application memory and is reset when the application restarts.

---

## 📂 Project Structure

```text
TaskBuddy/
│
├── index.py
├── system_prompt.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `index.py` | Main application, user interaction, API integration, and conversation management. |
| `system_prompt.py` | Contains the system instructions defining TaskBuddy's behaviour. |
| `requirements.txt` | Lists Python dependencies required to run the project. |
| `.env` | Stores the OpenRouter API key locally. |
| `.gitignore` | Prevents sensitive files and unnecessary directories from being tracked by Git. |
| `README.md` | Project documentation. |

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above.
- Git.
- An OpenRouter account.
- An OpenRouter API key.

### 1. Clone the repository

```bash
git clone https://github.com/cddharth/TaskBuddy.git
cd TaskBuddy
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

You can obtain an API key from:

https://openrouter.ai/

### 5. Run TaskBuddy

```bash
python index.py
```

Start interacting with TaskBuddy through your terminal.

---

## 🔐 Security

TaskBuddy uses environment variables to protect API credentials.

- API keys are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- Virtual environments are excluded from version control.
- API credentials should never be hardcoded into source files or committed to GitHub.

Never publish your API key in a public repository.

---

## 🚧 Current Limitations

This is the initial version of TaskBuddy.

Current limitations include:

- Conversation history is stored in memory and does not persist after restarting the application.
- Tasks are maintained through conversational context rather than a dedicated database.
- No automatic notifications or scheduled reminders.
- Currently operates through a command-line interface.
- No dedicated multi-agent orchestration yet.

---

## 🗺️ Future Development Roadmap

The project will gradually evolve from a simple conversational task manager into a more intelligent personal productivity assistant.

Planned enhancements:

- [ ] Persistent conversation memory.
- [ ] Database integration using SQLite or PostgreSQL.
- [ ] Task creation, updating, and deletion through dedicated tools.
- [ ] Task prioritization and deadline management.
- [ ] Daily and weekly planning.
- [ ] Multi-conversation context management.
- [ ] Specialized AI agents for task management, planning, and goal tracking.
- [ ] Supervisor agent for coordinating multiple agents.
- [ ] Web-based user interface.
- [ ] Calendar integration and automated reminders.

---

## 🎯 Project Objective

TaskBuddy is an ongoing learning and development project focused on exploring:

- LLM API integration.
- Prompt engineering.
- Conversational AI.
- Context and memory management.
- Tool calling and agent workflows.
- Multi-agent system architecture.

The long-term goal is to develop TaskBuddy into an intelligent personal AI assistant that can help users organize, plan, and execute their everyday activities.

---

## 👨‍💻 Author

**Siddhartha Sarkar**

GitHub: https://github.com/cddharth

**Project Repository:** https://github.com/cddharth/TaskBuddy

*Built with Python, OpenRouter, and NVIDIA Nemotron.*