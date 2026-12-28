
from unittest.mock import patch

from agent.react_loop import run_agent


def test_automatic_retry():

    # First execution fails, second execution succeeds
    failed_observation = {
        "success": False,
        "result": None,
        "error": "API request timed out"
    }

    successful_observation = {
        "success": True,
        "result": {
            "city": "Lahore",
            "country": "Pakistan",
            "temperature": 25.0,
            "feels_like": 26.0,
            "humidity": 50,
            "wind_speed": 5,
            "condition": "Clear sky"
        },
        "error": None
    }

    with patch(
        "agent.react_loop.execute_tool",
        side_effect=[
            failed_observation,
            successful_observation
        ]
    ) as mock_tool:

        result = run_agent(
            "What is the weather in Lahore?"
        )

        # Verify tool was executed twice
        assert mock_tool.call_count == 2

        assert result["success"] is True

        assert len(result["history"]) == 2

        assert result["history"][0]["success"] is False

        assert result["history"][1]["success"] is True

        print("\nAUTOMATIC RETRY TEST PASSED!")


if __name__ == "__main__":
    test_automatic_retry()
