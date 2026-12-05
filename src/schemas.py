
from pydantic import BaseModel, ConfigDict


class Usuarioschema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: bool | None = True
    admin: bool | None = False


    model_config = ConfigDict(from_attributes=True)
    

class pedidoschema(BaseModel):
    id: int
    nome: str

    model_config = ConfigDict(from_attributes=True)


class LoginSchema(BaseModel):
    email: str
    senha: str

    model_config = ConfigDict(from_attributes=True)

class ItensSchema(BaseModel):
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float

    model_config = ConfigDict(from_attributes=True)
   