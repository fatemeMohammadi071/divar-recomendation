from fastapi import FastAPI, HTTPException

from schemas import CreatePrompt, EditPrompt, PublicPrompt


def create_app(prompts: dict[int, dict]) -> FastAPI:
    """Each call creates an independent API. Keys are ids, values include the id."""
    app = FastAPI(title="Prompt library")
    
    @app.get("/v1/prompts/{id}", response_model=PublicPrompt)
    async def get_prompt(id: int):
        if id not in prompts:
            raise HTTPException(
                status_code=404,
                detail="Prompt not found"
            )

        return prompts[id]

    # Register the five routes here. Keep all changes in memory.
    return app


app = create_app({})
