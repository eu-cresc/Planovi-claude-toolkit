# TALA / EU-CRESC — ChatGPT and Codex v0.3
Additive patch for the chatgpt-codex branch based on v0.2. The claude-ro-en and localization-ro-en branches remain unchanged; original source/configuration remains as historical reference. No active Claude tooling is needed by the new workflows.
## Import
In GitHub Desktop select Planovi-claude-toolkit and chatgpt-codex, clean working tree. Extract the patch separately, copy its contents (AGENTS.md, .agents, .codex, docs, codex-tests) into the Git repository root, not the enclosing folder. Merge docs without overwriting original files. Review additions, commit and Push origin; do not propose an upstream PR. 
## Run
Start a new local Codex session in the project root. AGENTS.md defines coordination; invoke the scoped skill explicitly through $name or the selector. Seven TOML agents are available to compliant local clients; use explicit role prompts if native delegation is unavailable. Hosted ChatGPT needs uploaded/authorized files or an installed skill-containing plugin. The plugin and GitHub branch are separate installation surfaces; TOML role agents are local-only, hosted sessions use role playbooks. Do not assert access to local Office, GitHub or SharePoint without actual capability.
## Smoke test
Run from the root (Python 3.11+, standard library):
    
    python codex-tests/validate_v03.py

Ask for an input checklist for a fictional city with no real data, writes, installs or remote publication. This does not certify local Windows Office, full calculation engine/GIS, legal compliance or real city results. Preserve city data outside Git.
## Official docs checked 2026-12-17
- https://learn.chatgpt.com/docs/agent-configuration/agents-md
- https://learn.chatgpt.com/docs/agent-configuration/subagents
- https://learn.chatgpt.com/docs/build-skills
- https://developers.openai.com/plugins/build/plugins
