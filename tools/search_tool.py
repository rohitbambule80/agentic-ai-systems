class SearchTool:
    """
    Mock search tool.
    """

    knowledge_base = {
        "capital of france": "Paris",
        "capital of germany": "Berlin"
    }

    def search(self, query: str):
        query = query.lower()

        for key in self.knowledge_base:
            if key in query:
                return self.knowledge_base[key]

        return "No result found"
