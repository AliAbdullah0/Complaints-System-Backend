from fastapi import APIRouter,HTTPException,status
from pydantic import BaseModel
from prisma_client import prisma
from datetime import datetime

route = APIRouter(prefix="/api/complaints",tags=["complaints"])

@route.get("")
async def getAllComplaints(
    status: str | None = None,
    departmentId: int | None = None,
    categoryId: int | None = None,
    studentId: int | None = None,
):
    where = {}
    if status:
        where["status"] = status
    if departmentId:
        where["departmentId"] = departmentId
    if categoryId:
        where["categoryId"] = categoryId
    if studentId:
        where["studentId"] = studentId

    complaints = await prisma.complaint.find_many(
        where=where,
        include={
            "department":True,
            "statusHistory":True,
            "category":True
        },
        order={
            "createdAt":"desc"
        }
    )

    return complaints

class ComplaintRequest(BaseModel):
    subject:str
    description:str
    departmentId:int
    categoryId:int
    studentId:int
    status:str = "Submitted"
    priority:str = "medium"

@route.post("")
async def createComplaint(req:ComplaintRequest):
    year = datetime.now().year
    count = await prisma.complaint.count()
    ref = f"CMP-{year}-{count + 1:03d}"
    newComplaint = await prisma.complaint.create(
        data={
            "referenceNumber":ref,
            "studentId":req.studentId,
            "description":req.description,
            "status":req.status,
            "subject":req.subject,
            "priority":req.priority,
            "categoryId":req.categoryId,
            "departmentId":req.departmentId
        }
    )
    
    return newComplaint

@route.get("/{id}")
async def getComplaintById(id:int):
    complaint = await prisma.complaint.find_unique(
        where={
            "id":id
        },
        include={
            "student":True,
            "department":True,
            "statusHistory":True,
            "category":True,
            "responses": {
                "include": {
                    "staff": True
                }
            }
        },
    )

    if not complaint:
        raise HTTPException(
            status_code=404,detail="Complaint not found"
        )
    return complaint

class StatusUpdate(BaseModel):
    status:str
    staffId:int

@route.patch("/{id}/status")
async def updateStatus(body:StatusUpdate,id:int):
    existing = await prisma.complaint.find_unique(where={"id": id})
    if not existing:
        raise HTTPException(status_code=404, detail="Complaint not found")
    complaint = await prisma.complaint.update(
        where={
            "id":id
        },
        data={
            "status":body.status
        }
    )
    await prisma.statushistory.create(
        data={
            "complaintId":id,
            "oldStatus":existing.status,
            "newStatus":body.status,
            "changedBy":body.staffId
        }
    )
    return complaint
    
    
class StaffResponseRequest(BaseModel):
    staffId:int
    text:str

@route.post("/{id}/response")
async def addResponse(req:StaffResponseRequest,id:int):
    response = await prisma.response.create(
        data={
            "complaintId":id,
            "staffId":req.staffId,
            "text":req.text
        }
    )
    return response

class ComplaintUpdate(BaseModel):
    subject: str | None = None
    description: str | None = None
    categoryId: int | None = None
    departmentId: int | None = None
    priority: str | None = None

@route.put("/{id}")
async def updateComplaint(req: ComplaintUpdate, id: int):
    # Check complaint exists first
    existing = await prisma.complaint.find_unique(where={"id": id})
    if not existing:
        raise HTTPException(status_code=404, detail="Complaint not found")

    data = {}
    if req.subject is not None:
        data["subject"] = req.subject
    if req.description is not None:
        data["description"] = req.description
    if req.categoryId is not None:
        data["categoryId"] = req.categoryId
    if req.departmentId is not None:
        data["departmentId"] = req.departmentId
    if req.priority is not None:
        data["priority"] = req.priority

    complaint = await prisma.complaint.update(
        where={"id": id},
        data=data
    )
    return complaint