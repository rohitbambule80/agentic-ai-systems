class CalculatorTool:
    """
    Simple math tool used by agents.
    """

    def calculate(self, expression: str):
        try:
            result = eval(expression)
            return result
        except Exception:
            return "Invalid expression"
