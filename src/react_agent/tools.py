"""Tools used by the AI Research Assistant.

The agent can use web search for up-to-date information
and a calculator for mathematical expressions.
"""

import ast
import operator
from typing import Any, Callable, List, cast

from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langgraph.runtime import get_runtime

from react_agent.context import Context


async def search(query: str) -> dict[str, Any] | None:
    """Search the web for current and general information."""
    runtime = get_runtime(Context)

    wrapped = TavilySearch(
        max_results=runtime.context.max_search_results
    )

    return cast(
        dict[str, Any],
        await wrapped.ainvoke({"query": query})
    )


# Supported mathematical operators
_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}


def _calculate(node):
    """Safely evaluate a mathematical expression."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed.")

    if isinstance(node, ast.BinOp):
        left = _calculate(node.left)
        right = _calculate(node.right)

        operation = _OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator.")

        return operation(left, right)

    if isinstance(node, ast.UnaryOp):
        operand = _calculate(node.operand)

        operation = _OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator.")

        return operation(operand)

    raise ValueError("Invalid mathematical expression.")


@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression.

    Use this tool when the user asks for arithmetic calculations.
    Example: '25 * 4 + 10'
    """
    try:
        tree = ast.parse(expression, mode="eval")
        result = _calculate(tree.body)

        return str(result)

    except Exception:
        return "Unable to calculate the expression."


TOOLS: List[Callable[..., Any]] = [
    search,
    calculator,
]