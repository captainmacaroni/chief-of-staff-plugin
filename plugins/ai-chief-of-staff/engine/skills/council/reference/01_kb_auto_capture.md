---
name: kb-auto-capture
description: Turn manual note-taking into agent-driven automatic context capture. Your Chief of Staff reads your world (meetings, email, chat, conversations), decides what's worth keeping, and writes + links + cross-updates your knowledge base for you. Obsidian-native.
package: Advanced Capabilities — Chief of Staff
capability: 1 of 4
---

# Capability 1 — KB Auto-Capture

**What this upgrades:** The default Chief of Staff stores what you hand it. This makes capture *automatic*. Your COS reaches into your sources, judges what matters, and files it into your Obsidian vault without you typing notes. The difference between a notebook you fill and an operator that fills it for you.

**Designed for:** an Obsidian vault as the knowledge base, and a Claude Code-style agent with filesystem access (and ideally MCP connectors to your email/calendar/chat/meeting tools).

---

## The core idea

Capture is not transcription. A transcript is a dump; capture is an *interpreted, routed, linked* record. Three things your agent does that a tool cannot:

1. **Reaches into multiple live sources** and pulls context in.
2. **Judges what is worth keeping** (not everything, not verbatim).
3. **Routes, links, and cross-updates** related notes without you driving it.

This file installs four "gates" into your agent's behavior. A gate is a rule that fires at the moment context appears, so nothing is lost to the agent's context window resetting between sessions.

---

## The four capture gates

Add these to your agent's standing instructions (your `CLAUDE.md` or system prompt). They are the engine.

### Gate A — Real-time capture
When a decision, strategy, framework, or non-obvious insight emerges in conversation, **file it immediately** to the right vault folder. Do not wait until the end of the session. The agent's working memory is wiped on compaction; unfiled context is lost.
- Test: "Would the next session have to re-derive this?" If yes, file now.

### Gate B — Compile gate (fires after every write)
After writing any note, ask: *"What other notes does this touch?"* Then update them. At minimum check:
1. Does this change a status/overview note?
2. Is this a durable reference worth indexing?
3. Does it mention a person/project/initiative that has its own note? (link it with `[[wikilink]]`)
4. Does it create or resolve a commitment/task?

This is the difference between a pile of files and a compounding knowledge base.

### Gate C — Person/CRM gate (fires when a person surfaces)
After any meeting, message, or conversation involving a specific person:
1. If they have no note in `People/`, create one.
2. Append to their interaction log (date + one-line what-happened).
3. Update profile notes if new intel surfaced.

### Gate D — File-back gate (fires after research/Q&A)
After producing any synthesized answer that took more than one lookup, file it to the relevant folder. Research that lives only in chat vanishes; research filed becomes retrievable context forever.

---

## Source ingestion (where context comes from)

Wire whichever of these your agent has access to. Each becomes an automatic intake channel.

| Source | How it's captured | Notes |
|---|---|---|
| **Meetings** | Pull the transcript (Granola/Otter/Fathom/etc. via MCP or export), then *interpret* it into a structured note | Never copy verbatim — see Intelligent Interpretation below |
| **Email** | Scan inbox metadata on a cadence; body-read only items that look like action/decision | Metadata-first keeps it cheap |
| **Chat (Slack/Teams)** | Scan flagged messages; a "capture this" tag or emoji is a low-friction inbox | Give yourself a `note:` tag or a dedicated emoji |
| **Conversations with the agent** | The four gates above fire live | This is the highest-value channel |

### A low-friction capture inbox
Pick one tag (e.g. `note:` in a self-DM, or a `📌` emoji reaction) that means "remember this." Your agent processes the queue on its next run and files each item to the right place. You drop a thought; it does the filing.

---

## Obsidian-native conventions

Because the vault is Obsidian, write notes that Obsidian renders well:

- **Wikilinks:** link related notes with `[[Note Title]]`. Link liberally — a link to a note that doesn't exist yet is fine; it marks a note worth creating. This builds the graph automatically.
- **Frontmatter:** every note gets YAML frontmatter (`date`, `type`, `people`, `project`, `tags`). Dataview queries key off these, so they make the vault queryable.
- **Folder routing:** define a folder taxonomy up front (e.g. `Projects/`, `People/`, `Meetings/`, `Decisions/`, `Reference/`). The agent routes each note to the right folder; nothing lands at vault root.
- **Optional — Dataview dashboards:** create index notes with Dataview queries (e.g. "all open decisions," "people I haven't touched in 30 days"). These auto-update as the agent files new notes, giving you live dashboards for free.

---

## Intelligent interpretation (the anti-garbage rule)

Auto-capture fails if it just dumps. Before filing anything pulled from a transcript or external source:

1. **Normalize names.** Transcription tools mangle proper nouns. Keep a correction map (`MEMORY` note) of names your tools get wrong; fix them before filing. Cross-check against a dollar figure, email, or known fact when unsure.
2. **Tag claim status.** Mark every quantitative or strategic claim as `[FACT]` (sourced), `[DECISION]` (committed), `[HYPOTHESIS]` (discussed, unvalidated), or `[SPECULATION]` (brainstormed). Untagged numbers default to speculation. This stops a guess in a meeting from hardening into a "finding."
3. **Don't fabricate.** Every claim traces to something real. If uncertain, write `[VERIFY]` and move on. Never fill a gap with a plausible guess.

---

## Self-install (have your agent run this)

```
Steps for the agent:
1. Confirm the Obsidian vault path. Store it as KB_ROOT.
2. Create the folder taxonomy if missing:
   Projects/  People/  Meetings/  Decisions/  Reference/  _inbox/
3. Add Gates A–D (above) to your standing instructions verbatim.
4. Wire source connectors you have access to (email, calendar, meeting-notes, chat) via MCP.
5. Define the capture-inbox tag/emoji and add "process the capture inbox" to your session-start routine.
6. Create a MEMORY note for name-correction map + claim-status tagging rules.
7. (Optional) Create Dataview index notes for: open decisions, stale people, this-week's meetings.
```

## Where this lives in your COS

Your base package already has the structure this needs:
- **The four gates** → add to `CLAUDE.md`, or a new file in `.claude/rules/` alongside the filesystem-behavior and session-protocol rules.
- **Source-ingestion workflow** → `shared/workflows/auto_capture.md`.
- **Capture-inbox processing** → add one line to the session-protocol rule's session-start routine.
- **Name-correction + claim-status map** → `shared/` (your memory/preferences area).
- Captured notes route into your existing `brain/workspaces/*` plus a `People/` folder.

## Operating rules

- File in real-time, never batch to session end. "Later" doesn't come.
- Capture is bursty (runs when the agent runs + on scheduled scans), not a 24/7 daemon. The discipline of filing *now* is what makes it reliable.
- It's only as good as coverage + tagging. Unfiled = invisible to everything downstream (including Capability 3, search).

---

*Capability 1 of the Chief of Staff Advanced Capabilities Package. Pairs with: [[03_advanced_kb_search]] (makes captured notes retrievable), [[02_dreaming_introspection]] (maintains the vault overnight).*
