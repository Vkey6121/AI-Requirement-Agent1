from crewai import Crew
from agents import *
from tasks import *

def run_agents(user_input):

    crew = Crew(
        agents=[
            planner,
            story_writer,
            acceptance_writer,
            qa_agent,
            formatter
        ],

        tasks=[
            plan_task,
            story_task,
            acceptance_task,
            qa_task,
            format_task
        ],

        verbose=True
    )

    result = crew.kickoff(
        inputs={"input": user_input}
    )

    return result