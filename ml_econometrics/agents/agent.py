"""Agent facade for decision-system workflows that invoke pipelines."""

from typing import Any, Dict

from .tools_registry import get_registry
from ..pipelines import PricingPipeline


class DecisionAgent:
    """Agent wrapper that routes high-level requests to pipelines."""

    def __init__(self):
        self.registry = get_registry()
        self.pricing_pipeline = PricingPipeline()

    def run(self, task_name: str, data: Any) -> Dict[str, Any]:
        """Execute a high-level task through the decision system layer."""
        if task_name == "optimize_price_for_category_X":
            result = self.pricing_pipeline.run(data)
            return {
                "task": task_name,
                "result": result,
                "explanation": "Executed pricing pipeline for price optimization.",
            }
        raise ValueError(f"Unknown agent task: {task_name}")

    def get_tool(self, name: str):
        return self.registry.get_tool(name)
