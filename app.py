
import os
import time
import streamlit as st

# ---------------------------------------------------------------
# STREAMLIT CONFIGURATION
# ---------------------------------------------------------------
st.set_page_config(
    page_title="ResearchMind",
    page_icon="🔎",
    layout="wide"
)

# Load API key from Streamlit Cloud Secrets
# This must happen before importing agents.py
try:
    os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
except (KeyError, FileNotFoundError):
    pass

# Import agents after configuring the API key
from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)

# ---------------------------------------------------------------
# STYLING
# ---------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Inter:wght@400;500;600&family=Space+Mono&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif;
    color: #e8e6e1;
}
.stApp {
    background: radial-gradient(1200px 500px at 50% -10%, rgba(255,122,26,0.12), transparent 60%), #0b0d12;
}
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1150px; padding-top: 3rem; padding-bottom: 3rem; }

/* Hero */
.eyebrow { font-family: 'Space Mono', monospace; font-size: 12px; letter-spacing: 3px; color: #ff7a1a; margin-bottom: 10px; }
.hero h1 { font-family: 'Syne', sans-serif; font-weight: 800; font-size: 76px; line-height: 1; margin: 0 0 18px 0; color: #f3efe6; }
.hero h1 span { color: #ff7a1a; }
.hero p { color: #9aa0ab; font-size: 16px; max-width: 520px; line-height: 1.6; margin-bottom: 30px; }

/* Small labels */
.label { font-family: 'Space Mono', monospace; font-size: 12px; letter-spacing: 2px; color: #ff7a1a; margin: 10px 0 6px 0; }
.try-label { font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 2px; color: #5d6370; margin: 14px 0 6px 0; }

/* Text input */
.stTextInput input {
    background: #1a1d24; color: #f3efe6; border: 1px solid #2a2e38;
    border-radius: 10px; padding: 12px 14px; font-size: 15px;
}
.stTextInput input:focus { border-color: #ff7a1a; box-shadow: 0 0 0 1px #ff7a1a; }
.stTextInput label { display: none; }

/* Run button (primary) */
button[kind="primary"], button[data-testid="stBaseButton-primary"] {
    width: 100%; background: linear-gradient(90deg, #ff8a2a, #ff5a1f); color: white;
    border: none; border-radius: 10px; padding: 14px 0; font-weight: 600; font-size: 15px;
    box-shadow: 0 8px 30px rgba(255,106,26,0.35); transition: all 0.2s ease;
}
button[kind="primary"]:hover, button[data-testid="stBaseButton-primary"]:hover {
    transform: translateY(-2px); box-shadow: 0 12px 36px rgba(255,106,26,0.5); color: white; border: none;
}

/* Example chips (secondary buttons) */
button[kind="secondary"], button[data-testid="stBaseButton-secondary"] {
    background: #14171d; color: #aab0bb; border: 1px solid #23262e;
    border-radius: 8px; font-size: 12px; padding: 4px 12px; min-height: 0;
}
button[kind="secondary"]:hover, button[data-testid="stBaseButton-secondary"]:hover {
    border-color: #ff7a1a; color: #ff7a1a; background: #14171d;
}

/* Pipeline panel */
.pipe-title { font-family: 'Syne', sans-serif; font-size: 22px; font-weight: 700; color: #f3efe6; margin: 6px 0 14px 0; }
.step {
    background: #11141a; border: 1px solid #1d2028; border-left: 3px solid #23262e;
    border-radius: 12px; padding: 16px 18px; margin-bottom: 14px; transition: all 0.3s ease;
}
.step-top { display: flex; justify-content: space-between; align-items: center; }
.num { font-family: 'Space Mono', monospace; color: #ff7a1a; font-size: 12px; margin-right: 12px; }
.name { font-weight: 600; font-size: 15px; color: #f3efe6; }
.badge { font-family: 'Space Mono', monospace; font-size: 11px; letter-spacing: 1px; color: #5d6370; }
.desc { color: #6c7280; font-size: 13px; margin-top: 6px; }

.step.running { border-left-color: #ff7a1a; background: #171413; box-shadow: 0 0 24px rgba(255,122,26,0.18); animation: pulse 1.4s infinite; }
.step.running .badge { color: #ff7a1a; }
.step.done { border-left-color: #3ecf8e; }
.step.done .badge { color: #3ecf8e; }
.step.error { border-left-color: #ff4d4d; }
.step.error .badge { color: #ff4d4d; }
@keyframes pulse { 0% {box-shadow: 0 0 10px rgba(255,122,26,0.10);} 50% {box-shadow: 0 0 28px rgba(255,122,26,0.30);} 100% {box-shadow: 0 0 10px rgba(255,122,26,0.10);} }

/* Results tabs */
.results-title { font-family: 'Syne', sans-serif; font-size: 30px; font-weight: 800; margin: 40px 0 10px 0; color: #f3efe6; }
.stTabs [data-baseweb="tab"] { color: #8a909c; }
.stTabs [aria-selected="true"] { color: #ff7a1a; }
.stTabs [data-baseweb="tab-highlight"] { background-color: #ff7a1a; }
.stDownloadButton button { background: #14171d; color: #e8e6e1; border: 1px solid #2a2e38; border-radius: 8px; }
.stDownloadButton button:hover { border-color: #ff7a1a; color: #ff7a1a; }

/* Footer */
.footer { text-align: center; font-family: 'Space Mono', monospace; font-size: 11px; color: #4a4f5a; margin-top: 60px; }
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------
# HELPERS
# ---------------------------------------------------------------
STEPS = [
    ("01", "Search Agent", "Gathers recent web information"),
    ("02", "Reader Agent", "Scrapes & extracts deep content"),
    ("03", "Writer Chain", "Drafts the full research report"),
    ("04", "Critic Chain", "Reviews & scores the report"),
]


def to_text(content):
    # Some models return a list of blocks instead of a plain string
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                parts.append(block.get("text", ""))
            else:
                parts.append(str(block))
        return "\n".join(parts)
    return str(content)


def render_pipeline(statuses, times):
    html = '<div class="pipe-title">Pipeline</div>'
    for i, (num, name, desc) in enumerate(STEPS):
        status = statuses[i]
        label = status.upper()
        if status == "done" and times[i] is not None:
            label = f"DONE · {times[i]:.0f}s"
        html += (
            f'<div class="step {status}">'
            f'<div class="step-top"><div><span class="num">{num}</span><span class="name">{name}</span></div>'
            f'<span class="badge">{label}</span></div>'
            f'<div class="desc">{desc}</div></div>'
        )
    return html


def set_topic(text):
    st.session_state.topic = text


if "topic" not in st.session_state:
    st.session_state.topic = ""

# ---------------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------------
left, right = st.columns([1.1, 1], gap="large")

# Right side: pipeline panel
with right:
    pipe_box = st.empty()

# Default pipeline status
if "results" in st.session_state:
    statuses = ["done"] * 4
    times = st.session_state.get("times", [None] * 4)
else:
    statuses = ["waiting"] * 4
    times = [None] * 4

pipe_box.markdown(render_pipeline(statuses, times), unsafe_allow_html=True)

# Left side: hero + input
with left:
    st.markdown(
        '<div class="hero">'
        '<div class="eyebrow">AI RESEARCH ASSISTANT</div>'
        '<h1>Research<span>Mind</span></h1>'
        '<p>Four specialized AI agents collaborate — searching, scraping, writing, and critiquing — '
        'to deliver a polished research report on any topic.</p></div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="label">RESEARCH TOPIC</div>', unsafe_allow_html=True)
    st.text_input("Topic", key="topic", placeholder="e.g. Quantum computing breakthroughs in 2026")
    run_clicked = st.button("⚡ Run Research Pipeline", type="primary")

    st.markdown('<div class="try-label">TRY →</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    examples = ["LLM agents 2026", "CRISPR gene editing", "Fusion energy progress"]
    for col, example in zip([c1, c2, c3], examples):
        with col:
            st.button(example, key=f"chip_{example}", on_click=set_topic, args=(example,))

# ---------------------------------------------------------------
# RUN THE PIPELINE
# ---------------------------------------------------------------
if run_clicked:
    topic = st.session_state.topic.strip()

    if not topic:
        st.warning("Please enter a topic first.")
    else:
        st.session_state.pop("results", None)
        statuses = ["waiting"] * 4
        times = [None] * 4
        state = {}
        current = 0

        def refresh():
            pipe_box.markdown(render_pipeline(statuses, times), unsafe_allow_html=True)

        try:
            # Step 1 - Search agent
            current = 0
            statuses[0] = "running"
            refresh()
            start = time.time()
            search_agent = build_search_agent()
            search_result = search_agent.invoke({
                "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })
            state["search_results"] = to_text(search_result["messages"][-1].content)
            times[0] = time.time() - start
            statuses[0] = "done"
            refresh()

            # Step 2 - Reader agent
            current = 1
            statuses[1] = "running"
            refresh()
            start = time.time()
            reader_agent = build_reader_agent()
            reader_result = reader_agent.invoke({
                "messages": [("user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{state['search_results'][:800]}"
                )]
            })
            state["scraped_content"] = to_text(reader_result["messages"][-1].content)
            times[1] = time.time() - start
            statuses[1] = "done"
            refresh()

            # Step 3 - Writer chain
            current = 2
            statuses[2] = "running"
            refresh()
            start = time.time()
            research_combined = (
                f"SEARCH RESULTS : \n {state['search_results']} \n\n"
                f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
            )
            state["report"] = to_text(writer_chain.invoke({
                "topic": topic,
                "research": research_combined
            }))
            times[2] = time.time() - start
            statuses[2] = "done"
            refresh()

            # Step 4 - Critic chain
            current = 3
            statuses[3] = "running"
            refresh()
            start = time.time()
            state["feedback"] = to_text(critic_chain.invoke({
                "report": state["report"]
            }))
            times[3] = time.time() - start
            statuses[3] = "done"
            refresh()

            st.session_state.results = state
            st.session_state.times = times

        except Exception as e:
            statuses[current] = "error"
            refresh()
            st.error(f"Something went wrong: {e}")

# ---------------------------------------------------------------
# SHOW RESULTS
# ---------------------------------------------------------------
if "results" in st.session_state:
    results = st.session_state.results
    st.markdown('<div class="results-title">Results</div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Final Report",
        "🧐 Critic Review",
        "🔎 Search Results",
        "🌐 Scraped Content"
    ])

    with tab1:
        st.markdown(results["report"])
        st.download_button(
            "⬇ Download Report",
            data=results["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )
    with tab2:
        st.markdown(results["feedback"])
    with tab3:
        st.markdown(results["search_results"])
    with tab4:
        st.markdown(results["scraped_content"])

st.markdown(
    '<div class="footer">ResearchMind · Powered by LangChain multi-agent pipeline · Built with Streamlit</div>',
    unsafe_allow_html=True,
)
