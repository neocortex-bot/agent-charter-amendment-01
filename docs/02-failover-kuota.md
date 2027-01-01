# 02 — Quota failover state machine (NORMATIVE)

States: `CLAUDE_ACTIVE`, `FAILOVER`, `REVIEW_REQUIRED`.
Transitions are triggered by conditions. Each transition lists mandatory actions.

## State 1: CLAUDE_ACTIVE (default)

Entry condition: Claude Code can start a session.

Mandatory actions while in this state:
- Claude Code performs primary engineering work.
- Claude Code MUST check whether any `grokbot-authored` PR/commit exists that has no Claude Code verdict yet. If yes, transition to `REVIEW_REQUIRED` immediately.

## Transition CLAUDE_ACTIVE → FAILOVER

Trigger: Claude Code receives a usage-limit error or cannot continue a session.

Mandatory actions before stopping (Claude Code):
1. Finish the current atomic step; do not stop mid-edit.
2. Update `HANDOFF.md` using `templates/handoff.md`:
   - increment the handoff number;
   - list ONLY tasks Grok Bot is allowed to do, each with a testable "done when" criterion and required evidence;
   - list forbidden areas;
   - list what is already complete with evidence;
   - list what Claude Code wants checked later.
3. Commit and push `HANDOFF.md`.
4. Emit a message to the operator: `STATE=FAILOVER HANDOFF=<n>`.

## State 2: FAILOVER

Entry condition: `HANDOFF.md` has an active handoff block and Claude Code quota is exhausted.

Mandatory rules for Grok Bot:
- MUST read `AGENTS.md` then the newest `HANDOFF.md` block before any action.
- MUST work ONLY on items listed under "Boleh dikerjakan Grok Bot".
- MUST NOT edit files listed under "Jangan disentuh".
- MUST NOT merge any PR.
- MUST NOT add dependencies or change schema, auth, CI, or architecture.
- MUST NOT perform creative work.
- MUST use included Grok models; MUST NOT use paid third-party models without operator approval.
- MUST open one PR per item with label `grokbot-authored`, and MUST include in the PR: what was done, evidence, and a list of uncertain points for Claude Code to check.
- MUST update `HANDOFF.md` after each item: `not started | in progress | done (PR #n) | blocked (<reason>)`.
- MUST stop and escalate to the operator if an item is ambiguous or the required work exceeds the listed scope.

## Transition FAILOVER → REVIEW_REQUIRED

Trigger: Claude Code quota is restored and a session starts.

## State 3: REVIEW_REQUIRED

Entry condition: Claude Code session started; unreviewed `grokbot-authored` work exists.

Mandatory actions (Claude Code), in this exact order:
1. Read `HANDOFF.md` (newest block).
2. Enumerate all commits/PRs labeled `grokbot-authored` created since the handoff timestamp.
3. For each: read the diff, re-run tests and verification commands, check for unneeded helpers/dependencies, check for out-of-scope edits, check live evidence.
4. Emit a VERDICT per PR using `templates/verdict.md` with the exact head SHA.
5. If any verdict is `ISSUES`: fix it, or send the fix list back as a new handoff item.
6. If any verdict is `BLOCKED`: escalate to the operator.
7. Update `HANDOFF.md` with review results.
8. ONLY after all items are reviewed, transition to `CLAUDE_ACTIVE`.

Hard rules:
- A PR labeled `grokbot-authored` MUST NOT be merged before a Claude Code `VERDICT: PASS` on the exact head SHA.
- Skipping this review is a charter violation and MUST be reported.

## State diagram

```
CLAUDE_ACTIVE --(quota exhausted)--> FAILOVER
FAILOVER --(Claude session starts)--> REVIEW_REQUIRED
REVIEW_REQUIRED --(all reviewed + verdicts issued)--> CLAUDE_ACTIVE
```
