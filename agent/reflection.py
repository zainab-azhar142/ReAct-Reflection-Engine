
def reflect_on_error(plan, error, attempt):
    """
    Analyze tool execution errors and decide
    whether the previous action can be corrected.
    """

    error_message = str(error).lower()

    print("\n[REFLECTION] Analyzing execution failure...")
    print("Previous action:", plan["action"])
    print("Observed error:", error)

    # Case 1: Temporary API connection failure
    if plan["tool"] == "api":

        if "timed out" in error_message or "timeout" in error_message:

            if attempt < 1:

                print("[REFLECTION] Temporary API timeout detected.")
                print("[REFLECTION] Increasing request timeout.")

                corrected_plan = plan.copy()

                corrected_plan["input"] = {
                    "city": plan["input"],
                    "timeout": 20
                }

                return {
                    "retry": True,
                    "plan": corrected_plan,
                    "reason": "Retry API with a longer timeout."
                }

        # Case 2: City not found
        if "was not found" in error_message:

            print("[REFLECTION] The requested city was not found.")

            return {
                "retry": False,
                "plan": plan,
                "reason": "A valid city name is required."
            }

    # Case 3: Division by zero
    if "divide a number by zero" in error_message:

        print("[REFLECTION] Division by zero detected.")
        print("[REFLECTION] Cannot safely change the denominator automatically.")

        return {
            "retry": False,
            "plan": plan,
            "reason": "The user must provide a non-zero denominator."
        }

    # Case 4: Unknown or unsupported error
    print("[REFLECTION] No safe automatic correction found.")

    return {
        "retry": False,
        "plan": plan,
        "reason": "The action could not be safely corrected."
    }
