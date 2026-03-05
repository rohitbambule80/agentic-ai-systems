from agents.base_agent import BaseAgent


class PlannerAgent(BaseAgent):

    def __init__(self):
        super().__init__("planner")

    def run(self, task: str):
        """
        Very simple planner.
        Splits complex tasks into smaller steps.
        """

        steps = []

        if "and" in task:
            parts = task.split("and")
            for p in parts:
                steps.append(p.strip())
        else:
            steps.append(task)

        return {"plan": steps}
