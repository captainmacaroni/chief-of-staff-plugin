# Kit Changelog

Version history of the **AI Chief of Staff Learning Kit** itself. (This is distinct from `brain/learning/CHANGELOG.md`, which is the audit trail for *your* brain once you start using it.)

---

## v3.1.2 — legal canonicalized + flagship plugin skills (2026-07-23)

- `LEGAL.md` updated with verified facts from the published Privacy Policy (Dearborn Labs = technology consulting division of Clearcover, Inc.; Illinois law / Cook County jurisdiction; legal-notices@clearcover.com) and the canonical URLs: cos.dearbornlabs.com/ai-chief-of-staff-setup-wizard-disclosure, dearbornlabs.com/terms, dearbornlabs.com/privacy. Disclaimer/liability sections remain summary language pending final counsel sign-off.
- Setup wizard now presents the required disclosure verbatim before Step 1 and logs acknowledgment to the CHANGELOG — acceptance at point of use.
- Plugin: promoted two flagship skills — `cos-morning-brief` (daily brief + TODAY calendar section) and `cos-council` (council modes + pre-mortem); trigger phrases de-conflicted from cos-session/cos-run.

---

## v3.1.1 — legal docs (2026-07-23)

- Added `LEGAL.md` (root, engine-owned): warranty disclaimer, limitation of liability, AI-output disclaimer, local-first privacy statement. **Marked DRAFT pending counsel review**; canonical Terms/Privacy live at cos.dearbornlabs.com/terms and /privacy.
- README gains a Legal section; INSTALL.md gains acceptance-on-install language.
- Engine-only change — no migration required (demonstrates the v3.1 upgrade contract).

---

## v3.1.0 — productization: engine/state split, upgrades, honesty layer (2026-07-23)

The release that makes the kit upgradeable and its value visible.

**Engine/state separation (the big one):**
- Kit restructured into `engine/` (skills, workflows, evals, scripts, setup, migrations, VERSION — replaced wholesale on upgrade) and `brain/` (identity, knowledge, workspaces, learning, connectors, config.md, STATE.md — never touched by upgrades). Root `CLAUDE.md`/`README.md`/`INSTALL.md` are engine-owned.
- All internal path references rewritten; legacy paths resolve via the alias table in CLAUDE.md (non-breaking backstop).
- Session handoffs moved from `workflows/output/` to `brain/learning/handoffs/` (they're state, not code).

**Install + update path:**
- `INSTALL.md` — the two-folder contract, fresh install, update, rollback.
- `engine/migrations/` — per-version migration files; `3.0.0-to-3.1.0.md` documents this restructure with idempotent scripts.
- New workflow `update_kit.md` — "update my kit": replaces engine wholesale, runs migrations with per-step confirmation, verifies, logs. Never copies release files into brain/.

**Fail loudly (honesty layer):**
- New workflow `system_status.md` — every promised capability reported ON / CALIBRATING / DEGRADED / OFF with reason + the one fixing action. DEGRADED-by-design (manual scheduling, human spot-check) stated as a choice with a consequence.
- `brain/STATE.md` gains a `## System` section (refreshed cheaply at session_close); the boot brief surfaces a SYSTEM line whenever anything is degraded — silent degradation eliminated.

**Learning made visible:**
- New workflow `learning_digest.md` — weekly principal-facing digest: LEARNED / CHANGED / CAUGHT & CORRECTED / WANT TO CHANGE / PROOF, ≤250 words, every line traceable to a CHANGELOG entry. Weekly review now leads with it.

---

## v3.0.0 — the merge + context diet (2026-07-23)

Merged the best of the `chief-of-staff-macos` kit into the brain, and cut per-session context cost ~70%.

**Context diet:**
- `CLAUDE.md` rewritten as a ~900-word router (was ~6,500 words). Full design moved to `engine/ARCHITECTURE.md` (cold). Capture Gates A–D full spec moved to `engine/skills/operating/capture_gates.md`; compact trigger table stays in the router.
- New `brain/STATE.md` boot cache — rebuilt by `session_close.md` Step 6.5, read by `session_start.md` fast path. Staleness window: 3 days; stale/missing → Step 1-FULL source pass (which then rebuilds the cache).
- Hot/warm/cold tier system with folder defaults + frontmatter overrides; budgets: boot ≤5k tokens, workflow ≤15k. Spec in `engine/ARCHITECTURE.md`.
- MOC indexes for `brain/knowledge/strategic_thinking/` and `brain/knowledge/judgment_debiasing/` — "load MOCs, not folders" is now a router rule.
- Write-side discipline: `max_words` frontmatter caps enforced by `update_brain.md`; quarterly rotation extended to all learning logs + decisions raw_log (30 days hot).

**Merge (donor: chief-of-staff-macos kit):**
- `brain/workspaces/` objective model — per-objective STATUS.md / CHANGELOG.md / influences/DIGEST.md / internal / external + archive. Wired into session_start (boot brief), session_close (Step 4.5 status updates), weekly_review (Step 5 sweep), Gates A/B/D, and `brain/knowledge/priorities.md` (Workspace field).
- Per-action permission matrix in `brain/config.md` §0 — **reads autonomous, writes gated** default; W3 (send) and delete never proposable for loosening; N-rows constitutional. **Earned loosening:** weekly_review Step 6.5 proposes max one row/week on evidence (≥5 clean executions, zero misses/reversals).
- Kit-level banned AI-tell phrases merged into `brain/identity/voice.md`.

**Onboarding (engine/setup/SKILL.md + onboarding.md):**
- New Step 1.5 — the trust contract: 3 permission questions, earnable-loosening framing.
- New Step 3b — first win now scaffolds the principal's first workspace.
- Write-thin rule: bootstrapped files capped at ~150 words; new week-2 brain-fuel seed for permission review.

---

## v1.0.0 — initial release

**The kit.** A portable, markdown-first AI Chief of Staff with a built-in learning loop. Works on a fresh Cowork project with no scripts, cron, or second model required; scheduling, subagent judging, and the script harness are opt-in Advanced-tier power-ups.

**Pre-ship preparation:**
- Sanitized to a clean, generic template — all real personal/strategic data removed; illustrative examples use the fictional "Sam Reeves / Lakeside Mutual" universe only.
- Reset all logs and state files (`CHANGELOG`, pushback/output logs, observation directives, brain-fuel queue, decision log) to a clean empty-install state.
- Fixed the `update_brain.md` path reference in `CLAUDE.md`.
- Reconciled knowledge half-life thresholds across `quarterly_review.md`, `knowledge_staleness_rubric.md`, and `search.md` (canonical 365 / proven 180 / candidate 90 / unproven 30).
- Added `brain/config.md` — a single control panel for autonomy, judging, scheduling, cadence, and baseline.
- Reframed scheduling as portable-first (manual + Cowork tasks default); cron/launchd/Python marked Advanced (`engine/scripts/README.md`).
- Set conservative defaults: `autonomy: human-gated`, `judge: human-spot-check`, `scheduling: manual`.

**New in this release (learning layer):**
- Rich binary eval sets per core workflow (`engine/evals/`).
- Standalone error-analysis workflow.
- Guided setup skill.
- Branded README / quickstart with CTA.
