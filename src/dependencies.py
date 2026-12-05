from fastapi import Depends, HTTPException
from jose import JWTError, jwt
from sqlalchemy.orm import Session, sessionmaker

from Config import ALGORITHM, SECRET_KEY
from models import db, usuario
from security import oauth2_schema


def criar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()

def verificar_token(token: str=Depends(oauth2_schema), session: Session = Depends(criar_sessao)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id_usuario = int(dic_info.get("sub"))
    except JWTError:
      
        raise HTTPException(status_code=401, detail="Acesso negado")
    buscar_usuario = session.query(usuario).filter(usuario.id == id_usuario).first()
    if not buscar_usuario:
        raise HTTPException(status_code=401, detail="Acesso inválido")
    return buscar_usuario
