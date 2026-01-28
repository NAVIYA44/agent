from pydantic import BaseModel

class ModerationRequest(BaseModel):
    user_id: str
    community_id: str
    content: str
