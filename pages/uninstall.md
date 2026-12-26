---
title: "Uninstall LlamaSrv"
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-uninstall
---

From the source checkout on the target host:

```sh
cd /opt/dev/llamasrv
./scripts/uninstall.sh --check
sudo ./scripts/uninstall.sh
```

Uninstall stops and disables both services, removes LlamaSrv-owned systemd units and sudoers rules, and deletes the deployed application code and managed Python virtual environment.

**Retained:** `/opt/prod/llamasrv/conf/llamasrv.json`, external llama.cpp and model files, the `llamasrv` system account, and any unowned files. Uninstall does not purge data.

If retained files remain, `/opt/prod/llamasrv/` may remain. A later [reinstallation]({{ '/pages/install/' | relative_url }}) can reuse the saved settings.

---

[Documentation index]({{ '/' | relative_url }})
