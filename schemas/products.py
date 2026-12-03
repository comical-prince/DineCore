from pydantic import BaseModel


class ProductSchema(BaseModel):
    id: int
    product: str
    price: float
    is_available: bool
