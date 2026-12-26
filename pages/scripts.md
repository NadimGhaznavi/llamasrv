---
title: "Install, Upgrade, Uninstall"
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-scripts
---

The LlamaSrv repository includes three service-lifecycle scripts. Run them from `/opt/dev/llamasrv` on the target host.

| Task | Guide | Command |
| --- | --- | --- |
| First installation | [Install]({{ '/pages/install/' | relative_url }}) | `sudo ./scripts/install.sh` |
| Existing installation | [Upgrade]({{ '/pages/upgrade/' | relative_url }}) | `sudo ./scripts/upgrade.sh` |
| Removal | [Uninstall]({{ '/pages/uninstall/' | relative_url }}) | `sudo ./scripts/uninstall.sh` |

Each script supports `--check` to validate without making changes, and `--help` for command usage.

For models, configuration, and runtime controls, see [Using LlamaSrv]({{ '/pages/usage/' | relative_url }}).

---

[Documentation index]({{ '/' | relative_url }})
