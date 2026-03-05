from agents.base_agent import BaseAgent
from tools.calculator_tool import CalculatorTool
from tools.search_tool import SearchTool


class ToolAgent(BaseAgent):

    def __init__(self):
        super().__init__("tool_agent")
        self.calculator = CalculatorTool()
        self.search = SearchTool()

    def run(self, task: str):

        if "calculate" in task or "+" in task:
            expression = task.replace("calculate", "").strip()
            return {"tool": "calculator", "result": self.calculator.calculate(expression)}

        if "capital" in task:
            return {"tool": "search", "result": self.search.search(task)}

        return {"tool": "none", "result": "Task not understood"}
