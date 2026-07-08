# MCP Learning Path Generator

Repository: https://github.com/yuvrajranawat506-byte/learning-path

NxtWave MCP Workshop project — a Streamlit app that generates personalized day-wise learning paths using **Model Context Protocol (MCP)**, **Google Gemini**, and **Pipedream MCP servers** (YouTube + Google Drive or Notion).

## Features

- Generate personalized learning paths from a natural-language goal
- YouTube integration for video discovery and playlist creation
- Google Drive or Notion integration to save the learning path document
- Real-time progress tracking in the UI

## Prerequisites

- Python 3.10 or 3.11 (recommended)
- [Google AI Studio API key](https://aistudio.google.com/apikey)
- [Pipedream](https://pipedream.com) MCP server URLs:
  - YouTube (required)
  - Google Drive **or** Notion (optional secondary tool)

## Setup

```bash
cd mcp-learning-path-generator
python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`.

## How to get Pipedream MCP URLs

1. Sign in at [pipedream.com](https://pipedream.com)
2. Create a new MCP server workflow for **YouTube Data API**
3. Connect your Google account and copy the endpoint URL
4. Repeat for **Google Drive** or **Notion**
5. Paste the URLs in the Streamlit sidebar

## Usage

1. Enter your Google AI Studio API key
2. Paste your YouTube Pipedream URL (required)
3. Choose Drive or Notion and paste that URL
4. Enter a goal like: `I want to learn Python basics in 3 days`
5. Click **Generate Learning Path**

The agent will create a day-wise plan, save it to Drive/Notion, and build a YouTube playlist.

## Project Structure

```
mcp-learning-path-generator/
├── app.py           # Streamlit UI
├── utils.py         # MCP agent setup and execution
├── prompt.py        # Agent instructions
├── requirements.txt
└── README.md
```

## Workshop Submission Checklist

- [ ] App runs locally with `streamlit run app.py`
- [ ] Google API key configured
- [ ] Pipedream YouTube MCP URL working
- [ ] Drive or Notion MCP URL working
- [ ] Successfully generated a learning path with document + playlist links
- [ ] Push code to GitHub and submit project link on the workshop portal
- [ ] Share certificate post on LinkedIn (optional)

## Tech Stack

- Streamlit
- LangChain + LangGraph
- langchain-mcp-adapters
- Google Gemini
- Pipedream MCP Servers
