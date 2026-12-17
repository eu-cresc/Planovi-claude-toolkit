# Migration / Migrare v0.2 → v0.3
| Original | Runtime adaptation | Scope |
|---|---|---|
| CLAUDE.md | AGENTS.md | Project coordination; explicit gates and authorization |
| .claude/skills, skills-opcionalno | .agents/skills | 9 explicit-use portable skills; original files unchanged |
| .claude/agents | .codex/agents | 7 local agents, no fixed model or legacy tool declarations |
| Claude artifact | Local HTML and reviewed assets | No automatic host/publish; build on Windows copy |
| Workspace/context | Role files and source-linked artifacts | No fabricated connector access; explicit hosted fallback |
| SharePoint / Excel COM | Authorized connector or local Windows | No saving via openpyxl; canonical writes only after approval |
| Graphify | Optional verified CLI; portable curated-index fallback | No auto-install, remote LLM or hook; fallback is not the same format |
 
Retained original domain methodologies and numerical identifiers, but no current legal verification, national adaptation, or new scenario model is claimed. Language is chosen at task time (RO/EN), with original names retained for interoperability. Source English refs are included in skill packages for portability and remain historical. v0.2 RO/EN docs remain in the repository. No third-party data or tokens are included.
 
## Skills
- [formatiranje-studije](../../.agents/skills/formatiranje-studije/SKILL.md)
- [graphify](../../.agents/skills/graphify/SKILL.md)
- [hc-plan-creator](../../.agents/skills/hc-plan-creator/SKILL.md)
- [hc-scenario-analysis](../../.agents/skills/hc-scenario-analysis/SKILL.md)
- [pgh-power-bi](../../.agents/skills/pgh-power-bi/SKILL.md)
- [pgh-protokol](../../.agents/skills/pgh-protokol/SKILL.md)
- [pgh-scenarijski-dashboard](../../.agents/skills/pgh-scenarijski-dashboard/SKILL.md)
- [project-graph](../../.agents/skills/project-graph/SKILL.md)
- [revizija-dokumenata](../../.agents/skills/revizija-dokumenata/SKILL.md)

## Local role definitions
- [pgh-financijski](roles/pgh-financijski.md)
- [pgh-kontrolor](roles/pgh-kontrolor.md)
- [pgh-pisac](roles/pgh-pisac.md)
- [pgh-podaci](roles/pgh-podaci.md)
- [pgh-pravnik](roles/pgh-pravnik.md)
- [pgh-prostorni](roles/pgh-prostorni.md)
- [pgh-tehnicki](roles/pgh-tehnicki.md)
