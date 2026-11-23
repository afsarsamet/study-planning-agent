# Study Planning Agent

**Course:** Software Engineering and AI Agent Fundamentals
**Course code:** GAINBAN-SZOFMEIN-1
**Project type:** Semester laboratory project
**Current implementation:** Week 11 integrated locally and verified.

## About This Repository

This repository contains the semester project and laboratory artefacts for the Software Engineering and AI Agent Fundamentals course. Each laboratory adds documentation, models, source code, tests, or agent components to the same application.

The current executable combines planning, tool use, persistent memory, reflection and coordination. It uses deterministic rules and a fake calendar; no LLM, network connection, API key or third-party Python package is required.

## Run and verify

Run these commands from the repository root with Python 3.10 or newer:

```powershell
python run.py
python inspect_database.py
python -m unittest discover -s tests -v
python evaluate_agent.py
python -m agent.reflection_demo
```

The normal run reaches `Completed`, prints `REFLECTION -> ACCEPTED`, and displays two study sessions of 2.0 and 1.5 hours. The test suite contains 13 passing tests. The rejection demo intentionally prints `REFLECTION -> REJECTED`.

Use `python run.py --reset-db` when a fresh demonstration database is needed. This removes previous runtime demo data. After a clean success, SQLite contains one request, one plan, two plan items, one tool call and seven memory events.

| Controlled scenario | Command | Outcome |
|---|---|---|
| Missing assignments | `python run.py --no-assignments` | `WaitingForInput`; reflection skipped |
| Calendar outage | `python run.py --calendar-fail` | `Failed`; failed tool trace; reflection skipped |
| Unsupported provider | `python run.py --calendar-provider=unknown` | Configuration message; exit code 2 |

## Current Repository Structure

| Location | Source files and documentation |
|---|---|
| Repository root | `run.py`, `evaluate_agent.py`, `inspect_database.py`, `lab_agent.py`, `README.md`, `__init__.py`, `.gitignore`, historical `agent_memory.json` and `agent_output.txt` |
| Expected outputs | `EXPECTED_OUTPUT_WEEK10_TESTS.txt`, `EXPECTED_OUTPUT_WEEK10_EVALUATION.txt`, `EXPECTED_OUTPUT_WEEK10_RUNTIME.txt` |
| `agent/` | `__init__.py`, `states.py`, `planner.py`, `planning_policy.py`, `orchestrator.py`, `planning_agent.py`, `reflection_agent.py`, `coordinator.py`, `reflection_demo.py` |
| `adapters/` | `__init__.py`, `fake_calendar.py`, `logging_calendar.py`, `sqlite_database.py`, `sqlite_memory.py`, `sqlite_repository.py` |
| `domain/` | `__init__.py`, `models.py` |
| `ports/` | `__init__.py`, `calendar_port.py`, `memory_store.py`, `study_repository.py` |
| `factories/` | `__init__.py`, `calendar_factory.py` |
| `db/` | `schema.sql` |
| `tests/` | `__init__.py`, `test_planning_policy.py`, `test_calendar_integration.py`, `test_system_planning.py`, `test_acceptance_workflows.py`, `test_reflection_agent.py`, `test_agent_coordination.py` |
| `docs/` | `requirements.md`, `stakeholders.md`, `use-cases.md`, `user-stories.md` |
| `docs/models/` | `README.md`, `class-diagram.md`, `database-diagram.md`, `object-diagram.md`, `package-diagram.md`, `use-case-diagram.md` |
| `docs/behavior/` | `README.md`, `activity-diagram.md`, `sequence-diagram.md`, `state-machine-diagram.md` |
| `docs/architecture/` | `README.md`, `agent-architecture.md`, `architecture-decisions.md`, `interfaces.md`, `system-architecture.md` |
| `docs/data-model/` | `README.md`, `conceptual-model.md`, `relational-schema.md`, `normalization.md`, `mapping.md`, `queries.md` |
| `docs/project-management/` | `README.md`, `product-backlog.md`, `sprint-plan.md`, `sprint-board.md`, `daily-scrum-log.md`, `definition-of-done.md`, `sprint-review.md`, `retrospective.md`, `xp-tdd-notes.md` |
| `docs/design-patterns/` | `README.md`, `patterns.md`, `solid-review.md`, `code-review-checklist.md`, `traceability.md` |
| `docs/testing/` | `README.md`, `test-strategy.md`, `tdd-cycle.md`, `acceptance-scenarios.md`, `agent-evaluation.md` |
| `docs/agent-integration/` | `README.md`, `architecture.md`, `sequence.md`, `patterns.md`, `traceability.md`, `testing.md` |
| `notes/` | `week1.md` |

Runtime databases, SQLite sidecars and Python caches are excluded by `.gitignore`.

## Week 2 - Requirements Engineering

Week 2 adds stakeholder analysis, functional and non-functional requirements, AI-agent boundaries, user stories, acceptance criteria, traceability, and a Mermaid use-case-style model. The artefacts are stored in `docs/`.

