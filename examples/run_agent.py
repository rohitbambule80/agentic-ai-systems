from orchestrator.agent_orchestrator import AgentOrchestrator

if __name__ == "__main__":

    orchestrator = AgentOrchestrator()

    task = "Find the capital of France and calculate 100 + 50"

    result = orchestrator.run(task)

    print("\nAgent Execution Result")
    print("----------------------")
    print(result)
