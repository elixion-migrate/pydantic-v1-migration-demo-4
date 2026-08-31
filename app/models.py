from pydantic import BaseModel, field_validator, ConfigDict


class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    email: str

    @field_validator("name")
    @classmethod
    def strip_name(cls, v):
        return v.strip()


def serialize(user: User) -> dict:
    return user.model_dump()
