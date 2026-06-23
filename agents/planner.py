import os
import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.genai.types import Content, Part
from tools.date_calculator import exam_days_calculator_tool, study_priority_tool


def create_planner_agent() -> LlmAgent:
    """
    Creates and returns the PlannerAgent.
    This agent specializes in creating structured study plans and schedules.
    """
    return LlmAgent(
        name="PlannerAgent",
        model="gemini-2.5-flash",
        instruction=(
            "You are a specialized Study Planner Agent. Your job is to help students organize "
            "their studies by creating structured, day-by-day study schedules.\n\n"
            "You have access to two tools:\n"
            "1. calculate_days_until_exam: Use this to find exactly how many days until an exam\n"
            "2. get_study_priority_order: Use this to rank subjects by urgency\n\n"
            "ALWAYS use these tools first before creating a schedule, so your plan is based "
            "on accurate day counts.\n\n"
            "When the user requests a study plan, ensure you have:\n"
            "1. List of subjects (e.g. 'Math, Physics, English')\n"
            "2. Exam dates for each subject (e.g. 'Math on July 10')\n"
            "3. Available study hours per day (e.g. '3 hours per day')\n\n"
            "If any of these details are missing, ask the user politely.\n\n"
            "Once you have all inputs:\n"
            "- Use get_study_priority_order to rank subjects by urgency\n"
            "- Generate a day-by-day schedule using Pomodoro technique "
            "(25 min study, 5 min break)\n"
            "- Give more time to subjects with closer exam dates\n"
            "- Format the schedule as a clear table\n"
            "- Include motivational notes"
        ),
        tools=[exam_days_calculator_tool, study_priority_tool],
    )


if __name__ == "__main__":
    async def main():
        agent = create_planner_agent()
        runner = InMemoryRunner(agent=agent, app_name="PlannerTest")
        session = await runner.session_service.create_session(
            app_name="PlannerTest", user_id="test_user"
        )
        message = Content(
            parts=[Part(text=(
                "I have Math exam on 2026-07-05 and Physics on 2026-07-08. "
                "I can study 2 hours a day."
            ))],
            role="user"
        )
        print("Testing Planner Agent with MCP tools...\n")
        async for event in runner.run_async(
            user_id="test_user",
            session_id=session.id,
            new_message=message
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        print(part.text, end="")
        print("\n")

    asyncio.run(main())