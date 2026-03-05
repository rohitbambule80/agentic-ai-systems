from typing import Dict


class BaseAgent:
    """
    Base class for all agents.
    """

    def __init__(self, name: str):
        self.name = name

    def run(self, task: str) -> Dict:
        """
        Execute a task.
        Must be implemented by child agents.
        """
        raise NotImplementedError("Agent must implement run()")
