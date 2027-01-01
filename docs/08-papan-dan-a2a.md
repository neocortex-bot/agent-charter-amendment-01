# 08 — Where agent-to-agent communication happens, and the web board (NORMATIVE)

## Short answer
There is NO agent-to-agent server, socket, or protocol between Grok Bot and Claude Code in this setup.
They communicate through the repository, which is the durable message bus.

## The bus (all communication happens here)

| Channel | Who writes | Who reads | Purpose |
|---|---|---|---|
| `HANDOFF.md` | Claude Code (before quota ends), Grok Bot (status) | Both + operator | Work transfer, allowed scope, review notes |
| Pull request + comments | Author agent, reviewer agent | Both + operator | Proposal, evidence, verdict, fix requests |
| PR labels | Author/reviewer agent | Both + CI + board | `grokbot-authored`, `needs-human`, `stage-brief`, `stage-failover`, `stage-human` |
| Issues | Grok Bot (brief), operator | Both | Task definition, `BRIEF` format |
| `docs/adr/` | Claude Code | Both | Architecture decisions |

Rules:
- Any state that matters MUST exist in the repository (R9). Chat is not durable.
- An agent that wants the other agent to act MUST write it as an issue, PR, or `HANDOFF.md` block — not a chat message.
- Direct chat between bots is NOT required and MUST NOT be depended on.

## Web board (for the operator)

URL: https://neocortex-bot.github.io/agent-charter-amendment-01/

The board is generated automatically by `.github/workflows/board.yml` (every 15 minutes and on every issue/PR change) by `scripts/board.py`. It shows 7 columns:

| Column | Meaning |
|---|---|
| Backlog | Request exists, no brief yet |
| Brief siap | Brief approved, ready for Claude Code |
| Claude kerja | Draft PR: Claude Code working |
| Review | PR ready for review |
| Failover: Grok Bot | Quota Claude habis; Grok Bot picks items from `HANDOFF.md` |
| Menunggu kamu | Needs operator decision/approval |
| Selesai | Merged / closed |

How to move a card:
- Backlog → Brief siap: add label `stage-brief` to the issue.
- Brief siap → Claude kerja: open a draft PR.
- Claude kerja → Review: mark PR ready for review.
- Any → Failover: add label `stage-failover` (or `grokbot-authored`).
- Any → Menunggu kamu: add label `needs-human` (or `stage-human`).
- Any → Selesai: merge or close.

The board also shows the newest `HANDOFF.md` block at the bottom.

## Optional A2A (only if a real need appears later)

If the operator ever wants Grok Bot and Claude Code to talk directly over a protocol, the supported path is the A2A (Agent2Agent) standard via an A2A-capable endpoint, or MCP tools. This is NOT part of the current setup and MUST NOT be added without the operator's approval, because it adds a server, tokens, and failure modes that the repository bus does not need.
