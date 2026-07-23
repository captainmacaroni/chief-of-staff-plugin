---
quality: canonical
last_validated: YYYY-MM-DD
---

# Domain — Map of Content

> **This is where your domain reference material lives.** Bulk-imported, externally-validated knowledge about the field you work in — fundamentals, products, processes, terminology, regulations. It is *reference material*, not your personal notes (those go in the other `brain/knowledge/` files). Empty on a fresh install.

## How to use this folder

1. Drop domain reference files in `brain/knowledge/domain/` (e.g. `domain_fundamentals.md`, `domain_products.md`, `domain_processes.md`). Use clear, unique filenames.
2. Map them here so the assistant can route to the right file. Keep this list current — it's the entry point the workflows load first when a task needs domain context.
3. Tag each file `quality: canonical` in its frontmatter — these are imported references, so they follow the 365-day re-validation rule rather than the candidate→proven promotion path.

## The map

_No domain references yet. Add files above and list them here, e.g.:_

- `domain_fundamentals.md` — _core concepts and terminology of your field_
- `domain_products.md` — _the products/lines/offerings you work with_
- `domain_processes.md` — _how the key workflows in your domain actually run_

> The thinking workflows (`convene_council.md`, `council_assembly.md`) load `domain_moc.md` first when a decision is domain-specific, then follow this map to the relevant files.
