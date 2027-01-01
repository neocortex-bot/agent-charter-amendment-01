# 07 — Dr. Eggbot (Grok Bot meta-bot) — NORMATIVE role

## What Dr. Eggbot is
Dr. Eggbot is a hosted Grok Bot bot that ships with pstack (link published by pstack: x.ai/bot/93gOz3op1UQdBdbekQFLK). It serves exactly two functions:
1. Teaches coding bots how to use pstack.
2. Designs bots and routines with the same rigor (including non-coding bots).

## Where it fits in this charter

| Dr. Eggbot MAY | Dr. Eggbot MUST NOT |
|---|---|
| Design a new bot (persona, skills, routines) | Write or edit production code |
| Design or update scheduling routines | Review pull requests or give verdicts |
| Explain pstack usage to other bots | Merge, approve merges, approve releases |
| Suggest bot boundaries/roles | Access secrets, deploy keys, or merge rights |
| Create a routine such as daily `/maintain-verification-skill` | Perform creative work or asset generation |

## Rules when used
- Any bot or routine it creates MUST comply with `AGENTS.md` before being enabled.
- A routine it creates MUST have: trigger schedule, exact command/prompt, expected output, and a failure report destination (operator).
- A routine MUST NOT be given write access to `main`, secrets, or merge permissions.
- Routine cost counts against the shared Grok Bot usage pool. Operator MUST approve any routine that runs more than once per day.
- Dr. Eggbot output (bot design / routine design) MUST be recorded in the repository (e.g. `docs/bots/<name>.md`) before activation.

## Interaction with failover
- Dr. Eggbot is NOT part of the failover path. It MUST NOT take over Claude Code engineering work.
- During failover, only items in `HANDOFF.md` are allowed; bot design is NOT an allowed failover item unless the operator explicitly adds it.

## Escalation
- If Dr. Eggbot proposes a bot/routine that conflicts with `AGENTS.md` (e.g. a reviewer bot that can self-approve, or a routine that merges), the operator MUST reject it and the agent MUST record the rejection in the PR/issue.
