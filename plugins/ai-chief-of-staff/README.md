# AI Chief of Staff — Cowork Plugin

**A personal Chief of Staff that does real work today and gets sharper every week.** By Dearborn Labs.

Install the plugin, connect a project folder, say **"set me up"** (~17 minutes). Your Chief of Staff then preps your week, audits your calendar, drafts in your voice, tracks commitments, pressure-tests decisions through a Council — and proves it's learning with a weekly digest.

## How it's built

- **The plugin is the engine** — skills, workflows, drift-detection rubrics, evals, migrations. Updating the plugin updates the engine. You never edit it.
- **Your brain lives in your project folder** (`brain/`) — identity, knowledge, objectives, permissions, learning history. Plugin updates never touch it; version migrations run only with your line-by-line confirmation ("update my kit").

## Skills

| Skill | Say | Does |
|---|---|---|
| cos-setup | "set me up" | Scaffolds your brain + guided onboarding (identity, permission contract, first win) |
| cos-session | "catch me up" / "wrap up" | Boot brief from cache · close with capture, status updates, handoff |
| cos-morning-brief | "morning briefing" / "start my day" | Boot brief + TODAY: meetings in order with prep lines |
| cos-council | "convene my council" / "run a pre-mortem" | Pressure-tests a real decision through a panel of perspectives |
| cos-run | "run my calendar audit", "run my weekly review", "what did you learn this week"… | Any of the 20 workflows |
| cos-status | "system status" | Every capability: ON / CALIBRATING / DEGRADED / OFF, with reasons and fixes |
| cos-update | "update my kit" | Applies brain migrations after a plugin update |

## Defaults

Reads autonomous, writes gated — sending anything always requires your OK, and the assistant can only *earn* looser permissions through evidence you approve weekly. Nothing degrades silently: the boot brief flags it, "system status" explains it.

**Legal:** provided as is, without warranty; liability limited to the maximum extent permitted by law; outputs are AI-generated — review before acting. Local-first: your brain stays in your folder; Dearborn Labs never receives its content. Summary in `LEGAL.md`; canonical Terms/Privacy: cos.dearbornlabs.com/ai-chief-of-staff-setup-wizard-disclosure · dearbornlabs.com/terms · dearbornlabs.com/privacy. Installing means you accept them.

Kit v3.1.2 · engine docs in `engine/` · © Dearborn Labs · dearbornlabs.com
