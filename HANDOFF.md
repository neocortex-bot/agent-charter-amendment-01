# HANDOFF — quota handoff record (TEMPLATE + STATE)

INSTRUCTIONS (do not delete):
- Claude Code MUST fill this file before quota is exhausted, and MUST append a new block each time (never delete previous blocks).
- Grok Bot MUST read the newest block first, work ONLY on items listed under "Boleh dikerjakan Grok Bot", and update status after each item.
- Format is mandatory. Do not change headings.

---

## Handoff 000 — TEMPLATE (copy this structure; replace 000 with next number)

- Created: <YYYY-MM-DD HH:MM timezone>
- Created by: Claude Code
- Reason: quota exhausted | session closed
- Branch: <branch name>
- Open PRs: <#number, label>
- Failover mode: ACTIVE

### Boleh dikerjakan Grok Bot (ONLY these items)
- [ ] ITEM-1: <one-line task> — done when: <testable criterion> — evidence required: <command/artifact>
- [ ] ITEM-2: ...

### Jangan disentuh (FORBIDDEN areas)
- <path/area> — <reason>

### Yang sudah selesai (with evidence)
- <item> — <command -> exit 0; artifact path>

### Catatan untuk review Claude Code (what to check)
- <specific thing to inspect>
- <risk Grok Bot flagged>

### Grok Bot status (filled by Grok Bot)
- ITEM-1: not started | in progress | done (PR #n) | blocked (<reason>)
- Remaining: <list>