## Week 3 – UML Structural Modeling

Week 3 adds structural models and a small Python domain-model application. Mermaid sources are stored in `docs/models/`, and the Student, Assignment, StudyPlan, and PlanItem concepts are retained in `domain/models.py`.

## Week 4 - Behavioral Modeling

Week 4 adds an executable planning workflow and three behavioral views of the same use case: an activity-style flowchart, a native Mermaid state machine, and a native Mermaid sequence diagram. The sequence model includes an AI-agent-style component calling a calendar tool and handling both success and failure.

## Week 5 - Software Architecture

Week 5 refactors the behavioral prototype into a small modular architecture. The project separates domain concepts, orchestration, planning, external ports, and concrete adapters. Mermaid diagrams document the decomposition and dependency direction.

## Week 6 - Data Modeling and Persistence

Week 6 maps the Study Planning Agent domain model to a normalized relational schema and adds an executable SQLite persistence adapter. Students, assignments, plans and plan items are stored as business data. Planning-request state, memory events and calendar tool calls demonstrate persistence for agent workflows.

## Week 8 - Scrum Planning and Project Governance

- Planning artefacts: `docs/project-management/README.md` (index plus eight detailed Markdown files).

- Scope: Scrum planning and simulated iteration; no new production Python feature in Week 8.

- Sprint Goal: improve transparency, missing-deadline handling, and shareability.

- Selected: PB-01 (5 SP), PB-02 (3 SP), PB-03 (5 SP); 13 SP capacity.

- Final simulated board: 6 Done, 1 In Review, 1 In Progress; PB-03 is unfinished.

- Existing SQLite application remains the working technical baseline.

## Week 9 - SOLID Refactoring and Design Patterns

Week 9 refactors calendar-provider construction into `factories/calendar_factory.py` and adds tool-call logging through `adapters/logging_calendar.py`. `run.py` selects the configured provider, wraps it with `LoggingCalendarDecorator`, and injects the resulting `CalendarPort` into the existing orchestrator. The domain model, agent goal, and SQLite schema remain unchanged.

Documentation and engineering evidence: [`docs/design-patterns/README.md`](docs/design-patterns/README.md). The Factory/Decorator boundary is covered by automated integration tests, and the established success, controlled-failure, missing-input, and persistence behavior is retained.

## Week 10 - Testing, TDD and Agent Evaluation

Week 10 extracts the two-hour session limit and negative-estimate guard into `agent/planning_policy.py`. The planner accepts the policy as a dependency, and `run.py` supplies it explicitly.

Four test modules provide nine baseline tests covering the policy, Factory/Decorator integration, the complete SQLite workflow, and success/missing-input/tool-failure acceptance scenarios. `evaluate_agent.py` runs four isolated scenarios: task success is 2/4, expected behavior is 4/4, and completion in feasible cases is 2/2.

Documentation: [Testing and evaluation](docs/testing/README.md). The three `EXPECTED_OUTPUT_WEEK10_*.txt` files retain the Week 10 reference outputs; the current CLI also includes the Week 11 agent trace.

## Week 11 - Integrated AI-Agent Roles and Reflection

Week 11 adds specialized `PlanningAgent` and `ReflectionAgent` roles controlled by `AgentCoordinator`. The tested orchestrator, calendar boundary, SQLite persistence and `PlanningPolicy` remain in use. Planning and reflection share the same policy instance.

Reflection runs only after `Completed`. It checks assignment coverage, the two-hour session limit and unique slot labels. Missing-input and failed requests skip reflection. The review decision is saved to persistent memory. Three reflection tests and one coordination integration test extend the suite to 13 tests.

Documentation: [Agent integration](docs/agent-integration/README.md), including Mermaid architecture and sequence diagrams, pattern mapping, traceability and verified scenarios.

## Application Status

`run.py` is the current Week 11 entry point. `lab_agent.py` remains the historical Week 1 simulator. The normal planning path, controlled failures, reflection rejection, persistence and evaluation scenarios have been checked on 23 November 2026.

The coordinator returns a candidate `StudyPlan` even when reflection rejects it. A returned plan alone does not establish acceptance; inspect the reflection trace or saved verdict. Slot labels are demonstration strings, and the review does not detect arbitrary real-world time overlaps.

## Current Project Status

- Week 1: completed - Git workflow and introductory agent simulator.
- Week 2: completed - requirements engineering and use-case modeling.
- Week 3: completed - structural models and Python domain model.
- Week 4: completed - behavioral models and executable agent workflow.
- Week 5: completed - architectural decomposition and interfaces.
- Week 6: completed - conceptual data model, relational design and SQLite persistence.
- Week 8: completed - simulated Scrum planning, review, retrospective and XP/TDD overview.
- Week 9: completed - SOLID refactoring and Factory/Adapter/Decorator patterns.
- Week 10: completed - automated testing, TDD, acceptance checks and agent evaluation.
- Week 11: completed locally - planning, reflection, coordination, memory evidence and Mermaid documentation.

