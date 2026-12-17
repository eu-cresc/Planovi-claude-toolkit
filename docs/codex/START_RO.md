# TALA / EU-CRESC — versiunea v0.3 pentru ChatGPT și Codex
Această extensie pornește din localizarea v0.2 și se instalează exclusiv în ramura chatgpt-codex. Nu schimbă codul, traducerile v0.2 sau configurațiile Claude originale; acestea rămân ca surse istorice/neutilizate de noua orchestrare. Ramura claude-ro-en se păstrează separată. Pentru o separare completă a fișierelor active vechi se poate elimina .claude din ramura ChatGPT doar după verificarea compatibilității și confirmarea utilizatorului.

## A. Import GitHub Desktop (Windows)
1. Selectează repository-ul Planovi-claude-toolkit și ramura chatgpt-codex. Verifică 0 changed files.
2. Dezarhivează patch-ul separat. Selectează toate elementele **din interiorul** directorului patch (AGENTS.md, .agents, .codex, docs, codex-tests). Dacă nu vezi directoarele cu punct, în Explorer activează View → Show → Hidden items. Nu copia directorul patch ca subdirector.
3. Repository → Show in Explorer. Lipește elementele în rădăcina repository-ului. Combină docs; nu înlocui fișiere originale.
4. Verifică lista Changes: numai fișiere noi sub aceste căi. Commit cu mesajul Add ChatGPT Codex adaptation v0.3 și Push origin. Nu crea Pull Request către upstream.
5. În GitHub verifică ramura chatgpt-codex. Pentru Claude revino la claude-ro-en.

## B. Cum pornești Codex
Deschide repository-ul clonat, pe ramura chatgpt-codex, într-un client Codex care are acces la proiect. Pornește o sesiune nouă din rădăcină; Codex citește AGENTS.md și detectează Skills din .agents/skills. Invocă explicit un skill folosind selectorul Skills sau $nume în CLI/IDE. Agenții locali TOML sunt în .codex/agents. Poți cere agentului principal să folosească un rol; paralelizare numai cu acord explicit. Dacă nu apar, verifică ramura și rădăcina și repornește clientul. Nu face presupuneri despre modelul disponibil; se moștenește configurația validă a sesiunii.

## C. Utilizare în ChatGPT web
Un repository GitHub nu instalează automat skill-uri sau agenți în ChatGPT web. Pachetul privat separat EU-CRESC TALA Toolkit poate instala cele zece Skills dacă funcția este disponibilă și utilizatorul autorizează instalarea; până atunci, atașează fișierele SKILL.md, referințele relevante și documentele de lucru autorizate la sesiune, ori folosește un proiect ChatGPT cu acces autorizat la fișiere. Configurațiile TOML sunt pentru Codex local; ChatGPT folosește playbook-urile celor șapte roluri prin pgh-protokol (nu presupune instalarea a șapte agenți web). Orice acces la GitHub/SharePoint, Excel/Power BI sau publicare necesită capabilitatea și acordul corespunzător. Nu încărca date confidențiale.
 
## D. Primul test
Fără date reale, cere: $pgh-protokol — arată fluxul PLAN K1–K3 pentru un oraș fictiv, fără a modela sau a scrie fișiere; prezintă datele necesare. Apoi cere pgh-podaci să producă doar un inventar de date sintetic.

În PowerShell, din proiect:

    python codex-tests/validate_v03.py

Scriptul folosește Python 3.11+ și biblioteca standard. Nu instalează dependențe și nu scrie date reale. Testul integrat cu Excel COM, Power BI Desktop, QGIS/librării GIS și reperele planului rămâne pentru Windows cu date autorizate. v0.3 nu adaptează încă legislația României, EPSG/CRS sau parametrizarea Bucureștiului.
 
## E. Referințe oficiale (consultate 17.12.2026)
- https://learn.chatgpt.com/docs/agent-configuration/agents-md
- https://learn.chatgpt.com/docs/agent-configuration/subagents
- https://learn.chatgpt.com/docs/build-skills
- https://developers.openai.com/plugins/build/plugins
