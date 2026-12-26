# Control service

[Project scenarios](../README.md) · [bmforge-http](../../../.agents/skills/bmforge-http/references/specification.md) `0.6.0` · [Pin](../../../.agents/bmforge/lock.json)

The [handler](../../../llamasrv/server/LlamaSrvHandler.py) owns the panel, identity, health, status and two mutation routes. It delegates changes to [ControlPanel](../../../llamasrv/activity/ControlPanel.py). The client completion endpoint belongs to the engine.

## Acceptance

[HTTP tests](../../../tests/test_http.py) exercise local requests, malformed input, preserved settings and recovery. The HTTP module declares 0.5.1. The newer pin alone establishes no migration.

[Evaluation](../evaluation.md) · [Components](README.md)

## Related scenarios

[UC-01](../UC-01.md) · [UC-02](../UC-02.md) · [UC-03](../UC-03.md) · [UC-04](../UC-04.md) · [UC-08](../UC-08.md) · [UC-10](../UC-10.md) · [UC-11](../UC-11.md)
