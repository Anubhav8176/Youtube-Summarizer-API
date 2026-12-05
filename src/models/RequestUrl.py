from pydantic import BaseModel, HttpUrl

class RequestUrl(BaseModel):
    url: HttpUrl