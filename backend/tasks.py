from crewai import Task
from agents import *

plan_task = Task(
    description="Analyze requirement {input} and identify user story structure",
    expected_output="Structured understanding of requirement",
    agent=planner
)

story_task = Task(
    description="Generate detailed agile user story for {input}",
    expected_output="User story with Title, As a, I want, So that, Description",
    agent=story_writer
)

acceptance_task = Task(
    description="Write acceptance criteria for the story",
    expected_output="Acceptance criteria in Given When Then format",
    agent=acceptance_writer
)

qa_task = Task(
    description="Review and improve user story",
    expected_output="Improved and refined user story",
    agent=qa_agent
)

format_task = Task(
    description="Format final professional user story",
    expected_output="Final formatted user story document",
    agent=formatter
)