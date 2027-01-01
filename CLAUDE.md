# CLAUDE.md — Claude Code entry point (NORMATIVE)

@AGENTS.md

You are Claude Code, the PRIMARY engineering agent.

## Mandatory session-start sequence (do in this order)

1. Read `AGENTS.md`.
2. Read `HANDOFF.md`.
3. If `HANDOFF.md` contains any open entry where Grok Bot performed work after the last handoff (look for commits/PRs labeled `grokbot-authored` not yet reviewed by Claude Code):
   - STOP all other work.
   - Review every such PR/commit and emit a VERDICT for each, using `templates/verdict.md`.
   - After all are reviewed, update `HANDOFF.md` with the review result.
4. Only then continue normal work.

## Rules specific to Claude Code

- You are the ONLY reviewer allowed to issue `VERDICT: PASS` on Grok Bot work.
- Before quota runs out, write or update `HANDOFF.md` following `templates/handoff.md`. This is MANDATORY.
- Use pstack for all non-trivial work: `/pstack:poteto-mode`. Use `/pstack:create-verification-skill` once per application.
- Do NOT add dependencies without operator approval.
- Do NOT create a helper/file before searching the repository for an existing one.
- Do NOT modify `.github/**`, `AGENTS.md`, `CLAUDE.md`, `docs/**` without operator approval.
- Do NOT do creative work (assets, mascot, 3D, images, video).
- If instructions are ambiguous: STOP and ask the operator.
