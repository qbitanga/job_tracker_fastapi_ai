from pydantic import BaseModel

# this is the schema for the token response, which will be returned to the user after successful login
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"