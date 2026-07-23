# Advanced Tier (optional)

The base kit is complete on its own — manual triggers, a human in the loop, no dependencies. The Advanced tier is a set of **opt-in upgrades** for when you want the Chief of Staff to run more hands-off and more rigorously. Add them one at a time, only once the basics are part of your weekly rhythm. Nothing here is required, and skipping all of it costs you nothing on day one.

Everything is toggled in `brain/config.md`.

---

## 1. Scheduled tasks — make it automatic

**What it adds:** the recurring passes (weekly review, nightly dreaming) run on their own instead of waiting for you to say "run my weekly review."

**How:** ask Claude to set up scheduled tasks; it uses Cowork's scheduler and the cadence in `brain/config.md`. Then set `scheduling: cowork-tasks`.

**Fallback if you skip it:** trigger passes manually any time — they work identically.

---

## 2. Independent (cross-model) judging — make the quality checks trustworthy

**What it adds:** drift checks and eval runs are scored by a **subagent running a different model** than the one that produced the work. This is the integrity backbone — a judge that runs the same model as the worker just agrees with itself, so it can't catch the worker's drift.

**How:** if you have access to more than one model, set `judge: subagent`. Drift detection and the eval suite will spawn a second-model judge automatically.

**Fallback if you skip it:** `judge: human-spot-check` (the default) — you eyeball a sample of outputs during the weekly review. Less automatic, still effective. If `subagent` is set but a second model isn't reachable, runs are marked `unverified` rather than judged by the same model.

---

## 3. Script-based eval harness — make regression testing rigorous (Claude Code only)

**What it adds:** instead of the markdown eval workflow, a small program runs every eval case identically, spawns subagent judges, logs structured results you can diff across versions, and can **block** a brain change that fails the suite. More reproducible and more independent than the in-workflow version.

**Why it matters:** a regression test's value is that it runs identically every time. A script removes run-to-run variance and can't be talked past — it's a true gate. The markdown evals in `engine/evals/` are the portable version of the same idea; this is the rigorous upgrade.

**How:** Claude Code users with a command line can wire the eval sets in `engine/evals/` to a runner script. (Not included in v1 — on the roadmap. The markdown eval workflow is the supported path today.)

**Fallback if you skip it:** the markdown eval sets in `engine/evals/`, run manually or in the weekly review.

---

## 4. Semantic search index — faster, smarter retrieval (Claude Code only)

**What it adds:** `engine/scripts/kb_index_build.py` builds a quality- and recency-weighted semantic index over your brain so retrieval surfaces the best context first.

**How:** see `engine/scripts/README.md`. Requires Python and a command line.

**Fallback if you skip it:** plain-text search — `engine/skills/knowledge/search.md` falls back to it automatically when no index exists. For most brains this is perfectly adequate.

---

## A note on order

If you adopt the Advanced tier, a sane sequence is: **(1) scheduled tasks** first (biggest convenience), then **(2) cross-model judging** once you trust the basics, then the **(3) script harness** and **(4) index** only if you live in Claude Code and want maximum rigor. There's no prize for turning everything on at once — each addition is something more to maintain.
