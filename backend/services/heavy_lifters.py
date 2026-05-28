import anthropic
from google import genai
from core.config import settings


class HeavyLifterService:
    def __init__(self, anthropic_key: str = "", gemini_key: str = "", use_claude: bool = False):
        self.use_claude = use_claude

        # Priority: UI Vault Key -> .env Key
        self.anthropic_api_key = anthropic_key or settings.ANTHROPIC_API_KEY
        self.anthropic_client = anthropic.Anthropic(
            api_key=self.anthropic_api_key) if self.anthropic_api_key else None

        self.gemini_api_key = gemini_key or settings.GEMINI_API_KEY
        self.gemini_client = genai.Client(
            api_key=self.gemini_api_key) if self.gemini_api_key else None

    async def generate_code(self, prompt: str):
        system_instruction = "You are an expert software architect. Output code ONLY in a structured JSON format matching the STRICT OUTPUT RULES."

        if self.use_claude:
            print(">> ROUTING TO CLAUDE 3.7 (PREMIUM)")
            if not self.anthropic_client:
                return "Error: Anthropic API Key missing."
            try:
                message = self.anthropic_client.messages.create(
                    model="claude-3-7-sonnet-20250219",
                    max_tokens=8000,
                    system=system_instruction,
                    messages=[{"role": "user", "content": prompt}]
                )
                return message.content[0].text
            except Exception as e:
                return f"Error in Generation Phase: {str(e)}"
        else:
            print(">> ROUTING TO GEMINI 2.5 (FREE TIER)")
            if not self.gemini_client:
                return "Error: Gemini API Key missing."
            try:
                full_prompt = f"{system_instruction}\n\n{prompt}"
                response = self.gemini_client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=full_prompt
                )
                return response.text
            except Exception as e:
                return f"Error in Generation Phase: {str(e)}"
