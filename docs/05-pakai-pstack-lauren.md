# 05 — pstack (Lauren Tan workflow) — NORMATIVE installation and usage

pstack is an open-source skill set (github.com/cursor/plugins, MIT). It defines how agents work with rigor: verification first, prototype for design decisions, small verifiable PRs, independent verification.

## Required installation — Claude Code

Run once per machine:
```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
/pstack:setup-pstack
```

Required usage:
- For every non-trivial task, Claude Code MUST use `/pstack:poteto-mode`.
- Once per application, Claude Code MUST run `/pstack:create-verification-skill` to create the control CLI and feature map.
- For changes touching multiple files, Claude Code SHOULD use `/pstack:architect`.

## Required installation — Grok Bot

- Grok Bot MUST have the pstack plugin installed (native Grok Bot plugin).
- During failover, Grok Bot MUST use `/poteto-mode` and the application verification skill created by Claude Code.

## Which pstack practices are mandatory

1. Verification is infrastructure: evidence is mandatory (`AGENTS.md` section 5).
2. Control CLI exists for the application; agents MUST use it instead of eyeballing.
3. Feature map exists at `docs/features/README.md` in the application repo; agents MUST read it before exploring UI.
4. Design decisions use prototypes; agents MUST NOT accept the first design when alternatives exist.
5. Plans require evidence per item; a plan item without verification is invalid.

## Optional / skipped for solo founder

- Large-scale cloud swarm.
- Complex Cursor/Grok Bot automations.
- Extra external review bots (Macroscope, Greptile, CodeRabbit) — MAY be added later, MUST NOT be a requirement.

## Dr. Eggbot (pstack meta-bot)
- MAY be used to design bots and routines.
- MUST NOT write production code, review, or merge.
- Full rules: `docs/07-dr-eggbot.md`.
