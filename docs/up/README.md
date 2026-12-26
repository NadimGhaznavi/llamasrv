# LlamaSrv · Unified Process

**One local GPU, one active model, several client applications.** An application
such as R3el or ND3G goes straight to the inference listener. An operator uses
a separate control panel to choose what will run next.

[Use case diagrams](use-cases.md) · [Architecture and deployment](architecture.md) ·
[Test evaluation](evaluation.md) · [Component records](components/README.md) ·
[Operator guide](../../pages/usage.md)

Start with [a text request](UC-17.md) or follow a model switch from
[selection](UC-02.md) through [restart](UC-08.md), [readiness](UC-10.md)
and [identity](UC-16.md). A successful save, a restart acknowledgement and
a ready engine answer different questions.

## Decisions

| ID | Decision and authority | Consequence |
| --- | --- | --- |
| D-01 | The architect defined LlamaSrv as the shared inference platform. | Include model discovery, text and vision in the boundary. The externally provisioned llama.cpp engine implements part of the platform. |
| D-02 | The architect specified one active model on the locally installed GPU. | All clients use that model. Several GGUFs may be on disk. Selecting a different file changes the next launch for everyone. |
| D-03 | The architect owns capacity planning and the choice of workloads. | Load management is out of scope. No application scheduling, quotas, load balancing, automatic model routing or concurrency guarantee is assumed. |
| D-04 | The architect chose UP with testing throughout the lifecycle. | Keep goals, design choices and tests linked. Record observed outcomes separately from proposed expectations. |

This baseline reconstructs the [0.4.0 application](../../llamasrv/constants/DLlamaSrv.py)
at `d26d155` with the current documentation and BMUml changes. D-01 through
D-04 capture the architect's direction. The flows below describe the reviewed
source and guides. Their acceptance criteria are proposed for review.
Provisioning the host, obtaining or converting models and building llama.cpp
are external prerequisites. The [setup guides](../../pages/environment-setup.md)
describe the administrator's work.

## Actors

| ID | Role | Participation |
| --- | --- | --- |
| A-05 | Client Application | Discovers the active model and uses text or vision. Multiple clients can play this role. |
| A-02 | LLM Operator | Chooses settings, requests restart and verifies the result. |
| A-01 | System Administrator | Prepares the host, validates, installs, controls, upgrades and removes the platform. |
| A-03 | Monitoring System | Possible automated reader of identity and health. The endpoints exist. No particular monitoring integration is assumed. |
| A-04 | systemd | External service manager that executes control requests and initiates service launches. |

One person can perform both human roles. These roles describe responsibilities.
The panel has no login. The administrator must keep it on a trusted network.
UC-09 retains its ID as a supporting launch scenario within starts and restarts.

## Diagrams

From the repository root, use the [development environment](../../pages/project-structure.md)
and run `.venv/bin/python docs/up/render.py`. Open the printed local HTML file.
Choose a view, then select a goal or message to read the corresponding flow.
Use Tab, arrow keys and Enter for keyboard navigation and F to fit the view.
Regenerate after editing the `json bmuml` blocks. No server or network is needed.
The prose and tables below also work without a viewer.

## Shared inference

| Scenario | Initiator | Outcome |
| --- | --- | --- |
| [UC-16 · Discover the served model](UC-16.md) | Client Application or LLM Operator | Find the identifier to use for the next completion. |
| [UC-17 · Request text inference](UC-17.md) | Client Application | Obtain a generated response from the shared local model. |
| [UC-18 · Request vision inference](UC-18.md) | Client Application | Obtain an answer that depends on image content. |
| [UC-19 · Discover model capabilities](UC-19.md) | Client Application or LLM Operator | Decide whether the running model can accept images. |

## Configuration

