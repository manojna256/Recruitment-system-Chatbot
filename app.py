from graph import graph


def initialize_state(user_input):
    """
    Initialize the state required by LangGraph.
    """
    return {
        "user_input": user_input,
        "intent": "",
        "job_description": None,
        "retrieved_candidates": [],
        "shortlisted_candidates": [],
        "confirmed": False,
        "response": "",
    }


def main():
    print("=" * 60)
    print("🤖 AI Recruitment System Chatbot")
    print("=" * 60)

    print("\nYou can ask things like:")
    print("- How many applicants are there?")
    print("- Find Python Backend candidates")
    print("- Rewrite the job description")
    print("- Generate interview questions")
    print("- Salary expectations")
    print("\nType 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("\n👋 Thank you for using AI Recruitment System.")
            break

        state = initialize_state(user_input)

        try:
            result = graph.invoke(state)

            print("\nBot:")
            print("-" * 60)
            print(result["response"])
            print("-" * 60)

        except Exception as e:
            print("\nAn error occurred:")
            print(e)


if __name__ == "__main__":
    main()