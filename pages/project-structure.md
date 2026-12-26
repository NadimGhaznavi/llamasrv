---
title: "Architecture and project structure"
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-development
---

Two systemd services share one configuration file. Operators use the control
panel on port `51000`. Applications send prompts directly to `llama-server`
on port `51001`. Both ports are configurable.

[![The control panel saves settings and asks systemd to restart inference. Applications query the active model directly.]({{ '/pages/images/architecture.en.svg' | relative_url }})]({{ '/pages/images/architecture.en.svg' | relative_url }})

[Open the full-size diagram]({{ '/pages/images/architecture.en.svg' | relative_url }})

## When does a new model take over?

**Update** saves the selection to `llamasrv.json`. The current model keeps
serving requests. **Restart LLM** asks systemd to restart `llamasrv-llm`
while `llamasrv-http` stays up. At launch, the inference service reads the
file and starts `llama-server` with the saved options.

A restart can be accepted while the new model is still loading.
[Check readiness and confirm the model]({{ '/pages/usage/' | relative_url }}#switch-models)
before sending requests.

## Application structure

| Location | Purpose |
| --- | --- |
| `llamasrv/constants/DLlamaSrv.py` | Project identity, installation path, and default ports |
| `llamasrv/constants/DLlama.py`, `DQwen.py`, `DService.py` | Inference settings, default model, and systemd names |
| `llamasrv/interface/Configuration.py` | Load and validate persistent JSON settings |
| `llamasrv/interface/Network.py` | Resolve listener and client addresses |
| `llamasrv/interface/Llama.py` | Build the llama.cpp command and check readiness |
| `llamasrv/interface/Services.py` | Start, stop, install, and check systemd services |
| `llamasrv/activity/RunLlama.py` | Launch the selected model |
| `llamasrv/activity/ManageServices.py` | Control both installed services |
| `llamasrv/activity/ControlPanel.py` | Save browser settings and restart inference |
| `llamasrv/server/` | HTTP endpoints, control-panel templates, and static assets |
| `llamasrv/locales/` | Interface text and translations |
| `systemd/` | Unit templates and restricted sudoers policy |
| `scripts/` | Install, upgrade, uninstall, and helper commands |
| `tests/` | Configuration, HTTP, runtime, and deployment tests |
| `pages/` | Website and user documentation |

Develop in `/opt/dev/llamasrv`. The installed code and JSON configuration live in `/opt/prod/llamasrv`. The llama.cpp binary and models remain external, so the service can be shared with applications such as R3el and ND3G.

## Local development

Use Python 3.11 or newer. Automated tests do not require a GPU:

```sh
cd /opt/dev/llamasrv
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

Installation tests also expect Linux tools such as Bash, `systemd-analyze`, and `visudo`; they simulate systemd operations. Engineering conventions are pinned under `.agents/` using BMForge skills.

For deployment, see [Install LlamaSrv]({{ '/pages/install/' | relative_url }}).

---

[Documentation index]({{ '/' | relative_url }})
