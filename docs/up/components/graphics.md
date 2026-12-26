# Review the diagrams

[Project scenarios](../README.md) · [bmforge-graphics](../../../.agents/skills/bmforge-graphics/references/specification.md) `0.1.0` · [Pin](../../../.agents/bmforge/lock.json)

The [public diagram](../../../pages/images/architecture.en.svg) answers an
operator's question about where a request goes. The [editable foreground](../../../diagrams/architecture.en.svg)
describes the following paths in the 0.4.0 runtime at `d26d155`.

| Arrow | Evidence |
| --- | --- |
| Browser to panel, applications to inference | [Default ports](../../../llamasrv/constants/DLlamaSrv.py), [request example](../../../pages/usage.md) and [client flow](../UC-17.md) |
| Panel saves settings | [ControlPanel.update](../../../llamasrv/activity/ControlPanel.py) validates the selection and saves it without a restart. |
| Panel requests an inference restart | [Services.restart_llm](../../../llamasrv/interface/Services.py) submits a nonblocking systemd job. |
| Inference service reads settings | [Unit](../../../systemd/llamasrv-llm.service) invokes [RunLlama](../../../llamasrv/activity/RunLlama.py), which loads the configuration before replacing itself with the engine. |

From the repository root, compose a new preview with the pinned landscape.

```sh
python3 .agents/skills/bmforge-graphics/scripts/compose.py diagrams/architecture.en.svg \
  --project LlamaSrv --logo pages/images/llamasrv-logo.png \
  --output "$(mktemp -d)/architecture.en.svg"
```

The [configuration](../../../pages/images/configuration.png) and [model selection](../../../pages/images/model-selection.png)
screenshots show the [English panel](../../../llamasrv/server/templates/home.html)
rendered with default settings and sample filenames. The [offline viewer](../viewer.html)
uses BMUml separately through [render.py](../render.py).

## Acceptance

Inspect the composition at 1536 and 768 pixels, then compare it with the
[architecture guide](../../../pages/project-structure.md). The [site tests](../../../tests/test_pages.py)
check reproduction. In the interactive viewer, compare the accepted and
denied restart paths with [UC-08](../UC-08.md).

[Evaluation](../evaluation.md) · [Components](README.md)
