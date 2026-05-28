from perplexity import Perplexity
from core.config import settings


class ResearcherService:
    def __init__(self, api_key: str = None):
        self.key = api_key or settings.PERPLEXITY_API_KEY
        self.client = Perplexity(api_key=self.key)

    async def fetch_latest_docs(self, tech_stack: str):
        """Pulls the most recent library versions and docs."""
        query = f"Latest stable versions and documentation summary for {tech_stack} as of March 2026"
        try:
            # Using the new Sonar Pro endpoint for deep research
            search = self.client.search.create(
                query=query,
                max_results=5
            )
            return search.results[0].content if search.results else "No docs found."
        except Exception as e:
            return f"Research Error: {str(e)}"
