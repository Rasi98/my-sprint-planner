from fastapi import APIRouter
from app.models import Sprint
from app.db import sprint_collection
from app.db import list_serial
from bson import ObjectId

router = APIRouter()


# GET all
@router.get("/")
async def get_sprints():
    sprints = list_serial(sprint_collection.find())
    return sprints


@router.post("/")
async def post_sprint(sprint: Sprint):
    sprint_collection.insert_one(dict(sprint))


@router.put("/{id}")
async def put_sprint(id: str, sprint: Sprint):
    sprint_collection.find_one_and_update({"_id": ObjectId(id)}, {"$set": dict(sprint)})


@router.delete("/{id}")
async def delete_sprint(id: str):
    sprint_collection.find_one_and_delete({"_id": ObjectId(id)})
