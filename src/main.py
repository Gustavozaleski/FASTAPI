from pathlib import Path

from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from auth_routes import auth_router
from order_routes import order_router

app = FastAPI()


BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=str(BASE_DIR / "template"))
main_router = APIRouter(prefix="/home", tags=["home"])


@app.get("/", response_class=HTMLResponse)
async def Pagina_inicial(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"nome_usuario": "devesenvolvedor"}
    )


app.include_router(main_router)
app.include_router(auth_router)
app.include_router(order_router)
