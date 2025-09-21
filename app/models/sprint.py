from pydantic import BaseModel

class Sprint(BaseModel):
    name: str
    description: str