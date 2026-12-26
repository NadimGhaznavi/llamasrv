# LlamaSrv use case diagrams

[Scenario index and actor definitions](README.md) · [How to view diagrams](README.md#diagrams)

Each view groups related goals. Lines show which actors participate in each goal.
The same actor or goal retains its model ID across views.

## Shared inference

[UC-16](UC-16.md) · [UC-17](UC-17.md) · [UC-18](UC-18.md) · [UC-19](UC-19.md)

```json bmuml
{
  "type": "use-case",
  "title": "Shared inference",
  "subject": {"id": "platform", "name": "LlamaSrv"},
  "actors": [
    {"id": "a5", "name": "Client Application", "modelId": "A-05"},
    {"id": "a2", "name": "LLM Operator", "modelId": "A-02"}
  ],
  "useCases": [
    {"id": "UC-16", "modelId": "UC-16", "name": "Discover the served model"},
    {"id": "UC-17", "modelId": "UC-17", "name": "Request text inference"},
    {"id": "UC-18", "modelId": "UC-18", "name": "Request vision inference"},
    {"id": "UC-19", "modelId": "UC-19", "name": "Discover model capabilities"}
  ],
  "relationships": [
    {"id": "r0", "type": "association", "source": "a5", "target": "UC-16"},
    {"id": "r1", "type": "association", "source": "a5", "target": "UC-17"},
    {"id": "r2", "type": "association", "source": "a5", "target": "UC-18"},
    {"id": "r3", "type": "association", "source": "a5", "target": "UC-19"},
    {"id": "r4", "type": "association", "source": "a2", "target": "UC-19"},
    {"id": "verify", "type": "association", "source": "a2", "target": "UC-16"}
  ]
}
```

## Configuration

[UC-01](UC-01.md) · [UC-02](UC-02.md) · [UC-03](UC-03.md) · [UC-04](UC-04.md) · [UC-05](UC-05.md)

```json bmuml
{
  "type": "use-case",
  "title": "Configuration",
  "subject": {"id": "platform", "name": "LlamaSrv"},
  "actors": [
    {"id": "a2", "name": "LLM Operator", "modelId": "A-02"},
    {"id": "a1", "name": "System Administrator", "modelId": "A-01"}
  ],
  "useCases": [
    {"id": "UC-01", "modelId": "UC-01", "name": "View configuration"},
    {"id": "UC-02", "modelId": "UC-02", "name": "Select inference model"},
    {"id": "UC-03", "modelId": "UC-03", "name": "Configure inference"},
    {"id": "UC-04", "modelId": "UC-04", "name": "Configure network listeners"},
    {"id": "UC-05", "modelId": "UC-05", "name": "Validate inference configuration"}
  ],
  "relationships": [
    {"id": "r0", "type": "association", "source": "a2", "target": "UC-01"},
    {"id": "r1", "type": "association", "source": "a2", "target": "UC-02"},
    {"id": "r2", "type": "association", "source": "a2", "target": "UC-03"},
    {"id": "r3", "type": "association", "source": "a2", "target": "UC-04"},
    {"id": "r4", "type": "association", "source": "a1", "target": "UC-05"}
  ]
}
```

## Operations

[UC-06](UC-06.md) · [UC-07](UC-07.md) · [UC-08](UC-08.md) · [UC-09](UC-09.md)

```json bmuml
{
  "type": "use-case",
  "title": "Operations",
  "subject": {"id": "platform", "name": "LlamaSrv"},
  "actors": [
    {"id": "a1", "name": "System Administrator", "modelId": "A-01"},
    {"id": "a2", "name": "LLM Operator", "modelId": "A-02"},
    {"id": "a4", "name": "systemd", "modelId": "A-04"}
  ],
  "useCases": [
    {"id": "UC-06", "modelId": "UC-06", "name": "Start services"},
    {"id": "UC-07", "modelId": "UC-07", "name": "Stop services"},
    {"id": "UC-08", "modelId": "UC-08", "name": "Restart inference"},
    {"id": "UC-09", "modelId": "UC-09", "name": "Launch inference engine"}
  ],
  "relationships": [
    {"id": "r0", "type": "association", "source": "a1", "target": "UC-06"},
    {"id": "r1", "type": "association", "source": "a1", "target": "UC-07"},
    {"id": "r2", "type": "association", "source": "a2", "target": "UC-08"},
    {"id": "r3", "type": "association", "source": "a4", "target": "UC-09"},
    {"id": "r4", "type": "association", "source": "a4", "target": "UC-08"},
    {"id": "unit06", "type": "association", "source": "a4", "target": "UC-06"},
    {"id": "unit07", "type": "association", "source": "a4", "target": "UC-07"}
  ]
}
```

## Monitoring

[UC-10](UC-10.md) · [UC-11](UC-11.md)

```json bmuml
{
  "type": "use-case",
  "title": "Monitoring",
  "subject": {"id": "platform", "name": "LlamaSrv"},
  "actors": [
    {"id": "a2", "name": "LLM Operator", "modelId": "A-02"},
    {"id": "a3", "name": "Monitoring System", "modelId": "A-03"}
  ],
  "useCases": [
    {"id": "UC-10", "modelId": "UC-10", "name": "Monitor service health"},
    {"id": "UC-11", "modelId": "UC-11", "name": "Retrieve application information"}
  ],
  "relationships": [
    {"id": "r0", "type": "association", "source": "a2", "target": "UC-10"},
    {"id": "r1", "type": "association", "source": "a3", "target": "UC-11"},
    {"id": "r2", "type": "association", "source": "a3", "target": "UC-10"}
  ]
}
```

## Installation lifecycle

[UC-12](UC-12.md) · [UC-13](UC-13.md) · [UC-14](UC-14.md) · [UC-15](UC-15.md)

```json bmuml
{
  "type": "use-case",
  "title": "Installation lifecycle",
  "subject": {"id": "platform", "name": "LlamaSrv"},
  "actors": [
    {"id": "a1", "name": "System Administrator", "modelId": "A-01"},
    {"id": "a4", "name": "systemd", "modelId": "A-04"}
  ],
  "useCases": [
    {"id": "UC-12", "modelId": "UC-12", "name": "Validate deployment operation"},
    {"id": "UC-13", "modelId": "UC-13", "name": "Install LlamaSrv"},
    {"id": "UC-14", "modelId": "UC-14", "name": "Upgrade LlamaSrv"},
    {"id": "UC-15", "modelId": "UC-15", "name": "Uninstall LlamaSrv"}
  ],
  "relationships": [
    {"id": "r0", "type": "association", "source": "a1", "target": "UC-12"},
    {"id": "r1", "type": "association", "source": "a1", "target": "UC-13"},
    {"id": "r2", "type": "association", "source": "a1", "target": "UC-14"},
    {"id": "r3", "type": "association", "source": "a1", "target": "UC-15"},
    {"id": "r4", "type": "association", "source": "a4", "target": "UC-13"},
    {"id": "r5", "type": "association", "source": "a4", "target": "UC-14"},
    {"id": "r6", "type": "association", "source": "a4", "target": "UC-15"}
  ]
}
```
