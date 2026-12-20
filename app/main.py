import uvicorn
from fastapi import FastAPI
from app.db import Base, engine
from app.routes.tasks import router


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router, prefix="/tasks", tags=["tasks"])

if __name__ == "__main__":
    uvicorn.run(app, host='127.0.0.1', port=8000, reload=True)
