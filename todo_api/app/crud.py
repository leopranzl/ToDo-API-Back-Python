from typing import Dict, List
from . import schemas # Importa os schemas
from fastapi import HTTPException, status

_db_tasks: Dict[int, schemas.TaskDB] = {
    1: schemas.TaskDB(id=1, title="Comprar leite", description="Ir ao supermercado e comprar leite", completed=False),
    2: schemas.TaskDB(id=2, title="Estudar FastAPI", description="Ler a documentação oficial do FastAPI", completed=True),
}
_next_id = 3

def db_create_task(task_in: schemas.TaskCreate) -> schemas.TaskDB:
    global _next_id
    new_id = _next_id
    db_task = schemas.TaskDB(
        id=new_id,
        **task_in.model_dump(),
        completed=False
    )
    _db_tasks[new_id] = db_task
    _next_id += 1
    return db_task

def db_get_tasks(skip: int, limit: int) -> List[schemas.TaskDB]:
    return list(_db_tasks.values())[skip: skip + limit]

def db_get_task(task_id: int) -> schemas.TaskDB:
    task = _db_tasks.get(task_id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Tarefa com id {task_id} não encontrada"
        )
    return task
    
def db_update_task(task_id: int, task_in: schemas.TaskUpdate) -> schemas.TaskDB:
    task = _db_tasks.get(task_id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Tarefa com id {task_id} não encontrada"
        )
    update_data = task_in.model_dump(exclude_unset=True)
    db_task = db_task.model_copy(update=update_data)
    _db_tasks[task_id] = db_task
    return db_task

def db_delete_task(task_id: int) -> None:
    task = _db_tasks.get(task_id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Tarefa com id {task_id} não encontrada"
        )
    del _db_tasks[task_id]
    return

