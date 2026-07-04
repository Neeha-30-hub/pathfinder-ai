# 🧭 PATHFINDER AI
### Multi-Agent Career Guidance System for Engineering Students

> *"I built this because I needed it myself"*  
> — BTech 4th Year, Tier-3 College, 2027 Graduate

[![Kaggle](https://img.shields.io/badge/Kaggle-Capstone-blue)](https://kaggle.com)
[![Google ADK](https://img.shields.io/badge/Google-ADK-green)](https://google.com)
[![Gemini](https://img.shields.io/badge/Gemini-1.5Flash-orange)](https://aistudio.google.com)
[![Track](https://img.shields.io/badge/Track-Agents%20for%20Good-purple)](https://kaggle.com)

---

## 🎯 Problem

Every engineering student in a tier-3 college faces the same confusion:
- *"Which domain should I choose?"*
- *"Am I even employable?"*
- *"What do I learn? Where do I start?"*
- *"What if I don't get placed?"*

No honest, personalized answer exists. Career counselors give generic advice. 
YouTube gives information overload. Friends guess. Family panics.

**PATHFINDER AI gives every student a complete, honest, personalized career plan — in minutes.**

---

## 💡 Solution

One input from the student → complete output from **7 specialized AI agents**:

| Agent | What It Does |
|-------|-------------|
| 🔍 **Discovery Agent** | Finds your best-fit engineering domain |
| 📊 **Reality Check Agent** | Gives honest job readiness score (0-100) |
| 🎯 **Skill Gap Agent** | Identifies exact skills you're missing |
| 📅 **Learning Path Agent** | Day-by-day plan with FREE resources only |
| 💼 **Portfolio Builder Agent** | 3 portfolio projects designed for your level |
| 📄 **Resume Agent** | Builds resume from your REAL skills |
| 🔄 **Plan B Agent** | Backup strategy if primary domain doesn't work |

---

## 🏗️ Architecture

```
Student Input
      │
      ▼
┌─────────────────────────────────┐
│      CoordinatorAgent           │  ← Orchestrates all 7 agents
│   (core/coordinator.py)         │    Passes context between agents
└────────────┬────────────────────┘
             │
    ┌────────▼─────────────────────────────────────────┐
    │                  Agent Pipeline                   │
    │                                                   │
    │  [1] DiscoveryAgent ──────→ best domain           │
    │         │                                         │
    │  [2] RealityCheckAgent ───→ readiness score       │
    │         │                                         │
    │  [3] SkillGapAgent ───────→ gaps identified       │
    │         │                                         │
    │  [4] LearningPathAgent ───→ day-by-day plan       │
    │         │                                         │
    │  [5] PortfolioBuilderAgent→ 3 projects            │
    │         │                                         │
    │  [6] ResumeAgent ─────────→ complete resume       │
    │         │                                         │
    │  [7] PlanBAgent ──────────→ backup strategy       │
    └──────────────────────────────────────────────────┘
             │
      ┌──────▼──────┐
      │  Complete   │
      │Career Report│
      └─────────────┘
```

### MCP Integration
PATHFINDER exposes all agents as MCP tools via `mcp/pathfinder_mcp_server.py`,
allowing integration with Antigravity IDE and any MCP-compatible client.

---

## 🔒 Security & Privacy

PATHFINDER is built with **privacy-first** design:

- ✅ **No data stored** — all processing happens in memory only
- ✅ **No logging of PII** — name, email, phone never written to disk
- ✅ **Session wipe on exit** — `SecureSession.wipe()` zeros sensitive fields
- ✅ **No training data** — your input never trains any model
- ✅ **No API keys in code** — loaded from `.env` file only
- ✅ **Single session** — data exists only during the analysis, then gone

```python
# From core/session.py - automatic data erasure
def wipe(self):
    for field in SENSITIVE_FIELDS:  # name, email, phone, address...
        if field in self._data:
            self._data[field] = ""   # overwrite
            del self._data[field]    # then delete
```

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.10+
- Free Gemini API key from [aistudio.google.com](https://aistudio.google.com)

### Step 1: Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/pathfinder-ai.git
cd pathfinder-ai
```

### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set up API key
```bash
cp .env.example .env
# Edit .env and add your Gemini API key
# NEVER commit .env to GitHub
```

### Step 4: Run PATHFINDER
```bash
python main.py
```

### Step 5 (Optional): Run MCP Server
```bash
python mcp/pathfinder_mcp_server.py
```

---

## 🗂️ Project Structure

```
pathfinder-ai/
├── main.py                        # Entry point
├── requirements.txt               # Dependencies
├── .env.example                   # API key template
├── .gitignore                     # Excludes .env and secrets
│
├── core/
│   ├── coordinator.py             # Orchestrates all 7 agents
│   ├── session.py                 # Secure session + PII erasure
│   └── base_agent.py              # Base class for all agents
│
├── agents/
│   ├── agent1_discovery.py        # Domain discovery
│   ├── agent2_reality_check.py    # Job readiness score
│   ├── agent3_skill_gap.py        # Skill gap analysis
│   ├── agent4_learning_path.py    # Learning roadmap
│   ├── agent5_portfolio.py        # Portfolio projects
│   ├── agent6_resume.py           # Resume builder
│   └── agent7_planb.py            # Backup career plan
│
├── mcp/
│   └── pathfinder_mcp_server.py   # MCP server for Antigravity
│
└── utils/
    └── display.py                 # Terminal output formatting
```

---

## 🧪 Running in Kaggle Notebook

```python
# Cell 1: Install
!pip install google-generativeai python-dotenv mcp -q

# Cell 2: Set API key securely
import os
os.environ["GEMINI_API_KEY"] = "your_key_here"  # Use Kaggle Secrets instead

# Cell 3: Run
!python main.py
```

---

## 🌐 Live Demo

- **Hugging Face Demo**: [link-here]
- **Demo Video**: [YouTube link here]

---

## 🏆 Hackathon Info

- **Competition**: Kaggle x Google AI Agents Vibe Coding Capstone 2026
- **Track**: Agents for Good
- **Deadline**: July 6, 2026
- **Builder**: BTech 4th Year, Tier-3 College

---

## 📜 License

MIT License — free to use, learn from, and build on.

---

*Built with 💙 by a tier-3 student, for every tier-3 student who needed this.*
