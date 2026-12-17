from fastapi import APIRouter
from prisma_client import prisma 

route = APIRouter(prefix="/api",tags=["lookups"])

@route.get("/categories")
async def getCategories():
    return await prisma.category.find_many()

@route.get("/departments")
async def getDepartments():
    return await prisma.department.find_many()
