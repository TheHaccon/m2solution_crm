from pydantic import BaseModel, Field


class CompanySettingsOut(BaseModel):
    name: str
    address: str
    phone: str
    email: str
    website: str

    model_config = {"from_attributes": True}


class CompanySettingsUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    address: str | None = None
    phone: str | None = Field(default=None, max_length=64)
    email: str | None = Field(default=None, max_length=255)
    website: str | None = Field(default=None, max_length=255)