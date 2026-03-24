from pydantic import BaseModel

class SearchToolInput(BaseModel):
    query: str

class EmailToolInput(BaseModel):
    to: str
    body: str