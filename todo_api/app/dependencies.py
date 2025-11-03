from fastapi import Header, HTTPException, status
from .config import SECRET_TOKEN
from typing import Annotated

async def get_api_token(x_token: Annotated[str, Header()]):
    if x_token != SECRET_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticação inválido ou ausente",
        )