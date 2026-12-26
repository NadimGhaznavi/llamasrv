# Native service lifecycle

[Project scenarios](../README.md) · [bmforge-installation](../../../.agents/skills/bmforge-installation/references/specification.md) `0.6.0` · [Pin](../../../.agents/bmforge/lock.json)

[Installation](../../../scripts/install.py) owns the deployed files, managed Python environment and systemd definitions. The administrator owns provisioning. The existing contract retains configuration on removal and skips the upgrade health wait.

## Acceptance

[Lifecycle tests](../../../tests/test_installation.py) exercise offline installation, recovery, upgrade and removal with simulated host administration. The implementation marker is 0.1.3. The 0.6.0 reference differs on removal and readiness. This iteration adopts BMUml without changing these behaviours.

[Evaluation](../evaluation.md) · [Components](README.md)

## Related scenarios

[UC-05](../UC-05.md) · [UC-06](../UC-06.md) · [UC-07](../UC-07.md) · [UC-09](../UC-09.md) · [UC-12](../UC-12.md) · [UC-13](../UC-13.md) · [UC-14](../UC-14.md) · [UC-15](../UC-15.md)
