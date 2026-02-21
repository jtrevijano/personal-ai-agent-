# Personal AI Agent

An AI agent that manages my daily workflow — reads tasks from Notion, tracks GitHub activity, and answers questions about my notes using RAG.

Built as a learning project to develop practical AI agent engineering skills.

## Architecture

```
personal-ai-agent/
├── agent/
│   ├── core.py          ← Main agent loop (ReAct pattern)
│   ├── tools/
│   │   ├── notion.py    ← Read/create/update Notion tasks and notes
│   │   └── github.py    ← Issues, PRs, repos
│   └── rag/
│       ├── indexer.py   ← Index Notion pages with embeddings
│       └── retriever.py ← Semantic search over notes
├── evals/
│   └── test_agent.py    ← Automated evals (LLM-as-judge)
└── briefing.py          ← Morning briefing powered by the agent
```

## Stack

- **LLM**: Anthropic Claude (claude-sonnet-4-6)
- **Orchestration**: Anthropic SDK — tool use
- **Integrations**: Notion API · GitHub API
- **RAG**: Embeddings + vector search over Notion notes
- **Evals**: RAGAS + LangSmith

## Skills demonstrated

- Tool calling / function calling
- RAG pipeline end-to-end
- Agent loop (ReAct pattern)
- Multi-source data integration
- Automated evals for non-deterministic systems

## Setup

```bash
cp .env.example .env
# Fill in your API keys
pip install -r requirements.txt
python agent/core.py
```

## Progress

- [ ] M1: Agent loop + first Notion tool
- [ ] M2: GitHub tool + multi-tool orchestration
- [ ] M3: RAG over Notion notes
- [ ] M4: Semantic search tool
- [ ] M5: Evals suite
- [ ] M6: Multi-agent architecture
