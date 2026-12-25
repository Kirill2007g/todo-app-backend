from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers.category import router as category_router
from app.api.routers.task import router as task_router
from app.db.session import engine
from app.models.base import Base


@asynccontextmanager
async def lifespan(_: FastAPI):

    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router=task_router)
app.include_router(router=category_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://192.168.128.1:3000",
        "http://localhost:8080",
        "http://192.168.128.1:3000/",
    ],
    allow_methods=["*"],
)


# @app.get("/categories")
# def read_categories(db: Session = Depends(get_db)) -> list[CategorySchema]:
#     categories_from_db = db.scalars(select(CategoryORM)).all()
#     return [category_orm_to_model(category) for category in categories_from_db]

# @app.post("/categories", status_code=status.HTTP_201_CREATED)
# def create_category(payload: CategoryCreateSchema, db: Session = Depends(get_db)) -> CategorySchema:
#     new_category = CategoryORM(name=payload.name)
#     db.add(new_category)
#     db.commit()

#     return category_orm_to_model(new_category)

# @app.patch("/categories/{category_id}")
# def update_category(category_id: str, payload: CategoryUpdateSchema, db: Session = Depends(get_db)):
#     category_for_update = db.get(CategoryORM, category_id)
#     if payload.name:
#         category_for_update.name = payload.name

#     db.commit()
#     return category_for_update


# @app.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_category(category_id: str, db: Session = Depends(get_db)):
#     category_for_delete = db.get(CategoryORM, category_id)
#     db.delete(category_for_delete)
#     db.commit()
