# ⚔️ AgentArena — The Battle of AI Agents

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-🦜🔗-green.svg)](https://langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-🎈-red.svg)](https://streamlit.io/)

> A multi-agent AI collaboration platform where specialized agents work together to solve complex problems. Like having a virtual boardroom of AI experts brainstorming in real-time.

## 🎯 Overview

AgentArena creates a sandbox environment where multiple autonomous AI agents collaborate to solve user queries. Each agent has unique personas, goals, and skill sets, creating dynamic AI multiplayer interactions.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- API key from Groq, OpenAI, or Anthropic

### Installation
```bash
git clone https://github.com/yourusername/AgentArena.git
cd AgentArena
pip install -r requirements.txt
cp .env.example .env
# Add your API keys to .env file
```

### Basic Usage
```python
from arena_core import AgentArena

# Initialize the arena
arena = AgentArena()

# Run a collaborative session
result = await arena.run_arena("Design a sustainable food delivery startup")
print(result['final_synthesis'])
```

## 🏗️ Architecture

```mermaid
graph TD
    A[User Query] --> B[Arena Core]
    B --> C[Engineer Agent]
    B --> D[Finance Agent]
    
    C --> E[Memory System]
    D --> E
    
    E --> F[Moderator Agent]
    F --> G[Final Synthesis]
```

### Project Structure
```
AgentArena/
├── agents/                 # AI Agent implementations
│   ├── __init__.py        # Package initialization
│   ├── base_agent.py      # Base agent class
│   ├── engineer_agent.py  # Technical solutions
│   └── finance_agent.py   # Financial analysis
├── arena_core.py          # Core orchestration engine
├── config.yaml            # Agent configurations
├── requirements.txt       # Dependencies
└── .env.example          # Environment variables template
```

## 🤖 Available Agents

| Agent | Role | Expertise |
|-------|------|-----------|
| 👨‍💻 **Engineer** | Technical Architect | Python, AI/ML, System Design |
| 💰 **Finance** | Financial Analyst | Financial Modeling, ROI Analysis |

## 🌟 Features

- **Multi-Agent Collaboration**: Specialized AI agents work together
- **Extensible Architecture**: Easy to add new agent types
- **Configurable Agents**: YAML-based agent customization
- **Memory Integration**: Context-aware conversations
- **Async Processing**: Efficient agent orchestration

## 🎮 Example Usage

**Input:** "Create a business plan for an AI tutoring platform"

**Agent Responses:**
- 👨‍💻 **Engineer**: Analyzes technical requirements, scalability, AI model selection
- 💰 **Finance**: Creates revenue projections, cost structure, funding requirements

## ⚙️ Configuration

Customize agent behavior in `config.yaml`:

```yaml
agents:
  engineer:
    name: "EngineerAgent"
    role: "Technical Solutions Architect"
    skills: ["Python", "AI/ML", "System Design"]
    personality: "Analytical, pragmatic, detail-oriented"

llm_config:
  provider: "groq"
  model: "mixtral-8x7b-32768"
  temperature: 0.7
```

## 🛠️ Tech Stack

- **LLM Orchestration**: LangChain
- **Models**: Groq API, OpenAI, Anthropic
- **Configuration**: YAML
- **Language**: Python 3.8+

## 🤝 Contributing

We welcome contributions! Here are some ways to get involved:

- Add new agent types (Marketer, Legal, etc.)
- Implement additional tools and capabilities
- Improve documentation and examples
- Add tests and improve code quality

### Development Setup
```bash
# Clone and setup
git clone https://github.com/yourusername/AgentArena.git
cd AgentArena
pip install -r requirements.txt

# Run tests (when available)
pytest tests/
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with ❤️ for the open-source community
- Powered by LangChain and modern AI technologies
- Inspired by multi-agent systems research

---

**Ready to join the arena?** Start by exploring the existing agents and adding your own!