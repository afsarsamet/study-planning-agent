# Study Planning Agent

**Course:** Software Engineering and AI Agent Fundamentals
**Course code:** GAINBAN-SZOFMEIN-1
**Project type:** Semester laboratory project

## About This Repository

This repository contains the semester project and laboratory artefacts for the Software Engineering and AI Agent Fundamentals course.

The project is developed incrementally. Each laboratory adds software engineering documentation, models, source code, tests, or AI-agent-related components.

## Current Repository Structure

```text
study-planning-agent/
|-- README.md
|-- run.py
|-- inspect_database.py
|-- .gitignore
|-- db/
|   `-- schema.sql
|-- study_planning_agent/
|   |-- __init__.py
|   |-- domain/
|   |   |-- __init__.py
|   |   `-- models.py
|   |-- ports/
|   |   |-- __init__.py
|   |   |-- calendar_port.py
|   |   |-- memory_store.py
|   |   `-- study_repository.py
|   |-- adapters/
|   |   |-- __init__.py
|   |   |-- fake_calendar.py
|   |   |-- sqlite_database.py
|   |   |-- sqlite_memory.py
|   |   `-- sqlite_repository.py
|   `-- agent/
|       |-- __init__.py
|       |-- states.py
|       |-- planner.py
|       `-- orchestrator.py
`-- docs/
    `-- data-model/
        |-- README.md
        |-- conceptual-model.md
        |-- relational-schema.md
        |-- normalization.md
        |-- mapping.md
        `-- queries.md
```

## Week 2 - Requirements Engineering

Week 2 adds stakeholder analysis, functional and non-functional requirements, AI-agent boundaries, user stories, acceptance criteria, traceability, and a Mermaid use-case-style model. The artefacts are stored in `docs/`.

## Week 3 – UML Structural Modeling

Week 3 adds structural models and a small Python domain-model application. Mermaid sources are stored in `docs/models/`, and `app.py` implements the same Student, Assignment, StudyPlan, and PlanItem concepts shown in the diagrams.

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

Documentation and engineering evidence: [`docs/design-patterns/README.md`](docs/design-patterns/README.md). The Week 9 branch is `week9-solid-patterns`; merge it into `main` after verifying success, controlled failure, missing-input, and persistence scenarios. 



## Application Status

The executable `lab_agent.py` application is unchanged from Week 1. Week 2 changes the specification and project documentation, not the implementation.

## Current Project Status

- Week 1: completed - Git workflow and introductory agent simulator
- Week 2: completed - requirements engineering and use-case modeling
- Week 3: completed - structural models and Python domain model
- Week 4: completed - behavioral models and executable agent workflow
- Week 5: completed - architectural decomposition and interfaces
- Week 6: completed - conceptual data model, relational design, normalization and SQLite persistence
- Week 7: next - coding standards, code review, branching and traceability
- Week 8: completed - Scrum sprint planning, Product Backlog, Sprint Board, simulated Daily Scrum, Sprint Review, Retrospective, and XP/TDD overview 
- Week 9: completed - SOLID refactoring, Factory/Adapter/Decorator design patterns, and regression verification 
- Week 10: next - automated testing, TDD, and agent evaluation

