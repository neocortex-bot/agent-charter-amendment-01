# 03 — End-to-end workflow (NORMATIVE)

Steps are ordered. A step MUST NOT start before the previous gate passes.

## Step 0 — Request (Operator)
- Operator writes the request. Format: `BRIEF` (`templates/brief.md`) or plain text that Grok Bot converts.
- Gate: request exists with a testable "done when" criterion.

## Step 1 — Brief (Grok Bot)
- Grok Bot MUST convert the request into `templates/brief.md` format: goal, audience, done-when, constraints, required evidence, risk level.
- Grok Bot MUST send it to the operator.
- Gate: operator approves the brief.

## Step 2 — Design (Claude Code)
- Trigger: change touches more than one file, or a design choice exists.
- Claude Code MUST produce at least 2 options when a design choice exists; MAY produce throwaway prototypes.
- If the change alters module boundaries or data schema, Claude Code MUST write an ADR in `docs/adr/`.
- Gate: operator selects an option (or approves single design).

## Step 3 — Implementation (Claude Code)
- Claude Code MUST work on a branch, MUST NOT commit to `main` directly.
- Claude Code MUST run local gates: lint, typecheck, tests, build.
- Claude Code MUST collect evidence per `AGENTS.md` section 5.
- Gate: local gates green and evidence complete.

## Step 4 — Pull request (Claude Code)
- MUST use `templates/pr.md`.
- MUST be one logical change, < 400 changed lines (excluding lockfiles/generated).
- MUST include label if applicable: `grokbot-authored`, `deps`, `needs-human`, `security`, `breaking`.
- Gate: PR opened.

## Step 5 — Review
- Author MUST NOT review own work.
- If author is Grok Bot: reviewer MUST be Claude Code (see `docs/02-failover-kuota.md`).
- If author is Claude Code: reviewer is Grok Bot (evidence check) + CI; high-risk requires operator.
- Reviewer MUST emit `VERDICT` (`templates/verdict.md`) on exact head SHA.
- Gate: `VERDICT: PASS` on exact head SHA OR operator approval for high-risk changes.

## Step 6 — Merge
Merge is allowed ONLY if ALL are true:
1. `VERDICT: PASS` on the exact head SHA being merged.
2. CI is green on that SHA.
3. If the PR is labeled `grokbot-authored`: Claude Code verdict exists on that SHA.
4. If the change is high-risk (`AGENTS.md` section 7): operator approval recorded in the PR.
5. All review comments are answered and resolved.
6. No `ESCALATION` is open.

Merge method: squash. Branch deleted after merge.

## Step 7 — Release (Grok Bot routine or operator)
- Build with a version number.
- Release to beta first, then stable.
- Operator MUST approve promotion to stable.
- Monitor errors; rollback to previous version if metrics exceed baseline.
- Gate: operator approves stable promotion.

## Step 8 — If quota runs out at any step
- Follow `docs/02-failover-kuota.md`. Do not skip the handoff.

## What the operator sees per step

| Step | Operator action required |
|---|---|
| 0 | write request |
| 1 | approve brief |
| 2 | choose option |
| 3 | none |
| 4 | none |
| 5 | approve only high-risk |
| 6 | approve only high-risk |
| 7 | approve stable promotion |
