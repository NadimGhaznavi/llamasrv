---
title: "Changelog"
lang: en
locale: en-US
language_name: English
translation_key: llamasrv-changelog
---

All changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).


## [Unreleased]

## [0.5.1] - 2026-12-31 @ 15:51

### Summary

The sidebar now names Bear & Moose so readers know where the link leads.

### Changed

- Rename the sidebar link from “My Website” to “Bear & Moose” and keep its destination unchanged.

## [0.5.0] - 2026-12-26 @ 05:22

### Summary

The redesigned guides walk you from a fresh Linux host to your first prompt.
BMForge v0.39.3 connects the Unified Process diagrams and tests to the release review.

### Added

- Added an editable architecture diagram and current control panel screenshots.
  The usage guide shows how to check which model is serving after a restart.
  New tests check guide links and rebuild the diagram from its source.
- Pinned Checkpoint 0.2.0 and updated the native release script to require
  a review of the exact commit before publication. It checks again after
  confirmation so a later commit cannot reuse an earlier review.
- Documented the single-model inference platform, its deployment and its
  acceptance cases. Added an offline viewer using BMUml 1.2.0 and included
  the library in installation and upgrade checks. New tests check links,
  scenario coverage in diagrams and message order within guarded branches.
- Pinned Graphics 0.1.0, DL 0.4.0, UP Docs 0.9.0 and Testing 0.3.0.
  Started tracking LlamaSrv tasks in DevLog.

### Changed

- Adopted the Bear & Moose theme with shortcuts for setup, model switching
  and client requests. Kept existing guide URLs, added section navigation
  and excluded application files and internal documentation from Pages.
- Updated the project manager and all six pinned skills, including GitHub Pages
  0.2.0, HTTP 0.6.0 and Installation 0.6.0. Update checks now identify which
  source files changed and which skills use them.

## [0.4.0] - 2026-11-28 @ 16:56

### Summary

Control model thinking from the web panel with a reasoning switch and a
configurable token budget, defaulting to 1536 tokens.

### Added

- Save reasoning on/off and its token budget through the control panel, then
  apply them with Restart LLM. Existing configurations default to reasoning on
  with a 1536-token budget; budgets also support -1 (unrestricted) and 0 (end
  thinking immediately). Validate inputs and pass both options to llama.cpp.

## [0.3.4] - 2026-11-20 @ 19:46

### Summary

Successful HTTP checks no longer fill the service log during control-panel polling.
LLM restarts now run through systemd without waiting in the web request for shutdown.

### Fixed

- Suppress HTTP 200 access logs while retaining logs for other response codes
  and request errors.
- Submit a single nonblocking LLM restart job so a slow shutdown cannot time out
  between separate stop and start commands. Add its exact sudoers permission;
  acknowledge accepted jobs while readiness polling tracks model availability.

## [0.3.3] - 2026-11-20 @ 19:19

### Summary

Selecting a vision projector now sets a minimum image token budget to support
accurate grounding with Qwen vision models.

### Fixed

- Pass `--image-min-tokens 1024` when a vision projector is enabled, including
  selections saved through the web control panel. Omit the option for text-only
  configurations and document how the projector selection controls it.

## [0.3.2] - 2026-11-20 @ 18:38

### Summary

The setup guides follow the `/opt/dev` build and `/opt/prod` deployment
layout. Both Qwen models use one install procedure.

### Changed

- Grouped Linux setup, llama.cpp deployment, and converter dependencies in
  one host preparation guide.
- Consolidated model download, conversion, and deployment into a reusable
  guide with model-specific values in a table.
- Linked model selection to the control-panel guide and combined LlamaSrv
  installation and verification. Existing guide URLs point to the new steps.

## [0.3.1] - 2026-11-20 @ 18:02

### Summary

Environment setup now uses short linked guides for host preparation, model
download and conversion, and shared installation and verification of 4B or 9B.
Both models use the environment setup page as their overview.

### Changed

- Split the five environment setup steps into separate pages, preserving their
  shell commands and adding an overview, index links and previous/next navigation.
- Matched Qwen3.5-9B to the 4B download and conversion page format, linked both
  model paths from environment setup, and shared installation and verification
  guidance with explicit 4B prerequisites and 9B model selection.

### Removed

- Removed the redundant Qwen3.5-9B setup overview and pointed its index link to
  the 9B section of environment setup.

## [0.3.0] - 2026-11-20 @ 05:31

### Summary

Keep the project's pinned BMForge guidance current and provide a separate PROD
procedure for building and trying Qwen3.5-9B with vision alongside the existing 4B setup.

### Added

- A linked Qwen3.5-9B guide covering source conversion, Q4_K_M quantization,
  F16 vision projector installation, checksums, a 16k-context single-slot trial,
  text/image checks and restoration of the previous model and service settings.
  The existing 4B procedure and application defaults are preserved.

### Changed

