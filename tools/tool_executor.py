
from tools.calculator import calculate
from tools.api_tool import get_weather


TOOL_REGISTRY = {
    "calculator": calculate,
    "api": get_weather
}


def execute_tool(tool_name, tool_input):
    """
    Execute selected tool and return observation.
    """

    if tool_name not in TOOL_REGISTRY:

        return {
            "success": False,
            "result": None,
            "error": f"Tool '{tool_name}' not found."
        }

    try:

        tool_function = TOOL_REGISTRY[tool_name]

        if tool_name == "api" and isinstance(tool_input, dict):

            result = tool_function(
                tool_input["city"],
                timeout=tool_input["timeout"]
            )

        else:

            result = tool_function(tool_input)

        return {
            "success": True,
            "result": result,
            "error": None
        }

    except Exception as error:

        return {
            "success": False,
            "result": None,
            "error": str(error)
        }
