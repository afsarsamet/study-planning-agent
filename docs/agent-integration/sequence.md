# Week 11 - Agent Interaction Sequence

The first sequence shows specialist coordination. The second expands the planning
workflow, including calendar failures and persistent state. Each view uses at most
five participants.

## Specialist coordination

```mermaid
sequenceDiagram
    actor Student
    participant Coordinator as AgentCoordinator
    participant Planning as PlanningAgent
    participant Review as ReflectionAgent
    participant Memory as SQLiteMemoryStore
    Student->>Coordinator: request plan
    Coordinator->>Planning: execute student and assignments
    Planning-->>Coordinator: candidate and orchestrator state
    alt state is Completed
        Coordinator->>Review: review assignments and plan
        Review-->>Coordinator: ReflectionResult
        Coordinator->>Memory: append review verdict
        Coordinator-->>Student: candidate and visible verdict
    else state is WaitingForInput or Failed
        Coordinator->>Memory: append coordination stopped
        Coordinator-->>Student: empty plan and controlled outcome
    end
```

The coordinator reads `planning_agent.orchestrator.state` after `execute()`
returns. Its return value remains a `StudyPlan`; the verdict is printed and
persisted separately. Rejected candidates are returned for compatibility.

## Planning and persistence

```mermaid
sequenceDiagram
    participant Planning as PlanningAgent
    participant Core as StudyPlanningOrchestrator
    participant Calendar as CalendarPort
    participant Repository as StudyRepository
    participant Memory as SQLiteMemoryStore
    Planning->>Core: generate_plan student and assignments
    Core->>Repository: save input and create request
    Core->>Memory: append Observing
    alt assignments missing
        Core->>Repository: set WaitingForInput
        Core->>Memory: append WaitingForInput
        Core-->>Planning: empty StudyPlan
    else assignments supplied
        Core->>Calendar: get_availability
        alt calendar tool fails
            Calendar--xCore: CalendarUnavailableError
            Core->>Repository: log failed call and set Failed
            Core->>Memory: append Failed
            Core-->>Planning: empty StudyPlan
        else calendar tool succeeds
            Calendar-->>Core: available slots
            Core->>Repository: log success
            Core->>Memory: append tool and state events
            Core->>Core: create plan using Planner and policy
            Core->>Repository: save plan and set Completed
            Core->>Memory: append plan and Completed
            Core-->>Planning: candidate StudyPlan
        end
    end
```

## Trace checkpoint

The `REFLECTION CHECK` lines occur after `STATE -> Completed`.
Neither missing-input nor tool-failure scenarios may print
`REFLECTION -> ACCEPTED`.
