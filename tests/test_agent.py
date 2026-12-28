
from unittest.mock import patch

from agent.react_loop import run_agent


def test_maximum_step_limit():

    failed_observation = {
        "success": False,
        "result": None,
        "error": "Temporary API failure"
    }

    # Simulate repeated recoverable failures
    retry_decision = {
        "retry": True,
        "plan": {
            "tool": "api",
            "action": "get_weather",
            "input": {
                "city": "lahore",
                "timeout": 20
            },
            "reason": "Retry after API failure."
        },
        "reason": "Retrying the corrected action."
    }

    with patch(
        "agent.react_loop.execute_tool",
        return_value=failed_observation
    ) as mock_tool:

        with patch(
            "agent.react_loop.reflect_on_error",
            return_value=retry_decision
        ):

            result = run_agent(
                "What is the weather in Lahore?",
                max_steps=3
            )

            assert mock_tool.call_count == 3

            assert result["success"] is False

            assert result["answer"] == "Maximum step limit reached."

            print("\nMAXIMUM STEP LIMIT TEST PASSED!")


if __name__ == "__main__":
    test_maximum_step_limit()
