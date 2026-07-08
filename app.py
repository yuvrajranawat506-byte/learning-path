import streamlit as st

from utils import run_agent_sync

st.set_page_config(
    page_title="MCP Learning Path Generator",
    page_icon="🎓",
    layout="wide",
)

st.title("Model Context Protocol (MCP) - Learning Path Generator")
st.caption("NxtWave MCP Workshop Project | Streamlit + Gemini + Pipedream MCP Servers")

if "current_step" not in st.session_state:
    st.session_state.current_step = ""
if "progress" not in st.session_state:
    st.session_state.progress = 0.0
if "last_section" not in st.session_state:
    st.session_state.last_section = ""
if "is_generating" not in st.session_state:
    st.session_state.is_generating = False

st.sidebar.header("Configuration")

google_api_key = st.sidebar.text_input(
    "Google AI Studio API Key",
    type="password",
    help="Get a free key from https://aistudio.google.com/apikey",
)

st.sidebar.subheader("Pipedream MCP Server URLs")
youtube_pipedream_url = st.sidebar.text_input(
    "YouTube URL (Required)",
    placeholder="https://your-youtube-mcp-endpoint.m.pipedream.net",
)

secondary_tool = st.sidebar.radio(
    "Select Secondary Tool:",
    ["Drive", "Notion"],
)

if secondary_tool == "Drive":
    drive_pipedream_url = st.sidebar.text_input(
        "Google Drive URL",
        placeholder="https://your-drive-mcp-endpoint.m.pipedream.net",
    )
    notion_pipedream_url = None
else:
    notion_pipedream_url = st.sidebar.text_input(
        "Notion URL",
        placeholder="https://your-notion-mcp-endpoint.m.pipedream.net",
    )
    drive_pipedream_url = None

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
**How to get Pipedream URLs**
1. Go to [pipedream.com](https://pipedream.com) and sign in
2. Create MCP servers for YouTube (required) and Drive or Notion
3. Connect Google/Notion and copy each endpoint URL
"""
)

st.info(
    """
**Quick Guide**
1. Enter your Google AI Studio API key and YouTube Pipedream URL (required)
2. Select and configure your secondary tool (Google Drive or Notion)
3. Enter a clear learning goal, for example:
   - "I want to learn Python basics in 3 days"
   - "I want to learn data science basics in 10 days"
"""
)

st.header("Enter Your Goal")
user_goal = st.text_input(
    "Enter your learning goal:",
    placeholder="I want to learn React fundamentals in 5 days",
    help="Describe what you want to learn. The AI agent will create a day-wise path using YouTube and your selected tool.",
)

progress_container = st.container()
progress_bar = st.empty()


def update_progress(message: str) -> None:
    st.session_state.current_step = message

    if "Setting up agent with tools" in message:
        section = "Setup"
        st.session_state.progress = 0.1
    elif "Added Google Drive integration" in message or "Added Notion integration" in message:
        section = "Integration"
        st.session_state.progress = 0.2
    elif "Creating AI agent" in message:
        section = "Setup"
        st.session_state.progress = 0.3
    elif "Generating your learning path" in message:
        section = "Generation"
        st.session_state.progress = 0.5
    elif "Learning path generation complete" in message:
        section = "Complete"
        st.session_state.progress = 1.0
        st.session_state.is_generating = False
    else:
        section = st.session_state.last_section or "Progress"

    st.session_state.last_section = section
    progress_bar.progress(st.session_state.progress)

    with progress_container:
        if message == "Learning path generation complete!":
            st.success("All steps completed!")
        else:
            prefix = "✓" if st.session_state.progress >= 0.5 else "→"
            st.write(f"{prefix} {message}")


if st.button(
    "Generate Learning Path",
    type="primary",
    disabled=st.session_state.is_generating,
):
    if not google_api_key:
        st.error("Please enter your Google API key in the sidebar.")
    elif not youtube_pipedream_url:
        st.error("YouTube URL is required. Please enter your Pipedream YouTube URL in the sidebar.")
    elif (secondary_tool == "Drive" and not drive_pipedream_url) or (
        secondary_tool == "Notion" and not notion_pipedream_url
    ):
        st.error(f"Please enter your Pipedream {secondary_tool} URL in the sidebar.")
    elif not user_goal.strip():
        st.warning("Please enter your learning goal.")
    else:
        try:
            st.session_state.is_generating = True
            st.session_state.current_step = ""
            st.session_state.progress = 0.0
            st.session_state.last_section = ""

            result = run_agent_sync(
                google_api_key=google_api_key,
                youtube_pipedream_url=youtube_pipedream_url,
                drive_pipedream_url=drive_pipedream_url,
                notion_pipedream_url=notion_pipedream_url,
                user_goal=user_goal.strip(),
                progress_callback=update_progress,
            )

            st.header("Your Learning Path")
            if result and "messages" in result:
                for msg in result["messages"]:
                    st.markdown(msg.content)
            else:
                st.error("No results were generated. Please try again.")
                st.session_state.is_generating = False
        except Exception as exc:
            st.error(f"An error occurred: {exc}")
            st.error("Please check your API keys and Pipedream URLs, then try again.")
            st.session_state.is_generating = False
