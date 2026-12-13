# Portability and installation

The source follows a small subset of the [Agent Skills specification](https://agentskills.io/specification). Each directory has a matching name and a plain YAML header containing `name` and `description`. All references are local Markdown. There are no embedded skill scripts, hooks, connectors or credentials.

| Environment | Project destination or method | Evidence |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/<name>/` | Documented discovery path |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/<name>/` | Documented project path |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/<name>/` or `.agents/skills/<name>/` | Documented locations for supported clients |
| [ChatGPT](https://learn.chatgpt.com/docs/build-skills) or other chat | Paste the exported text with a task | Manual use, subject to context limits. This source archive is not a marketplace upload. |

Reviewed 12 December 2026. Offline tests cover text export and directory layout. No native installation, UI availability or implicit triggering was verified on the listed hosts. The pilot used supplied text in separate Work sessions.

## Copy one directory

From the toolkit root, substitute your own destination. Use one path per host. The helper creates the skill folder and refuses to replace an existing folder. You can also copy the complete directory by hand. Keep the repository license and notice when redistributing.

```sh
python3 tools/export.py creative-exploration --into ../demo/.agents/skills
```

For a fresh demo directory in PowerShell 5.1, run this from the toolkit root.

```powershell
py -3 .\tools\export.py creative-exploration --into ..\demo\.agents\skills
if ($LASTEXITCODE -ne 0) { throw "Export failed" }
Get-ChildItem -Recurse ..\demo\.agents\skills\creative-exploration
```

To display a single text version, run `python3 -X utf8 tools/export.py creative-exploration`. Copy the terminal output into a fresh session. The export includes examples. The comparison harness deliberately omits examples in both arms.

## Verify on a host

1. Record the host, build, model, workspace scope and whether another copy exists. Inspect the files before enabling discovery.
2. In a fresh test project, confirm the guide appears in the host’s supported picker or list. A missing picker leaves discovery unknown.
3. Request the skill explicitly. Verify a load event or trace when available. Then ask an unlabelled positive request and a literal control in separate clean sessions. Record the exact input, outcome and evidence of selection independently.
4. Classify each load as observed, absent with complete trace, or unknown. A useful answer alone cannot establish invocation. For an opt-out test, move only the newly copied directory out of the demo and start a fresh session.

Avoid duplicate installs in shared directories. Workspace rules, local policy and client versions can change behavior.
