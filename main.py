# from fastapi import FastAPI
# import agent.moderation_agent as moderation_agent
# import models.schemas as schemas
# import traceback

# app = FastAPI()
# agent = moderation_agent.ModerationAgent()


# @app.post("/moderate")
# async def moderate_content(request: schemas.ModerationRequest):
#     try:
#         return await agent.run(
#             user_id=request.user_id,
#             community_id=request.community_id,
#             content=request.content
#         )
#     except Exception as e:
#         # Print full traceback in terminal
#         traceback.print_exc()

#         # Return safe response instead of 500 crash
#         return {
#             "decision": "ERROR",
#             "reason": str(e)
#         }

from fastapi import FastAPI
from agent.moderation_agent import ModerationAgent
from models.schemas import ModerationRequest

app = FastAPI()

# Enable CORS
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = ModerationAgent()



@app.post("/moderate")
async def moderate_content(request: ModerationRequest):
    return await agent.run(
        user_id=request.user_id,
        community_id=request.community_id,
        content=request.content
    )
