from pydantic import BaseModel

class GenerateRequest(BaseModel):
    user_name: str
    topic: str
    urgency: str
    content_type: str

class GenerateResponse(BaseModel):
    status: str
    ai_decision: str
    build_time_seconds: int
    estimated_cost: int
    storage_path: str
