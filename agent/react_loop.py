
from agent.reasoning import analyze_query
from agent.reflection import reflect_on_error
from tools.tool_executor import execute_tool


def run_agent(user_query, max_steps=5):

    print("\n======================================")
    print("         REACT AGENT STARTED")
    print("======================================")

    history = []
    reflection_attempts = 0

    # Initial reasoning
    plan = analyze_query(user_query)

    for step in range(1, max_steps + 1):

        print(f"\n========== STEP {step} ==========")

        # THOUGHT
        print("\n[THOUGHT]", plan["reason"])
        print("Selected Tool:", plan["tool"])
        print("Selected Action:", plan["action"])
        print("Action Input:", plan["input"])

        if not plan["tool"]:
            answer = plan["reason"]
            print("\n[FINAL ANSWER]", answer)

            return {
                "success": False,
                "answer": answer,
                "history": history
            }

        # ACTION
        print("\n[ACTION] Executing selected tool...")

        observation = execute_tool(
            plan["tool"],
            plan["input"]
        )

        # OBSERVATION - SUCCESS
        if observation["success"]:

            result = observation["result"]
            print("\n[OBSERVATION]", result)

            history.append({
                "step": step,
                "thought": plan["reason"],
                "action": plan["action"],
                "tool": plan["tool"],
                "input": plan["input"],
                "observation": result,
                "success": True,
                "reflection": None
            })

            if plan["tool"] == "calculator":
                answer = f"The calculation result is {result}."

            elif plan["tool"] == "api":
                answer = (
                    f"Weather in {result['city']}, "
                    f"{result['country']}: "
                    f"{result['temperature']} °C, "
                    f"{result['condition']}."
                )

            print("\n[FINAL ANSWER]", answer)

            return {
                "success": True,
                "answer": answer,
                "history": history
            }

        # TOOL FAILURE
        error = observation["error"]
        print("\n[OBSERVATION] Tool Error:", error)

        # REFLECTION
        reflection = reflect_on_error(
            plan,
            error,
            reflection_attempts
        )

        print("\n[REFLECTION RESULT]")
        print("Reason:", reflection["reason"])

        history.append({
            "step": step,
            "thought": plan["reason"],
            "action": plan["action"],
            "tool": plan["tool"],
            "input": plan["input"],
            "observation": error,
            "success": False,
            "reflection": {
                "reason": reflection["reason"],
                "retry": reflection["retry"]
            }
        })

        if not reflection["retry"]:
            answer = (
                "The agent could not safely recover. "
                + reflection["reason"]
            )

            print("\n[FINAL ANSWER]", answer)

            return {
                "success": False,
                "answer": answer,
                "history": history
            }

        # Correct the previous action
        plan = reflection["plan"]
        reflection_attempts += 1

        print("\n[REFLECTION] Corrected action:", plan["input"])
        print("[REFLECTION] Retrying the tool...")

    answer = "Maximum step limit reached."

    print("\n[AGENT]", answer)

    return {
        "success": False,
        "answer": answer,
        "history": history
    }
