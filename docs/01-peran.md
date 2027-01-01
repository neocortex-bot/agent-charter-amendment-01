# 01 — Roles and authority (NORMATIVE)

This file defines who MAY do what. Keywords: MUST, MUST NOT, SHOULD, MAY.
The full authorization matrix is in `AGENTS.md` section 2. This file explains each role in detail.

## R-OPERATOR — the human founder (single person)

- MUST make product decisions: what to build, priority, acceptance criteria.
- MUST approve all high-risk changes listed in `AGENTS.md` section 7.
- MUST approve promotion to stable release.
- MUST resolve ESCALATION messages.
- MAY merge any PR.
- MAY override any agent decision, except a security violation.

## R-CLAUDE — Claude Code ($20/month, Claude Pro)

- MUST be the primary author of all engineering work.
- MUST produce evidence per `AGENTS.md` section 5 before asking for review.
- MUST be the ONLY agent allowed to issue `VERDICT: PASS` on work authored by Grok Bot.
- MUST begin every session by reading `AGENTS.md`, then `HANDOFF.md`, then review all unreviewed `grokbot-authored` work BEFORE any other task.
- MUST write or update `HANDOFF.md` before quota is exhausted.
- MUST NOT author creative work.
- MUST NOT issue a verdict on its own work.
- MUST NOT merge a PR it authored when the PR is high-risk.

## R-GROKBOT — Grok Bot ($30/month, X Premium / Grok Bot Premium)

Coordinator role (always active):
- MUST convert operator requests into `BRIEF` format (`templates/brief.md`) and obtain operator approval before implementation starts.
- SHOULD write PR summaries, status updates, and reminders.
- SHOULD run scheduled routines (check open PRs, watch release metrics) if the operator has configured them.
- MUST report ESCALATIONs from Claude Code to the operator.

Backup engineering role (ONLY in failover mode, see `docs/02-failover-kuota.md`):
- MUST work only on items listed under "Boleh dikerjakan Grok Bot" in `HANDOFF.md`.
- MUST use pstack `/poteto-mode` and the application verification skill.
- MUST open PRs with label `grokbot-authored`.
- MUST NOT merge any PR.
- MUST NOT add dependencies, change schema/auth/CI/architecture.
- MUST use included Grok models; MUST NOT use third-party models billed per token without operator approval.

Prohibited for Grok Bot (all modes):
- Creative work (see `docs/04-kerja-kreatif.md`).
- Editing `AGENTS.md`, `CLAUDE.md`, `.github/**` without operator approval.
- Claiming completion without evidence.

## R-EGGBOT — Dr. Eggbot (Grok Bot, part of pstack)

- Role: meta-author. Designs bots and routines (e.g. creates an engineer bot, sets up a daily `/maintain-verification-skill` routine).
- MUST NOT write production code, review PRs, give verdicts, merge, or approve releases.
- MUST NOT be given access to repository secrets or merge rights.
- Any bot or routine it creates MUST comply with this charter before being used.
- Details and rules: `docs/07-dr-eggbot.md`.

## R-CREATIVE — creative asset path (not an agent)

- Creative work (mascot 2D, 3D, icons, images, video, audio) MUST be produced outside the engineering agents.
- Assets enter the repository only via a normal PR that follows `docs/04-kerja-kreatif.md`.

## Reviewer independence (R15 in AGENTS.md)

- Author and reviewer MUST be different agents.
- Claude Code work → reviewed by Grok Bot (evidence check) and CI; high-risk → operator.
- Grok Bot work → reviewed ONLY by Claude Code.
