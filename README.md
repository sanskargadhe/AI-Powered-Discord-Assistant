# AI-Powered Discord Assistant

An AI-powered Discord bot built using Python and LangChain that provides intelligent conversations, real-time internet searching, and AI-generated images directly within Discord.

## Project Overview

This project integrates multiple AI services to create a Discord assistant capable of handling different types of user requests.

It uses Google's Gemini model as the main LLM, Tavily for searching the internet, and Cloudflare Workers AI for generating images from text prompts.

The LangChain agent automatically selects the appropriate tool depending on the user's request and returns the result directly to Discord.

## Features

- **AI-Powered Conversations:** Uses Google Gemini for answering general questions and generating responses.
- **Real-Time Internet Search:** Integrates Tavily Search API to retrieve current information from the internet.
- **AI Image Generation:** Uses Cloudflare Workers AI with the FLUX.1 Schnell model to generate images from text prompts.
- **Tool Integration:** Uses LangChain agents to decide which tool to execute based on the user's query.
- **Discord Integration:** Interacts with users directly through a Discord bot.

## Technologies Used

- Python
- LangChain
- Google Gemini
- Tavily Search API
- Cloudflare Workers AI
- FLUX.1 Schnell
- Discord.py
- Requests
- Python-dotenv

## Project Structure

```text
AI-Powered-Discord-Assistant/
│
├── agent.py
├── bot.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
│
└── generated_images/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd AI-Powered-Discord-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your API credentials:

```env
DISCORD_API_KEY=your_discord_bot_token
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
```

You can refer to `.env.example` for the required environment variable names.

### 5. Run the Discord Bot

```bash
python bot.py
```

Once the bot starts successfully, it can receive and respond to messages in your Discord server.

## How It Works

1. A user sends a message through Discord.
2. The message is passed to the LangChain agent.
3. Google Gemini processes the request and determines whether an external tool is needed.
4. Depending on the request:
   - Tavily searches the internet for current information.
   - Cloudflare Workers AI generates an image from the provided prompt.
5. The agent processes the tool output and prepares a response.
6. The result is delivered directly to the Discord channel.

## Example Use Cases

**General Conversation**

Ask questions and receive AI-generated responses.

**Internet Search**

Ask questions such as:

```text
Who is the current Prime Minister of India?
```

**Image Generation**

Provide a prompt such as:

```text
Generate an image of a futuristic city at night with flying cars.
```

The generated image is sent directly to the Discord channel.

## Environment Variables and Security

- Never upload your `.env` file to GitHub.
- Keep API keys and Discord bot tokens private.
- Use `.gitignore` to prevent sensitive files from being committed.
- Use `.env.example` to document the required environment variables without exposing credentials.

## Future Improvements

- Deploy the Discord bot on a cloud server for continuous availability.
- Add conversation memory to maintain context across messages.
- Improve error handling and API response management.
- Support additional AI
