# Platform boundary

[Project scenarios](../README.md) · [bmforge-project](../../../.agents/skills/bmforge-project/SKILL.md) `0.1.0` · [Pin](../../../.agents/bmforge/lock.json)

The [architect’s decisions](../README.md#decisions) place inference inside the application boundary. The engine is provisioned separately. Follow the [architecture](../architecture.md) from each responsibility to its owner.

## Acceptance

Trace [text requests](../UC-17.md) to the engine, then trace the [launcher](../../../llamasrv/activity/RunLlama.py) back to the shared model decision. Capacity planning remains with the operator.

[Evaluation](../evaluation.md) · [Components](README.md)

## Related scenarios

[UC-17](../UC-17.md) · [UC-19](../UC-19.md)
