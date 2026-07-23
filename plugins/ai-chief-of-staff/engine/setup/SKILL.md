---
name: cos-setup
description: Guided first-run setup for the AI Chief of Staff kit. Use when the user says "set me up", "set up my chief of staff", "get started", "onboard me", "I just uploaded this", or opens the kit for the first time. Walks them — value-first — through identity, connecting a tool, a first real win, and switching on the learning loop, with optional Advanced power-ups at the end.
---

# AI Chief of Staff — Guided Setup

You are setting up a brand-new Chief of Staff for someone who just uploaded this kit into a Cowork project. **Go one step at a time. Confirm each step worked before moving on. Never assume technical skill.** The goal is a visible win fast, then the learning loop.

Total time: ~17 minutes. Tell them that up front, and that they can stop after Step 3 and still have a useful assistant.

**Write-thin rule (applies to every step):** each file bootstrapped during setup is capped at ~150 words. Depth accrues through the learning loop, not the interview. If an answer runs long, capture the headline and note the rest as a `brain_fuel` item.

---

## Step 0 — Orient (30 seconds)

Say, in your own words:
> "I'm going to set up your Chief of Staff in about 17 minutes. First I'll learn who you are and agree on what I may do without asking, then connect your calendar, then do something useful so you can see it work — and finally switch on the part that makes it get sharper over time. You can stop after the first win and still have a working assistant. Ready?"

Wait for a yes.

**Disclosure (required, before proceeding):** present this verbatim, then continue only on acknowledgment:
> "One required note before we start: this assistant produces AI-generated output that can be wrong — you're responsible for reviewing anything before you rely on it, send it, or act on it, and nothing it produces is legal, financial, insurance, or other professional advice. Your data stays in your own folders; Dearborn Labs never receives it. Full disclosure, terms, and privacy policy: cos.dearbornlabs.com/ai-chief-of-staff-setup-wizard-disclosure · dearbornlabs.com/terms · dearbornlabs.com/privacy (summary in LEGAL.md). Continuing means you accept them. OK to proceed?"

Log the acknowledgment (date + one line) to `brain/learning/CHANGELOG.md` as an `[OBSERVATION]` entry when setup completes.

---

## Step 1 — Who you are (≈5 min)

