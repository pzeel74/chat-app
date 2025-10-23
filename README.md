# Simple Chat Application

A simple command-line chat application powered by OpenAI's GPT-3.5-turbo model. Have natural conversations with AI directly from your terminal!

## Features

- 💬 **Conversational AI**: Chat naturally with GPT-3.5-turbo
- 🧠 **Context Awareness**: Maintains conversation history for coherent multi-turn dialogues
- ⚡ **Simple & Lightweight**: No complex dependencies or setup
- 🛡️ **Error Handling**: Graceful handling of API errors and rate limits

## Prerequisites

- Python 3.7 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. **Clone or download this project**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**

   Create a `.env` file in the project directory:
   ```bash
   OPENAI_API_KEY=your_api_key_here
   ```

   Replace `your_api_key_here` with your actual OpenAI API key.

## Usage

Run the application:
```bash
python chat.py
```

Start chatting! Type your messages and press Enter. The AI will remember your conversation context.

To exit, type `quit` or press `Ctrl+C`.

### Example Conversation

```
You: Hello! What's the capital of France?