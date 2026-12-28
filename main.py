
from agent.react_loop import run_agent


def main():

    print("=" * 50)
    print("       CUSTOM REACT & REFLECTION AGENT")
    print("=" * 50)

    user_query = input("\nEnter your query: ")

    # Start the ReAct control loop
    result = run_agent(user_query)

    print("\n======================================")
    print("           EXECUTION SUMMARY")
    print("======================================")

    print("Success:", result["success"])
    print("Final Answer:", result["answer"])

    print("Total Steps:", len(result["history"]))

    print("\n[AGENT] Execution completed.")


if __name__ == "__main__":
    main()
