from pydantic import BaseModel, validator


class User(BaseModel):
    name: str
    email: str

    @validator("name")
    def strip_name(cls, v):
        return v.strip()

    class Config:
        orm_mode = True


def serialize(user: User) -> dict:
    return user.dict()
