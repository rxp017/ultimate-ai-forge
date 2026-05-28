from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.exceptions import RequestValidationError
from core.config import settings
from engine.orchestrator import Orchestrator
from engine.vfs_compiler import VFSCompiler
from pydantic import BaseModel, Field
import logging

# Configure basic logging for better observability
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.PROJECT_NAME, 
    version=getattr(settings, "VERSION", "1.0.0"),
    description="Backend API for the Ultimate AI Forge platform."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Exception Handlers for robust edge-case handling
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.error(f"Validation error: {exc}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "Invalid request payload format", "errors": exc.errors()}
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled server error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An unexpected internal server error occurred."}
    )

# UPGRADED: Now accepts dynamic keys from the UI with strict validation
class ProjectRequest(BaseModel):
    idea: str = Field(..., description="The main concept or description of the project to generate.")
    tech_stack: str = Field(default="FastAPI and React", description="The technology stack to use.")
    gemini_key: str = Field(default="", description="Optional Gemini API key for generation.")
    anthropic_key: str = Field(default="", description="Optional Anthropic API key for generation.")
    use_claude: bool = Field(default=False, description="Flag to prefer Claude (Anthropic) over Gemini.")

@app.post("/api/generate", summary="Generate a full project source code archive", response_class=StreamingResponse)
async def generate_project(request: ProjectRequest):
    """
    Generates a full-stack project based on the provided idea and tech stack.
    Utilizes the Orchestrator to route logic to the respective LLM (Gemini/Claude).
    Returns a zip archive of the generated codebase.
    """
    if request.use_claude and not request.anthropic_key:
        raise HTTPException(status_code=400, detail="Anthropic key is required when use_claude is True.")
    if not request.use_claude and not request.gemini_key:
        logger.warning("No Gemini key provided; engine may fail if system default is not set.")

    orchestrator = Orchestrator(
        anthropic_key=request.anthropic_key,
        gemini_key=request.gemini_key,
        use_claude=request.use_claude
    )

    try:
        logger.info(f"--- STARTING BUILD FOR: {request.idea} ---")
        final_code_json = await orchestrator.run_pipeline(request.idea, request.tech_stack)

        if not final_code_json:
            raise HTTPException(status_code=500, detail="Orchestrator returned empty codebase.")

        zip_buffer = VFSCompiler.create_zip_from_json(final_code_json)
        if not zip_buffer:
            raise HTTPException(status_code=500, detail="VFS Compiler failed to generate zip archive.")

        return StreamingResponse(
            zip_buffer,
            media_type="application/x-zip-compressed",
            headers={
                "Content-Disposition": "attachment; filename=ultimate-forge-project.zip"
            }
        )
    except ValueError as ve:
        logger.error(f"Validation error during generation: {str(ve)}")
        raise HTTPException(status_code=400, detail=f"Invalid configuration or parameters: {str(ve)}")
    except Exception as e:
        logger.error(f"CRITICAL ERROR during project generation: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/", summary="Health Check")
async def root():
    """
    Simple health check endpoint to verify the API is online.
    """
    return {"status": "online", "engine": getattr(settings, "PROJECT_NAME", "Ultimate AI Forge")}