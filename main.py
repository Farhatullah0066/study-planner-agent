import asyncio
import os
from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai.types import Content, Part
from agents.orchestrator import create_orchestrator_agent
from tools.security import sanitize_input, validate_api_key_loaded

# Load API key from .env file — NEVER hardcode keys
load_dotenv()


async def main():
    """Main entry point — runs the Study Planner multi-agent system."""

    print("=" * 50)
    print("   AI Study Planner — Powered by Google ADK")
    print("=" * 50)

    # Security check — verify API key is loaded safely
    key_check = validate_api_key_loaded()
    if not key_check["valid"]:
        print(f"\n❌ Security Error: {key_check['message']}")
        print(f"💡 Hint: {key_check['hint']}")
        return
    else:
        print(f"✅ API Key loaded securely ({key_check['key_preview']})")

    print("\nType 'quit' to exit.\n")
    print("You can ask me to:")
    print("  - Create a study schedule (e.g. 'I have Math and Physics exams')")
    print("  - Generate quiz questions (e.g. 'Quiz me on Newton's Laws')")
    print("-" * 50)

    # Create orchestrator agent
    orchestrator = create_orchestrator_agent()

    # Create runner and session
    runner = InMemoryRunner(agent=orchestrator, app_name="StudyPlanner")
    session = await runner.session_service.create_session(
        app_name="StudyPlanner",
        user_id="student_1"
    )

    print("\nStudy Assistant: Hello! I'm your AI Study Planner.")
    print("I can help you create study schedules or generate quiz questions.")
    print("What would you like to do today?\n")

    # Interactive conversation loop
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye! Good luck with your studies!")
            break

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("\nStudy Assistant: Goodbye! Good luck with your studies!")
            break

        if not user_input:
            continue

        # 🔒 Security: sanitize input before sending to agent
        security_check = sanitize_input(user_input)
        if not security_check["safe"]:
            print(f"\n⚠️  Input blocked: {security_check['reason']}")
            print("Please rephrase your request.\n")
            continue

        # Use sanitized input
        clean_input = security_check["sanitized_input"]
        message = Content(parts=[Part(text=clean_input)], role="user")

        try:
            print("\nStudy Assistant: ", end="", flush=True)
            async for event in runner.run_async(
                user_id="student_1",
                session_id=session.id,
                new_message=message
            ):
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if part.text:
                            print(part.text, end="", flush=True)
            print("\n")

        except Exception as e:
            print(f"\n[Error]: {e}")
            print("Please try again.\n")


if __name__ == "__main__":
    asyncio.run(main())