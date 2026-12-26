# Evidence for the platform baseline

[Scenarios](README.md) · [Architecture](architecture.md) · [Testing practice](components/testing.md)

## Question and plan

Can multiple applications use one local model while the operator safely
changes its configuration? The most consequential mistake would be to
report that a particular model is serving because a restart was accepted.
The architect owns intent and residual risk. The administrator selects a
safe target and approved maintenance window for any disruptive checks.

Start with the paired A and B cases on each linked page. A covers the
intended outcome and B a consequential exception. Each case gives the
setup, action and observations to compare. Use the existing Python suite
for regressions and the local viewer for diagram checks. For real-engine
procedures record host, application revision, engine build, model, optional
projector, effective configuration and observed GPU use. Use disposable
settings and restore the previous selection after an authorized trial.

## Observations

Baseline working tree based on `d26d155` (0.4.0), including the BMUml
dependency and UP documentation. Linux, Python 3.13.5, BMUml 1.2.0.
Run from the checkout root with local sockets available and the documented
[development prerequisites](../../pages/project-structure.md).

```sh
.venv/bin/python -m pip check
.venv/bin/python -B -m unittest discover -s tests -v
.venv/bin/python docs/up/render.py
```

The [fixture](../../tests/support.py) uses temporary files, a substitute
[llama-server](../../tests/fixtures/llama-server) and local HTTP. The
[installer tests](../../tests/test_installation.py) use real isolated Python
environments with offline wheels. They simulate systemd and account changes.
The installer fixture uses synthetic version numbers. No live host was modified.

| Obligation and case source | Observed at the automated boundary | Remaining check and owner |
| --- | --- | --- |
| [UC-01](UC-01.md), [UC-02](UC-02.md) · file selection | PASS · discovery, saved selection, rendered controls and rejection preserving bytes | Operator to check the missing-file warning and old model during a pending switch. |
| [UC-03](UC-03.md), [UC-04](UC-04.md) · durable settings | PASS · argument values, rejected input, failed replacement, save without restart and port conflict | Administrator to verify both listener transitions and the pending notice in a browser. |
| [UC-05](UC-05.md), [UC-09](UC-09.md) · launch inputs | PASS · read-only CLI, missing files, process arguments, probe recovery and signals against a substitute | Administrator to verify executable compatibility and actual GPU activity. |
| [UC-06](UC-06.md), [UC-07](UC-07.md) · service order | PASS · ordered commands, absent unit and lookup failure with substitutes | Administrator to exercise installed helper and partial failure in isolation. |
| [UC-08](UC-08.md) · restart outcome | PASS · 202 while unavailable, 400 before submission and 503 on denied or timed-out submission | Operator to confirm actual restart, panel availability and newly served identity together. |
| [UC-10](UC-10.md), [UC-11](UC-11.md) · discovery and readiness | PASS · identity, HEAD, 404, degraded component report and recovery over HTTP | Administrator to compare the running version and both health endpoints on target. |
| [UC-12](UC-12.md), [UC-13](UC-13.md) · safe installation | PASS · unchanged preflight snapshots, first-install failure marker protection and deployed imports with checkout hidden | Administrator to verify real service account and unit activation on a disposable host. |
| [UC-14](UC-14.md), [UC-15](UC-15.md) · ownership | PASS · saved bytes retained, upgrade without health wait, failed activation marker, removal and reinstall | Administrator to rehearse upgrade and removal on an authorized target. |
| [UC-16](UC-16.md), [UC-17](UC-17.md) · one shared model | NOT RUN · no completion or discovery API in the fixture | Client maintainer to run the two-client and model-switch cases. |
| [UC-18](UC-18.md), [UC-19](UC-19.md) · vision | PASS for projector arguments only. NOT RUN for image answers and capability discovery | Operator and client maintainer to contrast known vision and text-only configurations. |

These PASS entries describe the named observations only. The full manual
target procedures are NOT RUN. A missing executable check differs from a
blocked attempt. The competing-save question in the [index](README.md#iteration-practice)
has **NO CASE** for the desired winner until the architect decides the policy.

## Iteration result

- **PASS** — Dependency consistency and 59 automated checks passed with
  local sockets enabled. The initial sandbox blocked socket creation.
  The successful rerun exercised all five application test modules and the
  [UP consistency checks](../../tests/test_up.py). The latter check links,
  actor and scenario coverage, diagram endpoints and guarded message order.
- **PASS** — Headless Chrome loaded all ten local BMUml views at 390, 820
  and 1360 pixel viewport widths. Selecting mapped elements resolved the
  expected scenario. Arrow and Enter navigation changed the selection.
  The restart view exposed the denial guard to keyboard users. Use the zoom
  controls on narrow screens to read individual labels.

The active deployment and real text and vision responses remain unverified.

## Zebrafish release review

Compare the feature commit prepared for 0.5.0 with tag `v0.4.0` (`d26d155`).
The [release checkpoint](components/checkpoint.md) binds the final rerun and
decision to the full candidate ID in local Git metadata. The release commit
then assigns the version and codename.

- **Operator guides.** Follow [model switching](components/github-pages.md)
  through selection, restart and model discovery. The [site tests](../../tests/test_pages.py)
  caught a legacy changelog link and passed after its correction. YAML and
  front matter checks passed. A local Chrome preview with BMTheme 0.2.0
  checked the keyboard setup path, images and profile placement at 390 and
  1360 pixels. Check the actual Jekyll output after publication.
- **Views.** The [static diagram](components/graphics.md) explains the two
  ports. The ten interactive views cover the same platform in more detail.
  Retain both formats and keep the earlier PNGs available at their original
  public URLs. No application routing or model selection policy changed.
- **Test environment.** Retain the HTTP and signal checks for real sockets,
  service mocks for command order and failure, configuration and locale tests
  for defaults, and the CPU fixture for launch arguments and recovery. Keep
  the offline wheels and isolated install tests to detect checkout dependencies
  and missing BMUml assets. The UP tests check scenario links and diagram
  structure independently of the website. No test or fixture was retired.
- **Distribution.** The manager verifies each independent pin including
  templates moved to Installation. The native installer adds the BMUml
  import check. Existing removal and upgrade behaviour remains as described
  in [installation](components/installation.md). No service rollout is part
  of publication. Real GPU and client trials remain separate target checks.
- **Publication.** An isolated Git rehearsal rejected missing, malformed,
  iteration-only and stale evidence and a changed commit at confirmation.
  A reviewed fixture produced an annotated tag matching both remote tips.
  The release workflow is independent of the Pages build on main.
