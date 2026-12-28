
import re


def analyze_query(user_query):
    """
    Analyze user query and select an appropriate tool.
    """

    query = user_query.lower().strip()

    # Check for mathematical expressions
    math_pattern = (
        r"(-?\d+(?:\.\d+)?)\s*"
        r"([+\-*/])\s*"
        r"(-?\d+(?:\.\d+)?)"
    )

    math_match = re.search(math_pattern, query)

    if math_match:
        expression = math_match.group(0)

        return {
            "tool": "calculator",
            "action": "calculate",
            "input": expression,
            "reason": "The user requested a mathematical calculation."
        }

    # Check for weather-related queries
    weather_keywords = [
        "weather",
        "temperature",
        "forecast"
    ]

    if any(word in query for word in weather_keywords):

        # Extract city after in, for, at or of
        city_match = re.search(
            r"\b(?:in|for|at|of)\s+"
            r"([a-zA-Z][a-zA-Z\s]*?)"
            r"(?:\s+today|\s+tomorrow|\s+now|\?|$)",
            query
        )

        if city_match:
            city = city_match.group(1).strip()

            return {
                "tool": "api",
                "action": "get_weather",
                "input": city,
                "reason": "The user requested weather information."
            }

        return {
            "tool": None,
            "action": "unknown",
            "input": user_query,
            "reason": "Please specify a city for weather information."
        }

    # Handle unsupported queries
    return {
        "tool": None,
        "action": "unknown",
        "input": user_query,
        "reason": "No suitable tool was identified for this query."
    }