- Updated the six existing pinned BMForge skills and local manager to cached
  revision `7554b12a1733`, preserving attached mode, selected components and
  specification versions.

## [0.2.5] - 2026-11-07 @ 07:09

### Changed

- Website tweaks.

## [0.2.4] - 2026-11-07 @ 07:00

### Changed

- Reverted theme to fixed state.

## [0.2.3] - 2026-11-07 @ 06:19

### Summary

Upgrades no longer wait for an HTTP health response when restarting services.

### Changed

- Expanded the environment setup guide into a consistent Debian 13 walkthrough for supported NVIDIA or CPU hardware, including llama.cpp builds, Qwen3.5 vision conversion, and first-run checks.

### Fixed

- Skip the readiness health check during upgrades, including when services were
  stopped beforehand. Install readiness checks and upgrade failure handling for
  runtime validation and service start commands remain in place.

## [0.2.1] - 2026-11-07 @ 05:41

### Changed

- Rewrote the project documentation for readers: separate install, upgrade and uninstall guides, runtime examples, a clearer installation inventory, and a shorter project-structure page.

## [0.2.0] - 2026-11-07 @ 04:52

### Summary

Manage local inference through a browser control panel, with validated settings,
live readiness and narrowly authorized service restarts. Honor explicit Jinja
disable settings and keep installation tests reliable across releases.

### Added

- Dark, responsive HTTP control panel based on the configuration/status sketch,
  using the project logo, installed GGUF and projector selectors, English message
  keys, atomic settings updates, restart confirmation and live readiness.
- Passwordless start/stop grants for exactly the HTTP and LLM systemd units in
  `/etc/sudoers.d/llamasrv`, validated before installation and tracked for removal
  during uninstall. The LLM restart uses sequential noninteractive stop/start.
- Isolated production Jinja2 runtime and writable service-owned configuration,
  while keeping application code and the sudoers policy owned by root.
- HTTP and offline installation acceptance coverage for configuration validation,
  exact sudo commands, policy ownership/removal and isolated deployed rendering;
  operator documentation for the browser and service permissions.

### Fixed

- Explicitly disable llama.cpp chat templating with `--no-jinja` when runtime
  `jinja` is false; omitting `--jinja` left it enabled on builds such as wintermute's.
- Keep disposable lifecycle-test versions independent of the repository's
  current release metadata.

### Changed

- Updated site logo, again.

## [0.1.0] - 2026-11-07 @ 03:28

### Summary

Run a configurable standalone llama-server on port 51001 alongside LlamaSrv's
HTTP service on port 51000. Defaults match ax3l's Qwen3.5-4B vision setup;
operator-owned runtime settings survive installation and upgrades.

### Added

- Shared, validated runtime configuration for both listeners and the selected
  GGUF model, optional vision projector, context size, metrics and Jinja flags.
- llama-server launcher with fatal checks for missing or unusable external
  binaries and model files, and on-demand inference readiness in `/health`.
- Separate hardened systemd units, sequential service controls, and completed
  install/reinstall/upgrade/uninstall operations with configuration preservation,
  deployed-code checks and readiness-gated successful-version bookkeeping.
- GPU-free process/lifecycle tests and operator documentation for development
  on sally and manual installation on wintermute; Git and release operations
  remain operator-controlled.
- Standard-library threaded HTTP server started with `python3 -m llamasrv`,
  defaulting to `0.0.0.0:51000` from CMDB metadata, with JSON service information,
  `/health`, HEAD support, local-time request logs, bounded request timeouts,
  and graceful shutdown.
- Validated production JSON listener settings and CLI overrides, English CLI
  message catalogue, startup documentation, and HTTP/configuration/lifecycle
  acceptance checks.
- Pinned `bmforge-github-pages` skill with the local BMForge manager and lock file.
- Dark-themed Jekyll configuration for `llamasrv.osoyalce.com`, with English
  metadata, multilingual support, and the project's MyCount identifier.
- Documentation homepage, maintenance guide, and original SVG project logo.
- GitHub Actions workflow to build and deploy the documentation from `main`.
- Ignore rules for generated Jekyll output and caches.
- Pinned `bmforge-http` skill for the planned application web interface.
- Pinned `bmforge-project`, `bmforge-constants`, `bmforge-localization`, and
  `bmforge-installation` baseline skills at BMForge revision `29a100c39997`.
- Project engineering instructions and canonical `LlamaSrv` metadata, with
  initial version `0.0.0`, subtype `Application`, and base directory
  `/opt/prod/llamasrv`.
- Standard BMForge release script, CMDB checker, and install, upgrade, and
  uninstall entry points.
- Development guide covering the scaffold, verification, and remaining
  application implementation work.

### Changed

- Updated site logo.
- Keep the README focused on the project overview and documentation link.
- Exclude the application package from the documentation site output.

---

[Documentation index]({{ '/' | relative_url }})

