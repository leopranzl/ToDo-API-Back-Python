from fastapi import APIRouter, Depends, status
from typing import List
from . import schemas, crud, dependencies

# Cria o router
router = APIRouter()

# Define o alias da dependencia
ProtectedEndpoint = Depends(dependencies.get_api_token)

@router.post(
    "/tasks/",
     response_model=schemas.TaskDB,
    status_code=status.HTTP_201_CREATED,
    dependencies=[ProtectedEndpoint]
    )
async def create_task(task_in: schemas.TaskCreate):
    return crud.db_create_task(task_in)

@router.get(
    "/tasks",
    response_model=List[schemas.TaskDB],
    dependencies=[ProtectedEndpoint]
)
async def read_tasks(skip: int = 0, limit: int = 10):
    return crud.db_get_tasks(skip=skip, limit=limit)

@router.get(
    "/tasks/{task_id}",
    response_model=schemas.TaskDB,
    dependencies=[ProtectedEndpoint]
)
async def read_task(task_id: int):
    return crud.db_get_task(task_id)

@router.put(
    "/tasks/{task_id}",
    response_model=schemas.TaskDB,
    dependencies=[ProtectedEndpoint]
    )
async def update_task(task_id: int, task_in: schemas.TaskUpdate):
    return crud.db_update_task(task_id, task_in)


@router.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[ProtectedEndpoint]
    )
async def delete_task(task_id: int):
    return crud.db_delete_task(task_id=task_id)
    