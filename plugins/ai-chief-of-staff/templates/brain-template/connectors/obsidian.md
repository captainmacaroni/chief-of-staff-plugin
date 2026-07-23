---
connector_type: tooling
loaded_when: brain/identity/setup.md → tooling = obsidian
---

# Connector — Obsidian

> **Loaded automatically when `brain/identity/setup.md` declares `tooling: obsidian`.** This file tells the agent how to write, link, and format files so they render correctly in Obsidian. If you don't use Obsidian, ignore this file entirely — it won't be loaded.

---

## Vault path

The KB root is the path recorded in `brain/identity/setup.md` as `kb_root`. All file paths in scripts (`kb_index_build.py`, `kb_index_query.py`) are resolved from this root. If `kb_root` is blank, the agent will use the directory it's running from.

To set or update it:
```
Update my brain: set kb_root to /Users/[you]/Documents/[vault-name]
```

---

## Link syntax

Use **wikilinks** `[[filename]]` for cross-references between brain files — not standard markdown links.

| Situation | Write | Not |
|-----------|-------|-----|
| Link to a knowledge file | `[[people]]` | `[people](brain/knowledge/people.md)` |
| Link with display text | `[[people\|my people map]]` | `[my people map](brain/knowledge/people.md)` |
| Link to a heading | `[[people#Sarah Chen]]` | `[Sarah](#sarah-chen)` |

**Why:** Obsidian resolves wikilinks by filename across the vault, regardless of folder depth. Standard relative paths break when files move. Wikilinks also appear in Obsidian's backlinks panel and graph view — which is how cross-references become visible without reading every file.

---

## Frontmatter

Obsidian renders YAML frontmatter as a **Properties panel** (visible in Live Preview and Reading mode). Write it exactly as the this kit does:

```yaml
---
quality: canonical
last_validated: YYYY-MM-DD
---
```

Obsidian-specific frontmatter you can optionally add:
- `tags: [tag1, tag2]` — appears in tag search and graph color coding
- `aliases: [alternate name]` — lets `[[alternate name]]` resolve to this file

The agent will not add these unless you ask — but they're valid additions.

---

## Tags

Use `#tag` syntax inline or in frontmatter. Tags are searchable across the vault and appear in the Tags panel.

Suggested tag conventions for brain files:
- `#brain/knowledge/priority` — priority-level content
- `#brain/knowledge/people` — people profiles
- `#decision` — decision journal entries
- `#commitment` — individual commitments
- `#verified` — claim has been fact-checked

The agent will not enforce a tag taxonomy — these are suggestions. Define your own in `brain/knowledge/rules.md` if you want them applied consistently.

---

## File naming

Obsidian resolves wikilinks by filename (not path), so **filenames must be unique across the vault**. The this kit uses unique names by convention (e.g., `domain_fundamentals.md`, not `fundamentals.md`). Keep this when adding new files.

**Naming convention:** lowercase, hyphens or underscores, descriptive. Avoid generic names like `notes.md` or `meeting.md`.

---

## Graph view

Obsidian's graph view visualizes wikilinks as edges. The brain files become a visible knowledge graph once wikilinks are in place. The agent uses this structure when writing — cross-linking related files strengthens the graph and makes the brain more navigable.

Files with no incoming links (orphans) appear isolated in the graph. The stale knowledge audit in `quarterly_review.md` checks for these — a knowledge file with no wikilinks pointing to it may be orphaned or outdated.

---

## Plugins (optional, not required)

These plugins enhance how the brain works in Obsidian, but the brain functions without any of them:

| Plugin | What it adds | When useful |
|--------|-------------|-------------|
| **Dataview** | Query your brain like a database (e.g., "show all open commitments") | If you want to render dynamic views of `commitments.md` or `decisions/raw_log.md` |
| **Templater** | Insert templates with cursor focus and dynamic fields | If you're manually creating new knowledge files |
| **Calendar** | Sidebar calendar + daily notes | If you pair this brain with a daily note practice |
| **Kanban** | Board view for commitments | Alternative view for `brain/knowledge/commitments.md` |

The agent will not assume any plugin is installed. If you use Dataview queries, tell the agent: "I use Dataview — you can add queries to knowledge files." The agent will note this in `setup.md` and apply accordingly.

---

## Rendering assumptions

When writing content that will be read in Obsidian:

- **Callouts** render as colored blocks: `> [!NOTE]`, `> [!WARNING]`, `> [!TIP]`
- **Mermaid diagrams** render inline (if you want relationship maps, ask for Mermaid syntax)
- **Tables** render correctly in Reading mode; avoid complex table nesting
- **Code blocks** with a language tag render with syntax highlighting
- **Embeds** `![[filename]]` embed another note inline — the agent can write these if useful

---

## What NOT to do in Obsidian mode

- Don't use standard relative links `[text](./path/file.md)` — these break when files move and don't appear in backlinks
- Don't use absolute file paths in links — they break on other machines
- Don't write Logseq-style block references (`((block-id))`) — they won't render in Obsidian
- Don't create files with the same name in different folders — Obsidian link resolution becomes ambiguous

---

## Confirming Obsidian mode is active

At the start of any session where Obsidian mode applies, the agent will note: "Obsidian conventions active — using wikilinks." If you ever see standard markdown links in a file that should use wikilinks, say "fix the links in [file]" and the agent will convert them.
