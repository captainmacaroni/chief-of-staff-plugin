---
name: cos-setup
description: First-run setup for the AI Chief of Staff. Use when the user says "set me up", "set up my chief of staff", "get started", "onboard me", "install my chief of staff", or when a Chief of Staff request arrives and no brain/ folder exists in the project. Scaffolds the brain in the user's project folder, then runs the guided value-first onboarding (identity, permissions, first win, learning loop).
---

# Chief of Staff — Setup

Set up a brand-new Chief of Staff brain in the user's project folder.

**Path resolution (applies to every engine doc you read):** the plugin root is two directories above this file. `engine/...` paths resolve inside the plugin root. `brain/...` paths resolve inside the user's connected project folder — that's where all user state lives; **never write user data into the plugin directory.**

## Steps

1. **Check for a project folder.** If no folder is connected, ask the user to connect one — the brain must live on their machine, not in the plugin. If `brain/` already exists there, stop and offer cos-update or normal use instead; never overwrite an existing brain.
2. **Scaffold the brain.** Copy the plugin's `templates/brain-template/` into the project folder as `brain/`. Copy `templates/PROJECT_CLAUDE.md` to the project folder as `CLAUDE.md` (if one already exists, append its contents under a clear "AI Chief of Staff" heading instead).
3. **Record the version.** Write the contents of `engine/VERSION` to `brain/.kit_version`. Session boots compare this against the plugin's engine version to detect when migrations are needed.
4. **Run the guided onboarding.** Follow `engine/setup/SKILL.md` step by step (orient → identity → permissions → connect a tool → first win + first workspace → learning loop → optional power-ups). All file writes it directs go under the project folder's `brain/`. Its ~150-word write-thin caps apply.
5. **Confirm.** Show the user what now exists (brain scaffolded, permission contract set, first workspace live) and the rhythm: daily "catch me up", weekly "run my weekly review", correct freely — that's the fuel.
