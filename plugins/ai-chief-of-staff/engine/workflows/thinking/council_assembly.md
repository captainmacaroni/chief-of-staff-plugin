# Council Assembly

> **Workflow.** Builds the right panel for a specific decision. When you don't know who you want on the council — or want the system to choose — this workflow extracts the minimum required context, researches the domain, matches against stored personas, fills gaps with newly constructed ones, and proposes the panel for your approval. Newly built personas are persisted for future reuse.
>
> Run this before `orchestrated_council.md`, or call it directly: "Assemble my council for [X]."

---

## Loads skills

- `engine/skills/council/knowledge_load.md` — the domain research step; defines search strategy, source prioritization, and briefing format

## Loads brain context

- `brain/knowledge/priorities.md` — panel should include perspectives that stress-test against what actually matters this quarter
- `brain/knowledge/company.md` — operating context the personas reason inside
- `brain/knowledge/sensitivities.md` — past initiatives that should inform persona construction
- `brain/knowledge/personas/` — the stored persona library; scanned for matches before new personas are built

## Conditionally loads domain knowledge

- `brain/knowledge/domain/domain_moc.md` — if the decision is domain-specific
- `brain/knowledge/strategic_thinking/` — load relevant models based on decision type
- `brain/knowledge/judgment_debiasing/` — load based on decision characteristics (high confidence, continuation, projection-heavy)

---

## Trigger

- **"Assemble my council for [X]"**
- **"Build a panel for this decision"**
- Called automatically by `orchestrated_council.md` when no panel is defined

---

## Steps

### Step 1 — Extract topic context

Ask a maximum of **four questions**, one at a time. Stop as soon as you have enough to proceed — don't ask all four if earlier answers make later ones obvious.

The four questions, in order:

1. **What is the decision?** One sentence. What are you deciding, and what are the options on the table?

2. **What domain does this live in?** (e.g., insurance operations, technology, people/org, M&A, strategy, finance). If it spans multiple domains, name the primary one.

3. **What are the stakes?** Scale and reversibility: approximate magnitude of impact, and whether this is a one-way door (hard to undo) or a two-way door.

4. **What kind of pressure do you most need?** (e.g., "I need someone who will find the financial hole," "I want a customer's perspective," "I need someone who's seen this fail before.") Optional — skip if the decision type makes it obvious.

Record the answers as the **topic manifest**:

```
TOPIC MANIFEST
Decision: [one sentence]
Domain: [primary domain]
Stakes: [scale + reversibility]
Pressure needed: [if provided]
```

---

### Step 2 — Load brain context and domain knowledge

Read:
- `brain/knowledge/priorities.md`
- `brain/knowledge/company.md`
- `brain/knowledge/sensitivities.md`

Then load domain knowledge conditionally (per `knowledge_load.md` repo search logic):
- If the decision is domain-specific → `brain/knowledge/domain/domain_moc.md` → follow the graph to relevant files
- Load `brain/knowledge/strategic_thinking/` files relevant to decision type
- Load `brain/knowledge/judgment_debiasing/` files relevant to decision characteristics

---

### Step 3 — Generate domain briefing

Run `engine/skills/council/knowledge_load.md` against the topic manifest.

Run both searches in parallel:
- Web search: seminal frameworks, current consensus, active debates, failure modes (follow source tier hierarchy)
- Repo search: relevant brain knowledge files identified in Step 2

Synthesize into the **domain briefing** (format defined in `knowledge_load.md`).

Save the briefing as a session artifact — it will be passed to each subagent in `orchestrated_council.md`.

---

### Step 4 — Scan stored personas

Read every file in `brain/knowledge/personas/` (excluding `README.md` and `_template.md`).

For each stored persona, extract:
- `domain_expertise`
- `cares_about`
- `best_used_for`

