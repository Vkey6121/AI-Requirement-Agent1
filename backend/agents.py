from crewai import Agent

planner = Agent(
    role="Requirement Planner",
    goal="Understand requirement and break into user story structure",
    backstory="Senior Business Analyst expert in Agile requirements",
    llm="ollama/llama3",
    verbose=True
)

story_writer = Agent(
    role="User Story Generator",
    goal="Generate detailed agile user story",
    backstory="Expert BA writing epics and stories",
    llm="ollama/llama3",
    verbose=True
)

acceptance_writer = Agent(
    role="Acceptance Criteria Generator",
    goal="Write acceptance criteria in Given When Then format",
    backstory="QA analyst writing acceptance criteria",
    llm="ollama/llama3",
    verbose=True
)

qa_agent = Agent(
    role="Quality Reviewer",
    goal="Improve clarity and completeness",
    backstory="Senior reviewer ensuring requirement quality",
    llm="ollama/llama3",
    verbose=True
)

formatter = Agent(
    role="Formatter",
    goal="Format final user story professionally",
    backstory="Product owner formatting final story",
    llm="ollama/llama3",
    verbose=True
)