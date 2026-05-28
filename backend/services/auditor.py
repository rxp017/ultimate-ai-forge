from google import genai
from core.config import settings


class AuditorService:
    def __init__(self, api_key: str = None):
        self.key = api_key or settings.GEMINI_API_KEY
        self.client = genai.Client(api_key=self.key)

    async def verify_code(self, original_plan: str, generated_code: str):
        """Cross-checks generated code against the architectural plan."""
        prompt = f"""
        Architectural Plan: {original_plan}
        Generated Code: {generated_code}
        
        Task: Verify if the code matches the plan. Check for missing files or logic.
        Respond ONLY with 'VALID' or a detailed list of ERRORS.
        """
        try:
            # Using the new 2026 stable Gemini 3 Flash model
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Error in Verification Phase: {str(e)}"
