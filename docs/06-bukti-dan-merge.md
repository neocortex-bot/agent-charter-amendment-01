# 06 — Evidence, verdict, and merge checklist (NORMATIVE)

## Evidence (minimum, per `AGENTS.md` section 5)
A claim is valid ONLY with:
1. commit SHA (40 hex) of verified code;
2. exact command and exit code 0;
3. screenshot/snapshot/log path for behavior changes;
4. before/after numbers for performance changes;
5. negative test for security/permission changes.

## Verdict format (exact)
```
VERDICT: PASS | ISSUES | BLOCKED
REVIEWER: Claude Code | Grok Bot | Operator
SHA: <40 hex>
EVIDENCE:
- <command> -> exit 0, <summary>
- artifact: <path>
FINDINGS:
- <file:line> — <problem> — <impact> — <required fix>
```
- PASS = zero findings.
- ISSUES = at least one finding with required fix.
- BLOCKED = reviewer cannot decide; MUST include a question to operator.

## Who may issue verdict
- Work authored by Claude Code → Grok Bot (evidence check) + CI; high-risk → operator.
- Work authored by Grok Bot → Claude Code ONLY.
- Author MUST NOT issue verdict on own work (R15).

## Merge checklist (ALL must be true)
- [ ] VERDICT PASS on the exact head SHA (`AGENTS.md` section 6).
- [ ] CI green on that SHA.
- [ ] `grokbot-authored` PR has Claude Code PASS on that SHA.
- [ ] High-risk change has operator approval in PR.
- [ ] All review threads answered and resolved.
- [ ] No secrets added (`AGENTS.md` R7).
- [ ] No new dependency without operator approval (R12).
- [ ] Existing helper/module search stated (R13).
- [ ] Docs/map updated if structure changed (`docs/features`, `docs/adr`).

## Merge method
- Squash merge. Delete branch after merge.

## Operator review shortcut (non-technical)
Operator reads only: `## Alasan` (why), `## Bukti` (evidence), screenshot, and `## Risiko` (risk).
If any of these is missing, operator MUST reject the PR.