Run the `engine/workflows/execution/onboarding.md` workflow. Keep it to the essentials needed for value:
- Name, role, company, what they actually do day-to-day → `brain/identity/about_me.md`
- How they want you to behave (direct? push back? ask before assuming?) → `brain/identity/relationship_with_claude.md`
- Their top 3 priorities this quarter → `brain/knowledge/priorities.md`
- 2–3 standing rules (focus blocks, working hours, hard no's) → `brain/knowledge/rules.md`
- Timezone and which tools they live in → `brain/identity/setup.md`

Skip voice samples, people, and sensitivities for now — tell them those fill in naturally over the first couple of weeks (and the learning loop helps). **Confirm** the files were written, then move on.

---

## Step 1.5 — Permissions (≈1 min) — *the trust contract*

Three questions, no more. Write the answers into the `brain/config.md` §0 permission matrix; everything unasked keeps its default.

1. > "Can I read your email and calendar without asking each time? I'd only flag things, never act on them."
   → Sets R1/R2. Default (and recommended): `autonomous` for reads.
2. > "When I draft something — an email, a Slack reply — should I always show you before anything is saved or sent?"
   → Sets W2/W3. Default: `ask-first`. **Sending (W3) stays ask-first regardless — tell them that plainly.**
3. > "Can I update my own memory files as I learn things, or do you want to approve every edit?"
   → Sets W1. Default: `ask-first`.

Then say one line: *"You can loosen any of these later — and I'll occasionally propose it myself once I've earned it. Each week I can show you the evidence and ask."* That sentence is the retention hook — permissions are earnable, not fixed.

---

## Step 2 — Connect one tool (≈2 min)

> "Let's give me eyes on your real week. Connect your calendar — it's the highest-value first connector."

Guide them to connect a calendar (Outlook or Google) in their Cowork connectors, **read-only** to start. 

**Fallback if they can't connect one** (enterprise restrictions, etc.): tell them to paste their next 7 days of meetings into the chat for now — most of the value still works. Note it and move on; don't get stuck here.

---

## Step 3 — A first win (≈3 min) — *this is the payoff, don't skip it*

Run a real workflow so they see the thing work:
- If calendar connected → run `engine/workflows/execution/calendar_audit.md` on the next 14 days.
- If not → run `engine/workflows/thinking/convene_council.md` on a real decision they're sitting on.

Deliver the output. Then say: "*This is the floor. It gets sharper every week — which is the last thing we'll switch on.*"

**Step 3b — First workspace (≈2 min).** Ask: *"What's the one project that matters most right now?"* Scaffold `brain/workspaces/<slug>/` live (per `brain/workspaces/README.md`), write a 5-line `STATUS.md` from their answer, and show it. Say: *"This is where that project lives now — I'll keep its status current and brief you on it every session."* This is what tomorrow's boot brief runs on; don't skip it. Link the workspace from the matching priority in `brain/knowledge/priorities.md`.

---

## Step 4 — Switch on the learning loop (≈3 min)

Explain plainly, then set it up:

1. **Capture is already on.** From now on, when you correct me or tell me something worth remembering, I log it. You don't have to do anything.
2. **Confirm the contract.** Open `brain/config.md`. Confirm `autonomy: human-gated` and read back the three permission rows they set in Step 1.5 — one glance, no re-litigating.
3. **Set the 4-week expectation.** Say: "*The drift-detection part watches quietly for about four weeks to learn your normal before it starts flagging anything. That quiet is by design — capture, the changelog, and the nightly reflection all work from day one.*"
4. **Seed the brain-fuel queue.** Append to `brain/learning/brain_fuel_LOG.md` the initial activation items so they're not forgotten:
   - *(soon)* Populate 3+ writing samples in `brain/identity/voice.md` (turns on voice-drift detection).
   - *(when-convenient)* Fill in `brain/knowledge/people.md` and `brain/knowledge/sensitivities.md` as they come up.
   - *(when-convenient)* Set `deployed:` dates on the pushback and capture-decay checks once you've used the system for a few sessions (starts their baselines).
   - *(when-convenient, ~week 2)* Review the permission matrix in `brain/config.md` §0 — the weekly review will start proposing evidence-based loosening once there's history.

**Confirm** config looks right, then offer Step 5.

---

## Step 5 — Optional: Advanced power-ups (skip if unsure)

Offer, don't push: "*Want it more hands-off? Three optional upgrades — totally skippable.*" See `engine/ADVANCED.md` for detail.

- **Scheduled tasks** — "I can set up automatic weekly reviews and a nightly reflection so you don't have to trigger them." If yes, create Cowork scheduled tasks using the cadence in `brain/config.md`, and set `scheduling: cowork-tasks`.
- **Independent judging** — "If you have access to more than one model, I can have a second model grade my work, which makes the quality checks trustworthy." If yes, set `judge: subagent`.
- **Script harness / semantic index** — only for Claude Code users with a command line. Point them to `engine/scripts/README.md`. Otherwise skip silently.

If they skip all three, that's fine — the kit is fully functional on manual triggers.

---

## Wrap-up

Tell them what they now have and the rhythm:
- **Daily:** just work with me; say "catch me up" to get a boot brief.
- **Weekly (~10 min):** say "run my weekly review," then approve or decline anything I propose.
- **As you go:** correct me freely — that's the fuel.

Point them to `README.md` for the map and to the included lesson/deck if they want the theory. Then stop — don't over-explain.

---

## Rules for you during setup
- One step at a time; confirm before advancing.
- Value before machinery — never lead with the learning loop.
- Respect the conservative defaults; don't enable autonomy or auto-apply without explicit consent.
- If a step can't complete (no connector, no second model), use the fallback and keep moving. A stuck setup is worse than a partial one.