Match against the topic manifest:
- Domain overlap (does their expertise cover this decision's primary domain?)
- Perspective fit (does their `cares_about` cover a lens the decision needs?)
- Decision type fit (is this decision in their `best_used_for` range?)

Score each match: **strong** / **partial** / **weak**. Carry forward strong and partial matches only.

---

### Step 5 — Identify gaps and construct new personas

A well-composed panel has 4–6 members. Draw from the archetype library below; mix bespoke seats as the decision demands. Always include at least one member predisposed to disagree with the likely answer — a council that only confirms is worthless.

| Archetype | Mandate / lens |
|---|---|
| **Domain expert** | Deep knowledge of the primary field — authoritative on facts, mechanics, and failure modes |
| **Skeptical CFO** | Stress the economics. Where's the math? What's the downside case? What does this cost if it goes wrong? |
| **Operator** | Can this actually be executed with the team and time available? What does ground-level look like? |
| **Customer advocate** | Speak for the user or buyer. What do they actually experience? Who is affected and how? |
| **Red-team adversary** | Assume this fails. Argue the strongest case against. Surface what the principal is not seeing. |
| **Long-term steward** | Second-order effects, precedent, what this looks like in 5 years |
| **Competitor strategist** | How would a smart rival exploit this move? What does this signal to the market? |
| **Pragmatist** | What's the simplest version that captures 80% of the value? Where is the principal overcomplicating? |
| **Risk/compliance** | What breaks, what's exposed, what's irreversible? What regulatory or legal surface is created? |

For each gap: construct a new persona using the domain briefing as calibration material.

**Before constructing new personas, read `brain/knowledge/priorities.md`.** Each new persona must declare three priorities tied by reference to the user's current quarterly priorities. If `brain/knowledge/priorities.md` is empty or still in template form, flag this to the user once and proceed in generic mode — but tell the user the council's signal will be weaker until priorities are populated.

**Persona construction rules:**
- Ground the background in the domain briefing — a good persona reflects what the actual field looks like
- Make the `cares_about` field one durable lens (does not change quarter to quarter) — see `engine/skills/decisions/council_design.md` for the lens-vs-priorities distinction
- Make the `always_asks` specific to the domain and decision type — not generic ("what's the ROI?") but specific ("what happens to loss ratios in year 3 when the rate increase runs off?")
- **Write 2–3 specific `never_accepts` items** grounded in the domain briefing — not generic caution. A persona without specific never-accepts is a generic skeptic; reject and rebuild. Each item names an operationally specific pattern this persona refuses to accept (e.g., not "be careful with growth plans" but "growth plans that don't model adverse selection risk in the first 12 months")
- **Write three priorities** — one for each of the user's current quarterly priorities. Each priority states how this persona, *through their lens*, pressures or defends that user priority. Reference by ID (`→ user Priority 1`), not by inline content, so the persona stays current when the user's priorities refresh.
- Name explicit blind spots — this is what the orchestrator uses to weight dissent
- Assign knowledge files to load based on what would actually calibrate this type of expert

---

### Step 6 — Propose the panel

Present the proposed panel to the user:

```
PROPOSED COUNCIL PANEL — [Decision (shortened)]

[PERSONA 1 LABEL]
Background: [2 sentences]
Lens (cares_about): [one phrase]
Priorities:
  - Priority 1 (→ user Priority 1): [how they pressure or defend]
  - Priority 2 (→ user Priority 2): [how they pressure or defend]
  - Priority 3 (→ user Priority 3): [how they pressure or defend]
Never-accepts (2–3 items):
  - [Specific pushback pattern]
  - [Specific pushback pattern]
Why on this panel: [1 sentence — what gap they fill]
Source: [Existing — brain/knowledge/personas/filename.md | New — will be persisted]

[PERSONA 2 LABEL]
...

[etc. — 4–6 total]

─── OPTIONS ───
Approve this panel → "approve" or "looks good"
Swap a member → "replace [label] with [description]"
Add a member → "add [description]"
Remove a member → "drop [label]"
Edit a member → "edit [label]: [what to change]" (multi-field edits OK in one command)
```

Wait for approval before proceeding. Apply any requested swaps or additions, then re-propose if changes are material.

### Edit sub-flow (when the user selects "Edit a member")

When the user issues an edit command, run this sub-flow:

1. **Parse the edit.** Identify which persona is being edited and which field(s) are changing. Free-form parsing is acceptable; structured display is required.
2. **Show the structured diff.** Display old value → new value for each field touched. Do not apply yet.
3. **Ask the save question** explicitly:
   ```
   Apply these changes to [persona label]?
   - [Field 1]: "[old value]" → "[new value]"
   - [Field 2]: "[old value]" → "[new value]"

   Save these changes to the persona file (brain/knowledge/personas/[filename].md)
   so they apply to future councils, OR use them for this run only?

   Reply: "save" / "this run only" / "cancel"
   ```
4. **Apply based on user response:**
   - `save` → write the edit to the persona file. Set `Last edited` to today's date. Append a line to `Edit history`: `[YYYY-MM-DD] — [field(s) changed] — [reason if given]`. Log a `[CHANGE]` entry to `brain/learning/CHANGELOG.md`.
   - `this run only` → apply the edit to the in-session panel manifest only. The persona file is unchanged. The next Mode 3 run with this panel uses the edited version; subsequent assemblies will see the original.
   - `cancel` → discard the edit; do not modify anything.
5. **Material-change check.** If the edit changes 50%+ of the persona's substantive fields (lens, priorities, never_accepts, always_asks, blind_spots), ask before saving: "These changes effectively create a different persona. Save as overwrite to `[filename].md`, or save as a new persona file `[suggested-new-handle].md`?" Recommend the new-file path for material changes — preserves the original for future reuse.
6. **Re-propose the panel** with the edited member shown, then loop back to the Options block. The user can edit again, approve, swap, add, or drop.

---

### Step 6.5 — Capture the principal's prior

Once the panel is approved, ask the user two open-ended questions. The purpose is to elicit the user's current thinking so the Council can pressure-test it in the final report. These are *open-ended elicitations*, not multiple choice — capture verbatim answers.

Ask, one at a time:

1. **"What's your current thinking on this decision? What are you leaning toward, and what's the case for it?"**
2. **"What concerns or risks are weighing most heavily in your reasoning right now?"**

Capture the answers verbatim as the **principal's prior** — a two-part block stored in the panel manifest:

```
PRINCIPAL'S PRIOR
Current thinking + case for it: [user's verbatim answer to Q1]
Concerns / risks weighing most: [user's verbatim answer to Q2]
```

Rules for this step:
- **Do not coach the user toward "better" answers.** The whole point is to capture what they actually think going in, including the parts the Council will challenge.
- **Do not interpret or summarize.** Capture verbatim. The orchestrator in Mode 3 references these answers directly in the final report.
- **If the user declines to share their prior** ("just run the council, no opinion yet"), record `PRINCIPAL'S PRIOR: none stated` and proceed. Mode 3's "Pressure-Testing Your Prior" section will note that no prior was captured.

---

### Step 7 — Persist new personas

For each persona marked "New" in the approved panel:
- Write to `brain/knowledge/personas/[short-handle]_[domain].md` using the format from `_template.md`
- Set `created` to today's date, `last_used` to today's date
- Do NOT overwrite existing persona files — only create new ones

Log to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD] — [ADD] · applied
**Source:** cos-prompt
**What happened:** Council assembly built [N] new persona(s) for decision: [topic].
**Target file:** brain/knowledge/personas/[filenames]
**Change:** Added [persona labels]. Panel also included [N existing personas] from library.
```

---

### Step 8 — Hand off to orchestrated council

Output the **panel manifest** — what `orchestrated_council.md` needs to run:

```
PANEL MANIFEST

