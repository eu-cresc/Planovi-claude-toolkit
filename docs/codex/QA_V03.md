# QA v0.3 — structural and synthetic validation
Generated configuration parsed as YAML/TOML; active relative references checked; bundled Python syntax parsed. Test run in Linux Python 3.12.16 on supplied artifacts, no real city data:
 
    PASS: 9 skill directories, 7 agent TOML files and active relative links.
    PASS: synthetic CRF, annual energy, dispatch, losses and LCOH (not real city validation).
    PASS: portable graph build/query, inferred label, duplicate/missing-endpoint guards, no overwrite.
    PASS: upstream Word template ZIP integrity; Word layout/field refresh NOT tested.
    PASS: structural/synthetic checks only. Native agent model execution and real city data are not certified.
 
No model calls, no native role execution, no hosted plugin install, no Power BI/Office COM, GIS or parity verification. Original source code is preserved; included LCOH helper is a heuristic and not independently certified for all inputs. Actual EU/RO compliance and locality-specific engineering will be handled in later phases.

Git integration simulated in a fresh local repository from v0.2 archive: 153 source/localized files unchanged; 102 new paths staged; zero modified/deleted files; zero new files excluded by Git ignore.

Actual offline discovery test: Codex CLI 0.172.0-alpha.2 app-server skills/list recognized 9/9 project skills as enabled, zero project skill ingestion errors. No model turn or live agent execution was performed. 7 custom agents parsed as valid TOML; role playbooks are also available for hosted ChatGPT.
