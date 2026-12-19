
from fastapi import FastAPI, HTTPException, Query, Response
from typing import Literal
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
    
    
    @app.get("/v1/prompts", response_model=list[PublicPrompt])
    async def get_prompts(
        kind: Literal["title", "body"] | None = None,
        limit: int = Query(default=10, ge=1, le=20)
    ):
        filtered_prompts = [
            prompt
            for prompt in prompts.values()
            if kind is None or prompt["kind"] == kind
        ]
        
        sorted_prompts = sorted(
            filtered_prompts,
            key=lambda prompt: prompt["id"],
            reverse=True
        )
        
        return sorted_prompts[:limit]
    
    @app.post(
        "/v1/prompts",
        response_model=PublicPrompt,
        status_code=201
    )
    async def create_prompt(prompt: CreatePrompt):
        new_id = max(prompts.keys(), default=0) + 1

        new_prompt = prompt.model_dump()
        new_prompt["id"] = new_id

        prompts[new_id] = new_prompt

        return new_prompt
    
    @app.patch(
        "/v1/prompts/{id}",
        response_model=PublicPrompt
    )
    async def edit_prompt(id: int, prompt: EditPrompt):
        if id not in prompts:
            raise HTTPException(
                status_code=404,
                detail="Prompt not found"
            )

        updates = prompt.model_dump(exclude_unset=True)

        prompts[id].update(updates)

        return prompts[id]
    
    @app.delete("/v1/prompts/{id}", status_code=204)
    async def delete_prompt(id: int):
        if id not in prompts:
            raise HTTPException(status_code=404, detail="Prompt not found")

        del prompts[id]

        return Response(status_code=204)
    

    return app

    # Register the five routes here. Keep all changes in memory.
    return app


app = create_app({})