| Scenario | Initiator | Outcome |
| --- | --- | --- |
| [UC-01 · View configuration](UC-01.md) | LLM Operator | Inspect saved choices and discover provisioned model files before making a change. |
| [UC-02 · Select inference model](UC-02.md) | LLM Operator | Stage a provisioned model and optional vision projector for the next inference start. |
| [UC-03 · Configure inference](UC-03.md) | LLM Operator | Tune the next launch without disturbing active clients. |
| [UC-04 · Configure network listeners](UC-04.md) | LLM Operator | Save network ports for the panel and inference service. |
| [UC-05 · Validate inference configuration](UC-05.md) | System Administrator | Check launch prerequisites without starting a model. |

## Operations

| Scenario | Initiator | Outcome |
| --- | --- | --- |
| [UC-06 · Start services](UC-06.md) | System Administrator | Bring up both installed services in a predictable order. |
| [UC-07 · Stop services](UC-07.md) | System Administrator | Take the platform offline for maintenance. |
| [UC-08 · Restart inference](UC-08.md) | LLM Operator | Apply saved inference settings while the control panel stays available. |
| [UC-09 · Launch inference engine](UC-09.md) | systemd | Run the configured engine when systemd starts the inference unit. |

## Monitoring

| Scenario | Initiator | Outcome |
| --- | --- | --- |
| [UC-10 · Monitor service health](UC-10.md) | LLM Operator or Monitoring System | Distinguish an available control panel from a ready inference service. |
| [UC-11 · Retrieve application information](UC-11.md) | Monitoring System | Identify the responding control service and its health route. |

## Installation lifecycle

| Scenario | Initiator | Outcome |
| --- | --- | --- |
| [UC-12 · Validate deployment operation](UC-12.md) | System Administrator | Find missing prerequisites or ownership conflicts before changing a host. |
| [UC-13 · Install LlamaSrv](UC-13.md) | System Administrator | Bring a prepared host into service with a verified installation. |
| [UC-14 · Upgrade LlamaSrv](UC-14.md) | System Administrator | Replace the installed application while retaining operator settings. |
| [UC-15 · Uninstall LlamaSrv](UC-15.md) | System Administrator | Remove managed software while retaining operator settings and external assets. |

## Rules shared across scenarios

The platform has one active model (AC-01) on the local GPU (AC-02).
Applications share the inference endpoint (AC-03). The administrator
chooses workloads to fit available resources (AC-04). LlamaSrv leaves
load management outside the platform (AC-05). See the [decisions](#decisions)
for the scope of these constraints.

| Rule | Observable outcome | Example |
| --- | --- | --- |
| BR-01 | Update saves without restarting either service. | [UC-03](UC-03.md) |
| BR-02 | A rejected change preserves previously saved settings. | [UC-02](UC-02.md) |
| BR-03 | The next inference launch applies saved settings. | [UC-09](UC-09.md) |
| BR-04 | A new panel port requires a separate HTTP restart. | [UC-04](UC-04.md) |
| BR-05 | Restart acceptance can precede inference readiness. | [UC-08](UC-08.md) |
| BR-06 | HTTP can report that inference is unavailable. | [UC-10](UC-10.md) |
| BR-07 | Installation waits for readiness. Upgrade accepts successful starts. | [UC-13](UC-13.md), [UC-14](UC-14.md) |
| BR-08 | Removal retains settings, models and the external engine. | [UC-15](UC-15.md) |
| BR-09 | Start LLM before HTTP and stop in reverse order. | [UC-06](UC-06.md), [UC-07](UC-07.md) |

## Iteration practice

Use the [local UP guide](../../.agents/skills/bmforge-up-docs/references/usdp.md).
Begin with one actor goal and its most consequential exception. Check the
shared dependencies in both directions, derive observable cases, then
compare the authorized build with the expected outcome. Link new evidence
from [evaluation](evaluation.md). Keep existing IDs stable and distinguish
the candidate, publication and each running deployment.

**Open design question for the architect.** If one operator saves another
model while an accepted restart is pending, should the launcher use the
latest saved file or the selection at confirmation? The current implementation
reads at launch. [UC-08](UC-08.md) explains why the difference matters.
