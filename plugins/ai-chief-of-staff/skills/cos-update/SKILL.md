---
name: cos-update
description: Apply pending brain migrations after the AI Chief of Staff plugin is updated. Use when the user says "update my kit", "update my chief of staff", "run migrations", or when a session boot or system status reports the plugin engine version ahead of the brain's recorded version.
---

# Chief of Staff — Update (brain migrations)

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder.

In plugin mode, the engine updates itself when the user updates the plugin — there is nothing to replace manually. This skill handles the other half of the contract: bringing `brain/` in line when a new engine version requires it.

## Steps

1. Read `brain/.kit_version` (missing → treat as 3.1.0, the first plugin release) and `engine/VERSION`. Equal → "You're current" and stop.
2. List each applicable `engine/migrations/<from>-to-<to>.md` on the path between the two versions, in order.
3. For each migration, follow `engine/workflows/execution/update_kit.md` Steps 2 and 4: offer a restore point, show every brain-touching step, execute only on confirmation, run the verification block. **Never copy plugin files into `brain/`; never touch `brain/` outside a confirmed migration step.**
4. Write the new version to `brain/.kit_version`, run the system_status post-flight check, and log the upgrade to `brain/learning/CHANGELOG.md` per update_kit.md Step 5.
