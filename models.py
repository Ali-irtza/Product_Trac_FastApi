from pydantic import BaseModel, ConfigDict, Field, FiniteFloat


class Product(BaseModel):
    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)
    id: int = Field(gt=0, le=2_147_483_647)
    name: str = Field(min_length=1, max_length=200)
    price: FiniteFloat = Field(ge=0)
    quantity: int = Field(ge=0, le=2_147_483_647)
    description: str = Field(min_length=1, max_length=2000)
