# XNS Cloud

S3-compatible distributed storage. It speaks the S3 API, so existing S3 tooling works against it
unchanged — more at [xns.tech](https://xns.tech).

Two plans: $6 per TB per month for backups and archives, or $12 per TB per month for data you read
often, such as AI agents. See [pricing](https://xns.tech/pricing).

| Repository | What it is | Install / use | Source of truth |
|------------|------------|---------------|-----------------|
| [relayer-mcp](https://github.com/xns-cloud/relayer-mcp) | MCP server for XNS S3-compatible storage — agent-driven Relayer install & management. | `npx @xns-cloud/relayer-mcp` | [GitLab](https://gitlab.com/scpcorp/relayer-mcp) |
| [langchain-xns](https://github.com/xns-cloud/langchain-xns) | LangChain integration for XNS S3-compatible storage — document loaders and a ByteStore. | `pip install langchain-xns` | here |
| [xns-ai-cookbooks](https://github.com/xns-cloud/xns-ai-cookbooks) | Working recipes for AI pipelines on XNS S3-compatible storage. | clone and run | here |
| [relayer-quickstart](https://github.com/xns-cloud/relayer-quickstart) | Quick-start for XNS Relayer — self-hosted S3-compatible storage. Docker Compose + setup. | `docker compose up` | [GitLab](https://gitlab.com/scpcorp/relayer-quickstart) |
| [xns-s5cmd](https://github.com/xns-cloud/xns-s5cmd) | Parallel S3 CLI for XNS S3-compatible storage — s5cmd fork. | see the repo README | [GitLab](https://gitlab.com/scpcorp/xns-s5cmd) |

## Cookbook recipes

Each is a runnable script plus the architecture behind it, in
[xns-ai-cookbooks](https://github.com/xns-cloud/xns-ai-cookbooks).

| Recipe | What it does |
|--------|--------------|
| [Multimodal RAG](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/multimodal-rag) | Video speech and frames into transcripts and vision captions, cached in a bucket, then queried. |
| [Agentic Document Parsing](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/agentic-doc-parsing) | PDFs and spreadsheets parsed locally with Docling, extracted to structured JSON, cached per document. |
| [Fine-Tune Checkpointing](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/finetune-checkpointing) | Training checkpoints pushed to a bucket and recovered on a replacement GPU worker after preemption. |
| [Agent Workspace](https://github.com/xns-cloud/xns-ai-cookbooks/tree/main/agent-workspace) | CrewAI agents exchanging artifacts through a shared bucket instead of through the prompt. |

## Where to open issues

It depends on the row above.

- **Source of truth "GitLab"** — the GitHub copy is a read-only mirror, kept in sync
  automatically. Issues, merge requests and CI live on the GitLab source; open them there.
  [relayer-mcp](https://github.com/xns-cloud/relayer-mcp/issues) is the exception: its GitHub Issues are monitored too.
- **Source of truth "here"** — the repository is developed on GitHub. Issues and pull requests
  on the GitHub repo are the right place.
