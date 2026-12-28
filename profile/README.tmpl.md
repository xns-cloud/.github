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

<!-- REPO-TABLE -->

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
<!-- GH-ISSUES-EXCEPTION -->
- **Source of truth "here"** — the repository is developed on GitHub. Issues and pull requests
  on the GitHub repo are the right place.
