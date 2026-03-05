from agents.planner_agent import PlannerAgent
from agents.tool_agent import ToolAgent


class AgentOrchestrator:

    def __init__(self):
        self.planner = PlannerAgent()
        self.tool_agent = ToolAgent()

    def run(self, task: str):

        plan = self.planner.run(task)["plan"]

        results = []

        for step in plan:
            result = self.tool_agent.run(step)
            results.append(result)

        return {
            "task": task,
            "steps": plan,
            "results": results
        }
