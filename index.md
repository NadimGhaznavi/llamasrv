---
title: "LlamaSrv"
layout: single
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-home
permalink: /
---

Run **llama.cpp** as a Linux service. Choose a model in your browser and
share it across your applications. Every client uses the same active model.

[Set up a server]({{ '/pages/environment-setup/' | relative_url }}){: .btn}
[Switch models]({{ '/pages/usage/' | relative_url }}#switch-models){: .btn}
[Send a prompt]({{ '/pages/usage/' | relative_url }}#query-the-model){: .btn}

## First installation

1. [Prepare Debian 13]({{ '/pages/environment-setup/' | relative_url }}) and build llama.cpp for your hardware.
2. [Install Qwen3.5-4B]({{ '/pages/models/' | relative_url }}) with its matching vision projector.
3. [Install LlamaSrv]({{ '/pages/install/' | relative_url }}) and verify both services.

<details markdown="1">
<summary>Jump to a setup step</summary>

- **Host** · [Linux packages]({{ '/pages/prepare-linux/' | relative_url }}) · [llama.cpp build]({{ '/pages/build-llama-cpp/' | relative_url }}) · [Python environment]({{ '/pages/venv-setup/' | relative_url }})
- **Qwen3.5-4B** · [Download]({{ '/pages/download-qwen3.5-4b/' | relative_url }}) · [Convert and install]({{ '/pages/convert-install-qwen3.5-4b/' | relative_url }})
- **Qwen3.5-9B** · [Download]({{ '/pages/download-qwen3.5-9b/' | relative_url }}) · [Convert and install]({{ '/pages/convert-install-qwen3.5-9b/' | relative_url }})
- **Services** · [Install and verify]({{ '/pages/install-verify-llamasrv/' | relative_url }})

</details>

## Running a server

**Control panel** · Open `http://HOST:51000/` on a trusted network to
[adjust settings]({{ '/pages/usage/' | relative_url }}#control-panel) or
[check service health]({{ '/pages/usage/' | relative_url }}#check-status).

**Inference API** · Connect your application directly to `http://HOST:51001/`.
[Find the active model and send a request]({{ '/pages/usage/' | relative_url }}#query-the-model).

[Add a model]({{ '/pages/models/' | relative_url }}) ·
[Service commands]({{ '/pages/scripts/' | relative_url }}) ·
[Upgrade]({{ '/pages/upgrade/' | relative_url }}) ·
[Uninstall]({{ '/pages/uninstall/' | relative_url }})

## Project

[Architecture and source layout]({{ '/pages/project-structure/' | relative_url }}) ·
[Changelog]({{ '/CHANGELOG/' | relative_url }}) ·
[GitHub repository](https://github.com/NadimGhaznavi/llamasrv)