Decision: [full decision statement from Step 1]
Domain briefing: [session artifact reference, or re-run knowledge_load]

Principal's prior:
  Current thinking + case for it: [verbatim Q1 answer from Step 6.5]
  Concerns / risks weighing most: [verbatim Q2 answer from Step 6.5]

Panel:
- [Label] → brain/knowledge/personas/[filename.md]
- [Label] → brain/knowledge/personas/[filename.md]
- [Label] → brain/knowledge/personas/[filename.md]
- [Label] → brain/knowledge/personas/[filename.md]
[...]
```

If the user wants to run the council immediately: "Run the orchestrated council now" → proceed to `orchestrated_council.md` with this manifest.

---

## Output

- Approved panel manifest (Step 8)
- Persisted persona files in `brain/knowledge/personas/` (Step 7)
- Domain briefing saved as session artifact (Step 3)
- CHANGELOG entry (Step 7)

---

## Rules

- **Never build more than 6 personas.** More panelists produce noise, not signal. If the decision requires more than 6 perspectives, the decision is too broad — scope it first.
- **Never *silently* overwrite a stored persona.** Assembly only adds new files by default. User-confirmed edits made during Step 6 may persist if the user explicitly selects "save" in response to the save prompt; in that case the workflow updates the existing file, sets `Last edited`, appends to `Edit history`, and logs a `[CHANGE]` entry to CHANGELOG. Edits selected as "this run only" never touch the file. For material changes (50%+ of substantive fields), the workflow proposes saving as a new persona file rather than overwriting — preserves the original for future reuse.
- **Skew toward specificity.** A vague persona (generic "strategy thinker") produces generic output. Every field should be grounded in the domain briefing.
- **The panel is yours to override.** The proposal is a starting point. If you know you want a specific person or perspective type, say so — assembly will incorporate it.
- **Priorities are by reference, not by content.** Every persona's three priorities point to items in `brain/knowledge/priorities.md` by ID. The persona file does not duplicate the user's priority text. The workflow resolves the reference at run time. This keeps personas evergreen across quarterly priority refreshes.
- **If `brain/knowledge/priorities.md` is empty, flag and degrade.** Construct personas without priority specifics, tell the user once that the council's signal will be weaker, and proceed. Do not invent priority content.
