# Reference — Advanced Capabilities Source Documents

> These are the original source documents from the Advanced Capabilities package. They are preserved here for reference only.
>
> **The the kit implementations supersede them.** When these documents conflict with the the kit files (CLAUDE.md, workflow files, skill files), the the kit files win. These docs reflect the Obsidian-native COS architecture (`.claude/rules/`, `shared/scripts/`, `brain/workspaces/`); the the kit has adapted them to its own folder conventions.

---

| File | What it describes | Brain_template equivalent |
|---|---|---|
| `01_kb_auto_capture.md` | Four capture gates (A–D) for automatic context capture | Gates A–D in `CLAUDE.md` |
| `02_dreaming_introspection.md` | 6-phase overnight synthesis workflow | `engine/workflows/execution/dreaming.md` |
| `03_advanced_kb_search.md` | Quality-weighted semantic search over the KB | `engine/skills/knowledge/search.md` + `engine/scripts/kb_index_build.py` + `engine/scripts/kb_index_query.py` |
| `04_dynamic_council.md` | Council assembly, archetype library, output format | `engine/workflows/thinking/council_assembly.md` + `engine/workflows/thinking/orchestrated_council.md` |

Do not load these files in workflow composition manifests. Reference them if you need to understand the original intent behind a the kit feature.
