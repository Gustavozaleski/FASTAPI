from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from auth_routes import auth_router
from order_routes import order_router

app = FastAPI()


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")


app.include_router(auth_router)
app.include_router(order_router)
