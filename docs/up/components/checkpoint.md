# Verify the release candidate

[Components](README.md) · [Checkpoint 0.2.0](../../../.agents/skills/bmforge-checkpoint/references/specification.md) · [Evaluation](../evaluation.md)

Review the changes since the preceding tag and the full test environment.
After verification, the maintainer records the clean feature commit ID and
evidence with [new-release.sh](../../../scripts/new-release.sh). The record
stays in local Git metadata. [DevLog](dl.md) invokes that script for publication.

## Acceptance

Use a disposable repository with a local bare remote. A missing, malformed,
iteration-only or stale record must stop publication. Change the commit at
the confirmation prompt and check that main and dev have not moved. With a
new pass for the reviewed commit, confirm that the annotated tag resolves to
both published branch tips and that the next local branch is clean.
