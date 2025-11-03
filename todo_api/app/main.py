import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from . import router

app = FastAPI(title="Todo API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


# incluir o router
# esta linha adiciona todas as rotas (@router.post, @router.get, etc.) definidas no módulo router.py 
app.include_router(router.router)

@app.get("/")
async def root():
    return {"message": "bem-vindo a api de tarefas!"}
