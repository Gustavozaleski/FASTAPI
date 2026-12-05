
from pydantic import BaseModel, ConfigDict


class ResponsePedidoSchema(BaseModel):
    id: int 
    status: str
    preco: float


    model_config = ConfigDict(from_attributes=True)

