---
title: "Using LlamaSrv"
toc: true
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-usage
---

Use the browser to manage the server on port `51000`. Applications send
prompts to port `51001`. Replace `HOST` with your server name or IP address
and use your configured ports if you changed the defaults.

## Control panel

Open `http://HOST:51000/` on a trusted network. Choose a provisioned GGUF model and optional vision projector, adjust the context size and ports, or enable metrics and Jinja chat templates.

[View the configuration screen]({{ '/pages/images/configuration.png' | relative_url }})

**Enable reasoning** switches model thinking on or off (default: on).
**Reasoning budget** defaults to **1536 tokens**. Set a token limit, use `-1`
for unrestricted thinking, or `0` to end thinking immediately. The budget is
retained when reasoning is off.

**Update** saves configuration without restarting the services. **Restart LLM** applies saved inference settings. Changing the control-panel port requires an HTTP-service restart.

## Switch models

[Deploy the model files]({{ '/pages/models/' | relative_url }}), then open
the control panel at `http://HOST:51000/`.

1. Select the GGUF in **Model** and its matching file in **Vision projector**.
   Choose **None** for a text-only model.
2. Set **Context size** for the model and the available memory.
3. Click **Update**. Reload the panel to check the saved selection.
4. When you can interrupt inference for all clients, click **Restart LLM** and confirm.

[![The model selector pairs Qwen3.5-4B with its vision projector. Update and Restart LLM are separate actions.]({{ '/pages/images/model-selection.png' | relative_url }})]({{ '/pages/images/configuration.png' | relative_url }})

Selecting a vision projector automatically sets a minimum of 1024 tokens per
image to support accurate grounding with Qwen vision models. Choosing **None**
omits this option. Larger image token budgets can increase processing time and
memory use.

A restart acknowledgement only means systemd accepted the request. Wait
for `/health` to return HTTP 200, then confirm the active model with
`/v1/models`. For a vision model, check
that `/props` shows `"vision": true` under `modalities`.

```sh
curl -fsS http://127.0.0.1:51001/health
curl -fsS http://127.0.0.1:51001/v1/models
curl -fsS http://127.0.0.1:51001/props
```

If the model fails to load, [check the service logs](#check-status) or switch
back to the previous model, projector, and context size.

## Configuration

Settings live in `/opt/prod/llamasrv/conf/llamasrv.json` and survive upgrades. For example, a minimal configuration for a text-only model is:

```json
{
  "llama": {
    "model": "my-text-model.gguf",
    "mmproj": null
  }
}
```

If you edit an existing file, keep your other settings and change only the fields you need. The selected GGUF must already exist in `model_dir` (default `/opt/prod/models`).

The `llama` settings also accept `"reasoning": true` (or `false`) and
`"reasoning_budget": 1536`. Existing files without these fields use the defaults.
The launcher passes these as `--reasoning on|off` and `--reasoning-budget N`;
the installed llama.cpp build must support both options.

## Query the model

Run these commands on the server. First read the active model ID, then
replace the example ID in the chat request with the one you received.

```sh
curl http://127.0.0.1:51001/v1/models

curl http://127.0.0.1:51001/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "Qwen3.5-4B-Q4_K_M.gguf",
    "messages": [{"role": "user", "content": "Say hello in one sentence."}]
  }'
```

Clients such as R3el and ND3G share this [inference service]({{ '/pages/project-structure/' | relative_url }}).
After a model switch, check the ID again.

## Check status

```sh
systemctl status llamasrv-llm.service llamasrv-http.service
curl http://127.0.0.1:51000/health
curl http://127.0.0.1:51001/health
journalctl -u llamasrv-llm.service -u llamasrv-http.service -n 100
```

Start or stop both services with the installed helper:

```sh
sudo /opt/prod/llamasrv/scripts/services stop
sudo /opt/prod/llamasrv/scripts/services start
```

The control panel has no authentication. Keep port `51000` on a trusted network.

---

[Documentation index]({{ '/' | relative_url }})
