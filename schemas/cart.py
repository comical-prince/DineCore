from pydantic import BaseModel, Field


class CartSchema(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class CartResponseSchema(BaseModel):
    product_id: int
    product_name: str
    quantity: int


class CartUpdateSchema(BaseModel):
    product_id: int
    quantity: int = Field(ge=0)
