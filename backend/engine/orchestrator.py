import json
from services.heavy_lifters import HeavyLifterService
from services.auditor import AuditorService


class Orchestrator:
    # UPGRADED: Now accepts the use_claude flag
    def __init__(self, anthropic_key: str = "", gemini_key: str = "", use_claude: bool = False):
        self.builder = HeavyLifterService(
            anthropic_key=anthropic_key, gemini_key=gemini_key, use_claude=use_claude)
        self.auditor = AuditorService(
            api_key=gemini_key)  # Auditor is always Gemini

    async def run_pipeline(self, user_idea: str, tech_stack: str = "FastAPI and React"):
        print(f"--- LIVE MODE ENGAGED FOR: {user_idea} ---")

        print("--- PHASE 1: GENERATING ARCHITECTURE & CODE ---")
        enriched_prompt = f"User Idea: {user_idea}\nTech Stack: {tech_stack}\n\nBuild the multi-file architecture according to the STRICT OUTPUT RULES."
        raw_code = await self.builder.generate_code(enriched_prompt)

        print("--- PHASE 2: AUDITING CODE ---")
        audit_result = await self.auditor.verify_code(enriched_prompt, raw_code)

        if "VALID" not in audit_result.upper():
            print(f"--- PHASE 3: SURGICAL CORRECTION ---")
            correction_prompt = f"The auditor found errors: {audit_result}. Please fix this code:\n{raw_code}"
            raw_code = await self.builder.generate_code(correction_prompt)

        try:
            start_idx = raw_code.find('{')
            end_idx = raw_code.rfind('}') + 1
            clean_json = raw_code[start_idx:end_idx] if start_idx != - \
                1 and end_idx != 0 else raw_code
            json.loads(clean_json)
            return clean_json
        except Exception as e:
            print(f"JSON Parsing Error: {e}")
            return json.dumps({
                "files": [{"path": "ERROR_LOG.md", "content": f"# Parsing Error\n\nAI output invalid JSON.\n\nRaw:\n{raw_code}"}]
            })
