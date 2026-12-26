# How one model serves several applications

[Scenario index](README.md) · [Views](use-cases.md) · [Evaluation](evaluation.md)

## Analysis

A client depends on the **served model**. An operator chooses a **saved
configuration** from provisioned files. They can legitimately disagree.
For example, while A is serving, saving B changes the file and the next
panel snapshot. Clients still discover A until the engine changes. A successful
restart submission can be followed by a period when neither model is ready.

The panel boundary receives the selection. Configuration control validates
the proposed settings and preserves the previous file on rejection.
The inference boundary answers clients using the active model. These are
domain responsibilities, independent of Python class names.

```json bmuml
{
  "type": "analysis-class",
  "title": "Saved selection and active model",
  "classes": [
    {"id":"panel","name":"Control panel","stereotype":"boundary","modelId":"UC-01"},
    {"id":"change","name":"Validate selection","stereotype":"control","modelId":"UC-02"},
    {"id":"saved","name":"Saved settings","stereotype":"entity","modelId":"UC-03"},
    {"id":"api","name":"Inference API","stereotype":"boundary","modelId":"UC-17"},
    {"id":"active","name":"Active model","stereotype":"entity","modelId":"UC-16"}
  ],
  "relationships": [
    {"id":"submit","type":"association","source":"panel","target":"change","label":"submits"},
    {"id":"store","type":"association","source":"change","target":"saved","label":"updates"},
    {"id":"use","type":"association","source":"api","target":"active","label":"uses"}
  ]
}
```

## Design and implementation

| Responsibility | Owner and decision | Scenarios |
| --- | --- | --- |
| Manage desired state | [Handler](../../llamasrv/server/LlamaSrvHandler.py) validates requests. [ControlPanel](../../llamasrv/activity/ControlPanel.py) coordinates updates. [Configuration.save](../../llamasrv/interface/Configuration.py) replaces a validated file atomically. | [UC-01](UC-01.md) to [UC-04](UC-04.md) |
| Change the running process | [Services.restart_llm](../../llamasrv/interface/Services.py) submits a single nonblocking restart allowed by [sudoers](../../systemd/llamasrv.sudoers). The panel remains independently available. | [UC-06](UC-06.md), [UC-07](UC-07.md), [UC-08](UC-08.md) |
| Launch once per unit start | [RunLlama](../../llamasrv/activity/RunLlama.py) loads configuration. [Llama](../../llamasrv/interface/Llama.py) validates files, builds arguments and replaces the launcher with the engine. | [UC-05](UC-05.md), [UC-09](UC-09.md) |
| Observe the system | [LlamaSrvServer.health](../../llamasrv/server/LlamaSrvServer.py) probes the saved inference destination. [Network](../../llamasrv/interface/Network.py) resolves the endpoint. The [browser](../../llamasrv/server/static/ui.js) polls status. | [UC-10](UC-10.md), [UC-11](UC-11.md) |
| Answer clients | The external executable supplies the [engine API](../../pages/usage.md). Its API implementation is outside this source tree. No prompt passes through the control panel. | [UC-16](UC-16.md) to [UC-19](UC-19.md) |
| Own the native installation | [Installation.apply](../../scripts/install.py) reconciles the manifest and isolated runtime. A fresh install waits for readiness. An upgrade records success after verified deployment and successful starts. | [UC-12](UC-12.md) to [UC-15](UC-15.md) |

The component arrows show dependencies. The panel probes the engine and
requests restarts through systemd. The client relies directly on the engine.
The [restart sequence](UC-08.md) shows the two different replies.

```json bmuml
{
  "type":"component",
  "title":"Client and control paths",
  "components":[
    {"id":"client","name":"Client application","modelId":"A-05"},
    {"id":"control","name":"Control service","modelId":"UC-10"},
    {"id":"llm","name":"llama-server","modelId":"UC-17"},
    {"id":"manager","name":"systemd","modelId":"A-04"}
  ],
  "relationships":[
    {"id":"prompt","source":"client","target":"llm","type":"dependency","label":"completion"},
    {"id":"probe","source":"control","target":"llm","type":"dependency","label":"health"},
    {"id":"job","source":"control","target":"manager","type":"dependency","label":"restart"}
  ]
}
```

## Deployment

Expected single-host arrangement from the [unit templates](../../systemd/),
[metadata](../../llamasrv/constants/DLlamaSrv.py) and [install guide](../../pages/install.md).
Both services run as `llamasrv`. Ports are defaults and can change.
Client and operator endpoints are logical peers and may share a machine.
The GPU is local to the host. The diagram makes no claim about a live installation.

```json bmuml
{
  "type":"deployment",
  "title":"One host with a local GPU",
  "nodes":[
    {"id":"client","name":"Client host","modelId":"A-05"},
    {"id":"operator","name":"Operator workstation","modelId":"A-02"},
    {"id":"host","name":"Linux GPU host"}
  ],
  "artifacts":[
    {"id":"engine","name":"llamasrv-llm.service","modelId":"UC-09"},
    {"id":"panel","name":"llamasrv-http.service","modelId":"UC-01"},
    {"id":"config","name":"llamasrv.json","modelId":"UC-03"}
  ],
  "relationships":[
    {"id":"inference","source":"client","target":"host","type":"communication","label":"HTTP 51001"},
    {"id":"manage","source":"operator","target":"host","type":"communication","label":"HTTP 51000"},
    {"id":"engineUnit","source":"host","target":"engine","type":"deploy"},
    {"id":"panelUnit","source":"host","target":"panel","type":"deploy"},
    {"id":"settings","source":"host","target":"config","type":"deploy"}
  ]
}
```

- `/opt/prod/llamasrv` holds the application, `.venv`, `conf/llamasrv.json`,
  `.installation-manifest.json` and last-successful `.deployment-version`.
- The binary defaults to `/opt/prod/llama.cpp/bin/llama-server`. Model assets
  default to `/opt/prod/models`. The [administrator provisions them](../../pages/models.md).
- For an authorized target review, compare the expected candidate with the
  installed marker, running HTTP version from `/api`, the two health endpoints,
  engine model ID, modalities and GPU activity. Record the active configuration
  identity without private logs. A version marker alone cannot settle any of
  the runtime observations.
