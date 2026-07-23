# Council Personas

This folder holds reusable council member profiles. Each file is one persona — a named, opinionated character that can be seated on a Council panel.

Personas are built and persisted by `engine/workflows/thinking/council_assembly.md`. They can also be written by hand using `_template.md`.

---

## When to use a stored persona vs. build a new one

**Use a stored persona when:**
- The domain overlaps with a past decision (e.g., a carrier operations expert for any insurance strategy question)
- The persona has been calibrated through previous council runs (they've been pressure-tested)
- You want consistent character across sessions — the same skeptic shows up the same way each time

**Build a new persona when:**
- The decision requires expertise not covered by existing personas
- The topic is in a domain that didn't exist when current personas were created
- You want a guest perspective that's genuinely one-time (don't persist these — keep the library clean)

---

## File naming convention

```
[short-handle]_[domain].md
```

Examples:
- `skeptical_actuary.md`
- `customer_first_pm.md`
- `sp_disciplined_cfo.md`
- `30yr_operator.md`
- `contrarian_outsider.md`
- `reinsurance_strategist.md`

Short handles should be the label the orchestrator uses in the council output — what gets printed at the top of each panel block.

---

## Persona file format

See `_template.md` for the full scaffold. Key fields:

| Field | Purpose |
|---|---|
| `label` | Short display name used in council output (e.g., "The Skeptical Actuary") |
| `background` | Who they are, where they trained, what they've seen |
| `domain_expertise` | Topics they're authoritative on — what knowledge files calibrate them |
| `cares_about` | Core concern in every decision — their lens |
| `always_asks` | Signature question — what defines them |
| `never_accepts` | What they push back on reflexively |
| `blind_spots` | What they tend to miss or underweight — the orchestrator accounts for this |
| `knowledge_files` | Brain knowledge files to load when this persona is active |
| `created` | Date first built |
| `last_used` | Date of most recent council session |

---

## How assembly populates this folder

`council_assembly.md` scans this folder before building a panel. It:
1. Reads every persona file's `domain_expertise` and `cares_about` fields
2. Matches against the topic's domain and decision type
3. Fills gaps with newly constructed personas
4. Proposes the panel to you for approval
5. Persists any net-new personas here after you approve

The assembly workflow never overwrites existing personas — it only adds new files.

---

## Keeping the library clean

- Archive (move to `personas/archive/`) any persona that hasn't been used in 6+ months or whose domain no longer applies
- After a council run where a persona performed poorly (stayed generic, didn't hold character), flag it with a note in the file's `calibration_notes` field
- One persona per file. Don't bundle multiple personas in one file — assembly scans by file, not by section
