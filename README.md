<div align="center">

# 🔎 ResearchMind

### A multi-agent AI research system with a Streamlit interface

Four specialized AI agents collaborate to **search, read, write and critique**, turning any topic into a polished research report.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-FF7A1A?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## ✨ Overview

**ResearchMind** takes a single research topic and runs it through a four-step AI pipeline. Each agent has one job, and each one hands its output to the next:

1. **Search Agent** finds recent, reliable information on the web.
2. **Reader Agent** picks the best source and scrapes it for deeper content.
3. **Writer Chain** combines everything into a structured research report.
4. **Critic Chain** reviews the report and gives feedback.

The Streamlit UI shows the pipeline live, so you can watch each agent go from `WAITING` to `RUNNING` to `DONE`.

---

## 📸 Demo

> Add a screenshot of the app here: save it as `assets/screenshot.png` and it will show up below.

<div align="center">

![ResearchMind UI](assets/screenshot.png)

</div>

---

## 🚀 Features

- 🤖 **Multi-agent pipeline** with search, reader, writer and critic stages
- 🎨 **Modern dark UI** with an orange accent, built entirely in Streamlit
- ⚡ **Live pipeline tracker** showing the status and time taken for every step
- 💡 **One-click example topics** to try the app quickly
- 📑 **Tabbed results** with Final Report, Critic Review, Search Results and Scraped Content
- ⬇️ **Download the report** as a Markdown file
- 🖥️ **Terminal mode** is still available through `pipeline.py`

---

## 🧠 How It Works

```mermaid
flowchart LR
    A[📝 Research Topic] --> B[🔍 Search Agent]
    B -->|search results| C[📖 Reader Agent]
    C -->|scraped content| D[✍️ Writer Chain]
    D -->|draft report| E[🧐 Critic Chain]
    E --> F[📄 Final Report + Feedback]
```

| Step | Component | What it does |
|------|-----------|--------------|
| 1 | Search Agent | Searches the web for recent and reliable information on the topic |
| 2 | Reader Agent | Chooses the most relevant URL and scrapes it for deeper content |
| 3 | Writer Chain | Merges search results and scraped content into a full report |
| 4 | Critic Chain | Reviews the report and returns feedback |

---

## 🛠️ Tech Stack

| Area | Tools |
|------|-------|
| Language | Python |
| UI | Streamlit |
| Agent framework | LangChain, LangGraph |
| LLM | Google Gemini (`langchain-google-genai`) |
| Web search | Tavily |
| Web scraping | Requests, BeautifulSoup |

---

## 📁 Project Structure

```
MULTI AGENT SYSTEM/
├── app.py            # Streamlit UI (run this)
├── pipeline.py       # Core pipeline, also runs in the terminal
├── agents.py         # Search, reader, writer and critic definitions
├── tools.py          # Web search and scraping tools
├── requirements.txt  # Python dependencies
├── .env              # API keys (not committed)
└── assets/           # Screenshots for this README
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/Taiba-07/multi-agent-research-system.git
cd multi-agent-research-system
```

### 2. Create a virtual environment

Using [uv](https://github.com/astral-sh/uv):

```bash
uv venv
.venv\Scripts\activate
```

On macOS or Linux, activate with `source .venv/bin/activate`.

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Add your API keys

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> 🔒 `.env` is listed in `.gitignore`, so your keys are never pushed to GitHub.

---

## ▶️ Run the App

**Streamlit UI**

```bash
python -m streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

**Terminal mode**

```bash
python pipeline.py
```

---

## 💡 Example Topics

- `LLM agents 2026`
- `CRISPR gene editing`
- `Fusion energy progress`
- `Quantum computing breakthroughs`

---

## 🗺️ Roadmap

- [ ] Export reports as PDF
- [ ] Let the critic trigger an automatic rewrite loop
- [ ] Scrape multiple sources instead of one
- [ ] Add source citations in the final report
- [ ] Deploy on Streamlit Community Cloud

---

## 🤝 Contributing

Ideas and pull requests are welcome. Fork the repo, create a branch, and open a PR.

---

## 👩‍💻 Author

**Taiba**
Computer Science Engineering student, building projects in AI/ML and fintech.

[![GitHub](https://img.shields.io/badge/GitHub-Taiba--07-181717?style=for-the-badge&logo=github)](https://github.com/Taiba-07)

---

<div align="center">

⭐ If you found this project useful, consider giving it a star.

</div>
