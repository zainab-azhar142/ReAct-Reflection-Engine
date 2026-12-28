
# Custom ReAct & Reflection Engine

## Project Overview

This project implements a custom ReAct (Reasoning and Acting) agent with a Reflection mechanism using pure Python.

The agent analyzes user queries, selects suitable tools, executes actions, observes results, reflects on execution errors, and retries actions when a safe correction is possible.

## Key Features

- Custom ReAct loop implemented from scratch.
- Thought, Action, and Observation workflow.
- Calculator tool for mathematical operations.
- Weather API integration using Open-Meteo.
- Reflection mechanism for error analysis.
- Automatic retry after API timeout.
- Maximum execution step limit.
- Safe mathematical expression evaluation.
- Unit testing using Pytest.

## Project Structure

```text
ReAct_Reflection_Engine/
│
├── agent/
│   ├── __init__.py
│   ├── reasoning.py
│   ├── react_loop.py
│   └── reflection.py
│
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── api_tool.py
│   └── tool_executor.py
│
├── tests/
│   ├── test_calculator.py
│   ├── test_agent.py
│   ├── test_reasoning.py
│   └── test_reflection.py
│
├── main.py
├── requirements.txt
└── README.md

## Technologies Used

- Python 3.13
- Requests
- Pytest
- Open-Meteo Weather API

## Installation

1. Clone or download the project.
2. Open the project directory.
3. Create a virtual environment:

   python -m venv .venv

4. Activate the virtual environment:

   .venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

## Run the Project

Execute:

python main.py

Enter a query such as:

- What is 250 + 350?
- What is the weather in Lahore?

## ReAct Workflow

1. Thought: Analyze the user's query.
2. Action: Select and execute a suitable tool.
3. Observation: Collect the tool result.
4. Reflection: Analyze execution errors.
5. Retry: Correct the action when safely possible.
6. Final Answer: Return the result.

## Testing

Run all tests:

python -m pytest -v

The project currently includes 13 automated tests covering:

- Calculator operations.
- Invalid mathematical expressions.
- Tool selection.
- Unknown queries.
- Automatic reflection and retry.
- Maximum step limit.

## Reflection Example

When a weather API request times out:

1. The agent observes the timeout error.
2. Reflection identifies a temporary API timeout.
3. The agent increases the timeout from 10 to 20 seconds.
4. The corrected action is retried.
5. The agent returns the successful result.

## Limitations

- Tool selection uses rule-based reasoning.
- Reflection uses predefined error-handling rules.
- Weather information depends on API availability.
- Only the implemented tools and supported operations are available.

## Conclusion

This project demonstrates a custom ReAct and Reflection Engine built using pure Python without relying on agent frameworks such as LangChain or CrewAI.
