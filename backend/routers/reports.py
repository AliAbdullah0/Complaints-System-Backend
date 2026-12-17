from collections import Counter
from fastapi import APIRouter,HTTPException,status
from prisma_client import prisma

route = APIRouter(prefix="/api/reports",tags=["reports"])
        
@route.get("/summary")
async def getSummary():
    complaints = await prisma.complaint.find_many()
    statusCounts = Counter(c.status for c in complaints)
    return {
        "total": len(complaints),
        **dict(statusCounts)
    }

@route.get("/by-department")
async def getComplaintsByDepartment():
    complaints = await prisma.complaint.find_many(
        include={"department": True}  
    )
 
    counts = Counter(
        c.department.name if c.department else "Unassigned"
        for c in complaints
    )
 
    return [
        {"department": name, "count": count}
        for name, count in counts.most_common()
    ]

@route.get("/by-category")
async def getComplaintsByCategory():
    complaints = await prisma.complaint.find_many(
        include={"category": True} 
    )
 
    counts = Counter(
        c.category.name if c.category else "Unassigned"
        for c in complaints
    )
 
    return [
        {"category": name, "count": count}
        for name, count in counts.most_common()
    ]


@route.get("/over-time")
async def getOverTime():
    complaints = await prisma.complaint.find_many()
 
    counts = Counter(c.createdAt.strftime("%Y-%m-%d") for c in complaints)
 
    return [
        {"date": date, "count": count}
        for date, count in sorted(counts.items())
    ]