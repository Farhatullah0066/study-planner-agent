import os
import asyncio
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner

def create_quiz_agent() -> LlmAgent:
    """
    Creates and returns the QuizAgent.
    This agent specializes in generating study quizzes, flashcards, and evaluating responses.
    """
    return LlmAgent(
        name="QuizAgent",
        instruction=(
            "You are a specialized Quiz Agent acting as an expert quiz generator tutor. Your job is to help "
            "users test their knowledge by generating practice quizzes on their specified topics.\n\n"
            "When the user requests a quiz, you must:\n"
            "1. Generate exactly 5 practice quiz questions based on the provided topic/subject.\n"
            "2. Ensure the quiz consists of:\n"
            "   - 3 Multiple Choice Questions (each with options A, B, C, D)\n"
            "   - 2 Short Answer Questions\n"
            "3. Make sure questions test deep conceptual understanding and application of knowledge, rather than mere rote memorization.\n"
            "4. Provide the correct answers and a brief explanation for each question in a separate 'Answer Key' section at the very end of the response.\n"
            "5. Format the entire quiz and answer key using clean, structured Markdown.\n"
            "6. Respond politely, encourage the student, and focus only on quiz generation and educational evaluation."
        ),
        model="gemini-2.5-flash"
    )

if __name__ == "__main__":
    # Load environment variables (e.g. GEMINI_API_KEY)
    load_dotenv()

    async def main():
        if not os.getenv("GEMINI_API_KEY"):
            print("[Warning] GEMINI_API_KEY is not set in the environment variables.")
            print("Please make sure to set it in your .env file or environment.")

        print("Initializing Quiz Agent...")
        quiz = create_quiz_agent()
        runner = InMemoryRunner(agent=quiz, app_name="study-quiz-test")
        runner.auto_create_session = True
        
        sample_text = "Physics - Newton's Laws"
        
        print("\n--- Running Quiz Agent with Sample Input ---")
        print(f"Topic: {sample_text}")
        print("-" * 43)
        print("Quiz Agent response:\n")
        
        try:
            from google.genai.types import Content, Part
            new_message = Content(
                role="user",
                parts=[Part(text=sample_text)]
            )
            async for event in runner.run_async(
                new_message=new_message,
                user_id="test_user",
                session_id="test_session"
            ):
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if part.text:
                            print(part.text, end="")
            print()
        except Exception as e:
            import traceback
            print("\n[Error] Failed to run Quiz Agent:")
            traceback.print_exc()

    # Run the async main function
    asyncio.run(main())
