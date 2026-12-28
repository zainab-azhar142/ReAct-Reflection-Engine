from agent.reasoning import analyze_query


def test_calculator_tool_selection():
    result = analyze_query("What is 250 + 350?")

    assert result["tool"] == "calculator"
    assert result["action"] == "calculate"
    assert result["input"] == "250 + 350"


def test_weather_tool_selection():
    result = analyze_query("What is the weather in Lahore?")

    assert result["tool"] == "api"
    assert result["action"] == "get_weather"
    assert result["input"] == "lahore"


def test_unknown_query():
    result = analyze_query("Tell me a joke")

    assert result["tool"] is None
    assert result["action"] == "unknown"