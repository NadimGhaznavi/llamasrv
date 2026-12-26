# Evaluate an iteration

[Project scenarios](../README.md) · [bmforge-testing](../../../.agents/skills/bmforge-testing/references/specification.md) `0.3.0` · [Pin](../../../.agents/bmforge/lock.json)

Each goal owns its two proposed cases, initial conditions, expected results and links to existing checks. The [evaluation](../evaluation.md) records the procedure, scope, result and outstanding observations.

## Acceptance

Follow [restart](../UC-08.md) through [service tests](../../../tests/test_services.py) and [HTTP tests](../../../tests/test_http.py). Neither executes a real systemd restart. Keep the live-target question open.

[Evaluation](../evaluation.md) · [Components](README.md)

## Related scenarios

[All scenarios](../README.md)
