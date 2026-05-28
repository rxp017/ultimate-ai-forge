import io
import zipfile
import json


class VFSCompiler:
    @staticmethod
    def create_zip_from_json(code_payload: str):
        """
        Expects a JSON string like: {"files": [{"path": "src/main.py", "content": "print('hello')"}]}
        """
        memory_file = io.BytesIO()

        try:
            # Parse the code blocks (we'll tell Claude to output this format)
            data = json.loads(code_payload)

            with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                for file_info in data.get("files", []):
                    zip_file.writestr(file_info["path"], file_info["content"])

                # Automatically add a README
                readme_content = "# Generated Project\n\nRun the commands specified in the AI output."
                zip_file.writestr("README.md", readme_content)

            memory_file.seek(0)
            return memory_file
        except Exception as e:
            print(f"ZIP Creation Error: {e}")
            return None
