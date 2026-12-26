# Operator messages

[Project scenarios](../README.md) · [bmforge-localization](../../../.agents/skills/bmforge-localization/references/specification.md) `0.1.0` · [Pin](../../../.agents/bmforge/lock.json)

[Localizer](../../../llamasrv/interface/Localizer.py) resolves messages from the [English catalogue](../../../llamasrv/locales/en.json). Stable API keys remain independent of the selected language.

## Acceptance

[HTTP tests](../../../tests/test_http.py) check request isolation and escaping with a temporary catalogue. [Network tests](../../../tests/test_network.py) check message coverage. No new production language is implied.

[Evaluation](../evaluation.md) · [Components](README.md)

## Related scenarios

[UC-01](../UC-01.md) · [UC-03](../UC-03.md) · [UC-05](../UC-05.md) · [UC-08](../UC-08.md) · [UC-10](../UC-10.md)
