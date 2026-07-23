# engine/scripts/ — Advanced tier (optional)

**You do not need anything in this folder to use the kit.** Everything here is an opt-in power-up for people running on **Claude Code** with a command line. On Cowork, use the portable defaults instead (manual triggers or Cowork scheduled tasks — see `brain/config.md`).

| File | What it does | Portable alternative |
|------|--------------|----------------------|
| `run_dreaming.sh` | Runs the dreaming pass headless via the Claude CLI on a cron/launchd schedule | Say "Run dreaming," or a Cowork scheduled task |
| `dreaming_prompt.md` | The prompt `run_dreaming.sh` feeds to the CLI | The `engine/workflows/execution/dreaming.md` workflow, run in-session |
| `kb_index_build.py` | Builds a semantic search index over the brain (Python) | Plain-text search — `engine/skills/knowledge/search.md` falls back to this automatically when no index exists |
| `kb_index_query.py` | Queries the semantic index | Same fallback |

## When to bother

Add these only once the basics are part of your weekly rhythm and you want fully hands-off, overnight operation. Until then they add setup friction for no day-one benefit.

## Requirements (if you do use them)

- `run_dreaming.sh`: the Claude Code CLI, installed and authenticated; a system scheduler (cron or launchd).
- `kb_index_*.py`: Python 3 and the dependencies noted at the top of each script.

Paths in the scheduling examples use `<brain-root>` as a placeholder — substitute the absolute path to wherever this folder lives on your machine.
