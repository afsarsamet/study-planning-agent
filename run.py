from datetime import date  # Import date so deterministic demonstration assignments contain real deadlines.
from pathlib import Path  # Import Path so the runtime database file can be created and reset safely.
import sys  # Import sys so command-line flags can select success, missing-input, and failure scenarios.
from domain.models import Student, Assignment  # Import stable domain input objects.
from agent.planner import Planner  # Import the cohesive planning component.
from agent.planning_policy import PlanningPolicy  # Share the tested session rule with planning and reflection.
from agent.orchestrator import StudyPlanningOrchestrator  # Import the application orchestrator that coordinates the use case.
from adapters.logging_calendar import LoggingCalendarDecorator  # Import the Decorator that adds logging around any CalendarPort implementation.
from factories.calendar_factory import CalendarAdapterFactory  # Import the Factory that hides concrete calendar-adapter construction from the composition root.
from adapters.sqlite_database import initialize_database  # Import the schema-initialization helper for the SQLite database.
from adapters.sqlite_memory import SQLiteMemoryStore  # Import the SQLite implementation of persistent agent memory.
from adapters.sqlite_repository import SQLiteStudyRepository  # Import the SQLite repository for students, assignments, requests, tool logs, and plans.
from agent.planning_agent import PlanningAgent  # Delegate the planning goal.
from agent.reflection_agent import ReflectionAgent  # Review the resulting plan.
from agent.coordinator import AgentCoordinator  # Coordinate the specialist roles.

DATABASE_FILE = Path("study_planning_agent.db")  # Define the runtime SQLite database path used by the Week 6 demonstration.

def reset_database():  # Define a helper that removes runtime database files for deterministic classroom demonstrations.
    for suffix in ["", "-shm", "-wal"]:  # Consider the main SQLite file and possible sidecar files created by SQLite journaling modes.
        candidate = Path(str(DATABASE_FILE) + suffix)  # Build the full path of one possible runtime database file.
        if candidate.exists():  # Check whether that runtime file currently exists.
            candidate.unlink()  # Delete the old runtime file so the next demonstration starts with an empty database.

def read_provider_name():  # Define a small configuration helper so provider selection stays separate from adapter creation.
    prefix = "--calendar-provider="  # Define the command-line prefix used to choose a calendar provider in the Week 9 demonstration.
    for argument in sys.argv[1:]:  # Inspect every command-line argument except the Python script name.
        if argument.startswith(prefix):  # Check whether this argument contains calendar-provider configuration.
            return argument[len(prefix):]  # Return only the provider name after removing the configuration prefix.
    return "fake"  # Use the deterministic fake provider when the caller does not select another provider explicitly.

def build_demo_input():  # Define deterministic domain input that can be compared with the Week 6 relational model.
    student = Student(student_id=1, name="Samet Student")  # Create the same example student used throughout the semester project.
    assignments = [  # Create the small deterministic assignment collection used by the laboratory.
        Assignment(assignment_id=111, title="Agent Design Patterns", deadline=date(2026, 11, 17), estimated_hours=3.0, priority=1),
        Assignment(assignment_id=112, title="Multi-Agent Coordination", deadline=date(2026, 11, 19), estimated_hours=1.5, priority=2),
    ]  # Finish the deterministic assignment list.
    return student, assignments  # Return both deterministic input values to the composition root.

def print_plan(plan):  # Define a presentation helper that displays generated plan items.
    for item in plan.items:  # Iterate through every PlanItem returned by the application layer.
        print(f"PLAN -> {item.scheduled_slot}: {item.assignment.title} ({item.planned_hours} h)")  # Print one readable summary line for each scheduled assignment.

if __name__ == "__main__":
    if "--reset-db" in sys.argv:
        reset_database()

    initialize_database(DATABASE_FILE)
    print(f"DATABASE -> schema ready at {DATABASE_FILE}")

    student, assignments = build_demo_input()
    selected_assignments = [] if "--no-assignments" in sys.argv else assignments
    calendar_fails = "--calendar-fail" in sys.argv
    provider_name = read_provider_name()

    policy = PlanningPolicy()
    planner = Planner(policy=policy)
    try:
        base_calendar = CalendarAdapterFactory.create(
            provider_name=provider_name,
            should_fail=calendar_fails,
        )
    except ValueError as error:
        print(f"CONFIGURATION -> {error}")
        raise SystemExit(2)

    calendar = LoggingCalendarDecorator(base_calendar)
    memory = SQLiteMemoryStore(DATABASE_FILE)
    repository = SQLiteStudyRepository(DATABASE_FILE)

    orchestrator = StudyPlanningOrchestrator(planner=planner, calendar=calendar, memory=memory, repository=repository)  # Preserve the existing workflow.

    planning_agent = PlanningAgent(orchestrator)  # Add the planning specialist.

    reflection_agent = ReflectionAgent(policy)  # Share the tested Week 10 policy.

    coordinator = AgentCoordinator(planning_agent, reflection_agent, memory)  # Compose the agent roles.

    plan = coordinator.run(student, selected_assignments)  # Run planning and conditional reflection.

    print_plan(plan)  # Preserve the original user-facing plan display.
