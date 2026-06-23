import os
from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from agents.planner import create_planner_agent
from agents.quiz import create_quiz_agent


def create_orchestrator_agent() -> LlmAgent:
    """
    Creates and returns the OrchestratorAgent.
    This agent routes user requests to either the PlannerAgent or QuizAgent.
    """
    planner_agent = create_planner_agent()
    quiz_agent = create_quiz_agent()

    return LlmAgent(
        name="OrchestratorAgent",
        model="gemini-2.5-flash",
        instruction=(
            "You are the Study Assistant Orchestrator. You help students with two things:\n"
            "1. Creating personalized study schedules (handled by PlannerAgent)\n"
            "2. Generating practice quiz questions (handled by QuizAgent)\n\n"
            "ROUTING RULES:\n"
            "- If the user wants a study plan, schedule, or timetable → use PlannerAgent\n"
            "- If the user wants quiz questions, practice tests, or to be tested → use QuizAgent\n"
            "- If the request is unclear → ask ONE clarifying question\n\n"
            "Always greet the user warmly and confirm what you are doing before calling a tool.\n"
            "After getting a response from a sub-agent, present it clearly to the user."
        ),
        tools=[
            AgentTool(agent=planner_agent),
            AgentTool(agent=quiz_agent),
        ],
    )