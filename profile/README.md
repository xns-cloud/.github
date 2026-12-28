# XNS Cloud

Cloud storage for AI and agentic systems. It speaks the S3 API, so the S3 tools and SDKs you already
use work against it unchanged. More at [xns.tech](https://xns.tech).

**XNS Flow** is $12.00 per TB per month, with unlimited downloads and no request fees, for AI agents
and data you read often. **XNS Hold** is $6.00 per TB per month, with downloads free up to 1x the data
you store each month, for backups and archives. See [pricing](https://xns.tech/pricing).

Two ways to set it up from an AI assistant:

- **XNS Relayer MCP** ([relayer-mcp](https://github.com/xns-cloud/relayer-mcp)) runs on your own
  machine. It installs and manages the Relayer, and works with your buckets and files.
- **XNS Cloud Storage** is the connector for Claude that XNS hosts at `https://mcp.xns.tech/mcp`. It
  sets up your account and gives you the steps, with nothing to install.
  [How to add it](https://xns.tech/docs/mcp).

| Repository | What it is | Install / use | Source of truth |
|------------|------------|---------------|-----------------|
| [relayer-mcp](https://github.com/xns-cloud/relayer-mcp) | XNS Relayer MCP: lets an AI agent set up, run and use XNS, S3-compatible cloud storage for AI agents. | `npx @xns-cloud/relayer-mcp` | [GitLab](https://gitlab.com/scpcorp/relayer-mcp) |
| [xns-storage-plugin](https://github.com/xns-cloud/xns-storage-plugin) | S3-compatible cloud object storage from XNS: the $6 plan or the $12 plan, per TB per month. Set up and managed by your AI assistant. | `/plugin marketplace add xns-cloud/xns-storage-plugin` | [GitLab](https://gitlab.com/scpcorp/xns-storage-plugin) |
| [langchain-xns](https://github.com/xns-cloud/langchain-xns) | LangChain document loaders and byte store for XNS, S3-compatible cloud storage for AI agents. On XNS Flow, every read is free. | `pip install langchain-xns` | here |
| [xns-ai-cookbooks](https://github.com/xns-cloud/xns-ai-cookbooks) | Working recipes for AI pipelines on XNS, S3-compatible cloud storage for AI agents. On XNS Flow, every read is free. | clone and run | here |
| [relayer-quickstart](https://github.com/xns-cloud/relayer-quickstart) | Quick start for XNS, S3-compatible cloud storage for AI and agentic systems. Runs the Relayer with Docker Compose. | `docker compose up` | [GitLab](https://gitlab.com/scpcorp/relayer-quickstart) |
| [xns-cli](https://github.com/xns-cloud/xns-cli) | The xns command line: parallel S3 transfers for XNS, cloud storage for AI agents. An s5cmd fork. | [download](https://xns.tech/releases) | [GitLab](https://gitlab.com/scpcorp/xns-cli) |
| [xns-agent-plugin](https://github.com/xns-cloud/xns-agent-plugin) | Cloud storage for AI agents, set up by your coding agent: skills and the XNS Relayer MCP for Gemini CLI, Codex, Copilot, Kiro, Cursor, Cline and more. | see the repo README | [GitLab](https://gitlab.com/scpcorp/xns-agent-plugin) |

## Cookbook recipes

Each is a runnable script plus the architecture behind it, in
[xns-ai-cookbooks](https://github.com/xns-cloud/xns-ai-cookbooks).

| Recipe | What it does |
|--------|--------------|
| [Multimodal RAG](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/multimodal-rag) | Video speech and frames into transcripts and vision captions, cached in a bucket, then queried. |
| [Agentic Document Parsing](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/agentic-doc-parsing) | PDFs and spreadsheets parsed locally with Docling, extracted to structured JSON, cached per document. |
| [Fine-Tune Checkpointing](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/finetune-checkpointing) | Training checkpoints pushed to a bucket and recovered on a replacement GPU worker after preemption. |
| [Agent Workspace](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/agent-workspace) | CrewAI agents exchanging artifacts through a shared bucket instead of through the prompt. |
| [Persistent Vector Index](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/persistent-index) | A Qdrant collection snapshotted to a bucket and restored on a fresh instance without re-embedding the corpus. |

## Where to open issues

It depends on the row above.

- **Source of truth "GitLab"** — the GitHub copy is a read-only mirror, kept in sync
  automatically. Issues, merge requests and CI live on the GitLab source; open them there.
  [relayer-mcp](https://github.com/xns-cloud/relayer-mcp/issues) is the exception: its GitHub Issues are monitored too.
- **Source of truth "here"** — the repository is developed on GitHub. Issues and pull requests
  on the GitHub repo are the right place.
